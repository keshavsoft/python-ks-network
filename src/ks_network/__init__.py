"""ks-network — exposes only the latest version (v1) publicly."""

from .v1 import NmcliError, list_connections, main

__version__ = "0.1.0"
__all__ = ["NmcliError", "list_connections", "main", "__version__"]
