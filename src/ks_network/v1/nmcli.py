"""Read-only helpers for querying NetworkManager through nmcli."""

from __future__ import annotations

import shutil
import subprocess
from dataclasses import dataclass


class NmcliError(RuntimeError):
    """Raised when nmcli is missing or returns an error."""


@dataclass(frozen=True)
class Connection:
    name: str
    type: str
    device: str
    autoconnect: str
    priority: str
    active: bool = False
    ip_address: str = "--"


def _run_nmcli(*args: str) -> str:
    if shutil.which("nmcli") is None:
        raise NmcliError("nmcli was not found. Install/enable NetworkManager first.")
    result = subprocess.run(
        ["nmcli", "--terse", "--escape", "no", *args],
        check=False,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        message = result.stderr.strip() or "nmcli command failed"
        raise NmcliError(message)
    return result.stdout.strip()


def _active_connection_names() -> set[str]:
    output = _run_nmcli("--fields", "NAME", "connection", "show", "--active")
    return {line for line in output.splitlines() if line}


def _device_ip(device: str) -> str:
    if not device or device == "--":
        return "--"
    try:
        output = _run_nmcli("--fields", "IP4.ADDRESS", "device", "show", device)
    except NmcliError:
        return "--"
    addresses = [line.strip() for line in output.splitlines() if line.strip()]
    return ", ".join(addresses) if addresses else "--"


def list_connections(connection_type: str | None = None) -> list[Connection]:
    """Return saved NetworkManager connection profiles.

    nmcli's terse output is colon-delimited. `--escape no` keeps parsing
    straightforward; profile names containing literal colons are not supported
    in this initial version.
    """
    fields = "NAME,TYPE,DEVICE,AUTOCONNECT,AUTOCONNECT-PRIORITY"
    output = _run_nmcli("--fields", fields, "connection", "show")
    active_names = _active_connection_names()

    connections: list[Connection] = []
    for line in output.splitlines():
        parts = line.split(":")
        if len(parts) < 5:
            continue
        name, kind, device, autoconnect, priority = parts[:5]
        kind_normalized = kind.lower()
        type_aliases = {
            "ethernet": {"ethernet", "802-3-ethernet"},
            "wifi": {"wifi", "wireless", "802-11-wireless"},
            "wireless": {"wifi", "wireless", "802-11-wireless"},
            "vpn": {"vpn"},
            "bridge": {"bridge"},
        }
        if connection_type:
            accepted = type_aliases.get(connection_type.lower(), {connection_type.lower()})
            if kind_normalized not in accepted:
                continue
        active = name in active_names
        connections.append(
            Connection(
                name=name or "--",
                type=kind or "--",
                device=device or "--",
                autoconnect=autoconnect or "--",
                priority=priority or "0",
                active=active,
                ip_address=_device_ip(device) if active else "--",
            )
        )
    return connections
