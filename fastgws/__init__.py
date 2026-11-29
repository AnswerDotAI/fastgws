"""Modules:

- `fastgws.addons`: Google Workspace Add-ons deployment and test-installation lifecycle.
- `fastgws.admin`: Workspace user and license administration through Google APIs.
- `fastgws.auth`: OAuth, service account, and bearer-token credential helpers for fastgws.
- `fastgws.billing`: Google Cloud billing, BigQuery query, and Cloud Monitoring helpers.
- `fastgws.skill`: Use fastgws to read and work with Google Workspace and Google APIs from Python, including Workspace user administration. Use it when the task needs access to Gmail, Calendar, Drive, Docs, Sheets, Places, or another Google API published through Google's discovery documents."""

from .auth import *
from .core import *
from .admin import *
from .addons import *
from .billing import *

__version__ = "0.2.14"

def __getattr__(name):
    service = name.lower()
    if service in services():
        cls = type(name, (GWSApi,), {'service': service})
        globals()[name] = cls
        return cls
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
