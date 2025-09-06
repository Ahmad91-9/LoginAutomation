"""
Simple API client for RBPK desktop app.
All Firestore access is performed by the backend; this client issues HTTP requests.
"""

import os
import json
from typing import Any, Dict, Optional

import requests


API_BASE = os.environ.get("RBPK_API_BASE", "http://localhost:8000")
API_TOKEN = os.environ.get("RBPK_API_TOKEN", "dev-token")
TIMEOUT_SECS = 20


class ApiError(Exception):
    pass


def _headers() -> Dict[str, str]:
    return {
        "Authorization": f"Bearer {API_TOKEN}",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }


def login(username: str, password: str) -> Dict[str, Any]:
    """Authenticate user and return user_data (without sensitive fields)."""
    url = f"{API_BASE}/auth/login"
    payload = {"username": username, "password": password}
    resp = requests.post(url, headers=_headers(), data=json.dumps(payload), timeout=TIMEOUT_SECS)
    if resp.status_code != 200:
        raise ApiError(f"Login failed: {resp.status_code} {resp.text}")
    return resp.json()


def get_user(username: str) -> Dict[str, Any]:
    url = f"{API_BASE}/users/{username}"
    resp = requests.get(url, headers=_headers(), timeout=TIMEOUT_SECS)
    if resp.status_code != 200:
        raise ApiError(f"Get user failed: {resp.status_code} {resp.text}")
    return resp.json()


def register_user(data: Dict[str, Any]) -> Dict[str, Any]:
    """Register a new user. The backend performs validation and referral logic."""
    url = f"{API_BASE}/auth/register"
    resp = requests.post(url, headers=_headers(), data=json.dumps(data), timeout=TIMEOUT_SECS)
    if resp.status_code != 200:
        raise ApiError(f"Registration failed: {resp.status_code} {resp.text}")
    return resp.json()


def get_referrals_summary(username: str) -> Dict[str, Any]:
    url = f"{API_BASE}/referrals/summary/{username}"
    resp = requests.get(url, headers=_headers(), timeout=TIMEOUT_SECS)
    if resp.status_code != 200:
        raise ApiError(f"Referrals fetch failed: {resp.status_code} {resp.text}")
    return resp.json()


