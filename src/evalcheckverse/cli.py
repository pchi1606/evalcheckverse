"""Command line listing for the member registry."""

import argparse
import json

from .registry import cite, members, versions


def main(argv=None):
    """List members, optionally filtered by status, as text or JSON."""
    parser = argparse.ArgumentParser(prog="evalcheckverse")
    parser.add_argument("--status")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--versions", action="store_true")
    parser.add_argument("--cite", nargs="?", const="")
    args = parser.parse_args(argv)
    if args.versions:
        print(json.dumps(versions(), indent=2))
        return 0
    if args.cite is not None:
        print(cite(args.cite or None))
        return 0
    selected = members(args.status)
    if args.json:
        print(json.dumps([member.__dict__ for member in selected], indent=2))
    else:
        for member in selected:
            print(f"{member.name:16} {member.status:16} {member.question}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
