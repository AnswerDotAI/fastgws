"""Python client for Google Workspace and Google APIs built from discovery docs

fastgws builds async Python clients for Google APIs from Google's discovery documents. Each service exposes resource groups as attributes, operations as awaitable methods, and responses as lightweight objects. Use it as a foundation library for building domain libraries and pyskills. Agents encountering the package should read `doc(fastgws.guidance)` before calling raw discovery APIs."""

from .auth import *
from .core import *
from .admin import *
from .addons import *
from .billing import *
from .helpers import *


def __getattr__(name):
    service = name.lower()
    if service in services():
        cls = type(name, (GWSApi,), {'service': service})
        globals()[name] = cls
        return cls
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
