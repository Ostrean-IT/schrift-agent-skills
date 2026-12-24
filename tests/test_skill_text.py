import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL = os.path.join(ROOT, "skills", "schrift-api")

# The External API grows every week, so the skill never states that an operation is missing or read-only:
# it tells the assistant to search the OpenAPI file (SKILL.md, "Questions about how to do something", step 7).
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
]
PATTERN = re.compile("|".join("(?:" + item + ")" for item in ABSENCE_CLAIMS), re.IGNORECASE)
QUOTED = re.compile(r'`[^`]*`|"[^"\n]*"')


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
        self.assertTrue(PATTERN.search("the published API documentation does not describe the header yet"))
        self.assertFalse(PATTERN.search(QUOTED.sub(" ", 'never say "it cannot be done through the API"')))
        self.assertFalse(PATTERN.search("- **API:** not listed here - search the OpenAPI file."))
        self.assertFalse(PATTERN.search("A key can be issued read-only: every write through it is refused."))


if __name__ == "__main__":
    unittest.main()
