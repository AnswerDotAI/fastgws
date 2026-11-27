"""OAuth, service account, and bearer-token credential helpers for fastgws.

Docs: https://answerdotai.github.io/fastgws/auth.html.md
"""

from fastcore.utils import *
from fastcore.xdg import xdg_config_home
from google.auth.transport.requests import Request
from google.oauth2 import service_account
from pathlib import Path

from gclientid.creds import logout, oauth_creds, refresh_creds, token_has_scopes


__all__ = ['gws_config_dir', 'token_has_scopes', 'oauth_creds', 'refresh_creds', 'logout', 'svc_acct_creds', 'token', 'auth_headers']

def gws_config_dir():
    "Default fastgws config directory."
    p = xdg_config_home()/'fastgws'
    p.mkdir(parents=True, exist_ok=True)
    return p

def svc_acct_creds(sa_path=None, scopes=None, subject=None):
    "Service account creds for the required `scopes`, from config-dir `service_account.json` or `sa_path`, optionally delegated to `subject`."
    if scopes is None: raise ValueError('`scopes` is required')
    sa_path = Path(ifnone(sa_path, gws_config_dir()/'service_account.json'))
    creds = service_account.Credentials.from_service_account_file(str(sa_path), scopes=scopes)
    return creds.with_subject(subject) if subject else creds

def token(creds):
    "Return a fresh bearer token from google-auth credentials."
    if not creds.valid: creds.refresh(Request())
    return creds.token

def auth_headers(creds=None, token_=None):
    "Return Authorization headers from creds or a raw token."
    token_ = token_ or token(creds)
    return {'Authorization': f'Bearer {token_}'}
