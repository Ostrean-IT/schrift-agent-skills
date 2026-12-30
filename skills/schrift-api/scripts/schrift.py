#!/usr/bin/env python3
"""Command-line client for the Schrift External API, built for AI coding agents.

Standard library only; Python 3.9+. The API key is read from the environment or from the
file written by `login`, sent only in the X-Api-Key header, and never printed.
Run `python schrift.py --help` for the commands.
"""

import argparse
import contextlib
import errno
import functools
import getpass
import hashlib
import http.client
import json
import math
import os
import re
import stat
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid

if os.name == "nt":
    import msvcrt
else:
    import fcntl

VERSION = "2.1.7"
USER_AGENT = "schrift-agent-skill/" + VERSION
DEFAULT_TIMEOUT = 100
CHECK_PATH = "External/Documents/Tasks"
CHECK_QUERY = [("IsMyTask", "true"), ("PageSize", "1")]
CURRENT_ASSIGNMENT_PATH = "External/Dictionaries/Assignments/Current"
LOCAL_HOSTS = {"localhost", "127.0.0.1", "::1"}
MAX_ERROR_BODY = 4000
LOCK_WAIT_SECONDS = 10

# One row per error class: exit code and the next step shown to the agent.
ERRORS = {
    "API_ERROR": (1, "Fix the request using errorLabel in the response body below."),
    "USAGE": (2, "Fix the command; run 'schrift.py <command> --help' for its options."),
    "NOT_CONFIGURED": (
        3,
        "Ask the user to run 'schrift.py login' in their own terminal, or to set "
        "SCHRIFT_BASE_URL and SCHRIFT_API_KEY. Never ask for the key in the chat.",
    ),
    "POSITION_NOT_CONFIGURED": (
        10,
        "This server cannot tell the key's own position. Ask the user for the id of the position the key "
        "was issued for, then run 'schrift.py set-position <id>' or set SCHRIFT_POSITION_ID.",
    ),
    "ASSIGNMENT_INACTIVE": (
        13,
        "The key's assignment is not in effect now (it ended or has not started). Tell the user; writes need "
        "a key of an active assignment.",
    ),
    "CONFIG_CONFLICT": (
        11,
        "SCHRIFT_BASE_URL differs from the address the saved key belongs to. Set both "
        "SCHRIFT_BASE_URL and SCHRIFT_API_KEY, or run 'schrift.py login' again for the new address.",
    ),
    "SECURE_STORE_FAILED": (
        12,
        "The key was not saved. Set SCHRIFT_BASE_URL and SCHRIFT_API_KEY (and SCHRIFT_POSITION_ID) "
        "as environment variables instead.",
    ),
    "KEY_REJECTED": (
        4,
        "The key is wrong, expired or revoked. The user issues a new one in their employee "
        "profile and runs 'schrift.py login' again.",
    ),
    "NETWORK_ERROR": (
        5,
        "Check the company address. If the agent runs in a sandbox (for example Codex), allow "
        "network access for this command.",
    ),
    "FORBIDDEN": (
        6,
        "The position has no access to this object, or the External API is switched off in the company's account settings. "
        "Do not retry; tell the user.",
    ),
    "BLOCKED": (
        7,
        "The web application firewall refused the request. Do not retry the same request; "
        "rephrase the content or tell the user.",
    ),
    "RATE_LIMITED": (8, "Too many requests. Wait before the next call and do not retry in a loop."),
    "POSITION_MISMATCH": (
        9,
        "The position sent does not belong to this key. Run 'schrift.py status': it shows the key's own "
        "position and where the configured one comes from. Fix SCHRIFT_POSITION_ID or run "
        "'schrift.py set-position <id>' with the key's position.",
    ),
    "API_DOCS_UNAVAILABLE": (
        14,
        "Say that you could not check the API documentation now, never that the API cannot do it. "
        "Retry later or open https://api-docs.ostrean.com in a browser.",
    ),
}

UPLOAD_BLOCKED_HINT = (
    "The web application firewall refused the file, usually because of its text. "
    "Put the file into a .zip archive and upload the archive."
)

_secrets = set()


class SchriftError(Exception):
    def __init__(self, code, message, hint=None, details=None):
        super().__init__(message)
        self.code = code
        self.message = message
        self.hint = hint or ERRORS[code][1]
        self.details = details
        self.status = None
        self.label = None

    @property
    def exit_code(self):
        return ERRORS[self.code][0]


def _redact(text):
    for secret in _secrets:
        if secret:
            text = text.replace(secret, "***")
    return text


def out(text=""):
    print(_redact(str(text)), file=sys.stdout)


def err(text=""):
    print(_redact(str(text)), file=sys.stderr)


# ---------------------------------------------------------------- configuration


def config_path():
    explicit = os.environ.get("SCHRIFT_CONFIG", "").strip()
    if explicit:
        return os.path.abspath(os.path.expanduser(explicit))
    if os.name == "nt":
        base = os.environ.get("APPDATA") or os.path.join(os.path.expanduser("~"), "AppData", "Roaming")
    else:
        base = os.environ.get("XDG_CONFIG_HOME") or os.path.join(os.path.expanduser("~"), ".config")
    return os.path.join(base, "schrift", "config.json")


def normalize_origin(raw):
    """Return scheme://host[:port] for an address typed as in the browser."""
    text = (raw or "").strip()
    if not text:
        raise SchriftError("USAGE", "The company address is empty.")
    if not re.match(r"^[A-Za-z][A-Za-z0-9+.-]*://", text):
        text = "https://" + text
    try:
        parts = urllib.parse.urlsplit(text)
        port = parts.port
    except ValueError:
        raise SchriftError("USAGE", "The company address is not a valid URL.")
    scheme = parts.scheme.lower()
    host = (parts.hostname or "").lower()
    if scheme not in ("https", "http") or not host:
        raise SchriftError("USAGE", "The company address must look like https://yourcompany.ostrean.com.")
    if parts.username or parts.password:
        raise SchriftError("USAGE", "The company address must not contain a user name or password.")
    if scheme == "http" and host not in LOCAL_HOSTS:
        raise SchriftError("USAGE", "Only HTTPS addresses are allowed (plain HTTP only for localhost).")
    shown_host = "[" + host + "]" if ":" in host else host
    default_port = 443 if scheme == "https" else 80
    suffix = ":" + str(port) if port and port != default_port else ""
    return scheme + "://" + shown_host + suffix


def _settings_file_error(path):
    return SchriftError(
        "NOT_CONFIGURED",
        "The settings file " + path + " cannot be read or is not valid.",
        "Ask the user to run 'schrift.py logout' and then 'schrift.py login' in their own terminal.",
    )


def load_file():
    path = config_path()
    if not os.path.exists(path):
        return {}
    try:
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError):
        raise _settings_file_error(path)
    if not isinstance(data, dict):
        raise _settings_file_error(path)
    return data


def _file_origin(data):
    if not data.get("base_url"):
        return None
    try:
        return normalize_origin(str(data["base_url"]))
    except SchriftError:
        raise _settings_file_error(config_path())


def check_key(key, source):
    """The only writer of _secrets: a value is masked exactly when it may be sent."""
    if not re.fullmatch(r"[\x21-\x7e]{8,512}", key):
        raise SchriftError(
            "USAGE",
            "The API key from " + source + " contains spaces, line breaks or other characters an API key "
            "cannot have; it was not sent.",
            "Copy the key again as one line: the user runs 'schrift.py login' in their own terminal or "
            "fixes SCHRIFT_API_KEY.",
        )
    _secrets.add(key)
    return key


def _parse_position(value, source):
    text = str(value).strip()
    if not text.isdigit() or int(text) <= 0:
        raise SchriftError("USAGE", source + " must be a positive whole number.")
    return int(text)


class Settings:
    def __init__(self, origin, key, key_source, position, position_source, file_data):
        self.origin = origin
        self.key = key
        self.key_source = key_source
        self.position = position
        self.position_source = position_source
        self.file_data = file_data


def resolve_settings(require_key=True, data=None):
    """Resolve from the given settings-file snapshot, or read the file once when none is given."""
    loader = load_file if data is None else (lambda: data)
    env_key = os.environ.get("SCHRIFT_API_KEY", "").strip()
    env_base = os.environ.get("SCHRIFT_BASE_URL", "").strip()
    if env_key:
        if not env_base:
            raise SchriftError(
                "NOT_CONFIGURED",
                "SCHRIFT_API_KEY is set but SCHRIFT_BASE_URL is not; an environment key is used "
                "only with an environment address.",
                "Set SCHRIFT_BASE_URL to the company address as well.",
            )
        origin = normalize_origin(env_base)
        key, key_source = check_key(env_key, "SCHRIFT_API_KEY"), "environment"
        # The saved login only contributes a position saved for the same address; a broken file is ignored.
        try:
            data = loader()
            file_origin = _file_origin(data)
        except SchriftError:
            data, file_origin = {}, None
    else:
        data = loader()
        file_origin = _file_origin(data)
        file_key = str(data.get("api_key") or "").strip()
        key = key_source = None
        if file_key and file_origin:
            if env_base and normalize_origin(env_base) != file_origin:
                raise SchriftError(
                    "CONFIG_CONFLICT",
                    "SCHRIFT_BASE_URL points to another address than the saved login; the saved key is "
                    "not sent there.",
                )
            origin = file_origin
            key, key_source = check_key(file_key, "the saved login"), "saved login"
        else:
            origin = normalize_origin(env_base) if env_base else file_origin

    if require_key and not key:
        raise SchriftError("NOT_CONFIGURED", "No API key is configured.")

    position, position_source = None, None
    env_position = os.environ.get("SCHRIFT_POSITION_ID", "").strip()
    same_origin = bool(file_origin) and file_origin == origin
    if env_position:
        position, position_source = _parse_position(env_position, "SCHRIFT_POSITION_ID"), "environment"
    elif data.get("position_id") and same_origin:
        try:
            position = _parse_position(data["position_id"], "position_id in " + config_path())
            position_source = "saved by set-position"
        except SchriftError:
            if key_source != "environment":
                raise
    if position is None and same_origin and key and str(data.get("api_key") or "").strip() == key:
        # The key's own position applies only to the key it was read for, unlike the address-wide set-position.
        try:
            position = _parse_position(data.get("key_position_id") or "", "key_position_id")
            position_source = "the key's own, saved at login"
        except SchriftError:
            position = None
    return Settings(origin, key, key_source, position, position_source, data)


