"""CLI entry point."""

import argparse
import sys

from gmccc.runner import setup, uninstall


def main():
    parser = argparse.ArgumentParser(
        description="gmccc - skill hub for Claude Code and Codex"
    )
    aliases = {"i": "install", "u": "uninstall"}
    parser.add_argument(
        "command",
        choices=["install", "uninstall"],
        help="Commands (i = install, u = uninstall)",
    )

    # Resolve aliases before parsing
    raw = sys.argv[1:]
    if raw and raw[0] in aliases:
        raw[0] = aliases[raw[0]]
    args = parser.parse_args(raw)

    {"install": setup, "uninstall": uninstall}[args.command]()
