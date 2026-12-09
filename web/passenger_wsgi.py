"""Punto de entrada WSGI para cPanel / Phusion Passenger (blandskron.cl)."""

import sys
from pathlib import Path

BASE_DIR = str(Path(__file__).resolve().parent)
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from config.wsgi import application  # noqa: E402

__all__ = ["application"]