def _system32():
    return os.path.join(os.environ.get("SystemRoot", r"C:\Windows"), "System32")


def _create_private_file(path):
    """Create a new file that only the current user can open and return a descriptor for writing."""
    if os.name != "nt":
        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0)
        return os.open(path, flags, 0o600)
    import ctypes
    import msvcrt
    from ctypes import wintypes

    advapi = ctypes.WinDLL("advapi32", use_last_error=True)
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    convert = advapi.ConvertStringSecurityDescriptorToSecurityDescriptorW
    convert.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, ctypes.POINTER(ctypes.c_void_p), ctypes.c_void_p]
    convert.restype = wintypes.BOOL
    create = kernel.CreateFileW
    create.argtypes = [
        wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, ctypes.c_void_p, wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE,
    ]
    create.restype = wintypes.HANDLE
    kernel.LocalFree.argtypes = [ctypes.c_void_p]

    class SecurityAttributes(ctypes.Structure):
        _fields_ = [("nLength", wintypes.DWORD), ("lpSecurityDescriptor", ctypes.c_void_p), ("bInheritHandle", wintypes.BOOL)]

    descriptor = ctypes.c_void_p()
    sddl = "D:P(A;;FA;;;" + _current_user_sid(_system32()) + ")"
    if not convert(sddl, 1, ctypes.byref(descriptor), None):
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        attributes = SecurityAttributes(ctypes.sizeof(SecurityAttributes), descriptor, False)
        # Share mode 0: nobody else can open, rename or delete the file while the key is written.
        handle = create(path, 0x40000000, 0, ctypes.byref(attributes), 1, 0x80, None)
        error = ctypes.get_last_error()
    finally:
        kernel.LocalFree(descriptor)
    if handle is None or handle == ctypes.c_void_p(-1).value:
        raise ctypes.WinError(error)
    return msvcrt.open_osfhandle(handle, os.O_WRONLY)


def _protect_new_file(descriptor, path):
    """Confirm that the still empty file behind the descriptor is private, or raise OSError."""
    if os.name == "nt":
        system32 = _system32()
        if not _acl_is_owner_only(system32, path, _current_user_sid(system32)):
            raise OSError("the file ACL grants access to someone else")
        return
    os.fchmod(descriptor, 0o600)
    info = os.fstat(descriptor)
    if info.st_mode & 0o077 or info.st_uid != os.geteuid():
        raise OSError("the file is not private")


def _check_folder(folder):
    if os.name == "nt":
        return
    info = os.stat(folder)
    if info.st_uid not in (os.geteuid(), 0):
        raise OSError("the settings folder belongs to another user")
    if info.st_mode & 0o022 and not info.st_mode & stat.S_ISVTX:
        raise OSError("other users can write to the settings folder")


def _current_user_sid(system32):
    result = subprocess.run(
        [os.path.join(system32, "whoami.exe"), "/user", "/fo", "csv", "/nh"],
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
    )
    match = re.search(rb"S-1-[0-9-]+", result.stdout)
    if result.returncode != 0 or not match:
        raise OSError("cannot determine the current user's SID")
    return match.group(0).decode("ascii")


def read_sddl(system32, path):
    folder = tempfile.mkdtemp(prefix="schrift-acl-")
    saved = os.path.join(folder, "acl.txt")
    try:
        result = subprocess.run(
            [os.path.join(system32, "icacls.exe"), path, "/save", saved],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        if result.returncode != 0 or not os.path.exists(saved):
            raise OSError("cannot read the file ACL")
        with open(saved, "rb") as handle:
            raw = handle.read()
    finally:
        try:
            if os.path.exists(saved):
                os.remove(saved)
            os.rmdir(folder)
        except OSError:
            pass
    text = raw.decode("utf-16-le", "replace") if b"\x00" in raw else raw.decode("mbcs", "replace")
    match = re.search(r"D:[A-Z]*(\([^)]*\))+", text)
    if not match:
        raise OSError("cannot parse the file ACL")
    return match.group(0)


def sid_bytes(text):
    """Binary form of a SID written as S-1-... or as an SDDL alias (LA, BA, SY): the same account compares equal."""
    import ctypes
    from ctypes import wintypes

    advapi = ctypes.WinDLL("advapi32", use_last_error=True)
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    convert = advapi.ConvertStringSidToSidW
    convert.argtypes = [wintypes.LPCWSTR, ctypes.POINTER(ctypes.c_void_p)]
    convert.restype = wintypes.BOOL
    advapi.GetLengthSid.argtypes = [ctypes.c_void_p]
    advapi.GetLengthSid.restype = wintypes.DWORD
    kernel.LocalFree.argtypes = [ctypes.c_void_p]
    sid = ctypes.c_void_p()
    if not convert(text, ctypes.byref(sid)):
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        return ctypes.string_at(sid, advapi.GetLengthSid(sid))
    finally:
        kernel.LocalFree(sid)


def _acl_is_owner_only(system32, path, sid):
    dacl = read_sddl(system32, path)
    flags = dacl[2 : dacl.index("(")]
    aces = re.findall(r"\(([^)]*)\)", dacl)
    if "P" not in flags or not aces:
        return False
    owner = sid_bytes(sid)
    for ace in aces:
        fields = ace.split(";")
        if len(fields) < 6 or fields[0] != "A":
            return False
        # icacls writes well-known accounts as aliases, e.g. LA for the built-in Administrator the CI runner uses.
        try:
            if sid_bytes(fields[5]) != owner:
                return False
        except OSError:
            return False
    return True


def save_file(data, path=None):
    path = path or config_path()
    folder = os.path.dirname(path)
    content = json.dumps(data, indent=2).encode("utf-8")
    temp = os.path.join(folder, "." + os.path.basename(path) + "." + uuid.uuid4().hex + ".tmp")
    descriptor = None
    created = False
    try:
        os.makedirs(folder, mode=0o700, exist_ok=True)
        _check_folder(folder)
        descriptor = _create_private_file(temp)
        created = True
        _protect_new_file(descriptor, temp)
        view = memoryview(content)
        while view:
            view = view[os.write(descriptor, view) :]
        os.fsync(descriptor)
        os.close(descriptor)
        descriptor = None
        # rename moves the same protected object (inode / protected DACL), so its checked rights travel with it.
        os.replace(temp, path)
        created = False
    except BaseException as error:
        for cleanup in (
            lambda: os.close(descriptor) if descriptor is not None else None,
            lambda: os.remove(temp) if created and os.path.exists(temp) else None,
        ):
            try:
                cleanup()
            except OSError:
                pass
        if not isinstance(error, OSError):
            raise
        raise SchriftError(
            "SECURE_STORE_FAILED",
            "Could not create a settings file readable only by you (" + str(error) + ").",
        )
    return path


# ---------------------------------------------------------------- workspace choice

WORKSPACE_MODES = ("none", "files", "schrift")


def workspace_path():
    """One choice file per settings profile, beside it and named after it; it never holds the key."""
    path = config_path()
    # One file per profile and no two profiles on one file: "work.json" -> "work.workspace.json", "work" -> "work.workspace".
    if path.endswith(".json"):  # case-sensitive, or "work.JSON" would share the file of "work.json"
        return path[:-5] + ".workspace.json"
    return path + ".workspace"


def workspace_company():
    """The company the script talks to now, the same address 'status' shows; '' when no address is configured."""
    return resolve_settings(require_key=False).origin or ""


def _workspace_file():
    """Return the whole per-profile file: {"companies": {address: choice}}; raise USAGE when it cannot be read."""
    path = workspace_path()
    if not os.path.exists(path):
        return {"companies": {}}
    try:
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError):
        data = None
    companies = data.get("companies") if isinstance(data, dict) else None
    if not isinstance(companies, dict) or not all(
        isinstance(item, dict) and item.get("mode") in WORKSPACE_MODES for item in companies.values()
    ):
        raise SchriftError(
            "USAGE",
            "The workspace file " + path + " cannot be read or is not valid.",
            "Ask the user which mode to keep, then run 'schrift.py workspace set <none|files|schrift>' to rewrite it.",
        )
    return data


