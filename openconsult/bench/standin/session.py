"""The stand-in's way into the app (the details of run 11b; the plan review's
points 7a and 7b): one sign-in with the doctor's password, typed once with
the letters hidden and sent to 127.0.0.1 alone; the pages read with ?quiet,
which is not use; the live page's sound socket read as a reader that sends
a beat and nothing else. Nothing here writes a line in the app's audit log
but the login's own; the tool never logs out, which would write another.
No proxy is ever used, whatever the environment says."""

from __future__ import annotations

import getpass
import http.cookiejar
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from typing import Callable
from urllib.parse import urlsplit

from openconsult.bench.standin import words

LOOPBACK = "127.0.0.1"
BEAT = json.dumps({"type": "beat"})       # a type the socket ignores: the reader's only message
BEAT_S = 0.25
PATIENT = re.compile(r'href="/patients/(\d+)"')
CONSULTATION = re.compile(r'data-consultation="(\d+)"')
LOOK_AHEAD = 4                            # the consultation numbers after the newest that are asked each second


class Refused(Exception):
    pass


def check_address(app: str) -> str:
    """The app's address, http on 127.0.0.1 alone: the password goes nowhere else."""
    parts = urlsplit(app)
    if parts.scheme != "http" or parts.hostname != LOOPBACK or not parts.port:
        raise Refused(f"the app is given as http://{LOOPBACK}:PORT, not {app!r}")
    return f"http://{LOOPBACK}:{parts.port}"


def read_password(address: str, stdin=None, ask: Callable = getpass.getpass, say: Callable = print) -> str:
    """One try: from the terminal with the letters hidden; with no terminal, one line of the input, said so."""
    stdin = stdin or sys.stdin
    if stdin.isatty():
        return ask(words.PASSWORD_ASK.format(address=address))
    say(words.PASSWORD_NO_TERMINAL)
    return stdin.readline().rstrip("\r\n")


class App:
    """The cookie in memory, the Origin of the app's own address, and no proxy."""

    def __init__(self, base: str, opener=None):
        self.base = check_address(base)
        self.jar = http.cookiejar.CookieJar()
        self.opener = opener or urllib.request.build_opener(urllib.request.ProxyHandler({}),
                                                            urllib.request.HTTPCookieProcessor(self.jar))

    def sign_in(self, password: str) -> bool:
        body = urllib.parse.urlencode({"password": password}).encode()
        request = urllib.request.Request(f"{self.base}/login", data=body, method="POST",
                                         headers={"Origin": self.base, "Content-Type": "application/x-www-form-urlencoded"})
        try:
            with self.opener.open(request, timeout=30) as answer:
                landed = answer.geturl()
        except urllib.error.HTTPError:
            return False
        return not urlsplit(landed).path.startswith("/login")

    def read(self, path: str) -> str:
        sep = "&" if "?" in path else "?"
        with self.opener.open(urllib.request.Request(f"{self.base}{path}{sep}quiet=1"), timeout=30) as answer:
            return answer.read().decode("utf-8", "replace")

    def newest(self) -> int:
        """The newest consultation number on the patients' pages, read and never kept: 0 when there is none."""
        found = 0
        for patient in sorted(set(PATIENT.findall(self.read("/")))):
            numbers = [int(n) for n in CONSULTATION.findall(self.read(f"/patients/{patient}"))]
            found = max([found, *numbers])
        return found

    def cookie(self) -> str:
        return "; ".join(f"{c.name}={c.value}" for c in self.jar)

    def socket(self, n: int, connect=None):
        """The sound socket of consultation n, or None when the app closes it (n not running)."""
        from websockets.exceptions import ConnectionClosed, InvalidStatus
        from websockets.sync.client import connect as ws_connect
        connect = connect or ws_connect
        address = self.base.replace("http://", "ws://") + f"/consultations/{n}/sound"
        try:
            sock = connect(address, origin=self.base, additional_headers={"Cookie": self.cookie()}, proxy=None,
                           open_timeout=5)
            first = json.loads(sock.recv(timeout=5))
        except (ConnectionClosed, InvalidStatus, OSError, TimeoutError, ValueError):
            return None
        if not isinstance(first, dict) or first.get("type") != "state":
            sock.close()
            return None
        return sock, first["state"]
