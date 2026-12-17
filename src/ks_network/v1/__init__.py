"""v1 implementation of ks-network."""

from .cli import main
from .nmcli import NmcliError, list_connections

__all__ = ["NmcliError", "list_connections", "main"]
