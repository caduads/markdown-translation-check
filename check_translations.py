"""Compare Markdown heading levels and template variables across translations."""

import argparse
from collections import Counter
from pathlib import Path
import re
import sys


FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
HEADING = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]|$)")
VARIABLE = re.compile(r"\{\{\s*([a-zA-Z_][\w.-]*)\s*\}\}")


def read_structure(path):
    headings = []
    variables = Counter()
    opening_fence = ""

    for line in path.read_text(encoding="utf-8-sig").splitlines():
        fence = FENCE.match(line)
        if opening_fence:
            if fence:
                marker, rest = fence.groups()
                if marker.startswith(opening_fence) and not rest.strip():
                    opening_fence = ""
            continue
        if fence:
            marker, rest = fence.groups()
            if marker[0] == "~" or "`" not in rest:
                opening_fence = marker
                continue

        heading = HEADING.match(line)
        if heading:
            headings.append(len(heading.group(1)))
        variables.update(VARIABLE.findall(line))

    return headings, variables


def describe_variables(variables):
    return ", ".join(
        f"{{{{{name}}}}} ×{count}" for name, count in sorted(variables.items())
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path, help="Reference Markdown document")
    parser.add_argument("translations", type=Path, nargs="+", help="Translated Markdown documents")
    args = parser.parse_args()

    try:
        reference_headings, reference_variables = read_structure(args.reference)
    except (OSError, UnicodeError) as error:
        print(f"{args.reference}: {error}", file=sys.stderr)
        return 2

    status = 0
    for path in args.translations:
        try:
            headings, variables = read_structure(path)
        except (OSError, UnicodeError) as error:
            print(f"{path}: {error}", file=sys.stderr)
            status = 2
            continue

        issues = []
        if headings != reference_headings:
            issues.append(f"expected heading levels {reference_headings}, found {headings}")
        missing = reference_variables - variables
        extra = variables - reference_variables
        if missing:
            issues.append(f"missing variables: {describe_variables(missing)}")
        if extra:
            issues.append(f"extra variables: {describe_variables(extra)}")

        if issues:
            print(f"{path}: " + "; ".join(issues))
            status = max(status, 1)
        else:
            print(f"{path}: OK")

    return status


if __name__ == "__main__":
    sys.exit(main())
