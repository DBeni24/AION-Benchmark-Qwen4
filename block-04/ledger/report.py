"""Havi bruttó költségösszesítés a ledger csomagban.

A ``summarize`` a megadott hónap (``YYYY-MM``) és a ``success``/``failed``
státuszú sorok nettó összegét szolgáltatónként összegzi, majd a bruttó
összeget (``net * (1 + vat)``) két tizedesre kerekíti ``Decimal``
``ROUND_HALF_UP`` kerekítéssel.

Szabályok (a TASK.md szerint):
  * csak az adott ``YYYY-MM`` hónap számít,
  * csak ``success`` és ``failed`` státusz számít (a sikertelen kérés is
    kerülhet pénzbe); a ``cancelled`` (és minden egyéb státusz) nem számít,
  * azonos ``id`` esetén az első előfordulás számít (a továbbiak figyelmen
    kívül maradnak),
  * a ``net_huf`` nem negatív és decimális számmá alakítható,
  * hibás adat, dátum, hiányzó kulcs vagy negatív összeg esetén ``ValueError``,
  * üres lista -> üres szótár,
  * a ``vat`` nem negatív.
"""

from datetime import date
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
import re

__all__ = ["summarize"]

_REQUIRED_KEYS = ("id", "timestamp", "provider", "net_huf", "status")
_COUNTED_STATUSES = ("success", "failed")
_MONTH_RE = re.compile(r"(\d{4})-(\d{2})")
_DATE_RE = re.compile(r"(\d{4})-(\d{2})-(\d{2})")
_CENT = Decimal("0.01")
_ZERO = Decimal("0")


def _to_decimal(value, field):
    """Decimális számmá alakít; hibás adat esetén ``ValueError``-t dob."""
    if isinstance(value, Decimal):
        result = value
    else:
        try:
            result = Decimal(str(value))
        except (InvalidOperation, ValueError, TypeError, ArithmeticError):
            raise ValueError(f"invalid {field}: {value!r}")
    if not result.is_finite():
        raise ValueError(f"invalid {field}: {value!r}")
    return result


def _parse_month(month):
    """Értelmezi a ``YYYY-MM`` hónapot; hibás formátum esetén ``ValueError``."""
    if not isinstance(month, str):
        raise ValueError(f"invalid month: {month!r}")
    match = _MONTH_RE.fullmatch(month)
    if not match:
        raise ValueError(f"invalid month: {month!r}")
    year, mon = int(match.group(1)), int(match.group(2))
    if not 1 <= mon <= 12:
        raise ValueError(f"invalid month: {month!r}")
    return year, mon


def _parse_date(value):
    """Értelmezi az ``YYYY-MM-DD`` ISO dátumot; hibás dátum esetén ``ValueError``."""
    if not isinstance(value, str):
        raise ValueError(f"invalid timestamp: {value!r}")
    match = _DATE_RE.fullmatch(value)
    if not match:
        raise ValueError(f"invalid timestamp: {value!r}")
    try:
        return date(int(match.group(1)), int(match.group(2)), int(match.group(3)))
    except ValueError:
        raise ValueError(f"invalid timestamp: {value!r}")


def summarize(rows, month, vat=0.27):
    """Szolgáltatónkénti bruttó költségösszeg az adott hónapra.

    Visszatérési érték: ``dict`` ``provider -> Decimal`` (két tizedes,
    ``ROUND_HALF_UP``). Üres bemenetre üres szótár.
    """
    vat_rate = _to_decimal(vat, "vat")
    if vat_rate < 0:
        raise ValueError(f"negative vat: {vat!r}")
    year, mon = _parse_month(month)

    multiplier = Decimal(1) + vat_rate
    totals = {}
    seen = set()

    for row in rows:
        if not isinstance(row, dict):
            raise ValueError(f"invalid row: {row!r}")
        if "id" not in row:
            raise ValueError("missing key: id")
        row_id = row["id"]
        # Azonos id: csak az első előfordulás számít, a többi figyelmen kívül.
        if row_id in seen:
            continue
        seen.add(row_id)

        for key in _REQUIRED_KEYS:
            if key not in row:
                raise ValueError(f"missing key: {key}")

        day = _parse_date(row["timestamp"])
        net = _to_decimal(row["net_huf"], "net_huf")
        if net < 0:
            raise ValueError(f"negative net_huf: {row['net_huf']!r}")

        if day.year != year or day.month != mon:
            continue
        if row["status"] not in _COUNTED_STATUSES:
            continue

        provider = row["provider"]
        totals[provider] = totals.get(provider, _ZERO) + net

    return {
        provider: (net_sum * multiplier).quantize(_CENT, rounding=ROUND_HALF_UP)
        for provider, net_sum in totals.items()
    }
