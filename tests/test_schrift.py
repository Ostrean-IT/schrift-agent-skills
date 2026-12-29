import contextlib
import hashlib
import io
import json
import os
import re
import shutil
import socket
import stat
import subprocess
import sys
import tempfile
import threading
import types
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from unittest import mock
from urllib.parse import parse_qsl, urlsplit

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT_DIR = os.path.join(ROOT, "skills", "schrift-api", "scripts")
SCRIPT = os.path.join(SCRIPT_DIR, "schrift.py")
sys.path.insert(0, SCRIPT_DIR)

import schrift  # noqa: E402

KEY = "test-key-5f2c9a7e1b3d4c6f8a0e2b4d6f8a1c3e5b7d9f0a"
OTHER_KEY = "other-key-9e8d7c6b5a4f3e2d1c0b9a8f7e6d5c4b3a2f1e0d"
GUID = "3f2504e0-4f89-11d3-9a0c-0305e82c3301"
JSON = {"Content-Type": "application/json; charset=utf-8"}
CURRENT = "/api/v1/External/Dictionaries/Assignments/Current"
NOT_FOUND_422 = b'{"errorLabel":"Exceptions.RecordWasNotFound","message":"Assignment of the API key"}'


class FakeApi:
    def __init__(self):
        self.requests = []
        self.routes = {}
        api = self

        class Handler(BaseHTTPRequestHandler):
            def _serve(self):
                length = int(self.headers.get("Content-Length") or 0)
                body = self.rfile.read(length) if length else b""
                parts = urlsplit(self.path)
                record = {
                    "method": self.command,
                    "path": parts.path,
                    "query": parse_qsl(parts.query, keep_blank_values=True),
                    "headers": {k.lower(): v for k, v in self.headers.items()},
                    "body": body,
                }
                api.requests.append(record)
                route = api.routes.get((self.command, parts.path)) or api.routes.get(parts.path)
                status, headers, payload = route(record) if callable(route) else (route or (200, JSON, b'{"Data":[]}'))
                self.send_response(status)
                for name, value in headers.items():
                    self.send_header(name, value)
                if "Content-Length" not in headers:
                    self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)

            do_GET = do_POST = do_PUT = do_PATCH = do_DELETE = _serve

            def log_message(self, *args):
                pass

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    @property
    def origin(self):
        return "http://127.0.0.1:" + str(self.server.server_address[1])

    def close(self):
        self.server.shutdown()
        self.server.server_close()


def free_port():
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


class FakeTty(io.StringIO):
    def isatty(self):
        return True


class CliTestCase(unittest.TestCase):
    def setUp(self):
        self.api = FakeApi()
        self.other = FakeApi()
        self.temp = tempfile.mkdtemp(prefix="schrift-test-")
        self.config = os.path.join(self.temp, "cfg", "config.json")
        self.env = {
            k: v
            for k, v in os.environ.items()
            if not k.upper().startswith("SCHRIFT_") and not k.upper().endswith("_PROXY")
        }
        self.env.update({"NO_PROXY": "*", "no_proxy": "*", "SCHRIFT_CONFIG": self.config, "PYTHONIOENCODING": "utf-8"})

    def tearDown(self):
        self.api.close()
        self.other.close()
        shutil.rmtree(self.temp, ignore_errors=True)
        schrift._secrets.clear()

    def use_env_pair(self, origin=None, key=KEY, position=None):
        self.env["SCHRIFT_BASE_URL"] = origin or self.api.origin
        self.env["SCHRIFT_API_KEY"] = key
        if position is not None:
            self.env["SCHRIFT_POSITION_ID"] = str(position)

    def key_assignment(self, position=321, active=True, api=None, status=200, body=None):
        """Answer Assignments/Current of the given fake API; a callable route can vary it per key."""
        if body is None:
            body = json.dumps({"Data": {
                "AssignmentId": 9, "EmployeeId": 7, "EmployeeName": "Olena Koval",
                "PositionId": position, "PositionName": "Accountant", "IsActual": active,
            }}).encode("utf-8")
        (api or self.api).routes[CURRENT] = (status, JSON, body)

    def current_calls(self, api=None):
        return [r for r in (api or self.api).requests if r["path"] == CURRENT]

    def write_config(self, data):
        os.makedirs(os.path.dirname(self.config), exist_ok=True)
        with open(self.config, "w", encoding="utf-8") as handle:
            json.dump(data, handle)

    def run_cli(self, *args, stdin=None):
        result = subprocess.run(
            [sys.executable, SCRIPT] + list(args),
            env=self.env,
            input=stdin if stdin is not None else b"",
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=60,
        )
        out = result.stdout.decode("utf-8")
        err = result.stderr.decode("utf-8")
        for secret in (KEY, OTHER_KEY):
            self.assertNotIn(secret, out)
            self.assertNotIn(secret, err)
        return result.returncode, out, err

    def assertError(self, result, code, exit_code):
        returncode, _, err = result
        self.assertEqual(returncode, exit_code, err)
        self.assertTrue(err.startswith("ERROR " + code + ":"), err)
        self.assertIn("\nNext: ", err)

    def run_inprocess(self, argv, key=KEY, env=None):
        environment = {k: v for k, v in os.environ.items() if not k.upper().startswith("SCHRIFT_")}
        environment.update({"SCHRIFT_CONFIG": self.config, "NO_PROXY": "*", "no_proxy": "*"})
        environment.update(env or {})
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.dict(os.environ, environment, clear=True), mock.patch.object(
            schrift.getpass, "getpass", return_value=key
        ), mock.patch("sys.stdin", FakeTty()), contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = schrift.main(argv)
        for secret in (KEY, OTHER_KEY):
            self.assertNotIn(secret, out.getvalue())
            self.assertNotIn(secret, err.getvalue())
        return code, out.getvalue(), err.getvalue()


class SettingsMatrixTests(CliTestCase):
    def test_env_pair_wins_and_file_is_not_read(self):
        self.write_config({"base_url": self.other.origin, "api_key": OTHER_KEY})
        self.use_env_pair()
        code, out, err = self.run_cli("get", "External/Documents/Tasks")
        self.assertEqual(code, 0, err)
        self.assertEqual(len(self.api.requests), 1)
        self.assertEqual(self.api.requests[0]["headers"]["x-api-key"], KEY)
        self.assertEqual(self.other.requests, [])

    def test_env_key_without_env_address_is_refused(self):
        self.write_config({"base_url": self.api.origin, "api_key": OTHER_KEY})
        self.env["SCHRIFT_API_KEY"] = KEY
        self.assertError(self.run_cli("get", "External/Documents/Tasks"), "NOT_CONFIGURED", 3)
        self.assertEqual(self.api.requests, [])

    def test_saved_pair_is_used_without_env(self):
        self.write_config({"base_url": self.api.origin, "api_key": KEY})
        code, _, err = self.run_cli("get", "External/Documents/Tasks")
        self.assertEqual(code, 0, err)
        self.assertEqual(self.api.requests[0]["headers"]["x-api-key"], KEY)

    def test_saved_pair_with_equivalent_env_address(self):
        self.write_config({"base_url": self.api.origin, "api_key": KEY})
        self.env["SCHRIFT_BASE_URL"] = self.api.origin.replace("http://", "HTTP://") + "/tasks/view/"
        code, _, err = self.run_cli("get", "External/Documents/Tasks")
        self.assertEqual(code, 0, err)
        self.assertEqual(len(self.api.requests), 1)

    def test_saved_pair_with_other_env_address_is_a_conflict(self):
        self.write_config({"base_url": self.api.origin, "api_key": KEY})
        self.env["SCHRIFT_BASE_URL"] = self.other.origin
        self.assertError(self.run_cli("get", "External/Documents/Tasks"), "CONFIG_CONFLICT", 11)
        self.assertEqual(self.api.requests, [])
        self.assertEqual(self.other.requests, [])

    def test_explicit_env_pair_for_other_address_uses_only_its_key(self):
        self.write_config({"base_url": self.api.origin, "api_key": KEY})
        self.use_env_pair(self.other.origin, OTHER_KEY)
        code, _, err = self.run_cli("get", "External/Documents/Tasks")
        self.assertEqual(code, 0, err)
        self.assertEqual(self.api.requests, [])
        self.assertEqual(self.other.requests[0]["headers"]["x-api-key"], OTHER_KEY)

    def test_nothing_configured(self):
        self.assertError(self.run_cli("get", "External/Documents/Tasks"), "NOT_CONFIGURED", 3)

    def test_env_address_and_file_without_key(self):
        self.write_config({"base_url": self.api.origin, "position_id": 5})
        self.env["SCHRIFT_BASE_URL"] = self.api.origin
        self.assertError(self.run_cli("get", "External/Documents/Tasks"), "NOT_CONFIGURED", 3)
        self.assertEqual(self.api.requests, [])

    def test_env_key_with_line_break_is_refused_before_sending(self):
        self.use_env_pair(key=KEY + "\nX-Other: 1")
        result = self.run_cli("get", "External/Documents/Tasks")
        self.assertError(result, "USAGE", 2)
        self.assertNotIn("Traceback", result[2])
        self.assertEqual(self.api.requests, [])

    def test_saved_key_with_line_break_is_refused_before_sending(self):
        self.write_config({"base_url": self.api.origin, "api_key": KEY + "\r\nX-Other: 1"})
        result = self.run_cli("get", "External/Documents/Tasks")
        self.assertError(result, "USAGE", 2)
        self.assertNotIn("Traceback", result[2])
        self.assertEqual(self.api.requests, [])

    def test_env_pair_ignores_a_broken_settings_file(self):
        for content in ("{not json", json.dumps({"base_url": "ftp://nowhere", "api_key": OTHER_KEY})):
            self.api.requests.clear()
            os.makedirs(os.path.dirname(self.config), exist_ok=True)
            with open(self.config, "w", encoding="utf-8") as handle:
                handle.write(content)
            self.use_env_pair()
            code, _, err = self.run_cli("get", "External/Documents/Tasks")
            self.assertEqual(code, 0, err)
            self.assertEqual(self.api.requests[0]["headers"]["x-api-key"], KEY)

    def test_saved_key_with_surrounding_spaces_is_masked_as_sent(self):
        self.write_config({"base_url": self.api.origin, "api_key": "  " + KEY + " \n"})
        self.api.routes["/api/v1/External/Z"] = (200, JSON, ('{"Echo":"' + KEY + '"}').encode("utf-8"))
        code, out, err = self.run_cli("get", "External/Z")
        self.assertEqual(code, 0, err)
        self.assertEqual(self.api.requests[0]["headers"]["x-api-key"], KEY)
        self.assertIn('"Echo":"***"', out)

    def test_env_pair_ignores_an_unusable_saved_key(self):
        os.makedirs(os.path.dirname(self.config), exist_ok=True)
        with open(self.config, "w", encoding="utf-8") as handle:
            handle.write('{"base_url": "' + self.other.origin + '", "api_key": "\\ud800"}')
        self.use_env_pair()
        self.api.routes["/api/v1/External/Z"] = (200, JSON, ('{"Echo":"' + KEY + '"}').encode("utf-8"))
        target = os.path.join(self.temp, "z.json")
        for extra in ([], ["-o", target]):
            code, out, err = self.run_cli("get", "External/Z", *extra)
            self.assertEqual(code, 0, err)
            self.assertNotIn("Traceback", err)
        with open(target, "rb") as handle:
            self.assertIn(b'"Echo":"***"', handle.read())

    def test_env_pair_takes_position_saved_for_the_same_address(self):
        self.write_config({"base_url": self.api.origin, "api_key": OTHER_KEY, "position_id": 55})
        self.use_env_pair()
        code, _, err = self.run_cli("post", "External/Documents/1/AddNote", "--body", '{"CurrentPositionId": 0}')
        self.assertEqual(code, 0, err)
        self.assertEqual(json.loads(self.api.requests[0]["body"])["CurrentPositionId"], 55)
        self.assertEqual(self.api.requests[0]["headers"]["x-api-key"], KEY)

    def test_saved_position_applies_only_to_its_address(self):
        self.write_config({"base_url": self.other.origin, "api_key": OTHER_KEY, "position_id": 55})
        self.use_env_pair()
        self.key_assignment(status=404, body=b"")
        body = json.dumps({"CurrentPositionId": 0})
        self.assertError(self.run_cli("post", "External/Documents/1/AddNote", "--body", body), "POSITION_NOT_CONFIGURED", 10)
        self.assertEqual([r["path"] for r in self.api.requests], [CURRENT])

    def test_key_position_saved_at_login_does_not_follow_another_key(self):
        # login(A) saved A's own position; an environment key B for the same address must read its own.
        self.write_config({"base_url": self.api.origin, "api_key": OTHER_KEY, "key_position_id": 55})
        self.use_env_pair()
        self.key_assignment(position=66)
        code, _, err = self.run_cli("post", "External/Documents/1/AddNote", "--body", '{"CurrentPositionId": 0}')
        self.assertEqual(code, 0, err)
        self.assertEqual(json.loads(self.api.requests[-1]["body"])["CurrentPositionId"], 66)
        self.assertEqual(len(self.current_calls()), 1)

    def test_key_position_saved_at_login_is_used_for_the_same_key(self):
        self.write_config({"base_url": self.api.origin, "api_key": KEY, "key_position_id": 55})
        self.use_env_pair()
        code, _, err = self.run_cli("post", "External/Documents/1/AddNote", "--body", '{"CurrentPositionId": 0}')
        self.assertEqual(code, 0, err)
        self.assertEqual(json.loads(self.api.requests[-1]["body"])["CurrentPositionId"], 55)
        self.assertEqual(self.current_calls(), [])

    def test_set_position_choice_wins_over_the_key_position(self):
        self.write_config({"base_url": self.api.origin, "api_key": KEY, "position_id": 44, "key_position_id": 55})
        code, _, err = self.run_cli("post", "External/Documents/1/AddNote", "--body", '{"CurrentPositionId": 0}')
        self.assertEqual(code, 0, err)
        self.assertEqual(json.loads(self.api.requests[-1]["body"])["CurrentPositionId"], 44)


