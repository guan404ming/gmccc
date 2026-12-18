"""CLI entry point."""

import argparse
import sys
from pathlib import Path

from gmccc.runner import get_config, init, resolve_config_path, run_job, setup, uninstall


def cmd_info(config_path: Path | None):
    """Show the config path and jobs."""
    config_file = resolve_config_path(config_path)
    print(f"Config: {config_file}")

    config = get_config(config_path)
    print(f"\nJobs ({len(config.jobs)}):")
    for j in config.jobs:
        status = "enabled" if j.enabled else "disabled"
        print(f"  - {j.name} /{j.skill} ({status})")


def main():
    parser = argparse.ArgumentParser(description="gmccc - Claude workflow automation")
    aliases = {"i": "install", "u": "uninstall", "r": "run", "c": "config", "t": "test"}
    parser.add_argument(
        "command",
        nargs="?",
        choices=["install", "uninstall", "run", "config", "info", "test"],
        help="Commands (i = install, u = uninstall, r = run, c = config, t = test)",
    )
    parser.add_argument("name", nargs="?", help="Argument for run/config commands")

    # Resolve aliases before parsing
    raw = sys.argv[1:]
    if raw and raw[0] in aliases:
        raw[0] = aliases[raw[0]]
    args = parser.parse_args(raw)

    config_path = Path(args.name) if args.name and args.command == "config" else None

    if args.command == "config":
        init(config_path)
        return

    if args.command == "uninstall":
        uninstall()
        return

    if args.command == "info":
        cmd_info(config_path)
        return

    if args.command == "install":
        setup(config_path)
        return

    dry_run = args.command == "test"
    config = get_config(config_path)
    config_dir = resolve_config_path(config_path).parent
    logs_dir = config_dir / "logs"
    jobs = config.jobs

    if args.command == "run":
        if not args.name:
            print("Usage: gmccc run <name>")
            sys.exit(1)
        jobs = [j for j in jobs if j.name == args.name]
        if not jobs:
            print(f"Job '{args.name}' not found.")
            sys.exit(1)

    for job in jobs:
        run_job(job, email=config.email, logs_dir=logs_dir, dry_run=dry_run)