def load_workspace(company):
    """Return the choice saved for this company of this profile, None when there is none."""
    return _workspace_file()["companies"].get(company)


def describe_company(company):
    return company or "no company address"


def workspace_subfolder(company):
    """The company's own folder inside schrift-ai/, so two companies in one working folder share no file."""
    if not company:
        return "no-company"
    scheme, rest = company.split("://", 1)
    # A non-Latin label becomes its punycode form, as a browser shows it, so two such addresses never share a name.
    if not rest.isascii():
        host, sep, port = rest.partition(":")  # not an IPv6 literal, so ":" can only start the port
        labels = [label if label.isascii() else "xn--" + label.encode("punycode").decode("ascii") for label in host.split(".")]
        rest = ".".join(labels) + sep + port
    # Port and IPv6 brackets -> characters every file system accepts; a host name never holds "_".
    name = re.sub(r"[^a-z0-9.-]", "_", rest)
    return name if scheme == "https" else scheme + "_" + name


def workspace_notes(company, folder=None):
    """Where the notes, index and archives of this company live."""
    relative = os.path.join("schrift-ai", workspace_subfolder(company))
    if folder:
        return os.path.join(folder, relative)
    return relative + os.sep + " in the working folder"


def describe_workspace(data, company):
    text = data["mode"]
    # Earlier options stay stored for a later switch back; only files mode uses the folder.
    if data["mode"] == "files" and data.get("folder"):
        text += " (" + workspace_notes(company, data["folder"]) + ")"
    return text


def _workspace_status_line(company):
    try:
        data = load_workspace(company)
    except SchriftError:
        return "Workspace: unreadable - " + workspace_path() + "; 'workspace set <mode>' rewrites it"
    return "Workspace: " + (describe_workspace(data, company) if data else "not set") + " - for " + describe_company(company)


def _try_lock(descriptor):
    """Take the OS lock without waiting; False while another descriptor holds it."""
    try:
        if os.name == "nt":
            os.lseek(descriptor, 0, os.SEEK_SET)
            msvcrt.locking(descriptor, msvcrt.LK_NBLCK, 1)
        else:
            fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return True
    except (BlockingIOError, PermissionError):
        return False
    except OSError as error:
        if os.name == "nt" and error.errno in (errno.EACCES, errno.EDEADLK):
            return False
        raise


@contextlib.contextmanager
def settings_lock(create_folder=True):
    """Serialize changes of the settings file between processes; hold it only around a re-read and a save.

    The OS lock lives on an open descriptor of a lock file that is never deleted, so it ends with its process.
    """
    path = config_path()
    folder = os.path.dirname(path)
    try:
        if create_folder:
            os.makedirs(folder, mode=0o700, exist_ok=True)
        elif not os.path.isdir(folder):
            raise OSError("the settings folder does not exist")
        flags = os.O_RDWR | os.O_CREAT | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_BINARY", 0)
        descriptor = os.open(path + ".lock", flags, 0o600)
    except OSError as error:
        raise SchriftError("SECURE_STORE_FAILED", "Could not open the settings lock (" + str(error) + ").")
    try:
        deadline = time.monotonic() + LOCK_WAIT_SECONDS
        while True:
            try:
                if _try_lock(descriptor):
                    break
            except OSError as error:
                raise SchriftError("SECURE_STORE_FAILED", "Could not lock the settings file (" + str(error) + ").")
            if time.monotonic() >= deadline:
                raise SchriftError(
                    "SECURE_STORE_FAILED",
                    "Another schrift.py process is changing the settings file; nothing was saved.",
                    "Run the command again in a moment.",
                )
            time.sleep(0.05)
    except BaseException:
        os.close(descriptor)
        raise
    try:
        yield _HeldLock(descriptor)
    finally:
        if os.name == "nt":
            try:
                os.lseek(descriptor, 0, os.SEEK_SET)
                msvcrt.locking(descriptor, msvcrt.LK_UNLCK, 1)
            except OSError:
                pass
        os.close(descriptor)


class _HeldLock:
    """The lock file's content is the logout generation: it survives the settings file, so a removal is visible."""

    def __init__(self, descriptor):
        self.descriptor = descriptor

    def generation(self):
        os.lseek(self.descriptor, 0, os.SEEK_SET)
        return os.read(self.descriptor, 64).decode("ascii", "replace")

    def mark_logout(self):
        os.lseek(self.descriptor, 0, os.SEEK_SET)
        os.ftruncate(self.descriptor, 0)
        os.write(self.descriptor, uuid.uuid4().hex.encode("ascii"))


def _login_identity(data):
    """Address, key and login id of a settings file; any change between a read and a save means another login."""
    return _file_origin(data), str(data.get("api_key") or "").strip(), data.get("login_id")


def _identity_or_unreadable(data_loader):
    try:
        return _login_identity(data_loader())
    except SchriftError:
        return "unreadable"


def _settings_state(lock, data_loader):
    """What a save must find unchanged: the login in the file and the logout generation (a file that came and went)."""
    try:
        generation = lock.generation()
    except OSError as error:
        raise SchriftError("SECURE_STORE_FAILED", "Could not read the settings lock (" + str(error) + ").")
    return _identity_or_unreadable(data_loader), generation


# ---------------------------------------------------------------- HTTP


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _opener():
    return urllib.request.build_opener(_NoRedirect())


def build_url(origin, path, query=None):
    text = (path or "").strip()
    if not text:
        raise SchriftError("USAGE", "The API path is empty.")
    if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*://", text):
        parts = urllib.parse.urlsplit(text)
        if normalize_origin(parts.scheme + "://" + parts.netloc) != origin:
            raise SchriftError("USAGE", "A full URL must point to the configured company address " + origin + ".")
        url = origin + (parts.path or "/") + ("?" + parts.query if parts.query else "")
    else:
        relative = text.lstrip("/")
        if not relative.lower().startswith("api/v1/"):
            relative = "api/v1/" + relative
        url = origin + "/" + relative
    if query:
        url += ("&" if "?" in url else "?") + urllib.parse.urlencode(query)
    return url


def _short(url, origin):
    return url[len(origin) :] if url.startswith(origin) else url


class Response:
    def __init__(self, status, headers, body):
        self.status = status
        self.headers = headers
        self.body = body


def _classify(status, headers, body, upload=False):
    text = body.decode("utf-8", "replace")
    content_type = (headers.get("Content-Type") or "").lower() if headers else ""
    parsed = None
    try:
        parsed = json.loads(text) if text.strip() else None
    except ValueError:
        parsed = None
    shown = text if len(text) <= MAX_ERROR_BODY else text[:MAX_ERROR_BODY] + "\n... (truncated)"
    if status == 401:
        return SchriftError("KEY_REJECTED", "HTTP 401: the API key was not accepted.")
    if status == 403:
        is_html = "html" in content_type or text.lstrip().startswith("<")
        is_firewall = isinstance(parsed, dict) and parsed.get("cloudflare_error")
        if is_html or is_firewall:
            name = parsed.get("error_name") if isinstance(parsed, dict) else None
            message = "HTTP 403: the request was blocked before reaching Schrift" + (" (" + name + ")." if name else ".")
            return SchriftError("BLOCKED", message, UPLOAD_BLOCKED_HINT if upload else None)
        return SchriftError("FORBIDDEN", "HTTP 403: access denied.", details=shown or None)
    if status == 429:
        retry = headers.get("Retry-After") if headers else None
        scope = headers.get("X-RateLimit-Scope") if headers else None
        if not scope and isinstance(parsed, dict) and isinstance(parsed.get("limit"), str):
            scope = parsed.get("limit")
        hint = (ERRORS["RATE_LIMITED"][1] + (" Retry-After: " + retry + " s." if retry else "")
                + (" Limit: " + scope + "." if scope else ""))
        return SchriftError("RATE_LIMITED", "HTTP 429: rate limit reached.", hint)
    if status == 422 and "couldn't set current position" in text.lower():
        return SchriftError("POSITION_MISMATCH", "HTTP 422: Couldn't Set Current Position.", details=shown)
    if 300 <= status < 400:
        location = headers.get("Location") if headers else None
        target = urllib.parse.urlsplit(location).netloc if location else ""
        return SchriftError(
            "API_ERROR",
            "HTTP " + str(status) + ": the server redirected" + (" to " + target if target else "") + "; redirects are not followed.",
            "Use the exact company address shown in the browser address bar.",
        )
    return SchriftError("API_ERROR", "HTTP " + str(status) + " from the API.", details=shown or None)


def _error_label(body):
    try:
        parsed = json.loads(body.decode("utf-8", "replace"))
    except ValueError:
        return None
    if not isinstance(parsed, dict):
        return None
    for name, value in parsed.items():
        if name.lower() == "errorlabel" and isinstance(value, str):
            return value
    return None