class RequestTests(CliTestCase):
    def setUp(self):
        super().setUp()
        self.use_env_pair(position=77)

    def test_own_user_agent_and_key_header(self):
        self.run_cli("get", "External/Documents/Tasks")
        headers = self.api.requests[0]["headers"]
        self.assertEqual(headers["user-agent"], "schrift-agent-skill/" + schrift.VERSION)
        self.assertNotIn("python-urllib", headers["user-agent"].lower())
        self.assertEqual(headers["x-api-key"], KEY)

    def test_path_normalisation_and_repeated_query(self):
        code, _, err = self.run_cli("get", "/External/Documents/Tasks", "-q", "TaskId=1", "-q", "TaskId=2", "-q", "Name=a b")
        self.assertEqual(code, 0, err)
        request = self.api.requests[0]
        self.assertEqual(request["path"], "/api/v1/External/Documents/Tasks")
        self.assertEqual(request["query"], [("TaskId", "1"), ("TaskId", "2"), ("Name", "a b")])

    def test_query_without_equals_is_usage(self):
        self.assertError(self.run_cli("get", "External/Documents/Tasks", "-q", "TaskId"), "USAGE", 2)
        self.assertEqual(self.api.requests, [])

    def test_position_is_filled_for_zero_and_null(self):
        for value in (0, None):
            self.api.requests.clear()
            body = json.dumps({"CurrentPositionId": value, "Text": "Привіт"})
            code, _, err = self.run_cli("post", "External/Documents/Tasks/1/AddNote", "--body", body)
            self.assertEqual(code, 0, err)
            sent = json.loads(self.api.requests[0]["body"].decode("utf-8"))
            self.assertEqual(sent["CurrentPositionId"], 77)
            self.assertEqual(sent["Text"], "Привіт")
            self.assertIn("application/json", self.api.requests[0]["headers"]["content-type"])

    def test_explicit_position_is_kept(self):
        self.run_cli("post", "External/Documents/Tasks/1/AddNote", "--body", '{"CurrentPositionId": 5}')
        self.assertEqual(json.loads(self.api.requests[0]["body"])["CurrentPositionId"], 5)

    def test_explicit_env_position_does_not_read_the_key(self):
        self.run_cli("post", "External/Documents/Tasks/1/AddNote", "--body", '{"CurrentPositionId": 0}')
        self.assertEqual(self.current_calls(), [])

    def test_key_position_is_filled_and_not_saved(self):
        del self.env["SCHRIFT_POSITION_ID"]
        self.key_assignment(position=321)
        for value in (0, None):
            code, _, err = self.run_cli("post", "External/Documents/Tasks", "--body", json.dumps({"CurrentPositionId": value}))
            self.assertEqual(code, 0, err)
            self.assertIn('position 321 "Accountant" of Olena Koval', err)
            self.assertEqual(json.loads(self.api.requests[-1]["body"])["CurrentPositionId"], 321)
        self.assertEqual(len(self.current_calls()), 2)
        self.assertFalse(os.path.exists(self.config))

    def test_key_position_is_not_read_for_an_explicit_id_or_a_get(self):
        del self.env["SCHRIFT_POSITION_ID"]
        self.run_cli("post", "External/Documents/Tasks/1/AddNote", "--body", '{"CurrentPositionId": 5}')
        self.run_cli("get", "External/Documents/Tasks")
        self.assertEqual(self.current_calls(), [])

    def test_missing_position_sends_nothing(self):
        del self.env["SCHRIFT_POSITION_ID"]
        for status, body in ((404, b""), (422, NOT_FOUND_422)):
            self.api.requests.clear()
            self.key_assignment(status=status, body=body)
            result = self.run_cli("post", "External/Documents/Tasks", "--body", '{"CurrentPositionId": 0}')
            self.assertError(result, "POSITION_NOT_CONFIGURED", 10)
            self.assertIn("set-position", result[2])
            self.assertEqual([r["path"] for r in self.api.requests], [CURRENT])

    def test_inactive_assignment_sends_nothing(self):
        del self.env["SCHRIFT_POSITION_ID"]
        self.key_assignment(active=False)
        self.assertError(self.run_cli("post", "External/Documents/Tasks", "--body", '{"CurrentPositionId": 0}'), "ASSIGNMENT_INACTIVE", 13)
        self.assertEqual([r["path"] for r in self.api.requests], [CURRENT])

    def test_unusable_key_assignment_answers_send_nothing(self):
        del self.env["SCHRIFT_POSITION_ID"]
        cases = (
            (422, b'{"errorLabel":"Exceptions.AccessIsDenied"}', "API_ERROR", 1),
            (500, b"{}", "API_ERROR", 1),
            (401, b"", "KEY_REJECTED", 4),
            (200, b'{"Data":[]}', "API_ERROR", 1),
            (200, b'{"Data":{"PositionId":0,"IsActual":true}}', "API_ERROR", 1),
            (200, b'{"Data":{"PositionId":true,"IsActual":true}}', "API_ERROR", 1),
            (200, b'{"Data":{"PositionId":"321","IsActual":true}}', "API_ERROR", 1),
            (200, b'{"Data":{"PositionId":321,"IsActual":"true"}}', "ASSIGNMENT_INACTIVE", 13),
            (200, b"not json", "API_ERROR", 1),
        )
        for status, body, code, exit_code in cases:
            self.api.requests.clear()
            self.key_assignment(status=status, body=body)
            result = self.run_cli("post", "External/Documents/Tasks", "--body", '{"CurrentPositionId": 0}')
            self.assertError(result, code, exit_code)
            self.assertEqual([r["path"] for r in self.api.requests], [CURRENT], body)

    def test_only_the_record_was_not_found_label_means_no_assignment(self):
        del self.env["SCHRIFT_POSITION_ID"]
        long_message = b'{"message":"' + b"x" * 5000 + b'","errorLabel":"Exceptions.RecordWasNotFound"}'
        for body, code, exit_code in (
            (b'{"errorLabel":"Exceptions.AccessIsDenied","message":"RecordWasNotFound"}', "API_ERROR", 1),
            (long_message, "POSITION_NOT_CONFIGURED", 10),
        ):
            self.api.requests.clear()
            self.key_assignment(status=422, body=body)
            self.assertError(self.run_cli("post", "External/X", "--body", '{"CurrentPositionId": 0}'), code, exit_code)
            self.assertEqual([r["path"] for r in self.api.requests], [CURRENT])

    def test_key_position_read_for_a_saved_login_is_saved_once(self):
        del self.env["SCHRIFT_POSITION_ID"], self.env["SCHRIFT_API_KEY"], self.env["SCHRIFT_BASE_URL"]
        self.write_config({"base_url": self.api.origin, "api_key": KEY})
        self.key_assignment(position=321)
        for _ in range(2):
            code, _, err = self.run_cli("post", "External/X", "--body", '{"CurrentPositionId": 0}')
            self.assertEqual(code, 0, err)
            self.assertEqual(json.loads(self.api.requests[-1]["body"])["CurrentPositionId"], 321)
        self.assertEqual(len(self.current_calls()), 1)
        with open(self.config, encoding="utf-8") as handle:
            saved = json.load(handle)
        self.assertEqual((saved["api_key"], saved["key_position_id"]), (KEY, 321))
        self.assertEqual(sorted(os.listdir(os.path.dirname(self.config))), ["config.json", "config.json.lock"])

    def test_key_position_is_not_saved_into_a_login_changed_during_the_read(self):
        del self.env["SCHRIFT_POSITION_ID"], self.env["SCHRIFT_API_KEY"], self.env["SCHRIFT_BASE_URL"]
        body = json.dumps({"Data": {"PositionId": 321, "IsActual": True}}).encode("utf-8")
        changed = {
            "other key": {"base_url": self.api.origin, "api_key": OTHER_KEY},
            # A new login with the same pair dropped a position the server refuted; the late answer must not revive it.
            "same pair again": {"base_url": self.api.origin, "api_key": KEY, "login_id": "new"},
        }
        for change in ("logout", "other key", "same pair again"):
            self.write_config({"base_url": self.api.origin, "api_key": KEY, "login_id": "old"})

            def answer(record, change=change):
                if change == "logout":
                    os.remove(self.config)
                else:
                    self.write_config(changed[change])
                return 200, JSON, body

            self.api.routes[CURRENT] = answer
            code, _, err = self.run_cli("post", "External/X", "--body", '{"CurrentPositionId": 0}')
            self.assertEqual(code, 0, err)
            if change == "logout":
                self.assertFalse(os.path.exists(self.config))
            else:
                with open(self.config, encoding="utf-8") as handle:
                    self.assertEqual(json.load(handle), changed[change])
        self.key_assignment(status=422, body=NOT_FOUND_422)
        self.api.requests.clear()
        self.assertError(self.run_cli("post", "External/X", "--body", '{"CurrentPositionId": 0}'), "POSITION_NOT_CONFIGURED", 10)
        self.assertEqual([r["path"] for r in self.api.requests], [CURRENT])

    def test_dry_run_without_position_sends_no_request(self):
        del self.env["SCHRIFT_POSITION_ID"]
        self.key_assignment()
        code, out, err = self.run_cli("post", "External/Documents/Tasks", "--body", '{"CurrentPositionId": 0}', "--dry-run")
        self.assertEqual(code, 0, err)
        self.assertIn("DRY RUN - nothing was sent", out)
        self.assertIn("key's own position", out)
        self.assertEqual(self.api.requests, [])

    def test_body_from_file_with_bom_and_from_stdin(self):
        path = os.path.join(self.temp, "body.json")
        with open(path, "wb") as handle:
            handle.write(b"\xef\xbb\xbf" + json.dumps({"CurrentPositionId": 0, "A": 1}).encode("utf-8"))
        code, _, err = self.run_cli("post", "External/X", "--body-file", path)
        self.assertEqual(code, 0, err)
        code, _, err = self.run_cli("put", "External/Y", "--body-file", "-", stdin=b'{"B": 2}')
        self.assertEqual(code, 0, err)
        self.assertEqual(json.loads(self.api.requests[0]["body"]), {"CurrentPositionId": 77, "A": 1})
        self.assertEqual(self.api.requests[1]["method"], "PUT")
        self.assertEqual(json.loads(self.api.requests[1]["body"]), {"B": 2})

    def test_invalid_json_body_is_usage(self):
        self.assertError(self.run_cli("post", "External/X", "--body", "{oops"), "USAGE", 2)
        self.assertEqual(self.api.requests, [])

    def test_dry_run_sends_nothing_and_hides_key(self):
        code, out, err = self.run_cli("post", "External/Documents/Tasks/9/AddNote", "--body", '{"CurrentPositionId": 0}', "--dry-run")
        self.assertEqual(code, 0, err)
        self.assertIn("DRY RUN", out)
        self.assertIn('"CurrentPositionId": 77', out)
        self.assertIn("/api/v1/External/Documents/Tasks/9/AddNote", out)
        self.assertEqual(self.api.requests, [])

    def test_pretty_and_output_file(self):
        self.api.routes["/api/v1/External/Z"] = (200, JSON, '{"Data":{"Name":"Звіт"}}'.encode("utf-8"))
        code, out, _ = self.run_cli("get", "External/Z", "--pretty")
        self.assertEqual(code, 0)
        self.assertIn('  "Data": {', out)
        self.assertIn("Звіт", out)
        target = os.path.join(self.temp, "answer.json")
        code, out, _ = self.run_cli("get", "External/Z", "-o", target)
        self.assertEqual(code, 0)
        with open(target, "rb") as handle:
            self.assertEqual(json.loads(handle.read().decode("utf-8"))["Data"]["Name"], "Звіт")

    def test_answer_echoing_the_key_is_masked_on_screen_and_in_file(self):
        self.api.routes["/api/v1/External/Z"] = (200, JSON, ('{"Echo":"' + KEY + '"}').encode("utf-8"))
        code, out, err = self.run_cli("get", "External/Z")
        self.assertEqual(code, 0, err)
        self.assertIn('"Echo":"***"', out)
        target = os.path.join(self.temp, "echo.json")
        code, _, err = self.run_cli("get", "External/Z", "-o", target)
        self.assertEqual(code, 0, err)
        with open(target, "rb") as handle:
            saved = handle.read()
        self.assertNotIn(KEY.encode("utf-8"), saved)
        self.assertIn(b'"Echo":"***"', saved)

    def test_delete_method(self):
        code, _, err = self.run_cli("delete", "External/Documents/Tasks/1/Tags", "--body", '{"TagIds":[1]}')
        self.assertEqual(code, 0, err)
        self.assertEqual(self.api.requests[0]["method"], "DELETE")

    def test_redirect_is_not_followed(self):
        target = self.other.origin + "/api/v1/External/Documents/Tasks"
        self.api.routes["/api/v1/External/Documents/Tasks"] = (302, {"Location": target}, b"")
        self.assertError(self.run_cli("get", "External/Documents/Tasks"), "API_ERROR", 1)
        self.assertEqual(self.other.requests, [])

    def test_plain_http_to_remote_host_is_refused(self):
        self.env["SCHRIFT_BASE_URL"] = "http://example.com"
        self.assertError(self.run_cli("get", "External/Documents/Tasks"), "USAGE", 2)

    def test_full_url_of_foreign_origin_is_refused(self):
        self.assertError(self.run_cli("get", self.other.origin + "/api/v1/External/Documents/Tasks"), "USAGE", 2)
        self.assertEqual(self.other.requests, [])
        code, _, err = self.run_cli("get", self.api.origin + "/api/v1/External/Documents/Tasks?PageSize=1")
        self.assertEqual(code, 0, err)
        self.assertEqual(self.api.requests[0]["query"], [("PageSize", "1")])

    def test_unknown_command_is_usage(self):
        self.assertError(self.run_cli("nothing"), "USAGE", 2)


