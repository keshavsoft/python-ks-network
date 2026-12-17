"""Command-line interface for ks-network."""

from __future__ import annotations

import argparse
import sys

from .nmcli import NmcliError, list_connections


def _print_table(rows: list[dict[str, str]]) -> None:
    columns = [
        ("NAME", "name"),
        ("TYPE", "type"),
        ("DEVICE", "device"),
        ("STATE", "state"),
        ("AUTOCONNECT", "autoconnect"),
        ("PRIORITY", "priority"),
        ("IP ADDRESS", "ip_address"),
    ]
    widths = {
        key: max(len(label), *(len(row[key]) for row in rows)) if rows else len(label)
        for label, key in columns
    }
    print("  ".join(label.ljust(widths[key]) for label, key in columns))
    print("  ".join("-" * widths[key] for _, key in columns))
    for row in rows:
        print("  ".join(row[key].ljust(widths[key]) for _, key in columns))


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="ks-network",
        description="Inspect Linux NetworkManager connections (read-only).",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    connections = subparsers.add_parser(
        "connections", help="List saved NetworkManager connection profiles."
    )
    connections.add_argument(
        "--type",
        choices=("ethernet", "wifi", "wireless", "vpn", "bridge", "all"),
        default="all",
        help="Filter by connection type (default: all).",
    )

    args = parser.parse_args()
    try:
        selected_type = None if args.type == "all" else args.type
        profiles = list_connections(selected_type)
    except NmcliError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    rows = [
        {
            "name": item.name,
            "type": item.type,
            "device": item.device,
            "state": "active" if item.active else "saved",
            "autoconnect": item.autoconnect,
            "priority": item.priority,
            "ip_address": item.ip_address,
        }
        for item in profiles
    ]
    if not rows:
        print("No matching connections found.")
        return 0
    _print_table(rows)
    return 0
