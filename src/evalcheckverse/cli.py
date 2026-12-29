"""Command line listing for the member registry."""

import argparse
import json
from dataclasses import asdict

from .registry import MEMBERS, STATUSES, cite, members, versions


def main(argv=None):
    """List members, optionally filtered by status, as text or JSON."""
    parser = argparse.ArgumentParser(prog="evalcheckverse")
    parser.add_argument("--status", choices=sorted(STATUSES),
                        help="member status filter; released is the only status today")
    parser.add_argument("--json", action="store_true")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--versions", action="store_true")
    group.add_argument("--cite", nargs="?", const="", metavar="NAME",
                       choices=[""] + [m.name for m in MEMBERS],
                       help="member name; omit NAME for all members")
    args = parser.parse_args(argv)
    if (args.versions or args.cite is not None) and (
            args.status is not None or args.json):
        parser.error("--status/--json only apply to the member listing")
    if args.versions:
        print(json.dumps(versions(), indent=2))
        return 0
    if args.cite is not None:
        print(cite(args.cite or None))
        return 0
    selected = members(args.status)
    if args.json:
        print(json.dumps([asdict(member) for member in selected], indent=2))
    else:
        for member in selected:
            print(f"{member.name:16} {member.status:16} {member.question}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