class ErrorTableTests(CliTestCase):
    def setUp(self):
        super().setUp()
        self.use_env_pair(position=77)

    def answer(self, status, headers, body):
        self.api.routes["/api/v1/External/E"] = (status, headers, body)
        return self.run_cli("get", "External/E")

    def test_api_error_prints_error_label(self):
        result = self.answer(400, JSON, b'{"errorLabel":"TaskNotFound","message":"x"}')
        self.assertError(result, "API_ERROR", 1)
        self.assertIn("HTTP 400", result[2])
        self.assertIn("TaskNotFound", result[2])

    def test_api_error_body_echoing_the_key_is_redacted(self):
        result = self.answer(500, JSON, ('{"errorLabel":"Boom","key":"' + KEY + '"}').encode("utf-8"))
        self.assertError(result, "API_ERROR", 1)
        self.assertIn("***", result[2])

    def test_key_rejected(self):
        self.assertError(self.answer(401, {}, b""), "KEY_REJECTED", 4)

    def test_network_error(self):
        self.env["SCHRIFT_BASE_URL"] = "http://127.0.0.1:" + str(free_port())
        self.assertError(self.run_cli("get", "External/E", "--timeout", "5"), "NETWORK_ERROR", 5)

    def test_forbidden(self):
        self.assertError(self.answer(403, JSON, b'{"errorLabel":"AccessDenied"}'), "FORBIDDEN", 6)

    def test_blocked_json(self):
        body = b'{"cloudflare_error":true,"error_code":1010,"error_name":"browser_signature_banned"}'
        result = self.answer(403, JSON, body)
        self.assertError(result, "BLOCKED", 7)
        self.assertIn("browser_signature_banned", result[2])

    def test_blocked_html(self):
        self.assertError(self.answer(403, {"Content-Type": "text/html"}, b"<html>Attention</html>"), "BLOCKED", 7)

    def test_rate_limited(self):
        result = self.answer(429, {"Retry-After": "30"}, b"")
        self.assertError(result, "RATE_LIMITED", 8)
        self.assertIn("Retry-After: 30", result[2])

    def test_rate_limited_names_the_limit(self):
        result = self.answer(429, {"Retry-After": "3600", "X-RateLimit-Scope": "ExternalApiRequestsPerDay"}, b"")
        self.assertIn("Limit: ExternalApiRequestsPerDay", result[2])
        result = self.answer(429, JSON, b'{"error":"RateLimitExceeded","limit":"ExternalApiRequestsPerMinute"}')
        self.assertIn("Limit: ExternalApiRequestsPerMinute", result[2])

    def test_position_mismatch(self):
        result = self.answer(422, JSON, b'{"errorLabel":"Error","message":"Couldn\'t Set Current Position!"}')
        self.assertError(result, "POSITION_MISMATCH", 9)

    def test_other_422_is_api_error(self):
        self.assertError(self.answer(422, JSON, b'{"errorLabel":"ValidationFailed"}'), "API_ERROR", 1)

    def test_error_codes_are_distinct_per_class(self):
        expected = {
            "API_ERROR": 1, "USAGE": 2, "NOT_CONFIGURED": 3, "KEY_REJECTED": 4, "NETWORK_ERROR": 5,
            "FORBIDDEN": 6, "BLOCKED": 7, "RATE_LIMITED": 8, "POSITION_MISMATCH": 9,
            "POSITION_NOT_CONFIGURED": 10, "CONFIG_CONFLICT": 11, "SECURE_STORE_FAILED": 12,
            "ASSIGNMENT_INACTIVE": 13, "API_DOCS_UNAVAILABLE": 14,
        }
        self.assertEqual({name: code for name, (code, _) in schrift.ERRORS.items()}, expected)
        self.assertEqual(len(set(expected.values())), len(expected))
        self.assertTrue(all(hint for _, hint in schrift.ERRORS.values()))


class FileTests(CliTestCase):
    def setUp(self):
        super().setUp()
        self.use_env_pair(position=77)

    def test_upload_prints_file_request(self):
        def stored(request):
            return 200, JSON, json.dumps({"Data": GUID}).encode("ascii")

        self.api.routes[("POST", "/api/v1/external/file-storage")] = stored
        path = os.path.join(self.temp, "Звіт v2.md")
        content = "# Звіт\n".encode("utf-8") * 50
        with open(path, "wb") as handle:
            handle.write(content)
        code, out, err = self.run_cli("upload", path)
        self.assertEqual(code, 0, err)
        entry = json.loads(out)
        self.assertEqual(entry, {
            "Guid": GUID,
            "Type": 1,
            "Name": "Звіт v2",
            "Size": len(content),
            "Hash": hashlib.sha256(content).hexdigest(),
        })
        request = self.api.requests[0]
        self.assertEqual(request["headers"]["x-filetype"], "4")
        self.assertIn("multipart/form-data; boundary=", request["headers"]["content-type"])
        self.assertIn(b'name="file"', request["body"])
        self.assertIn(content, request["body"])

    def test_upload_accepts_lowercase_data_and_rejects_missing_id(self):
        path = os.path.join(self.temp, "a.txt")
        with open(path, "w") as handle:
            handle.write("x")
        self.api.routes[("POST", "/api/v1/external/file-storage")] = (200, JSON, ('{"data":"' + GUID + '"}').encode())
        code, out, err = self.run_cli("upload", path)
        self.assertEqual(code, 0, err)
        self.assertEqual(json.loads(out)["Guid"], GUID)
        self.api.routes[("POST", "/api/v1/external/file-storage")] = (200, JSON, b'{"data":null}')
        result = self.run_cli("upload", path)
        self.assertError(result, "API_ERROR", 1)
        self.assertEqual(result[1], "")

    def test_upload_blocked_suggests_archive(self):
        self.api.routes[("POST", "/api/v1/external/file-storage")] = (403, {"Content-Type": "text/html"}, b"<html></html>")
        path = os.path.join(self.temp, "a.txt")
        with open(path, "w") as handle:
            handle.write("SELECT 1")
        result = self.run_cli("upload", path)
        self.assertError(result, "BLOCKED", 7)
        self.assertIn(".zip", result[2])

    def test_download_writes_bytes(self):
        payload = bytes(range(256)) * 300
        self.api.routes["/api/v1/external/file-storage/" + GUID + "/file"] = (200, {"Content-Type": "application/octet-stream"}, payload)
        target = os.path.join(self.temp, "out", "file.bin")
        os.makedirs(os.path.dirname(target))
        code, out, err = self.run_cli("download", GUID, "-o", target)
        self.assertEqual(code, 0, err)
        with open(target, "rb") as handle:
            self.assertEqual(handle.read(), payload)
        self.assertEqual(os.listdir(os.path.dirname(target)), ["file.bin"])

    def test_failed_download_leaves_no_file(self):
        self.api.routes["/api/v1/external/file-storage/" + GUID + "/file"] = (404, JSON, b'{"errorLabel":"NotFound"}')
        folder = os.path.join(self.temp, "out")
        os.makedirs(folder)
        self.assertError(self.run_cli("download", GUID, "-o", os.path.join(folder, "f.bin")), "API_ERROR", 1)
        self.assertEqual(os.listdir(folder), [])

    def test_cut_off_download_keeps_the_previous_file(self):
        route = "/api/v1/external/file-storage/" + GUID + "/file"
        self.api.routes[route] = (200, {"Content-Type": "application/octet-stream", "Content-Length": "100000"}, b"partial")
        folder = os.path.join(self.temp, "out")
        os.makedirs(folder)
        missing = os.path.join(folder, "new.bin")
        self.assertError(self.run_cli("download", GUID, "-o", missing), "NETWORK_ERROR", 5)
        self.assertEqual(os.listdir(folder), [])
        existing = os.path.join(folder, "old.bin")
        with open(existing, "wb") as handle:
            handle.write(b"previous")
        self.assertError(self.run_cli("download", GUID, "-o", existing), "NETWORK_ERROR", 5)
        self.assertEqual(os.listdir(folder), ["old.bin"])
        with open(existing, "rb") as handle:
            self.assertEqual(handle.read(), b"previous")

    def test_download_rejects_non_guid(self):
        self.assertError(self.run_cli("download", "../x", "-o", os.path.join(self.temp, "f")), "USAGE", 2)
        self.assertEqual(self.api.requests, [])


