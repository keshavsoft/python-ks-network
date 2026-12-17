"""Public CLI entry point — delegates to the latest version (v1)."""

from .v1.cli import _print_table, main

__all__ = ["_print_table", "main"]
