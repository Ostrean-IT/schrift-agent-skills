import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "skills", "schrift-api")

# The External API grows every week, so the skill never states that an operation is missing or read-only:
# it tells the assistant to search the OpenAPI file.
ABSENCE_CLAIMS = [
    r"\bno (external )?api routes?\b",
    r"\bno (write |read )?routes?\b",
    r"\bnot (yet )?in the (public )?api( documentation)?\b",
    r"\bnot (open|available|exposed|published) (to|in|through|via) the (external )?api\b",
    r"\b(cannot|can't|can not|could not) be [a-z ,-]{0,40}\b(through|via|with|in) the (external )?api\b",
    r"\b(the|external) api (cannot|can't|does not|doesn't|has no|only reads|is read[- ]only)\b",
    r"\b(api|route)s? (is|are) read[- ]only\b",
    r"\bread[- ]only (through|via|in) the (external )?api\b",
    r"\bonly in the web app\b",
    r"\b(web app|web) only\b(?! for)",
    r"\bhas no [a-z-]+ filters?\b",
    r"\bno (api )?(operations?|endpoints?|methods?) (removes?|reads?|writes?|changes?|deletes?|sets?|exists?)\b",
    r"\bdocumentation does not (describe|list|cover)\b",
    r"\bthere (is|are|was|were) no\s+([a-z'-]+\s+){0,4}(endpoints?|routes?|operations?|methods?)\b",
    r"\b(has|have|with|offers?) no\s+([a-z'-]+\s+){0,3}(endpoints?|routes?|operations?|methods?)\b",
]
PATTERN = re.compile("|".join("(?:" + item + ")" for item in ABSENCE_CLAIMS), re.IGNORECASE)
QUOTED = re.compile(r'`[^`]*`|"[^"\n]*"')

# A name such as `UpdateTask` is a promise that the operation exists: it must be in the published documentation.
OPERATIONS_FILE = os.path.join(ROOT, "tests", "api_operations.txt")
OPERATION_NAME = re.compile(
    r"`((?:Get|List|Create|Update|Delete|Copy|Count|Send|Add|Close|Open|Change|Restore|Affix|Reject|Import|Plan|Process"
    r"|Launch|Stop|Search|Mark|Download|Upload|Register|Withdraw|Cancel|Archive|Return|Move|Merge|Set|Reserve)"
    r"[A-Z][A-Za-z]*)`"
)
# Request fields, enum values and rights that look like operation names.
NOT_OPERATIONS = set(
    """
    AddAgents AddContacts AddFiles AddLinkPropertyIds AddNote AddRoles AffixAgreement AffixApproval AffixSigning
    AffixVisaing CloseByAffixAgreement CloseByAffixApproval CloseByAffixSigning CloseByAffixVisaing
    CloseByCancel CloseByChanging CloseByReceiving CloseByRejecting CloseByWithdrawing CloseEventDate
    CopyFromTemplateId CreateJournals DeleteAssignments DeleteFileId DeleteLinkPropertyIds DeleteRoles PlanItemId PlanItems
    PlanProcessAutoRules PlanProcessing RegisterPositionId RejectAgreement RejectApproval RejectEventDate SendType
    RejectSigning RejectVisaing SearchMatch SendMessage WithdrawOnExpire WithdrawSigning
    """.split()
)


def released_text_files():
    yield os.path.join(ROOT, "README.md")
    for folder, _, names in os.walk(SKILL):
        for name in sorted(names):
            if name.endswith(".md"):
                yield os.path.join(folder, name)


def absence_claims():
    found = []
    for path in released_text_files():
        with open(path, encoding="utf-8") as handle:
            for number, line in enumerate(handle, 1):
                # Quoted text is what the assistant must not say or what a screen shows, not a claim of the skill.
                match = PATTERN.search(QUOTED.sub(" ", line))
                if match:
                    found.append("%s:%d: %s" % (os.path.relpath(path, ROOT), number, match.group(0)))
    return found


