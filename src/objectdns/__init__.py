"""ObjectDNS: persistent resource identity, verifiable continuity."""

from .core import Client, Registry, Retired, serve

__version__ = "0.1.0"
__all__ = ["Client", "Registry", "Retired", "serve"]