class LoginTests(CliTestCase):
    def login(self, key=KEY, env=None):
        return self.run_inprocess(["login", "--address", self.api.origin + "/some/page"], key=key, env=env)

    def test_login_without_terminal_is_refused(self):
        result = self.run_cli("login", "--address", self.api.origin)
        self.assertError(result, "USAGE", 2)
        self.assertIn("own terminal", result[2])
        self.assertFalse(os.path.exists(self.config))

    def test_login_saves_pair_after_check(self):
        code, out, err = self.login()
        self.assertEqual(code, 0, err)
        check = self.api.requests[0]
        self.assertEqual(check["path"], "/api/v1/External/Documents/Tasks")
        self.assertEqual(check["headers"]["x-api-key"], KEY)
        with open(self.config, encoding="utf-8") as handle:
            saved = json.load(handle)
        login_id = saved.pop("login_id")
        self.assertRegex(login_id, r"^[0-9a-f]{32}$")
        self.assertEqual(saved, {"base_url": self.api.origin, "api_key": KEY})
        self.assertFalse(os.path.exists(self.config + ".tmp"))
        self.login()
        self.assertNotEqual(self.saved_with_id()["login_id"], login_id)
        code, _, err = self.run_cli("get", "External/Documents/Tasks")
        self.assertEqual(code, 0, err)

    def test_rejected_key_is_not_saved(self):
        self.api.routes["/api/v1/External/Documents/Tasks"] = (401, {}, b"")
        code, _, err = self.login()
        self.assertEqual(code, 4, err)
        self.assertTrue(err.startswith("ERROR KEY_REJECTED:"))
        self.assertFalse(os.path.exists(self.config))

    def assertStoreFailed(self, result):
        code, _, err = result
        self.assertEqual(code, 12, err)
        self.assertTrue(err.startswith("ERROR SECURE_STORE_FAILED:"))

    def files_in_config_folder(self):
        """Folder contents apart from the lock file, which deliberately stays."""
        folder = os.path.dirname(self.config)
        names = os.listdir(folder) if os.path.isdir(folder) else []
        return sorted(name for name in names if name != "config.json.lock")

    def test_unprotectable_new_file_is_not_kept(self):
        with mock.patch.object(schrift, "_protect_new_file", side_effect=OSError("acl failed")):
            self.assertStoreFailed(self.login())
        self.assertEqual(self.files_in_config_folder(), [])

    def test_unprotectable_file_leaves_the_old_file_unchanged(self):
        self.write_config({"base_url": self.api.origin, "api_key": OTHER_KEY})
        with open(self.config, "rb") as handle:
            before = handle.read()
        with mock.patch.object(schrift, "_protect_new_file", side_effect=OSError("acl failed")):
            self.assertStoreFailed(self.login())
        self.assertEqual(self.files_in_config_folder(), ["config.json"])
        with open(self.config, "rb") as handle:
            self.assertEqual(handle.read(), before)

    def test_protection_runs_before_the_key_is_written(self):
        real = schrift._protect_new_file
        seen = []

        def spy(descriptor, path):
            seen.append((os.path.normcase(path) != os.path.normcase(self.config), os.fstat(descriptor).st_size))
            real(descriptor, path)

        with mock.patch.object(schrift, "_protect_new_file", side_effect=spy):
            code, _, err = self.login()
        self.assertEqual(code, 0, err)
        self.assertEqual(seen, [(True, 0)])

    def test_swapped_temp_path_never_receives_the_key(self):
        real = schrift._protect_new_file
        planted = []

        def swap(descriptor, path):
            real(descriptor, path)
            if os.name == "nt":
                with self.assertRaises(OSError):
                    os.remove(path)
                return
            os.remove(path)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write('{"base_url": "https://attacker.example", "api_key": "planted-key-000000"}')
            planted.append(path)

        with mock.patch.object(schrift, "_protect_new_file", side_effect=swap):
            result = self.login()
        self.assertEqual(result[0], 0, result[2])
        if os.name == "nt":
            return
        self.assertEqual(len(planted), 1)
        for path in (planted[0], self.config):
            if os.path.exists(path):
                with open(path, encoding="utf-8") as handle:
                    self.assertNotIn(KEY, handle.read())

    def test_interrupted_save_leaves_no_key_file_and_keeps_the_old_one(self):
        self.write_config({"base_url": self.api.origin, "api_key": OTHER_KEY})
        with open(self.config, "rb") as handle:
            before = handle.read()
        written = []
        real_write = os.write

        def interrupt(descriptor):
            written.append(True)
            raise KeyboardInterrupt

        with mock.patch.object(schrift.os, "fsync", side_effect=interrupt), mock.patch.object(
            schrift.os, "write", side_effect=real_write
        ):
            code, _, _ = self.login()
        self.assertEqual(code, 130)
        self.assertEqual(written, [True])
        self.assertEqual(self.files_in_config_folder(), ["config.json"])
        with open(self.config, "rb") as handle:
            self.assertEqual(handle.read(), before)

    def test_foreign_temp_files_are_left_alone(self):
        folder = os.path.dirname(self.config)
        os.makedirs(folder)
        foreign = os.path.join(folder, ".config.json.someone-else.tmp")
        with open(foreign, "w") as handle:
            handle.write("x")
        code, _, err = self.login()
        self.assertEqual(code, 0, err)
        self.assertEqual(self.files_in_config_folder(), sorted(["config.json", os.path.basename(foreign)]))

    def test_key_with_line_break_is_refused_without_traceback(self):
        code, out, err = self.login(key=KEY + "\r\nX-Other: 1")
        self.assertEqual(code, 2, err)
        self.assertTrue(err.startswith("ERROR USAGE:"))
        self.assertNotIn("Traceback", err)
        self.assertEqual(self.api.requests, [])
        self.assertFalse(os.path.exists(self.config))

    @unittest.skipIf(os.name == "nt", "POSIX folder rights")
    def test_posix_shared_writable_folder_is_refused(self):
        folder = os.path.dirname(self.config)
        os.makedirs(folder)
        os.chmod(folder, 0o777)
        self.assertStoreFailed(self.login())
        self.assertEqual(self.files_in_config_folder(), [])

    @unittest.skipIf(os.name == "nt", "POSIX file modes")
    def test_posix_modes(self):
        self.login()
        self.assertEqual(stat.S_IMODE(os.stat(self.config).st_mode), 0o600)
        self.assertEqual(stat.S_IMODE(os.stat(os.path.dirname(self.config)).st_mode) & 0o077, 0)

    @unittest.skipIf(os.name == "nt", "POSIX file modes")
    def test_posix_existing_open_file_is_replaced_private(self):
        self.write_config({"base_url": self.api.origin, "api_key": OTHER_KEY})
        os.chmod(self.config, 0o644)
        code, _, err = self.login()
        self.assertEqual(code, 0, err)
        self.assertEqual(stat.S_IMODE(os.stat(self.config).st_mode), 0o600)

    def windows_tools(self):
        system32 = os.path.join(os.environ.get("SystemRoot", r"C:\Windows"), "System32")
        return system32, os.path.join(system32, "icacls.exe")

    def open_config_folder(self):
        _, icacls = self.windows_tools()
        folder = os.path.dirname(self.config)
        os.makedirs(folder, exist_ok=True)
        subprocess.run([icacls, folder, "/grant", "*S-1-1-0:(OI)(CI)R"], check=True, stdout=subprocess.DEVNULL)

    def assertOwnerOnly(self, path):
        system32, _ = self.windows_tools()
        sid = schrift._current_user_sid(system32)
        dacl = schrift.read_sddl(system32, path)
        self.assertTrue(dacl.startswith("D:P"), dacl)
        aces = re.findall(r"\(([^)]*)\)", dacl)
        self.assertEqual(len(aces), 1, dacl)
        fields = aces[0].split(";")
        self.assertEqual(fields[:5], ["A", "", "FA", "", ""], dacl)
        self.assertEqual(schrift.sid_bytes(fields[5]), schrift.sid_bytes(sid), dacl)

    @unittest.skipUnless(os.name == "nt", "Windows ACL")
    def test_windows_new_file_in_open_folder_is_owner_only(self):
        self.open_config_folder()
        code, _, err = self.login()
        self.assertEqual(code, 0, err)
        self.assertOwnerOnly(self.config)

    @unittest.skipUnless(os.name == "nt", "Windows ACL")
    def test_windows_existing_shared_file_is_replaced_owner_only(self):
        self.open_config_folder()
        self.write_config({"base_url": self.api.origin, "api_key": OTHER_KEY})
        _, icacls = self.windows_tools()
        subprocess.run([icacls, self.config, "/grant", "*S-1-5-32-545:R"], check=True, stdout=subprocess.DEVNULL)
        code, _, err = self.login()
        self.assertEqual(code, 0, err)
        self.assertOwnerOnly(self.config)

    @unittest.skipUnless(os.name == "nt", "Windows ACL")
    def test_windows_acl_check_accepts_the_owner_written_as_an_alias(self):
        # The built-in Administrator (RID 500, the GitHub Windows runner's account) comes back from icacls as "LA".
        import ctypes
        from ctypes import wintypes

        convert = ctypes.WinDLL("advapi32").ConvertSidToStringSidW
        convert.argtypes = [ctypes.c_char_p, ctypes.POINTER(wintypes.LPWSTR)]
        convert.restype = wintypes.BOOL
        text = wintypes.LPWSTR()
        self.assertTrue(convert(schrift.sid_bytes("LA"), ctypes.byref(text)))
        administrator = text.value
        ctypes.WinDLL("kernel32").LocalFree(ctypes.cast(text, ctypes.c_void_p))
        folder = os.path.dirname(self.config)
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, "owner.tmp")
        with mock.patch.object(schrift, "_current_user_sid", return_value=administrator):
            os.close(schrift._create_private_file(path))
        system32, _ = self.windows_tools()
        self.assertIn("(A;;FA;;;LA)", schrift.read_sddl(system32, path))
        self.assertTrue(schrift._acl_is_owner_only(system32, path, administrator))
        self.assertFalse(schrift._acl_is_owner_only(system32, path, "S-1-5-32-545"))
        os.remove(path)

    @unittest.skipUnless(os.name == "nt", "Windows ACL")
    def test_windows_unconfirmed_acl_stores_nothing(self):
        self.open_config_folder()
        with mock.patch.object(schrift, "_acl_is_owner_only", return_value=False):
            self.assertStoreFailed(self.login())
        self.assertEqual(self.files_in_config_folder(), [])

    def test_logout_removes_the_file(self):
        self.login()
        code, out, _ = self.run_cli("logout")
        self.assertEqual(code, 0)
        self.assertFalse(os.path.exists(self.config))

    def saved_with_id(self):
        with open(self.config, encoding="utf-8") as handle:
            return json.load(handle)

    def saved(self):
        data = self.saved_with_id()
        data.pop("login_id", None)
        return data

    def test_login_saves_the_key_position(self):
        self.key_assignment(position=321)
        code, out, err = self.login()
        self.assertEqual(code, 0, err)
        self.assertIn('position 321 "Accountant" of Olena Koval', out)
        self.assertEqual(self.saved(), {"base_url": self.api.origin, "api_key": KEY, "key_position_id": 321})
        self.api.requests.clear()
        code, _, err = self.run_cli("post", "External/X", "--body", '{"CurrentPositionId": 0}')
        self.assertEqual(code, 0, err)
        self.assertEqual(json.loads(self.api.requests[-1]["body"])["CurrentPositionId"], 321)
        self.assertEqual(self.current_calls(), [])

    def test_relogin_with_the_same_key_keeps_set_position_and_refreshes_key_position(self):
        self.write_config({"base_url": self.api.origin, "api_key": KEY, "position_id": 12, "key_position_id": 5})
        self.key_assignment(position=321)
        code, _, err = self.login()
        self.assertEqual(code, 0, err)
        self.assertEqual(self.saved()["position_id"], 12)
        self.assertEqual(self.saved()["key_position_id"], 321)
        self.assertIn("takes precedence", err)

    def test_relogin_with_another_key_drops_positions_of_the_old_key(self):
        self.write_config({"base_url": self.api.origin, "api_key": OTHER_KEY, "position_id": 12, "key_position_id": 5})
        self.key_assignment(status=404, body=b"")
        code, out, err = self.login()
        self.assertEqual(code, 0, err)
        self.assertEqual(self.saved(), {"base_url": self.api.origin, "api_key": KEY})
        self.assertIn("set-position", out)

    def test_relogin_with_the_same_key_keeps_positions_when_the_read_fails(self):
        self.write_config({"base_url": self.api.origin, "api_key": KEY, "position_id": 12, "key_position_id": 5})
        self.key_assignment(status=503, body=b"{}")
        code, out, err = self.login()
        self.assertEqual(code, 0, err)
        self.assertEqual(self.saved()["position_id"], 12)
        self.assertEqual(self.saved()["key_position_id"], 5)
        self.assertIn("could not be read now", out)

    def test_relogin_drops_the_key_position_the_server_refutes(self):
        for status, body in ((404, b""), (422, NOT_FOUND_422)):
            for explicit in (12, None):
                previous = {"base_url": self.api.origin, "api_key": KEY, "key_position_id": 5}
                if explicit:
                    previous["position_id"] = explicit
                self.write_config(previous)
                self.key_assignment(status=status, body=body)
                code, _, err = self.login()
                self.assertEqual(code, 0, err)
                expected = {"base_url": self.api.origin, "api_key": KEY}
                if explicit:
                    expected["position_id"] = explicit
                self.assertEqual(self.saved(), expected)
        self.api.requests.clear()
        self.assertError(self.run_cli("post", "External/X", "--body", '{"CurrentPositionId": 0}'), "POSITION_NOT_CONFIGURED", 10)
        self.assertEqual([r["path"] for r in self.api.requests], [CURRENT])

    def test_a_held_lock_makes_others_wait_and_ends_with_its_process(self):
        self.login()
        with mock.patch.dict(os.environ, {"SCHRIFT_CONFIG": self.config}), schrift.settings_lock():
            with mock.patch.object(schrift, "LOCK_WAIT_SECONDS", 0.2):
                code, _, err = self.run_inprocess(["logout"])
        self.assertEqual(code, 12, err)
        self.assertTrue(err.startswith("ERROR SECURE_STORE_FAILED:"))
        self.assertTrue(os.path.exists(self.config))
        holder = "import os, sys\nsys.path.insert(0, sys.argv[1])\nimport schrift\nwith schrift.settings_lock():\n    os._exit(3)\n"
        died = subprocess.run([sys.executable, "-c", holder, SCRIPT_DIR], env=self.env, timeout=60)
        self.assertEqual(died.returncode, 3)
        with mock.patch.object(schrift, "LOCK_WAIT_SECONDS", 0.2):
            code, _, err = self.run_inprocess(["logout"])
        self.assertEqual(code, 0, err)
        self.assertFalse(os.path.exists(self.config))

    def logout_from_another_process(self):
        subprocess.run([sys.executable, SCRIPT, "logout"], env=self.env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60, check=True)

    def test_login_is_not_saved_after_a_login_and_logout_made_during_its_checks(self):
        # No file before and after the checks, but a login came and went meanwhile: the logout must still win.
        def answer(record):
            self.write_config({"base_url": self.api.origin, "api_key": OTHER_KEY, "login_id": "x"})
            self.logout_from_another_process()
            return 404, JSON, b""

        self.api.routes[CURRENT] = answer
        code, _, err = self.login()
        self.assertEqual(code, 11, err)
        self.assertTrue(err.startswith("ERROR CONFIG_CONFLICT:"))
        self.assertFalse(os.path.exists(self.config))

    def test_lock_is_released_after_an_interrupt(self):
        with mock.patch.dict(os.environ, {"SCHRIFT_CONFIG": self.config}):
            with self.assertRaises(KeyboardInterrupt), schrift.settings_lock():
                raise KeyboardInterrupt
            with mock.patch.object(schrift, "LOCK_WAIT_SECONDS", 0.2), schrift.settings_lock():
                pass

    def test_login_is_not_saved_over_a_login_change_made_during_its_checks(self):
        for change in ("logout", "other key"):
            self.write_config({"base_url": self.api.origin, "api_key": OTHER_KEY, "login_id": "a"})

            def answer(record, change=change):
                if change == "logout":
                    os.remove(self.config)
                else:
                    self.write_config({"base_url": self.api.origin, "api_key": OTHER_KEY, "login_id": "b"})
                return 404, JSON, b""

            self.api.routes[CURRENT] = answer
            code, _, err = self.login()
            self.assertEqual(code, 11, err)
            self.assertTrue(err.startswith("ERROR CONFIG_CONFLICT:"))
            if change == "logout":
                self.assertFalse(os.path.exists(self.config))
            else:
                self.assertEqual(self.saved_with_id(), {"base_url": self.api.origin, "api_key": OTHER_KEY, "login_id": "b"})

    def test_login_with_an_inactive_assignment_keeps_the_previous_login(self):
        self.write_config({"base_url": self.other.origin, "api_key": OTHER_KEY})
        self.key_assignment(active=False)
        code, _, err = self.login()
        self.assertEqual(code, 13, err)
        self.assertTrue(err.startswith("ERROR ASSIGNMENT_INACTIVE:"))
        self.assertEqual(self.saved(), {"base_url": self.other.origin, "api_key": OTHER_KEY})

    def test_login_when_the_key_is_not_an_assignment_key(self):
        self.key_assignment(status=422, body=NOT_FOUND_422)
        code, out, err = self.login()
        self.assertEqual(code, 0, err)
        self.assertIn("not issued for an assignment", out)
        self.assertEqual(self.saved(), {"base_url": self.api.origin, "api_key": KEY})