def published_operations():
    with open(OPERATIONS_FILE, encoding="utf-8") as handle:
        return {line.strip() for line in handle if line.strip() and not line.startswith("#")}


def unknown_operations(text, known):
    return [name for name in OPERATION_NAME.findall(text) if name not in known and name not in NOT_OPERATIONS]


class OperationNameTests(unittest.TestCase):
    def test_every_operation_the_skill_names_is_published(self):
        known = published_operations()
        found = []
        for path in released_text_files():
            with open(path, encoding="utf-8") as handle:
                for number, line in enumerate(handle, 1):
                    for name in unknown_operations(line, known):
                        found.append("%s:%d: %s" % (os.path.relpath(path, ROOT), number, name))
        self.assertEqual(
            found, [], "Not in tests/api_operations.txt (a field name goes to NOT_OPERATIONS):\n" + "\n".join(found)
        )

    def test_the_check_finds_an_invented_operation(self):
        known = published_operations()
        self.assertIn("UpdateTask", known)
        self.assertEqual(unknown_operations("use `RenameTask` or `UpdateTaskName`", known), ["UpdateTaskName"])
        self.assertEqual(NOT_OPERATIONS & known, set())


class LinkTests(unittest.TestCase):
    def test_every_link_to_a_file_leads_to_a_file(self):
        found = []
        for path in released_text_files():
            with open(path, encoding="utf-8") as handle:
                for target in re.findall(r"\]\(([^)#\s]+)", handle.read()):
                    if not re.match(r"[a-z]+:", target) and not os.path.exists(os.path.join(os.path.dirname(path), target)):
                        found.append("%s: %s" % (os.path.relpath(path, ROOT), target))
        self.assertEqual(found, [])

    def test_the_index_names_every_record_and_nothing_else(self):
        with open(os.path.join(SKILL, "SKILL.md"), encoding="utf-8") as handle:
            index = handle.read().split("<!-- index:start -->")[1].split("<!-- index:end -->")[0]
        listed, area = [], ""
        for line in index.splitlines():
            area = (re.search(r"`(records/[a-z]+)/`", line) or [None, area])[1]
            name = re.match(r"- `([a-z0-9-]+\.md)`", line)
            if name:
                listed.append(area + "/" + name.group(1))
        records = [os.path.relpath(path, SKILL).replace(os.sep, "/") for path in released_text_files()
                   if path.startswith(os.path.join(SKILL, "records"))]
        self.assertEqual(sorted(listed), sorted(records))


class AbsenceClaimTests(unittest.TestCase):
    def test_the_skill_states_no_missing_or_read_only_api_operation(self):
        found = absence_claims()
        self.assertEqual(found, [], "Replace each with a pointer to the OpenAPI file:\n" + "\n".join(found))

    def test_the_check_finds_a_claim(self):
        self.assertTrue(PATTERN.search("- **API:** no External API route."))
        self.assertTrue(PATTERN.search("roles are read only in the API"))
        self.assertTrue(PATTERN.search("it is done only in the web app."))
        self.assertTrue(PATTERN.search("The flag cannot be set through the API."))
        self.assertTrue(PATTERN.search("No operation removes a language."))
        self.assertTrue(PATTERN.search(QUOTED.sub(" ", 'There is no "edit task" route')))
        self.assertTrue(PATTERN.search("There is no endpoint to rename a task"))
        self.assertTrue(PATTERN.search("There are no report or summary operations"))
        self.assertTrue(PATTERN.search("the published API documentation does not describe the header yet"))
        self.assertFalse(PATTERN.search(QUOTED.sub(" ", 'never say "it cannot be done through the API"')))
        self.assertFalse(PATTERN.search("- **API:** not listed here - search the OpenAPI file."))
        self.assertFalse(PATTERN.search("A key can be issued read-only: every write through it is refused."))


if __name__ == "__main__":
    unittest.main()
