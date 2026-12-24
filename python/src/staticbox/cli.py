import argparse
import json
import sys

from . import Box, StaticBoxError, __version__


def main(argv=None):
    parser = argparse.ArgumentParser(prog="staticbox", description="A real Chrome for your scripts and agents.")
    parser.add_argument("--version", action="version", version=__version__)
    commands = parser.add_subparsers(dest="command", required=True)
    check = commands.add_parser("check", help="open a page and list what is broken on it (exit code 1 when something is)")
    check.add_argument("url")
    check.add_argument("--json", action="store_true", help="print the whole report")
    check.add_argument("--screenshot", metavar="FILE", help="also save a JPEG of the page")
    read = commands.add_parser("read", help="print the text of a page")
    read.add_argument("url")
    commands.add_parser("cdp-url", help="print a CDP address for one connection within a minute")
    args = parser.parse_args(argv)
    # Captured output on Windows is not UTF-8. A sign it does not know is written as its code, like \u2713, and must not stop the command.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")
    box = Box()
    try:
        if args.command == "read":
            print(box.read(args.url))
        elif args.command == "cdp-url":
            print(box.cdp_url())
        else:
            return _check(box, args)
    except StaticBoxError as error:
        print(error, file=sys.stderr)
        return 2
    return 0


def _check(box, args):
    report = box.check(args.url)
    if args.screenshot:
        box.screenshot(args.screenshot)
    problems = [line for line in report.get("problems") or [] if not line.startswith("none found")]
    broken = bool(problems) or (report.get("status") or 0) >= 400
    if args.json:
        print(json.dumps({key: value for key, value in report.items() if key != "look_for"}, indent=2))
        return int(broken)
    print(f"{report.get('status')} {report.get('title')} {report.get('url')}")
    for line in problems:
        print("- " + line)
    for name in ("console_errors", "bad_requests", "broken_images"):
        for item in report.get(name) or []:
            print("  " + (item if isinstance(item, str) else json.dumps(item)))
    if not broken:
        print("Nothing broken found.")
    return int(broken)