def send(settings, method, url, body=None, content_type=None, extra_headers=None, timeout=DEFAULT_TIMEOUT, upload=False, sink=None):
    request = urllib.request.Request(url, data=body, method=method)
    request.add_header("X-Api-Key", settings.key)
    request.add_header("User-Agent", USER_AGENT)
    request.add_header("Accept", "application/json")
    if content_type:
        request.add_header("Content-Type", content_type)
    for name, value in (extra_headers or {}).items():
        request.add_header(name, value)
    try:
        response = _opener().open(request, timeout=timeout)
    except urllib.error.HTTPError as error:
        try:
            payload = error.read()
        except (OSError, http.client.HTTPException):
            payload = b""
        classified = _classify(error.code, error.headers, payload, upload)
        classified.status = error.code
        classified.label = _error_label(payload)
        if ((error.headers.get("Idempotent-Replayed") if error.headers else "") or "").strip().lower() == "true":
            classified.message += (
                " (Idempotent-Replayed: the saved answer of the first request with this key; its write may already be saved -"
                " read it back, do not resend with a new key)"
            )
        raise classified
    except (urllib.error.URLError, OSError, http.client.HTTPException) as error:
        reason = getattr(error, "reason", None) or error
        raise SchriftError("NETWORK_ERROR", "Cannot reach " + settings.origin + ": " + str(reason) + ".")
    try:
        with response:
            if sink is not None:
                size = 0
                while True:
                    chunk = response.read(65536)
                    if not chunk:
                        break
                    sink.write(chunk)
                    size += len(chunk)
                expected = (response.headers.get("Content-Length") or "").strip()
                if expected.isdigit() and size != int(expected):
                    raise SchriftError(
                        "NETWORK_ERROR",
                        "The download stopped after " + str(size) + " of " + expected + " bytes; nothing was saved.",
                    )
                return Response(response.status, response.headers, size)
            return Response(response.status, response.headers, response.read())
    except (OSError, http.client.HTTPException) as error:
        raise SchriftError("NETWORK_ERROR", "The connection broke while reading the answer: " + str(error) + ".")


# ---------------------------------------------------------------- commands


def _parse_query(items):
    pairs = []
    for item in items or []:
        if "=" not in item:
            raise SchriftError("USAGE", "Query parameter '" + item + "' must look like Name=Value.")
        name, value = item.split("=", 1)
        if not name.strip():
            raise SchriftError("USAGE", "Query parameter '" + item + "' has no name.")
        pairs.append((name.strip(), value))
    return pairs


def _read_body(args):
    if args.body is not None and args.body_file is not None:
        raise SchriftError("USAGE", "Use either --body or --body-file, not both.")
    if args.body_file == "-":
        text = sys.stdin.buffer.read().decode("utf-8-sig")
    elif args.body_file is not None:
        try:
            with open(args.body_file, "rb") as handle:
                text = handle.read().decode("utf-8-sig")
        except OSError as error:
            raise SchriftError("USAGE", "Cannot read the body file: " + str(error) + ".")
    elif args.body is not None:
        text = args.body
    else:
        return None
    try:
        return json.loads(text)
    except ValueError as error:
        raise SchriftError("USAGE", "The request body is not valid JSON: " + str(error) + ".")


class KeyAssignment:
    def __init__(self, position_id, position_name, employee_name, active):
        self.position_id = position_id
        self.position_name = position_name
        self.employee_name = employee_name
        self.active = active

    def describe(self):
        position = str(self.position_id) if self.position_id else "?"
        return "position " + position + ' "' + self.position_name + '" of ' + self.employee_name


def _positive_int(value):
    return value if isinstance(value, int) and not isinstance(value, bool) and value > 0 else None


def read_key_assignment(settings, timeout):
    """Return (KeyAssignment, None), or (None, reason) when this server cannot tell the key's position."""
    try:
        response = send(settings, "GET", build_url(settings.origin, CURRENT_ASSIGNMENT_PATH), timeout=timeout)
    except SchriftError as error:
        if error.status == 404:
            return None, "this server has no " + CURRENT_ASSIGNMENT_PATH + " (HTTP 404)"
        if error.status == 422 and error.label == "Exceptions.RecordWasNotFound":
            return None, "the key is not issued for an assignment (HTTP 422 RecordWasNotFound)"
        raise
    try:
        parsed = json.loads(response.body.decode("utf-8"))
    except ValueError:
        parsed = None
    data = parsed.get("Data") if isinstance(parsed, dict) else None
    if not isinstance(data, dict):
        raise SchriftError("API_ERROR", CURRENT_ASSIGNMENT_PATH + " answered without an assignment.")
    position_id = _positive_int(data.get("PositionId"))
    active = data.get("IsActual") is True
    if active and position_id is None:
        raise SchriftError("API_ERROR", CURRENT_ASSIGNMENT_PATH + " answered without a valid PositionId.")
    return (
        KeyAssignment(
            position_id,
            str(data.get("PositionName") or "(no name)"),
            str(data.get("EmployeeName") or "(no name)"),
            active,
        ),
        None,
    )


def _inactive_error(assignment, suffix):
    return SchriftError("ASSIGNMENT_INACTIVE", "The key's assignment (" + assignment.describe() + ") is not active; " + suffix)


def _apply_position(payload, settings, timeout, dry_run):
    """Fill a top-level CurrentPositionId of 0/null; return a note for a dry run, which sends nothing at all."""
    if not isinstance(payload, dict) or "CurrentPositionId" not in payload:
        return None
    value = payload["CurrentPositionId"]
    if not (value is None or value == 0 or value == "0" or value == ""):
        return None
    if settings.position is not None:
        payload["CurrentPositionId"] = settings.position
        return None
    if dry_run:
        return (
            "CurrentPositionId will be the key's own position, read from " + CURRENT_ASSIGNMENT_PATH
            + " when the request is sent; 'schrift.py status' shows it."
        )
    # Never send 0: with an administrative key the server would record the write from no position at all.
    assignment, reason = read_key_assignment(settings, timeout)
    if assignment is None:
        raise SchriftError(
            "POSITION_NOT_CONFIGURED",
            "The body needs CurrentPositionId, no position is configured and " + reason + ". Nothing was sent.",
        )
    if not assignment.active:
        raise _inactive_error(assignment, "nothing was sent.")
    payload["CurrentPositionId"] = assignment.position_id
    err("Position: " + assignment.describe() + " - the API key's own position." + _remember_key_position(settings, assignment))
    return None


def _remember_key_position(settings, assignment):
    """Save the read position for the saved login it belongs to; a key only from the environment is not saved."""
    if settings.key_source != "saved login":
        return ""
    try:
        with settings_lock(create_folder=False):
            data = load_file()
            # A login replaced, removed or saved again during the read is not the one the answer belongs to.
            if _login_identity(data) != _login_identity(settings.file_data):
                return ""
            if data.get("key_position_id") == assignment.position_id:
                return ""
            data["key_position_id"] = assignment.position_id
            save_file(data)
    except SchriftError as error:
        return " Not saved (" + error.message + "); the next write reads it again."
    return " Saved for the next writes."


def _print_body(response, args):
    body = response.body
    for secret in _secrets:
        if secret:
            body = body.replace(secret.encode("utf-8"), b"***")
    if args.output:
        with open(args.output, "wb") as handle:
            handle.write(body)
        out("HTTP " + str(response.status) + "; " + str(len(body)) + " bytes -> " + args.output)
        return
    if not body:
        out("HTTP " + str(response.status))
        return
    text = body.decode("utf-8", "replace")
    if args.pretty:
        try:
            text = json.dumps(json.loads(text), indent=2, ensure_ascii=False)
        except ValueError:
            pass
    out(text)


def cmd_request(args):
    method = args.command.upper()
    settings = resolve_settings()
    url = build_url(settings.origin, args.path, _parse_query(args.query))
    payload = _read_body(args) if method != "GET" else None
    headers = None
    key = getattr(args, "idempotency_key", None)
    if key is not None:
        if not re.fullmatch(r"[\x21-\x7e]{1,255}", key):
            raise SchriftError("USAGE", "--idempotency-key must be 1-255 visible ASCII characters without spaces.")
        headers = {"Idempotency-Key": key}
    body = None
    note = None
    if payload is not None:
        note = _apply_position(payload, settings, args.timeout, args.dry_run)
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    if args.dry_run:
        out("DRY RUN - nothing was sent")
        out(method + " " + url)
        out("X-Api-Key: (hidden, from " + settings.key_source + ")")
        if note:
            out("Note: " + note)
        if headers:
            out("Idempotency-Key: " + headers["Idempotency-Key"])
        if payload is not None:
            out(json.dumps(payload, indent=2, ensure_ascii=False))
        return 0
    response = send(
        settings,
        method,
        url,
        body,
        "application/json; charset=utf-8" if body is not None else None,
        extra_headers=headers,
        timeout=args.timeout,
    )
    if headers and (response.headers.get("Idempotent-Replayed") or "").strip().lower() == "true":
        err("Note: Idempotent-Replayed - this is the saved answer of the first request with this key; nothing was created again.")
    _print_body(response, args)
    return 0


def _check(settings, timeout):
    send(settings, "GET", build_url(settings.origin, CHECK_PATH, CHECK_QUERY), timeout=timeout)


