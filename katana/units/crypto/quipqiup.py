"""
Substituion cipher solver, by outsourcing to https://quipqiup.com/.

The gist of this code is ripped from 
https://github.com/rallip/substituteBreaker. The unit takes the target, and
if it does not look English text but it is clearly printable characters, it
offers it to quipqiup online. 

This unit inherits from the 
:class:`katana.unit.NotEnglishAndPrintableUnit` class, as we can expect
the data to still be printable characters (letters, numbers and punctuation)
but not readable English. It also inherits from the 
:class:`katana.units.crypto.CryptoUnit` class to ensure it is not a viable
URL or potentially useful file.

.. note::

    This unit **does not recurse**. It simply looks for flags in the output of
    quipqiup's best potential solution. Note that Katana might find flags
    that are not in the specific flag format, but also denoted in a 
    "the flag is:" structure.

"""


import re
import time
from typing import Any, Dict, List

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.ssl_ import create_urllib3_context

from katana.unit import NotEnglishAndPrintableUnit, NotApplicable
from katana.units.crypto import CryptoUnit

URL = "https://quipqiup.com"
REQUEST_TIMEOUT = 10
SOLVE_TIMEOUT = 15


class QuipqiupAdapter(HTTPAdapter):
    """
    Offer OpenSSL's default ciphers instead of Python's shorter list.
    quipqiup.com uses ``DHE-RSA-AES128-SHA``, which Python leaves out, and the
    handshake hangs without it. Certificates are still verified.
    """

    def init_poolmanager(self, *args, **kwargs):
        kwargs["ssl_context"] = create_urllib3_context(ciphers="DEFAULT")
        super(QuipqiupAdapter, self).init_poolmanager(*args, **kwargs)


def solve_substitution(cipher: str) -> List[Dict[str, Any]]:
    """
    Submit a ciphertext to quipqiup and poll until it has finished solving.

    :param cipher: The ciphertext to solve.

    :return: The solutions found, each with a ``plaintext`` and a ``logp`` \
    score. Empty if quipqiup does not finish within ``SOLVE_TIMEOUT`` seconds.
    """

    with requests.Session() as session:
        session.mount(URL, QuipqiupAdapter())

        def post(endpoint: str, data: Dict[str, Any]) -> Dict[str, Any]:
            response = session.post(
                f"{URL}/{endpoint}", json=data, timeout=REQUEST_TIMEOUT
            )
            response.raise_for_status()
            return response.json()

        job = post("solve", {"ciphertext": cipher, "clues": "", "mode": "auto"})
        deadline = time.monotonic() + SOLVE_TIMEOUT

        while time.monotonic() < deadline:
            time.sleep(job["poll_interval"])
            status = post("status", {"id": job["id"]})
            if status.get("last"):
                return status["solutions"]

    return []


class Unit(NotEnglishAndPrintableUnit, CryptoUnit):

    GROUPS = ["crypto", "quipquip", "substitution"]
    """
    These are "tags" for a unit. Considering it is a Crypto unit, "crypto"
    is included, and the name of the unit and some other related topics.
    """

    BLOCKED_GROUPS = ["crypto"]
    """
    These are tags for groups to not recurse into. Recursing into other crypto units
    would be silly.
    """

    PRIORITY = 60
    """
    Priority works with 0 being the highest priority, and 100 being the 
    lowest priority. 50 is the default priorty. This unit has a slightly
    lower priority.
    """

    RECURSE_SELF = False
    """
    This unit **does not recurse**. It simply looks for flags in the output of
    quipqiup's best potential solution.
    """

    def __init__(self, *args, **kwargs):
        super(Unit, self).__init__(*args, **kwargs)

        try:
            self.raw_target = self.target.stream.read().decode("utf-8")
        except UnicodeDecodeError:
            raise NotApplicable("unicode error, unlikely usable cryptogram")

        # quipqiup only substitutes letters, and replies with invalid JSON
        # when there are none
        if not re.search("[A-Za-z]", self.raw_target):
            raise NotApplicable("no letters to substitute")

    def evaluate(self, case: Any) -> None:
        """
        Evaluate the target.

        :param case: A case returned by ``enumerate``. For this unit, the \
        ``enumerate`` function is not used.

        :return: None. This function should not return any data.
        """

        try:
            solutions = solve_substitution(self.raw_target)
        except requests.exceptions.RequestException:
            # quipqiup is unreachable or failing, which says nothing about
            # the target
            return

        found_solution = ""
        best_score = -10
        for sol in solutions:
            if sol["logp"] > best_score:
                found_solution = sol["plaintext"]
                best_score = sol["logp"]

        self.manager.register_data(self, found_solution)