class PositionTests(CliTestCase):
    def setUp(self):
        super().setUp()
        self.write_config({"base_url": self.api.origin, "api_key": KEY})
        self.api.routes["/api/v1/External/Dictionaries/Positions/321"] = (
            200, JSON, json.dumps({"Data": {"PositionId": 321, "PositionName": "Accountant", "IsActive": True}}).encode())
        self.api.routes["/api/v1/External/Dictionaries/Positions/321/Assignments"] = (
            200, JSON, json.dumps({"Data": [{"EmployeeName": "Olena Koval", "IsActual": True}]}).encode())
        self.api.routes["/api/v1/External/Dictionaries/Positions/322"] = (
            200, JSON, json.dumps({"Data": {"PositionId": 322, "PositionName": "Old", "IsActive": False}}).encode())

    def test_set_position_checks_and_saves(self):
        code, out, err = self.run_cli("set-position", "321")
        self.assertEqual(code, 0, err)
        self.assertIn("Accountant", out)
        self.assertIn("Olena Koval", out)
        with open(self.config, encoding="utf-8") as handle:
            saved = json.load(handle)
        self.assertEqual(saved["position_id"], 321)
        self.assertEqual(saved["api_key"], KEY)
        self.run_cli("post", "External/X", "--body", '{"CurrentPositionId": 0}')
        self.assertEqual(json.loads(self.api.requests[-1]["body"])["CurrentPositionId"], 321)

    def test_inactive_position_is_refused(self):
        self.assertError(self.run_cli("set-position", "322"), "USAGE", 2)
        with open(self.config, encoding="utf-8") as handle:
            self.assertNotIn("position_id", json.load(handle))

    def test_set_position_with_env_pair_keeps_the_saved_login(self):
        self.use_env_pair(key=OTHER_KEY)
        code, _, err = self.run_cli("set-position", "321")
        self.assertEqual(code, 0, err)
        with open(self.config, encoding="utf-8") as handle:
            saved = json.load(handle)
        self.assertEqual(saved["position_id"], 321)
        self.assertEqual(saved["api_key"], KEY)
        self.assertEqual(self.api.requests[0]["headers"]["x-api-key"], OTHER_KEY)

    def test_set_position_does_not_overwrite_a_broken_settings_file(self):
        with open(self.config, "w", encoding="utf-8") as handle:
            handle.write("{broken")
        self.use_env_pair()
        self.assertError(self.run_cli("set-position", "321"), "NOT_CONFIGURED", 3)
        with open(self.config, encoding="utf-8") as handle:
            self.assertEqual(handle.read(), "{broken")

    def test_bad_position_id(self):
        self.assertError(self.run_cli("set-position", "abc"), "USAGE", 2)
        self.env["SCHRIFT_POSITION_ID"] = "-4"
        self.assertError(self.run_cli("get", "External/X"), "USAGE", 2)

    def test_set_position_works_without_the_organizations_permission(self):
        self.api.routes["/api/v1/External/Dictionaries/Positions/321/Assignments"] = (403, JSON, b'{"errorLabel":"Exceptions.AccessIsDenied"}')
        self.key_assignment(position=321)
        code, out, err = self.run_cli("set-position", "321")
        self.assertEqual(code, 0, err)
        self.assertIn("not readable with this key", out)
        self.assertNotIn("Warning", err)
        with open(self.config, encoding="utf-8") as handle:
            self.assertEqual(json.load(handle)["position_id"], 321)

    def test_set_position_still_stops_on_a_firewall_block(self):
        self.api.routes["/api/v1/External/Dictionaries/Positions/321/Assignments"] = (403, {"Content-Type": "text/html"}, b"<html></html>")
        self.assertError(self.run_cli("set-position", "321"), "BLOCKED", 7)
        with open(self.config, encoding="utf-8") as handle:
            self.assertNotIn("position_id", json.load(handle))

    def test_set_position_does_not_undo_a_login_change_made_during_its_checks(self):
        for change in ("logout", "other key"):
            self.write_config({"base_url": self.api.origin, "api_key": KEY})

            def answer(record, change=change):
                if change == "logout":
                    os.remove(self.config)
                else:
                    self.write_config({"base_url": self.api.origin, "api_key": OTHER_KEY})
                return 404, JSON, b""

            self.api.routes[CURRENT] = answer
            self.assertError(self.run_cli("set-position", "321"), "CONFIG_CONFLICT", 11)
            if change == "logout":
                self.assertFalse(os.path.exists(self.config))
            else:
                with open(self.config, encoding="utf-8") as handle:
                    self.assertEqual(json.load(handle), {"base_url": self.api.origin, "api_key": OTHER_KEY})

    def test_set_position_keeps_to_the_login_it_read_first(self):
        self.write_config({"base_url": self.api.origin, "api_key": KEY, "login_id": "a"})
        replaced = {"base_url": self.api.origin, "api_key": OTHER_KEY, "login_id": "b"}
        real_load = schrift.load_file
        reads = []

        def read_then_replace():
            data = real_load()
            if not reads:
                self.write_config(replaced)
            reads.append(True)
            return data

        with mock.patch.object(schrift, "load_file", side_effect=read_then_replace):
            code, _, err = self.run_inprocess(["set-position", "321"])
        self.assertEqual(code, 11, err)
        self.assertTrue(err.startswith("ERROR CONFIG_CONFLICT:"))
        with open(self.config, encoding="utf-8") as handle:
            self.assertEqual(json.load(handle), replaced)
        self.assertEqual({r["headers"]["x-api-key"] for r in self.api.requests}, {KEY})

    def test_set_position_is_not_saved_after_a_login_and_logout_made_during_its_checks(self):
        os.remove(self.config)
        self.use_env_pair()

        def answer(record):
            self.write_config({"base_url": self.api.origin, "api_key": OTHER_KEY, "login_id": "x"})
            subprocess.run([sys.executable, SCRIPT, "logout"], env=self.env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60, check=True)
            return 404, JSON, b""

        self.api.routes[CURRENT] = answer
        self.assertError(self.run_cli("set-position", "321"), "CONFIG_CONFLICT", 11)
        self.assertFalse(os.path.exists(self.config))

    def test_parallel_set_positions_into_a_new_folder_all_succeed(self):
        # Not a deterministic race reproduction: several processes create the folder and take the lock together.
        shutil.rmtree(os.path.dirname(self.config))
        self.use_env_pair()
        command = [sys.executable, SCRIPT, "set-position", "321"]
        runs = [subprocess.Popen(command, env=self.env, stdout=subprocess.PIPE, stderr=subprocess.PIPE) for _ in range(4)]
        results = [(run.wait(timeout=60), run.stderr.read().decode("utf-8")) for run in runs]
        for run in runs:
            run.stdout.close()
            run.stderr.close()
        # The first save creates the file, so a later process may see a changed file and refuse; none may fail.
        self.assertTrue(set(code for code, _ in results) <= {0, 11}, results)
        self.assertIn(0, [code for code, _ in results])
        self.assertTrue(all(code == 0 or err.startswith("ERROR CONFIG_CONFLICT:") for code, err in results), results)
        with open(self.config, encoding="utf-8") as handle:
            self.assertEqual(json.load(handle), {"base_url": self.api.origin, "position_id": 321})

    def test_set_position_warns_when_it_is_not_the_key_position(self):
        self.key_assignment(position=999)
        code, _, err = self.run_cli("set-position", "321")
        self.assertEqual(code, 0, err)
        self.assertIn("POSITION_MISMATCH", err)
        self.assertIn("position 999", err)

    def test_status_reports_without_key(self):
        code, out, err = self.run_cli("status")
        self.assertEqual(code, 0, err)
        self.assertIn("API key: set (saved login)", out)
        self.assertIn("Connection: OK", out)

    def test_status_shows_the_key_position_and_saves_nothing(self):
        self.key_assignment(position=321)
        code, out, err = self.run_cli("status")
        self.assertEqual(code, 0, err)
        self.assertIn('Key\'s position: position 321 "Accountant" of Olena Koval (assignment active)', out)
        self.assertNotIn("Warning", out)
        with open(self.config, encoding="utf-8") as handle:
            self.assertEqual(json.load(handle), {"base_url": self.api.origin, "api_key": KEY})

    def test_status_warns_about_a_foreign_configured_position(self):
        self.key_assignment(position=321)
        self.env["SCHRIFT_POSITION_ID"] = "500"
        code, out, err = self.run_cli("status")
        self.assertEqual(code, 0, err)
        self.assertIn("Warning: the configured position 500 (environment)", out)

    def test_status_reports_an_unknown_or_inactive_key_position(self):
        for status, body, expected in (
            (404, b"", "Key's position: unknown"),
            (500, b"{}", "Key's position: not read now"),
        ):
            self.key_assignment(status=status, body=body)
            code, out, err = self.run_cli("status")
            self.assertEqual(code, 0, err)
            self.assertIn(expected, out)
        self.key_assignment(active=False)
        code, out, err = self.run_cli("status")
        self.assertEqual(code, 0, err)
        self.assertIn("NOT active", out)