def cmd_status(args):
    out("schrift-agent-skill " + VERSION + " (Python " + sys.version.split()[0] + ")")
    path = config_path()
    out("Settings file: " + path + (" (exists)" if os.path.exists(path) else " (none)"))
    settings = resolve_settings(require_key=False)
    out("Address: " + (settings.origin or "not set"))
    out("API key: " + ("set (" + settings.key_source + ")" if settings.key else "not set"))
    if settings.position:
        out("Position: " + str(settings.position) + " (" + settings.position_source + ")")
    else:
        out("Position: not saved - writes that need CurrentPositionId read the key's own position first")
    out(_workspace_status_line(settings.origin or ""))
    if not settings.key:
        raise SchriftError("NOT_CONFIGURED", "No API key is configured.")
    _check(settings, args.timeout)
    out("Connection: OK")
    try:
        assignment, reason = read_key_assignment(settings, args.timeout)
    except SchriftError as error:
        out("Key's position: not read now (" + error.code + ": " + error.message + ")")
        return 0
    if assignment is None:
        out("Key's position: unknown - " + reason + "; writes need 'set-position <id>' or SCHRIFT_POSITION_ID")
        return 0
    out(
        "Key's position: " + assignment.describe()
        + (" (assignment active)" if assignment.active else " (assignment NOT active - writes are refused)")
    )
    if settings.position and assignment.position_id and settings.position != assignment.position_id:
        out(
            "Warning: the configured position " + str(settings.position) + " (" + settings.position_source
            + ") is not the key's own; writes with CurrentPositionId 0 will fail with POSITION_MISMATCH."
        )
    return 0


def cmd_login(args):
    if not sys.stdin.isatty():
        raise SchriftError(
            "USAGE",
            "login needs an interactive terminal: the key is typed with hidden input.",
            "Ask the user to run 'schrift.py login' in their own terminal, not through the agent.",
        )
    address = args.address or input("Company address, as in your browser (https://yourcompany.ostrean.com): ")
    origin = normalize_origin(address)
    key = getpass.getpass("API key (input hidden): ").strip()
    if not key:
        raise SchriftError("USAGE", "The API key is empty.")
    check_key(key, "the input")
    settings = Settings(origin, key, "login", None, None, {})
    with settings_lock() as lock:
        before = _settings_state(lock, load_file)
    _check(settings, args.timeout)
    assignment, unknown, server_cannot_tell = None, None, False
    try:
        assignment, reason = read_key_assignment(settings, args.timeout)
        if assignment is None:
            unknown, server_cannot_tell = "The key's position is unknown: " + reason + ".", True
    except SchriftError as error:
        unknown = "The key's position could not be read now (" + error.code + "); writes read it when they need it."
    if assignment is not None and not assignment.active:
        raise _inactive_error(assignment, "the login was not saved and the previous one is unchanged.")
    data = {"base_url": origin, "api_key": key, "login_id": uuid.uuid4().hex}
    with settings_lock() as lock:
        if _settings_state(lock, load_file) != before:
            raise SchriftError(
                "CONFIG_CONFLICT",
                "The saved login changed while the key was being checked (another login or logout); "
                "this login was not saved.",
                "Run 'schrift.py status' to see the current login, then 'schrift.py login' again if needed.",
            )
        try:
            previous = load_file()
            same_login = _login_identity(previous)[:2] == (origin, key)
        except SchriftError:
            same_login, previous = False, {}
        if same_login:
            # A position chosen for another key would act for the wrong assignment, so only the same key keeps it;
            # a server that answered it cannot tell the key's position refutes the one saved before.
            for name in ("position_id",) if server_cannot_tell else ("position_id", "key_position_id"):
                if previous.get(name):
                    data[name] = previous[name]
        if assignment is not None:
            data["key_position_id"] = assignment.position_id
        path = save_file(data)
    out("Logged in to " + origin + ". The key is saved in " + path + " (readable only by you).")
    if os.environ.get("SCHRIFT_API_KEY", "").strip():
        err("Note: SCHRIFT_API_KEY is set in the environment and takes precedence over the saved login.")
    if assignment is not None:
        out("Position: " + assignment.describe() + " - the key's own position, used for writes.")
        explicit = data.get("position_id")
        if explicit and str(explicit) != str(assignment.position_id):
            err("Note: position " + str(explicit) + " saved by set-position takes precedence over the key's own.")
    else:
        out(unknown)
        if server_cannot_tell and "position_id" not in data and "key_position_id" not in data:
            out("Next: ask the user for the key's position id and run 'schrift.py set-position <id>'.")
    return 0


def cmd_logout(args):
    path = config_path()
    removed = False
    if os.path.isdir(os.path.dirname(path)):
        with settings_lock(create_folder=False) as lock:
            if os.path.exists(path):
                try:
                    lock.mark_logout()
                except OSError:
                    pass  # removing the key matters more than flagging the removal to commands already running
                os.remove(path)
                removed = True
    out("Removed " + path + "." if removed else "No saved login.")
    if os.environ.get("SCHRIFT_API_KEY", "").strip():
        err("Note: SCHRIFT_API_KEY is still set in the environment.")
    return 0


def cmd_set_position(args):
    position = _parse_position(args.position_id, "The position id")
    # One strict read serves both the key and the final comparison; a broken file is not rewritten.
    with settings_lock() as lock:
        data = load_file()
        before = _settings_state(lock, lambda: data)
    settings = resolve_settings(data=data)
    file_origin = _file_origin(data)
    if file_origin and file_origin != settings.origin:
        raise SchriftError(
            "CONFIG_CONFLICT",
            "The saved login belongs to " + file_origin + ", not to " + settings.origin + ".",
            "Set SCHRIFT_POSITION_ID in the environment together with SCHRIFT_BASE_URL and SCHRIFT_API_KEY.",
        )
    base = "External/Dictionaries/Positions/" + str(position)
    found = json.loads(send(settings, "GET", build_url(settings.origin, base), timeout=args.timeout).body or b"{}")
    details = found.get("Data") if isinstance(found, dict) else None
    if not isinstance(details, dict):
        raise SchriftError("API_ERROR", "Position " + str(position) + " was not found.")
    if not details.get("IsActive"):
        raise SchriftError("USAGE", "Position " + str(position) + " is deactivated; choose an active position.")
    people = None
    try:
        listed = json.loads(
            send(settings, "GET", build_url(settings.origin, base + "/Assignments", [("IsActual", "true")]), timeout=args.timeout).body
            or b"{}"
        )
        people = [
            item.get("EmployeeName")
            for item in (listed.get("Data") or [] if isinstance(listed, dict) else [])
            if isinstance(item, dict) and item.get("EmployeeName")
        ]
    except SchriftError as error:
        # The employee list needs the Organizations read permission, which an ordinary employee's key lacks.
        if error.code != "FORBIDDEN":
            raise
    try:
        assignment, _ = read_key_assignment(settings, args.timeout)
    except SchriftError:
        assignment = None
    with settings_lock() as lock:
        # Saving the copy read before the network calls could undo a logout or a new login made meanwhile.
        current = load_file()
        if _settings_state(lock, lambda: current) != before:
            raise SchriftError(
                "CONFIG_CONFLICT",
                "The saved login changed while the position was being checked; nothing was saved.",
                "Run 'schrift.py status' and then 'schrift.py set-position " + str(position) + "' again.",
            )
        current["base_url"] = settings.origin
        current["position_id"] = position
        path = save_file(current)
    out("Position " + str(position) + ": " + str(details.get("PositionName") or "(no name)") + " (active).")
    if people is None:
        out("Employees: not readable with this key (needs the Organizations read permission)")
    else:
        out("Employees: " + (", ".join(people) if people else "none currently assigned"))
    out("Saved in " + path + ".")
    if assignment is not None and assignment.position_id and assignment.position_id != position:
        err(
            "Warning: the API key's own position is " + assignment.describe() + "; writes from position "
            + str(position) + " will likely fail with POSITION_MISMATCH."
        )
    env_position = os.environ.get("SCHRIFT_POSITION_ID", "").strip()
    if env_position and env_position != str(position):
        err("Note: SCHRIFT_POSITION_ID=" + env_position + " is set in the environment and takes precedence.")
    return 0


def _workspace_id(value, name):
    try:
        number = int(value)
    except ValueError:
        number = 0
    if number <= 0:
        raise SchriftError("USAGE", name + " must be a positive whole number, not '" + value + "'.")
    return number


def cmd_workspace(args):
    company = workspace_company()
    if args.action is None:
        if args.mode or args.folder or args.document_type or args.journal:
            raise SchriftError("USAGE", "Use 'workspace set <none|files|schrift> [options]' to save a choice.")
        data = load_workspace(company)
        out("Company: " + describe_company(company))
        out("Workspace: " + (data["mode"] if data else "not set"))
        out("Notes: " + workspace_notes(company, data.get("folder") if data else None))
        if data:
            out("Folder: " + (data.get("folder") or "not set"))
            out("Document type: " + str(data.get("document_type") or "not set"))
            out("Journal: " + str(data.get("journal") or "not set"))
        out("Saved in " + workspace_path() + (" (exists)" if os.path.exists(workspace_path()) else " (none)"))
        return 0
    if args.action != "set":
        raise SchriftError("USAGE", "Unknown workspace action '" + args.action + "'; use 'workspace set <mode>'.")
    if args.mode not in WORKSPACE_MODES:
        raise SchriftError("USAGE", "The workspace mode must be one of: " + ", ".join(WORKSPACE_MODES) + ".")
    try:
        whole = _workspace_file()
    except SchriftError:
        whole = {"companies": {}}  # 'set' is the documented way to rewrite a broken file
    data = dict(whole["companies"].get(company) or {})
    data["mode"] = args.mode
    if args.folder:
        folder = os.path.abspath(os.path.expanduser(args.folder))
        if not os.path.isdir(folder):
            raise SchriftError("USAGE", "The folder " + folder + " does not exist.")
        data["folder"] = folder
    if args.document_type:
        data["document_type"] = _workspace_id(args.document_type, "The document type id")
    if args.journal:
        data["journal"] = _workspace_id(args.journal, "The journal id")
    whole["companies"][company] = data
    try:
        path = save_file(whole, workspace_path())
    except SchriftError as error:
        raise SchriftError(
            "SECURE_STORE_FAILED",
            error.message,
            "The choice was not saved. Tell the user and keep it in settings.md of this company's notes folder instead: "
            + workspace_notes(company, data.get("folder"))
            + ".",
        )
    out("Workspace: " + describe_workspace(data, company) + " - for " + describe_company(company) + ". Saved in " + path + ".")
    return 0


