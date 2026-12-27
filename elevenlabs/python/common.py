"""Shared by the scripts: settings and requests."""

import os
import re
import sys
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv(Path(__file__).parent.parent / ".env")


def setting(name):
    value = os.getenv(name, "")
    if not value or value.startswith("YOUR_"):
        sys.exit(f"Set {name} in .env.")
    return value


def phone_number(value, name):
    if not re.fullmatch(r"\+[1-9]\d{6,14}", value):
        sys.exit(f"{name} should be a full number with + and country code.")
    return value


def sip_domain():
    value = setting("VOBIZ_SIP_DOMAIN")
    if not re.fullmatch(r"[A-Za-z0-9-]+\.sip\.vobiz\.ai", value):
        sys.exit("VOBIZ_SIP_DOMAIN should look like abc123.sip.vobiz.ai.")
    return value


def number_to_call():
    if len(sys.argv) != 2:
        sys.exit("Usage: python call.py +91YYYYYYYYYY")
    return phone_number(sys.argv[1], "The number to call")


def post(url, headers, body):
    try:
        response = requests.post(url, headers=headers, json=body, timeout=120)
    except requests.RequestException as error:
        sys.exit(f"No answer from {url} ({type(error).__name__}). Check your dashboard before you try again.")
    if not response.ok:
        sys.exit(f"{url} returned {response.status_code}: {response.text[:500]}")
    return response.json()