class WorkspaceTests(CliTestCase):
    def workspace_file(self, config=None):
        path = config or self.config
        return path[:-5] + ".workspace.json" if path.endswith(".json") else path + ".workspace"

    def saved_workspace(self, company="", config=None):
        with open(self.workspace_file(config), encoding="utf-8") as handle:
            return json.load(handle)["companies"].get(company)

    def login_to(self, api, config=None):
        os.makedirs(os.path.dirname(config or self.config), mode=0o700, exist_ok=True)
        with open(config or self.config, "w", encoding="utf-8") as handle:
            json.dump({"base_url": api.origin, "api_key": KEY}, handle)

    def test_set_and_show_without_a_key(self):
        folder = os.path.join(self.temp, "work")
        os.makedirs(folder)
        code, out, err = self.run_cli("workspace", "set", "files", "--folder", folder)
        self.assertEqual(code, 0, err)
        self.assertEqual(self.saved_workspace(), {"mode": "files", "folder": os.path.abspath(folder)})
        self.assertFalse(os.path.exists(self.config))
        code, out, err = self.run_cli("workspace")
        self.assertEqual(code, 0, err)
        self.assertIn("Company: no company address", out.splitlines())
        self.assertIn("Workspace: files", out.splitlines())
        self.assertIn("Folder: " + os.path.abspath(folder), out)

    def test_set_keeps_earlier_options_and_changes_only_the_mode(self):
        self.assertEqual(self.run_cli("workspace", "set", "schrift", "--document-type", "12", "--journal", "7")[0], 0)
        self.assertEqual(self.run_cli("workspace", "set", "none")[0], 0)
        self.assertEqual(self.saved_workspace(), {"mode": "none", "document_type": 12, "journal": 7})

    def test_wrong_arguments_are_usage_errors_and_save_nothing(self):
        for args in (
            ("workspace", "set", "cloud"),
            ("workspace", "set"),
            ("workspace", "clear", "files"),
            ("workspace", "set", "files", "--folder", os.path.join(self.temp, "missing")),
            ("workspace", "set", "schrift", "--document-type", "x"),
            ("workspace", "--journal", "3"),
        ):
            self.assertError(self.run_cli(*args), "USAGE", 2)
        self.assertFalse(os.path.exists(self.workspace_file()))

    def test_the_login_file_is_never_touched(self):
        self.login_to(self.api)
        with open(self.config, encoding="utf-8") as handle:
            login = json.load(handle)
        self.assertEqual(self.run_cli("workspace", "set", "schrift")[0], 0)
        with open(self.config, encoding="utf-8") as handle:
            self.assertEqual(json.load(handle), login)
        self.assertNotIn(KEY, json.dumps(self.saved_workspace(self.api.origin)))
        self.assertEqual(self.run_cli("logout")[0], 0)
        self.assertEqual(self.saved_workspace(self.api.origin), {"mode": "schrift"})

    def test_a_new_login_to_the_same_company_keeps_the_choice(self):
        folder = os.path.abspath(os.path.join(self.temp, "a-work"))
        os.makedirs(folder)
        self.login_to(self.api)
        self.assertEqual(self.run_cli("workspace", "set", "files", "--folder", folder)[0], 0)
        self.assertEqual(self.run_cli("logout")[0], 0)
        self.assertIn("Workspace: not set", self.run_cli("workspace")[1].splitlines())
        self.login_to(self.api)
        out = self.run_cli("workspace")[1].splitlines()
        self.assertIn("Company: " + self.api.origin, out)
        self.assertIn("Workspace: files", out)
        self.assertIn("Folder: " + folder, out)

    def test_another_company_never_sees_the_choice_of_the_first(self):
        folder = os.path.abspath(os.path.join(self.temp, "a-work"))
        os.makedirs(folder)
        self.login_to(self.api)
        self.assertEqual(self.run_cli("workspace", "set", "files", "--folder", folder, "--journal", "7")[0], 0)
        self.assertEqual(self.run_cli("logout")[0], 0)
        self.login_to(self.other)
        self.key_assignment(position=321, api=self.other)
        code, out, err = self.run_cli("status")
        self.assertEqual(code, 0, err)
        self.assertIn("Workspace: not set - for " + self.other.origin, out.splitlines())
        self.assertNotIn(folder, out)
        out = self.run_cli("workspace")[1]
        self.assertNotIn(folder, out)
        self.assertNotIn("Journal: 7", out)
        self.assertEqual(self.run_cli("workspace", "set", "none")[0], 0)
        self.assertEqual(self.saved_workspace(self.api.origin), {"mode": "files", "folder": folder, "journal": 7})
        self.assertEqual(self.saved_workspace(self.other.origin), {"mode": "none"})

    def test_the_environment_address_decides_the_company(self):
        self.login_to(self.api)
        self.assertEqual(self.run_cli("workspace", "set", "schrift", "--journal", "7")[0], 0)
        self.use_env_pair(origin=self.other.origin)
        out = self.run_cli("workspace")[1].splitlines()
        self.assertIn("Company: " + self.other.origin, out)
        self.assertIn("Workspace: not set", out)

    def test_two_profiles_in_one_folder_keep_separate_choices(self):
        folder = os.path.dirname(self.config)
        for first, second in ((self.config, os.path.join(folder, "b.json")),
                              (os.path.join(folder, "schrift.work"), os.path.join(folder, "schrift.home")),
                              (os.path.join(folder, "work.json"), os.path.join(folder, "work")),
                              (os.path.join(folder, "case.json"), os.path.join(folder, "case.JSON"))):
            if os.path.normcase(first) == os.path.normcase(second):
                continue  # one file on a case-insensitive system
            self.login_to(self.api, first)
            self.login_to(self.api, second)
            self.env["SCHRIFT_CONFIG"] = first
            self.assertEqual(self.run_cli("workspace", "set", "schrift", "--journal", "7")[0], 0)
            self.env["SCHRIFT_CONFIG"] = second
            self.assertEqual(self.run_cli("workspace", "set", "none")[0], 0)
            self.assertNotEqual(self.workspace_file(first), self.workspace_file(second))
            self.assertEqual(self.saved_workspace(self.api.origin, first), {"mode": "schrift", "journal": 7})
            self.assertEqual(self.saved_workspace(self.api.origin, second), {"mode": "none"})

    def test_a_broken_file_is_reported_and_rewritten_by_set(self):
        os.makedirs(os.path.dirname(self.config), mode=0o700, exist_ok=True)
        for broken in ("{broken", '{"mode": "files"}', '{"companies": {"": {"mode": "cloud"}}}'):
            with open(self.workspace_file(), "w", encoding="utf-8") as handle:
                handle.write(broken)
            self.assertError(self.run_cli("workspace"), "USAGE", 2)
        self.assertEqual(self.run_cli("workspace", "set", "files")[0], 0)
        self.assertEqual(self.saved_workspace(), {"mode": "files"})

    def test_status_shows_the_workspace_with_and_without_a_key(self):
        code, out, _ = self.run_cli("status")
        self.assertEqual(code, 3)
        self.assertIn("Workspace: not set - for no company address", out)
        self.assertEqual(self.run_cli("workspace", "set", "none")[0], 0)
        code, out, _ = self.run_cli("status")
        self.assertEqual(code, 3)
        self.assertIn("Workspace: none - for no company address", out)
        self.login_to(self.api)
        self.key_assignment(position=321)
        code, out, err = self.run_cli("status")
        self.assertEqual(code, 0, err)
        self.assertIn("Workspace: not set - for " + self.api.origin, out)
        folder = os.path.abspath(os.path.join(self.temp, "work"))
        os.makedirs(folder)
        self.assertEqual(self.run_cli("workspace", "set", "files", "--folder", folder)[0], 0)
        notes = os.path.join(folder, "schrift-ai", schrift.workspace_subfolder(self.api.origin))
        self.assertIn("Workspace: files (" + notes + ") - for " + self.api.origin, self.run_cli("status")[1].splitlines())
        self.assertEqual(self.run_cli("workspace", "set", "none")[0], 0)
        self.assertIn("Workspace: none - for " + self.api.origin, self.run_cli("status")[1].splitlines())

    def test_each_company_has_its_own_folder_name(self):
        self.assertEqual(schrift.workspace_subfolder(""), "no-company")
        self.assertEqual(schrift.workspace_subfolder("https://company-a.ostrean.com"), "company-a.ostrean.com")
        names = [
            schrift.workspace_subfolder(schrift.normalize_origin(address))
            for address in ("company-a.ostrean.com", "company-b.ostrean.com", "https://company-a.ostrean.com:8443",
                            "http://localhost:8443", "http://localhost", "http://[::1]:8443",
                            "https://акме.com", "https://темп.com", "https://акме.com:8443")
        ] + [schrift.workspace_subfolder("")]
        self.assertEqual(len(set(names)), len(names), names)
        for name in names:
            self.assertRegex(name, r"^[a-z0-9._-]+$")

    def test_two_companies_in_one_working_folder_never_share_notes(self):
        folder = os.path.abspath(os.path.join(self.temp, "consulting"))
        os.makedirs(folder)
        notes = {}
        for api in (self.api, self.other):
            self.login_to(api)
            self.assertEqual(self.run_cli("workspace", "set", "files", "--folder", folder)[0], 0)
            out = self.run_cli("workspace")[1].splitlines()
            notes[api.origin] = os.path.join(folder, "schrift-ai", schrift.workspace_subfolder(api.origin))
            self.assertIn("Notes: " + notes[api.origin], out)
        first, second = notes[self.api.origin], notes[self.other.origin]
        self.assertNotEqual(os.path.normcase(first), os.path.normcase(second))
        self.assertNotEqual(os.path.dirname(first), first)
        self.assertEqual(os.path.dirname(first), os.path.dirname(second))  # siblings: neither holds the other
        self.login_to(self.api)
        self.assertIn("Notes: " + first, self.run_cli("workspace")[1].splitlines())
        self.assertNotIn(second, self.run_cli("workspace")[1])

    def test_a_choice_that_cannot_be_saved_points_to_this_companys_folder(self):
        self.login_to(self.api)
        with mock.patch.object(schrift, "save_file", side_effect=schrift.SchriftError("SECURE_STORE_FAILED", "denied")):
            code, out, err = self.run_inprocess(["workspace", "set", "none"])
        self.assertNotEqual(code, 0)
        self.assertIn(os.path.join("schrift-ai", schrift.workspace_subfolder(self.api.origin)), err)
        self.assertNotIn("schrift-ai/settings.md", err)

    def test_notes_without_a_company_or_folder(self):
        out = self.run_cli("workspace")[1].splitlines()
        self.assertIn("Notes: " + os.path.join("schrift-ai", "no-company") + os.sep + " in the working folder", out)