def _multipart(field, filename, content):
    boundary = "----schrift" + uuid.uuid4().hex
    safe = filename.replace("\r", "").replace("\n", "").replace('"', "%22")
    encoded = urllib.parse.quote(filename, safe="")
    head = (
        "--" + boundary + "\r\n"
        'Content-Disposition: form-data; name="' + field + '"; filename="' + safe + "\"; filename*=UTF-8''" + encoded + "\r\n"
        "Content-Type: application/octet-stream\r\n\r\n"
    ).encode("utf-8")
    tail = ("\r\n--" + boundary + "--\r\n").encode("ascii")
    return head + content + tail, "multipart/form-data; boundary=" + boundary


def cmd_upload(args):
    path = args.file
    if not os.path.isfile(path):
        raise SchriftError("USAGE", "File not found: " + path)
    settings = resolve_settings()
    url = build_url(settings.origin, "api/v1/external/file-storage")
    with open(path, "rb") as handle:
        content = handle.read()
    name = os.path.basename(path)
    entry = {
        "Guid": None,
        "Type": args.attachment_type,
        "Name": os.path.splitext(name)[0],
        "Size": len(content),
        "Hash": hashlib.sha256(content).hexdigest(),
    }
    if args.dry_run:
        out("DRY RUN - nothing was sent")
        out("POST " + url + "  (multipart field 'file', X-FileType: " + str(args.file_type) + ")")
        out(os.path.abspath(path) + "  " + str(len(content)) + " bytes")
        return 0
    body, content_type = _multipart("file", name, content)
    response = send(
        settings,
        "POST",
        url,
        body,
        content_type,
        {"X-FileType": str(args.file_type)},
        timeout=args.timeout,
        upload=True,
    )
    text = response.body.decode("utf-8", "replace").strip()
    try:
        parsed = json.loads(text)
    except ValueError:
        parsed = text
    if isinstance(parsed, dict):
        guid = next((value for name, value in parsed.items() if name.lower() == "data"), None)
    else:
        guid = parsed
    if not isinstance(guid, str) or not re.match(r"^[0-9a-fA-F-]{36}$", guid.strip()):
        raise SchriftError("API_ERROR", "The upload answer carries no file id.", details=text[:MAX_ERROR_BODY] or None)
    entry["Guid"] = guid.strip()
    rendered = json.dumps(entry, indent=2)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as handle:
            handle.write(rendered)
        out("Uploaded " + name + " -> " + args.output)
    else:
        out(rendered)
    return 0


