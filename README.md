# ks-network

A lightweight Python CLI from KeshavSoft for inspecting NetworkManager connections on Linux (including Raspberry Pi OS).

## First milestone

List saved Ethernet (wired) connection profiles, including inactive profiles:

```bash
uvx ks-network connections --type ethernet
```

List all saved connection profiles:

```bash
uvx ks-network connections
```

The table includes connection name, type, device, active state, autoconnect, and autoconnect priority. IP address is shown when the profile's device is currently active and has an address.

## Requirements

- Linux with NetworkManager
- `nmcli` available on `PATH`
- Python 3.10+ (when running from a local checkout)

This first version is read-only. It does not change connection settings.

## Run from this repository

```bash
uv run ks-network connections --type ethernet
```

Or install locally:

```bash
uv tool install .
ks-network connections --type ethernet
```

## Example output

```text
NAME       TYPE      DEVICE  STATE   AUTOCONNECT  PRIORITY  IP ADDRESS
aditya     ethernet  eth0    active  yes          100       10.10.10.8/8
home       ethernet  --      saved   yes          10        --
```

## Development

```bash
uv sync
uv run python -m ks_network connections --type ethernet
```

## Scope

The initial release only discovers and displays connections. Commands to modify priorities, activate/deactivate profiles, or edit IP configuration should be added only after the discovery output is verified on the target Raspberry Pi.
# python-ks-network