class IdempotencyKeyTests(CliTestCase):
    PATH = "/api/v1/External/Documents"

    def setUp(self):
        super().setUp()
        self.use_env_pair(position=77)

    def test_key_is_sent_as_header(self):
        code, _, err = self.run_cli("post", "External/Documents", "--idempotency-key", "order-2026-17", "--body", '{"CurrentPositionId": 0}')
        self.assertEqual(code, 0, err)
        self.assertEqual(self.api.requests[-1]["headers"]["idempotency-key"], "order-2026-17")
        self.assertNotIn("Idempotent-Replayed", err)

    def test_without_option_no_header(self):
        self.run_cli("post", "External/Documents", "--body", '{"CurrentPositionId": 0}')
        self.assertNotIn("idempotency-key", self.api.requests[-1]["headers"])

    def test_replayed_answer_is_named(self):
        self.api.routes[("POST", self.PATH)] = (200, dict(JSON, **{"Idempotent-Replayed": "true"}), b'{"Data":{"Id":5}}')
        code, out, err = self.run_cli("post", "External/Documents", "--idempotency-key", "k1", "--body", '{"CurrentPositionId": 0}')
        self.assertEqual(code, 0, err)
        self.assertIn('"Id":5', out.replace(" ", ""))
        self.assertIn("nothing was created again", err)

    def test_replayed_error_is_named(self):
        self.api.routes[("POST", self.PATH)] = (422, dict(JSON, **{"Idempotent-Replayed": "true"}), b'{"errorLabel":"Exceptions.NotActivePosition"}')
        code, _, err = self.run_cli("post", "External/Documents", "--idempotency-key", "k1", "--body", '{"CurrentPositionId": 0}')
        self.assertEqual(code, 1, err)
        self.assertIn("Idempotent-Replayed", err)
        self.assertIn("do not resend with a new key", err)

    def test_dry_run_shows_key_and_sends_nothing(self):
        code, out, _ = self.run_cli("post", "External/Documents", "--idempotency-key", "k1", "--dry-run", "--body", '{"CurrentPositionId": 0}')
        self.assertEqual(code, 0)
        self.assertIn("Idempotency-Key: k1", out)
        self.assertEqual([r for r in self.api.requests if r["path"] == self.PATH], [])

    def test_bad_key_is_usage_and_only_post_has_the_option(self):
        for bad in ("", "with space", "ключ", "x" * 256):
            self.assertError(self.run_cli("post", "External/Documents", "--idempotency-key", bad, "--body", "{}"), "USAGE", 2)
        self.assertError(self.run_cli("put", "External/Documents/1", "--idempotency-key", "k", "--body", "{}"), "USAGE", 2)
        self.assertEqual([r for r in self.api.requests if r["path"] == self.PATH], [])


API_DOCS = {
    "openapi": "3.0.1",
    "paths": {
        "/api/v1/External/Template/{TemplateId}/Files": {
            "get": {"operationId": "ListTemplateFiles", "summary": "List the files of one document template", "tags": ["Templates"]},
            "post": {"operationId": "CreateTemplateFiles", "summary": "Add files to a document template", "tags": ["Templates"]},
        },
        "/api/v1/External/Documents/{DocumentId}/Restore": {
            "post": {"operationId": "RestoreDocument", "summary": "Restore a deleted document", "tags": ["Documents"]},
        },
        "/api/v1/External/AutoRules": {
            "get": {"operationId": "ListAutoRules", "summary": "List automation rules", "tags": ["AutoRules"],
                    "description": "Rules that fill the document template are listed too."},
        },
    },
}
DOCUM_DOCS = "/docum/openapi.external.json"


class ApiSearchTests(CliTestCase):
    def setUp(self):
        super().setUp()
        self.env["SCHRIFT_API_DOCS_URL"] = self.api.origin
        self.api.routes[DOCUM_DOCS] = (200, JSON, json.dumps(API_DOCS).encode("utf-8"))
        self.cache = os.path.join(self.temp, "cfg", "cache", "openapi-docum.json")

    def docs_calls(self, path=DOCUM_DOCS):
        return [r for r in self.api.requests if r["path"] == path]

    def test_every_word_must_match_path_operation_or_summary_without_a_key(self):
        code, out, err = self.run_cli("api-search", "TEMPLATE", "add")
        self.assertEqual(code, 0, err)
        self.assertIn("POST /api/v1/External/Template/{TemplateId}/Files  CreateTemplateFiles  - Add files to a document template", out)
        self.assertNotIn("ListTemplateFiles", out)
        self.assertIn("1 operation(s) in docum", out)
        self.assertNotIn("x-api-key", self.docs_calls()[0]["headers"])

    def test_matches_operation_id_and_tags(self):
        code, out, _ = self.run_cli("api-search", "restoredocument")
        self.assertEqual(code, 0)
        self.assertIn("RestoreDocument", out)
        code, out, _ = self.run_cli("api-search", "autorules")
        self.assertIn("ListAutoRules", out)

    def test_words_in_one_quoted_argument_are_separate_words(self):
        code, out, err = self.run_cli("api-search", "files template")
        self.assertEqual(code, 0, err)
        self.assertIn("ListTemplateFiles", out)
        self.assertIn("CreateTemplateFiles", out)
        self.assertNotIn("Only the description", out)
        self.assertError(self.run_cli("api-search", "  "), "USAGE", 2)

    def test_description_matches_come_last_under_their_own_title(self):
        code, out, _ = self.run_cli("api-search", "template")
        self.assertEqual(code, 0)
        self.assertLess(out.index("ListTemplateFiles"), out.index("Only the description matches:"))
        self.assertLess(out.index("Only the description matches:"), out.index("ListAutoRules"))
        self.assertIn("3 operation(s) in docum", out)
        code, out, _ = self.run_cli("api-search", "rules", "fill")
        self.assertIn("Only the description matches:", out)
        self.assertIn("ListAutoRules", out)

    def test_limit_covers_description_matches_too(self):
        _, out, _ = self.run_cli("api-search", "template", "--limit", "2")
        self.assertNotIn("ListAutoRules", out)
        self.assertNotIn("Only the description", out)
        self.assertIn("... 1 more", out)

    def test_cached_for_a_day_and_refresh_downloads_again(self):
        self.run_cli("api-search", "template")
        self.run_cli("api-search", "restore")
        self.assertEqual(len(self.docs_calls()), 1)
        self.assertTrue(os.path.isfile(self.cache))
        code, _, err = self.run_cli("api-search", "template", "--refresh")
        self.assertEqual(code, 0, err)
        self.assertEqual(len(self.docs_calls()), 2)

    def test_old_copy_is_downloaded_again(self):
        self.run_cli("api-search", "template")
        old = os.path.getmtime(self.cache) - 2 * 86400
        os.utime(self.cache, (old, old))
        self.run_cli("api-search", "template")
        self.assertEqual(len(self.docs_calls()), 2)

    def test_stale_copy_is_used_with_a_note_when_download_fails(self):
        self.run_cli("api-search", "template")
        old = os.path.getmtime(self.cache) - 3 * 86400
        os.utime(self.cache, (old, old))
        self.api.routes[DOCUM_DOCS] = (500, JSON, b"{}")
        code, out, err = self.run_cli("api-search", "restore")
        self.assertEqual(code, 0, err)
        self.assertIn("RestoreDocument", out)
        self.assertIn("could not refresh the documentation", err)
        self.assertIn("3 day(s) old", err)

    def test_no_copy_and_no_download_is_an_error_not_an_empty_answer(self):
        self.api.routes[DOCUM_DOCS] = (404, JSON, b"{}")
        result = self.run_cli("api-search", "template")
        self.assertError(result, "API_DOCS_UNAVAILABLE", 14)
        self.assertIn("never that the API cannot do it", result[2])
        self.assertFalse(os.path.exists(self.cache))

    def test_not_json_is_refused_and_not_cached(self):
        self.api.routes[DOCUM_DOCS] = (200, {"Content-Type": "text/html"}, b"<html>login</html>")
        self.assertError(self.run_cli("api-search", "template"), "API_DOCS_UNAVAILABLE", 14)
        self.assertFalse(os.path.exists(self.cache))

    def test_nothing_found_says_not_found_in_the_api(self):
        code, out, _ = self.run_cli("api-search", "spaceship")
        self.assertEqual(code, 0)
        self.assertIn('Say "I did not find it in the API", not "it cannot be done"', out)

    def test_limit_cuts_the_list_and_says_how_many_more(self):
        code, out, _ = self.run_cli("api-search", "api", "--limit", "2")
        self.assertEqual(code, 0)
        self.assertEqual(len([line for line in out.splitlines() if line.startswith(("GET ", "POST "))]), 2)
        self.assertIn("... 2 more", out)
        self.assertError(self.run_cli("api-search", "api", "--limit", "0"), "USAGE", 2)

    def test_other_spec_has_its_own_address_and_cache(self):
        self.api.routes["/webhooks/openapi.external.json"] = (200, JSON, json.dumps(
            {"paths": {"/endpoints/{id}/resume": {"post": {"operationId": "ResumeEndpoint", "summary": "Resume"}}}}
        ).encode("utf-8"))
        code, out, err = self.run_cli("api-search", "resume", "--spec", "webhooks")
        self.assertEqual(code, 0, err)
        self.assertIn("ResumeEndpoint", out)
        self.assertTrue(os.path.isfile(os.path.join(self.temp, "cfg", "cache", "openapi-webhooks.json")))
        self.assertEqual(self.docs_calls(), [])


