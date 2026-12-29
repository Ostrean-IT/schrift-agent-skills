"""Rewrite tests/api_operations.txt from the published API documentation. Run it before a release."""
import datetime
import json
import os
import urllib.request

SERVICES = ("docum", "filestorage", "webhooks")
URL = "https://api-docs.ostrean.com/%s/openapi.external.json"
TARGET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "api_operations.txt")


def main():
    names = set()
    for service in SERVICES:
        request = urllib.request.Request(URL % service, headers={"User-Agent": "schrift-agent-skill-tests"})
        with urllib.request.urlopen(request, timeout=60) as answer:
            paths = json.load(answer)["paths"]
        names.update(
            operation["operationId"]
            for methods in paths.values()
            for operation in methods.values()
            if isinstance(operation, dict) and operation.get("operationId")
        )
    with open(TARGET, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(
            "# operationId of every operation in the published API documentation (docum, file storage, webhooks), %s.\n"
            "# Refresh: python tests/update_api_operations.py\n" % datetime.date.today().isoformat()
        )
        handle.write("\n".join(sorted(names)) + "\n")
    print("%d operations" % len(names))


if __name__ == "__main__":
    main()