def cmd_download(args):
    guid = args.guid.strip()
    if not re.match(r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$", guid):
        raise SchriftError("USAGE", "The file id must be a GUID (FileGuid from .../Files).")
    settings = resolve_settings()
    url = build_url(settings.origin, "api/v1/external/file-storage/" + guid + "/file")
    target = os.path.abspath(args.output)
    if args.dry_run:
        out("DRY RUN - nothing was sent")
        out("GET " + url + " -> " + target)
        return 0
    folder = os.path.dirname(target) or "."
    descriptor, temp = tempfile.mkstemp(prefix=".schrift-download-", dir=folder)
    try:
        with os.fdopen(descriptor, "wb") as sink:
            response = send(settings, "GET", url, timeout=args.timeout, sink=sink)
        os.replace(temp, target)
    except BaseException:
        try:
            os.remove(temp)
        except OSError:
            pass
        raise
    out("HTTP " + str(response.status) + "; " + str(response.body) + " bytes -> " + target)
    return 0


# ---------------------------------------------------------------- API documentation search

API_DOCS_URL = "https://api-docs.ostrean.com"
API_DOCS_SPECS = ("docum", "filestorage", "webhooks")
DOCS_MAX_AGE = 24 * 3600
API_DOCS_METHODS = ("get", "post", "put", "patch", "delete")


def _api_docs_base():
    return (os.environ.get("SCHRIFT_API_DOCS_URL") or API_DOCS_URL).strip().rstrip("/")


def _fetch_public(url, timeout):
    """Bytes of a public documentation file; no key is sent."""
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with _opener().open(request, timeout=timeout) as response:
            return response.read()
    except urllib.error.HTTPError as error:
        raise SchriftError("API_DOCS_UNAVAILABLE", "HTTP " + str(error.code) + " for " + url + ".")
    except (urllib.error.URLError, OSError, http.client.HTTPException) as error:
        reason = getattr(error, "reason", None) or error
        raise SchriftError("API_DOCS_UNAVAILABLE", "Cannot download " + url + ": " + str(reason) + ".")


def _write_cache(target, payload):
    folder = os.path.dirname(target)
    os.makedirs(folder, exist_ok=True)
    descriptor, temp = tempfile.mkstemp(prefix=".docs-", dir=folder)
    try:
        with os.fdopen(descriptor, "wb") as handle:
            handle.write(payload)
        os.replace(temp, target)
    except BaseException:
        try:
            os.remove(temp)
        except OSError:
            pass
        raise


def _load_cached(name, download, refresh=False):
    """Return (document, note): the cached copy next to the settings file, downloaded again when older than a day."""
    target = os.path.join(os.path.dirname(config_path()), "cache", name)
    try:
        age = time.time() - os.path.getmtime(target)
    except OSError:
        age = None
    if age is not None and age < DOCS_MAX_AGE and not refresh:
        try:
            with open(target, encoding="utf-8") as handle:
                return json.load(handle), None
        except (OSError, ValueError):
            pass
    try:
        return download(target), None
    except SchriftError as error:
        if age is None:
            raise
        try:
            with open(target, encoding="utf-8") as handle:
                document = json.load(handle)
        except (OSError, ValueError):
            raise error
        days = int(age // 86400)
        return document, "Note: could not refresh the documentation (" + error.message + "); searched a copy " + str(days) + " day(s) old."


def _download_api_docs(spec, target, timeout):
    url = _api_docs_base() + "/" + spec + "/openapi.external.json"
    payload = _fetch_public(url, timeout)
    try:
        document = json.loads(payload.decode("utf-8"))
    except ValueError:
        raise SchriftError("API_DOCS_UNAVAILABLE", url + " did not return JSON.")
    if not isinstance(document, dict) or not isinstance(document.get("paths"), dict):
        raise SchriftError("API_DOCS_UNAVAILABLE", url + " is not an OpenAPI document.")
    _write_cache(target, payload)
    return document


def load_api_docs(spec, refresh=False, timeout=DEFAULT_TIMEOUT):
    return _load_cached("openapi-" + spec + ".json", lambda target: _download_api_docs(spec, target, timeout), refresh)


def search_api_docs(document, words):
    """Operations that contain every word, case ignored: (by path, operationId, summary or tags; only with the description)."""
    needles = [word.lower() for word in words]
    found, by_description = [], []
    for path, item in sorted((document.get("paths") or {}).items()):
        if not isinstance(item, dict):
            continue
        for method in API_DOCS_METHODS:
            operation = item.get(method)
            if not isinstance(operation, dict):
                continue
            operation_id = operation.get("operationId") or ""
            summary = " ".join((operation.get("summary") or "").split())
            tags = " ".join(str(tag) for tag in operation.get("tags") or [])
            haystack = " ".join((path, operation_id, summary, tags)).lower()
            if all(needle in haystack for needle in needles):
                found.append((method.upper(), path, operation_id, summary))
                continue
            haystack += " " + str(operation.get("description") or "").lower()
            if all(needle in haystack for needle in needles):
                by_description.append((method.upper(), path, operation_id, summary))
    return found, by_description


def cmd_api_search(args):
    words = " ".join(args.words).split()  # "template file" in quotes is two words as well
    if not words:
        raise SchriftError("USAGE", "Give at least one word to search for, e.g. 'schrift.py api-search template'.")
    if args.limit < 1:
        raise SchriftError("USAGE", "--limit must be 1 or more.")
    document, note = load_api_docs(args.spec, refresh=args.refresh, timeout=args.timeout)
    if note:
        err(note)
    found, by_description = search_api_docs(document, words)
    room = args.limit
    for title, operations in ((None, found), ("Only the description matches:", by_description)):
        shown = operations[:room]
        room -= len(shown)
        if title and shown:
            out(title)
        for method, path, operation_id, summary in shown:
            out(method + " " + path + "  " + (operation_id or "-") + "  - " + (summary or "(no summary)"))
    total = len(found) + len(by_description)
    if total > args.limit:
        out("... " + str(total - args.limit) + " more; add a word or raise --limit.")
    if total:
        out(str(total) + " operation(s) in " + args.spec + ". Read the description of each before you conclude.")
    else:
        out("Nothing in " + args.spec + " matches all of: " + ", ".join(words) + ". Try another word for the object "
            "or the action (the API names things in its own words), or another --spec. "
            "Say \"I did not find it in the API\", not \"it cannot be done\".")
    return 0


# ---------------------------------------------------------------- help center and record search

HELP_URL = "https://help-ua.ostrean.com"
HELP_PAGES = 20
HELP_HITS = 6
RECORD_HITS = 6
HELP_WHOLE = 2  # the best sections are shown whole: an answer is built from them
HELP_WHOLE_CHARS = 6000
HELP_CHARS = 900
TRANSLATIONS_FILE = "search-translations.md"
TRANSLATED = 0.5  # a translation or a synonym counts half of the word itself
WHOLE_LIST = "(give the whole list)"  # somebody else works by it: shown complete whenever it fits, a part would be passed on as all of it
SAY_ALL = "(say all of it)"  # the conditions a reply must not lose: always shown complete, in the short notes too
CAUTION_WEIGHT = 1
CAUTION = re.compile(r"\b(?:not|never|no|nobody|nothing|cannot|only|must|unless|except|without|until|before)\b", re.I)
LINK_LINE = re.compile(r"\s*- (?:\*\*Every path|\*\*Controls:|\*\*Connected:|Practice:)|\*\*Goal behind it")  # says nothing by itself, shown when room is left
STEM = 5  # the first letters stand for the word: Ukrainian and Russian endings differ


def _help_base():
    return (os.environ.get("SCHRIFT_HELP_URL") or HELP_URL).strip().rstrip("/")


def _parse_help(index, full):
    """(articles of llms-full.txt, [(title, url)] it lacks). It gives no addresses: llms.txt lists all titles with them, in the same order."""
    listed = [(" ".join(title.split()), url) for title, url in re.findall(r"^\* \[(.+)\]\((\S+?)(?:\.md)?\)\s*$", index, re.M)]
    articles = []
    for text in re.split(r'^---\nlanguage: "[^"\n]*"\n---\n', full.replace("\r\n", "\n"), flags=re.M):
        text = text.strip()
        heading = re.match(r"# (.+)", text)
        if not heading:
            continue
        title = " ".join(heading.group(1).split())
        place = next((i for i, (name, _) in enumerate(listed) if name == title), None)
        articles.append({"title": title, "url": listed.pop(place)[1] if place is not None else "", "text": text})
    return articles, listed


def _download_help(target, timeout):
    index = _fetch_public(_help_base() + "/llms.txt", timeout).decode("utf-8", "replace")
    pages = []
    while len(pages) < HELP_PAGES:  # each page of about 1 MB ends with a link to the next one
        name = "/llms-full.txt" + ("/%d" % len(pages) if pages else "")
        text = _fetch_public(_help_base() + name, timeout).decode("utf-8", "replace").replace("\r\n", "\n")
        body = re.sub(r"\n\[Next Page\]\([^)\n]*\)\s*\Z", "\n", text)
        pages.append(body)
        if body == text:
            break
    articles, absent = _parse_help(index, "\n".join(pages))
    if not articles:
        raise SchriftError("API_DOCS_UNAVAILABLE", _help_base() + "/llms-full.txt holds no articles.")
    articles += [{"title": title, "url": url, "text": ""} for title, url in absent]
    _write_cache(target, json.dumps(articles, ensure_ascii=False).encode("utf-8"))
    return articles


def _split_sections(text):
    """[(heading, body)] of a Markdown text, cut at every heading of levels 1-4 and at every numbered practice (**P17. ...**)."""
    sections, heading, lines, fenced = [], "", [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            fenced = not fenced
        match = None if fenced else re.match(r"(?:#{1,4} +|\*\*(?=P\d+\. ))(.+?)(?:\*\*)?$", line.rstrip())
        if match:
            sections.append((heading, "\n".join(lines).strip()))
            heading, lines = match.group(1).replace("**", "").strip(), []
        else:
            lines.append(line)
    sections.append((heading, "\n".join(lines).strip()))
    return [(heading, body) for heading, body in sections if len(body) > 40]


def _words(text):
    return re.findall(r"[a-zа-яёіїєґ0-9]{3,}", text.lower())


def _terms(text):
    return [_stem(word) for word in _words(text)]


def _stem(word):
    if len(word) > 4 and "a" <= word[0] <= "z":  # English endings: signs, signed, signing are one word
        word = re.sub(r"(?<=[^s])s$|(?<=\w{3})(?:ed|ing)$", "", word)
        word = word[:-1] if len(word) > 4 and word.endswith("e") else word
    return word[:STEM]


@functools.lru_cache(None)
def _translations():
    """{stem: [(word, stems of its line)]}: the notes are in English, the questions are not."""
    same = {}
    with open(os.path.join(_references(), TRANSLATIONS_FILE), encoding="utf-8") as handle:
        for line in handle:
            if " => " in line:
                stems = set(_terms(line))
                for word in _words(line):
                    same.setdefault(_stem(word), []).append((word, stems))
    return same


def _query(text, same):
    """{stem of a query word: the other stems that count for it}. Different words may share a stem (контрагент, контроль):
    only the lines with the dictionary word nearest to the whole query word count."""
    query = {}
    for word in _words(text):
        near = [(len(os.path.commonprefix((word, name))), stems) for name, stems in same.get(_stem(word), ())]
        longest = max((length for length, _ in near), default=0)
        query.setdefault(_stem(word), set()).update(*(stems for length, stems in near if length == longest))
    return {stem: others - {stem} for stem, others in query.items()}


def _help_sections(articles):
    for article in articles:
        text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", article["text"])
        for heading, body in _split_sections(re.sub(r"\n\s*\n", "\n\n", text)):
            yield {"kind": "help", "where": article["url"], "title": article["title"], "heading": heading, "body": body,
                   "articles": {article["url"].rsplit("/", 1)[-1]}}


def _references():
    return os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "references")


def _record_sections():
    """Every knowledge record as one section: the search only names it, the reader opens the whole file."""
    folder = os.path.join(os.path.dirname(_references()), "records")
    for current, _, names in sorted(os.walk(folder)):
        for name in sorted(names):
            if not name.endswith(".md"):
                continue
            path = os.path.join(current, name)
            with open(path, encoding="utf-8") as handle:
                text = handle.read()
            title = re.match(r"# (.+)", text)
            asks = re.search(r"\*\*Asks like:\*\* *(.+)", text)
            short = re.search(r"\*\*In short:\*\* *(.+)", text)
            yield {"kind": "record", "where": "records/" + os.path.relpath(path, folder).replace(os.sep, "/"),
                   "title": title.group(1).strip() if title else name, "asks": asks.group(1) if asks else "",
                   "short": short.group(1).strip() if short else "", "body": text}


def _count(terms):
    count = {}
    for term in terms:
        count[term] = count.get(term, 0) + 1
    return count


def _rank(sections, fields, query):
    """[(score, section)], best first: BM25 of every (weight, text of a section) field, so that long words never hide the body and the reverse.
    query: {word: translations}. A section that has more of the query words, translated or not, goes higher."""
    counts = [[_count(_terms(text(section))) for section in sections] for _, text in fields]
    average = [max(sum(sum(count.values()) for count in column) / max(len(column), 1), 1) for column in counts]
    scores, share, whole = [0] * len(sections), [0] * len(sections), 0
    for word, others in sorted(query.items()):
        own = {i for column in counts for i, count in enumerate(column) if word in count}
        near = own | {i for column in counts for i, count in enumerate(column) if not others.isdisjoint(count)}
        if not near:
            continue
        rare, rare_near = (math.log(1 + (len(sections) - n + 0.5) / (n + 0.5)) for n in (len(own) or len(near), len(near)))
        whole += rare
        for i in near:
            share[i] += rare * (1 if i in own else TRANSLATED)
            for (weight, _), column, usual in zip(fields, counts, average):
                count = column[i]
                times = count.get(word, 0) + TRANSLATED * sum(count.get(other, 0) for other in others)
                value = rare if word in count else TRANSLATED * rare + (1 - TRANSLATED) * rare_near
                scores[i] += weight * value * times * 2.2 / (times + 1.2 * (0.25 + 0.75 * sum(count.values()) / usual))
    found = ((score * (1 + part / whole), section) for score, part, section in zip(scores, share, sections) if score > 0)
    return sorted(found, key=lambda item: -item[0])


def search_help(sections, query):
    """(help sections, records), best first."""
    found = _rank([s for s in sections if s["kind"] == "help"], [(1, lambda s: " ".join((s["title"], s["heading"], s["heading"], s["body"])))], _query(query, {}))
    records = _rank([s for s in sections if s["kind"] == "record"], [(2, lambda s: s["title"] + " " + s["asks"]), (1, lambda s: s["body"])], _query(query, _translations()))
    return [section for _, section in found[:HELP_HITS]], [section for _, section in records[:RECORD_HITS]]


def _pieces(body):
    """[(block number, sentence)]: paragraphs and list items cut into sentences, so that a long one is shown in part and not skipped."""
    blocks = [block.rstrip() for block in re.split(r"\n(?= *(?:- |\* |\d+\. ))|\n\s*\n", body) if block.strip()]
    return [(number, piece) for number, block in enumerate(blocks) for piece in re.split(r"(?<=[.!?;])\s+(?=\S)", block) if piece.strip()]


def _excerpt(body, query, limit, words=()):
    """The whole body when short; otherwise its sentences nearest to the query, those with a ban or a condition first, in order, [...] for the rest."""
    body = re.sub(r"\n *- Source:[ ,\w-]*(?=\n|$)", "", body)  # only article ids: the reader of the excerpt needs no line for them
    if len(body) <= limit:
        return body
    pieces = _pieces(body)
    limit = max([limit] + [len(line) + 1 for line in body.splitlines() if SAY_ALL in line])
    wanted = [{word} | others for word, others in _query(query, _translations()).items()]

    def matches(text):
        terms = set(_terms(text))
        return sum(not group.isdisjoint(terms) for group in wanted)

    blocks = {}
    for number, piece in pieces:
        blocks[number] = (blocks[number] + " " if number in blocks else "") + piece
    near = {number: matches(block + " " + " ".join(text for start, text in words if start and start in block))
            for number, block in blocks.items()}

    def value(i):
        number, piece = pieces[i]
        if SAY_ALL in blocks[number] or WHOLE_LIST in blocks[number] and len(blocks[number]) < limit:
            return math.inf
        if LINK_LINE.match(blocks[number]):
            return -1
        return near[number] + matches(piece) + CAUTION_WEIGHT * bool(CAUTION.search(piece))

    chosen, room = {}, limit
    for i in sorted(range(len(pieces)), key=lambda i: (-value(i), i)):
        if len(pieces[i][1]) < room or not chosen:
            chosen[i] = pieces[i][1] if len(pieces[i][1]) <= room else pieces[i][1][:room] + " [...]"
            room -= len(chosen[i]) + 1
    text, previous = "", -1
    for i in sorted(chosen):
        same = previous >= 0 and pieces[i][0] == pieces[previous][0]
        gap = i != previous + 1
        text += (" " if same else "\n" if text else "") + ("[...] " if gap else "") + chosen[i]
        previous = i
    return text + ("" if previous == len(pieces) - 1 else "\n[...]")


def _load_sections(args):
    """Sections of the help center and the knowledge records; a help center that was not read in full is reported to stderr."""
    try:
        articles, note = _load_cached("help-uk.json", lambda target: _download_help(target, args.timeout), args.refresh)
    except SchriftError as error:
        articles, note = [], ("WARNING: the help center was not searched, only the records of this skill: " + error.message
                              + " Say that you could not read the help center now, never that it does not describe this.")
    if note:
        err(note)
    unread = [article["title"] for article in articles if not article["text"]]
    if unread:
        err("WARNING: the full text of the help center lacks these articles, they were not searched (open them by address from llms.txt): " + "; ".join(unread))
    return list(_help_sections(articles)) + list(_record_sections())


def cmd_help_search(args):
    query = " ".join(args.words)
    if not _terms(query):
        raise SchriftError("USAGE", "Give words of 3 letters or longer, e.g. 'schrift.py help-search нагадування підпис'.")
    help_hits, records = search_help(_load_sections(args), query)
    out("=== RECORDS OF THIS SKILL" + (" (read the whole file of the one that fits, never answer from this line):" if records else ": nothing found"))
    for number, section in enumerate(records, 1):
        out("[R%d] %s  %s - %s" % (number, section["where"], section["title"], section["short"]))
    out()
    out("=== HELP CENTER" + (" (its conditions are not checked; a record wins over it):" if help_hits else ": nothing found"))
    for number, section in enumerate(help_hits, 1):
        out()
        out("[H%d] %s > %s  %s" % (number, section["title"], section["heading"], section["where"]))
        out(_excerpt(section["body"], query, HELP_WHOLE_CHARS if number <= HELP_WHOLE else HELP_CHARS))
    out()
    out("[...] is a cut: open the address for the rest.")
    return 0


# ---------------------------------------------------------------- entry point


class _Parser(argparse.ArgumentParser):
    def error(self, message):
        raise SchriftError("USAGE", message)


def build_parser():
    parser = _Parser(
        prog="schrift.py",
        description="Schrift External API client for AI agents. Version " + VERSION + ".",
        epilog="Settings: SCHRIFT_BASE_URL + SCHRIFT_API_KEY (or 'login'), SCHRIFT_POSITION_ID "
        "(or 'set-position'; by default the key's own position), SCHRIFT_CONFIG (settings file path).",
    )
    parser.add_argument("--version", action="version", version="schrift-agent-skill " + VERSION)
    commands = parser.add_subparsers(dest="command", metavar="command")
    commands.required = True

    common = _Parser(add_help=False)
    common.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT, help="seconds (default 100)")

    commands.add_parser("status", parents=[common], help="show settings and check the connection")
    login = commands.add_parser("login", parents=[common], help="save the company address and API key (user's terminal only)")
    login.add_argument("--address", help="company address as in the browser, e.g. https://yourcompany.ostrean.com")
    commands.add_parser("logout", help="delete the saved login")
    position = commands.add_parser("set-position", parents=[common], help="save another position for writes instead of the key's own")
    position.add_argument("position_id")
    workspace = commands.add_parser("workspace", help="show or save where the agent keeps working topics (no key needed)")
    workspace.add_argument("action", nargs="?", help="'set' to save a choice; nothing to show the saved one")
    workspace.add_argument("mode", nargs="?", help="none, files or schrift")
    workspace.add_argument("--folder", help="working folder that holds schrift-ai/ (mode files)")
    workspace.add_argument("--document-type", help="document type id for topic documents (mode schrift)")
    workspace.add_argument("--journal", help="journal id for topic documents (mode schrift)")

    for name in ("get", "post", "put", "patch", "delete"):
        sub = commands.add_parser(name, parents=[common], help=name.upper() + " an External API path")
        sub.add_argument("path", help="e.g. External/Documents/Tasks")
        sub.add_argument("-q", "--query", action="append", metavar="NAME=VALUE", help="query parameter; repeat for lists")
        if name == "post":
            sub.add_argument("--idempotency-key", metavar="KEY", help="send Idempotency-Key: a repeat with the same key and request within 24 h creates nothing again")
        if name != "get":
            sub.add_argument("--body", help="JSON body as a string")
            sub.add_argument("--body-file", help="JSON body file; '-' reads stdin")
        sub.add_argument("--dry-run", action="store_true", help="print the request instead of sending it")
        sub.add_argument("--pretty", action="store_true", help="indent the JSON answer")
        sub.add_argument("-o", "--output", help="write the answer to a file")

    upload = commands.add_parser("upload", parents=[common], help="upload a file and print its FileRequest entry")
    upload.add_argument("file")
    upload.add_argument("--file-type", type=int, default=4, help="FileStorage type (default 4)")
    upload.add_argument("--attachment-type", type=int, default=1, help="Type in the printed entry (default 1, additional file)")
    upload.add_argument("--dry-run", action="store_true")
    upload.add_argument("-o", "--output", help="write the entry to a file")

    download = commands.add_parser("download", parents=[common], help="download a stored file")
    download.add_argument("guid", help="FileGuid from .../Files")
    download.add_argument("-o", "--output", required=True, help="target file")
    download.add_argument("--dry-run", action="store_true")

    search = commands.add_parser(
        "api-search", parents=[common], help="search the API documentation by path, operationId, summary and tags, then by description (no key needed)"
    )
    search.add_argument("words", nargs="+", help="every word must match, case ignored, e.g. template file")
    search.add_argument("--spec", choices=API_DOCS_SPECS, default="docum", help="which API: docum (default), filestorage or webhooks")
    search.add_argument("--refresh", action="store_true", help="download the documentation again (it is cached for a day)")
    search.add_argument("--limit", type=int, default=60, help="lines to show (default 60)")

    help_search = commands.add_parser(
        "help-search", parents=[common], help="find records of this skill by any word and search the help center (no key needed)"
    )
    help_search.add_argument("words", nargs="+", help="any of the words may match, e.g. нагадування підпис remind")
    help_search.add_argument("--refresh", action="store_true", help="download the help center again (it is cached for a day)")
    return parser


HANDLERS = {
    "status": cmd_status,
    "login": cmd_login,
    "logout": cmd_logout,
    "set-position": cmd_set_position,
    "workspace": cmd_workspace,
    "get": cmd_request,
    "post": cmd_request,
    "put": cmd_request,
    "patch": cmd_request,
    "delete": cmd_request,
    "upload": cmd_upload,
    "download": cmd_download,
    "api-search": cmd_api_search,
    "help-search": cmd_help_search,
}


def main(argv=None):
    try:
        args = build_parser().parse_args(argv)
        return HANDLERS[args.command](args)
    except SchriftError as error:
        err("ERROR " + error.code + ": " + error.message)
        err("Next: " + error.hint)
        if error.details:
            err(error.details)
        return error.exit_code
    except KeyboardInterrupt:
        err("Interrupted.")
        return 130


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