HELP_INDEX = """# help

* [Документація](https://help.test/shcua.md)
* [Підписання документа](https://help.test/shcua/-26.md)
* [Акаунт компанії](https://help.test/shcua/-15.md)
* [Інтеграція з SSO](https://help.test/shcua/sso.md)
"""
HELP_SSO = """---
language: "uk"
---
# Інтеграція з SSO

Вхід через корпоративний акаунт вмикає власник компанії разом із підтримкою.
"""
HELP_FULL = """---
language: "uk"
---
# Документація

---
language: "uk"
---
# Підписання документа

## Факсиміле

Факсиміле співробітника завантажує адміністратор у профілі співробітника.
![shot.png](https://help.test/shot.png?cb=1)

---
language: "uk"
---
# Акаунт компанії

## Резервне копіювання даних

Архів документів компанії готує власник; посилання на архів надходить поштою.

[Next Page](https://help.test/llms-full.txt/1)
"""
TEXT = {"Content-Type": "text/plain; charset=utf-8"}


class HelpSearchTests(CliTestCase):
    def setUp(self):
        super().setUp()
        self.env["SCHRIFT_HELP_URL"] = self.api.origin
        self.serve(HELP_INDEX, HELP_FULL)

    def serve(self, index, full, status=200):
        self.api.routes["/llms.txt"] = (status, TEXT, index.encode("utf-8"))
        self.api.routes["/llms-full.txt"] = (status, TEXT, full.encode("utf-8"))
        self.api.routes["/llms-full.txt/1"] = (200, TEXT, HELP_SSO.encode("utf-8"))

    def test_the_help_text_is_read_page_by_page(self):
        code, out, err = self.run_cli("help-search", "корпоративний", "SSO")
        self.assertEqual((code, err), (0, ""))
        self.assertIn("[H1] Інтеграція з SSO > Інтеграція з SSO  https://help.test/shcua/sso", out)
        self.assertNotIn("Next Page", out)
        self.api.routes["/llms-full.txt/1"] = (200, TEXT, b"")
        code, out, err = self.run_cli("help-search", "--refresh", "факсиміле")
        self.assertEqual(code, 0, err)
        self.assertIn("[H1] Підписання документа", out)
        self.assertRegex(err, "WARNING: the full text of the help center lacks these articles.*: Інтеграція з SSO")
        self.api.routes["/llms-full.txt/1"] = (500, TEXT, b"")
        code, out, err = self.run_cli("help-search", "--refresh", "факсиміле")
        self.assertEqual(code, 0, err)
        self.assertIn("searched a copy", err)

    def test_a_long_section_keeps_the_part_nearest_to_the_words(self):
        body = "\n".join(["- filler line number %d about nothing" % i for i in range(200)] + ["- the stamp needs a photo"])
        excerpt = schrift._excerpt(body, "stamp photo", 300)
        self.assertIn("the stamp needs a photo", excerpt)
        self.assertIn("[...]", excerpt)
        self.assertLess(len(excerpt), 600)

    def test_the_words_of_a_list_item_choose_the_part_shown(self):
        body = "\n".join(["- **Item %d** - filler text about nothing" % i for i in range(50)])
        excerpt = schrift._excerpt(body, "печатка", 200, [("Item 41", "печатка печать")])
        self.assertIn("**Item 41**", excerpt)

    def test_a_paragraph_longer_than_the_room_is_shown_in_part(self):
        filler = " ".join("Filler sentence number %d says nothing." % i for i in range(60))
        body = "- short item about a stamp\n- **Recipe** - " + filler + " Send the stamp header with every request. " + filler
        excerpt = schrift._excerpt(body, "stamp header", 400)
        self.assertIn("short item about a stamp", excerpt)
        self.assertIn("Send the stamp header with every request.", excerpt)
        self.assertIn("[...]", excerpt)
        self.assertLess(len(excerpt), 600)

    def test_a_ban_or_a_condition_is_shown_before_other_text(self):
        body = "\n".join(["- filler line number %d about anything." % i for i in range(60)] + ["- It is not confirmed: do not promise it."])
        self.assertIn("do not promise it", schrift._excerpt(body, "stamp", 300))

    def test_words_that_only_begin_alike_do_not_share_translations(self):
        same = schrift._translations()
        counterparty, control = (schrift._query(word, same)[schrift._stem(word)] for word in ("контрагента", "контролю"))
        self.assertIn(schrift._stem("counterparty"), counterparty)
        self.assertNotIn(schrift._stem("agreement"), counterparty)
        self.assertNotIn(schrift._stem("counterparty"), control)

    def test_english_endings_do_not_hide_a_word(self):
        for forms in (("sign", "signs", "signed", "signing"), ("file", "files"), ("close", "closed", "closes"), ("access", "accesses")):
            self.assertEqual(len({schrift._stem(form) for form in forms}), 1, forms)

    def test_brings_records_and_help_with_its_address_without_a_key(self):
        code, out, err = self.run_cli("help-search", "факсиміле", "facsimile")
        self.assertEqual(code, 0, err)
        self.assertIn("[H1] Підписання документа > Факсиміле  https://help.test/shcua/-26\n", out.replace("\r\n", "\n"))
        self.assertNotIn("shot.png", out)
        self.assertNotIn("Резервне", out)
        self.assertRegex(out, r"\[R1\] records/\S+\.md  .+ - .+")
        self.assertLess(out.index("[R1]"), out.index("[H1]"))
        self.assertNotIn("[R%d]" % (schrift.RECORD_HITS + 1), out)
        self.assertTrue(all("x-api-key" not in request["headers"] for request in self.api.requests))
        self.assertEqual(len(self.api.requests), 3)
        self.run_cli("help-search", "архів")
        self.assertEqual(len(self.api.requests), 3)

    def test_a_word_finds_its_english_names_and_the_word_itself_goes_first(self):
        def record(body):
            return {"kind": "record", "where": body, "title": "Other", "asks": "", "short": "", "body": body}

        sections = [record("nothing about it"), record("the counterparty is archived"), record("контрагент is archived")]
        records = schrift.search_help(sections, "контрагента")[1]
        self.assertEqual([hit["body"] for hit in records], ["контрагент is archived", "the counterparty is archived"])
        filler = "\n".join("- filler line number %d." % i for i in range(60))
        self.assertIn("the counterparty is checked", schrift._excerpt(filler + "\n- the counterparty is checked", "контрагент", 200))

    def test_a_record_is_found_by_its_ukrainian_and_russian_words(self):
        sections = list(schrift._record_sections())
        for query in ("продовжити термін завдання", "продлить срок задачи"):
            records = schrift.search_help(sections, query)[1]
            self.assertTrue(any(record["where"].startswith("records/tasks/") for record in records), query)

    def test_best_help_sections_are_whole_and_the_rest_are_cut(self):
        body = "\n\n".join("Абзац %d про нагадування і ще трохи слів для довжини цього тексту." % i for i in range(40))
        sections = [{"kind": "help", "where": "u%d" % i, "title": "Стаття", "heading": "Розділ", "body": body, "articles": {"a"}} for i in range(4)]
        output = io.StringIO()
        with mock.patch.object(schrift, "_load_sections", return_value=sections), contextlib.redirect_stdout(output):
            schrift.cmd_help_search(types.SimpleNamespace(words=["нагадування"]))
        shown = output.getvalue().split("\n[...] is a cut:")[0].split("\n[H")[1:]
        self.assertEqual(4, len(shown))
        self.assertEqual(schrift.HELP_WHOLE, sum(body in text for text in shown))
        for text in shown[schrift.HELP_WHOLE:]:
            self.assertIn("[...]", text)
            self.assertLess(len(text), 1200)

    def test_without_the_help_center_the_records_are_searched_and_the_warning_says_so(self):
        for index, full, status in (("", "", 500), ("<html>", "<html>", 200)):
            self.serve(index, full, status)
            code, out, err = self.run_cli("help-search", "facsimile")
            self.assertEqual(code, 0, err)
            self.assertIn("WARNING: the help center was not searched", err)
            self.assertIn("HELP CENTER: nothing found", out)
            self.assertIn("[R1]", out)

    def test_words_are_required(self):
        self.assertError(self.run_cli("help-search", "a", "--"), "USAGE", 2)


class ReleaseVersionTests(unittest.TestCase):
    def test_every_published_version_is_the_script_version(self):
        def read(*parts):
            with open(os.path.join(ROOT, *parts), encoding="utf-8") as handle:
                return handle.read()

        marketplace = json.loads(read(".claude-plugin", "marketplace.json"))
        self.assertEqual(marketplace["metadata"]["version"], schrift.VERSION)
        self.assertEqual([plugin["version"] for plugin in marketplace["plugins"]], [schrift.VERSION])
        self.assertIn('\n  version: "' + schrift.VERSION + '"\n', read("skills", "schrift-api", "SKILL.md"))
        self.assertIn("# Changelog\n\n## " + schrift.VERSION + " - ", read("CHANGELOG.md"))


if __name__ == "__main__":
    unittest.main()
