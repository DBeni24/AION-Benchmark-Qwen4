"""CSV export a ledger összesítéshez.

A ``to_csv`` a ``summarize`` által előállított ``provider -> bruttó Ft``
szótárat CSV szöveggé alakítja:
  * fejléc: ``provider,gross_huf``,
  * szolgáltatónév szerint rendezve,
  * két tizedesjeggyel,
  * a CSV szabványos idézőjelezésével (``csv`` modul, ``QUOTE_MINIMAL``),
  * LF (``\\n``) sorvéggel.
"""

import csv
import io
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

__all__ = ["to_csv"]

_CENT = Decimal("0.01")
_HEADER = ("provider", "gross_huf")


def _format_amount(value):
    """Két tizedesre kerekített, fixpontos szöveg (``ROUND_HALF_UP``)."""
    if isinstance(value, Decimal):
        amount = value
    else:
        try:
            amount = Decimal(str(value))
        except (InvalidOperation, ValueError, TypeError, ArithmeticError):
            raise ValueError(f"invalid gross_huf: {value!r}")
    if not amount.is_finite():
        raise ValueError(f"invalid gross_huf: {value!r}")
    amount = amount.quantize(_CENT, rounding=ROUND_HALF_UP)
    return format(amount, "f")


def to_csv(summary):
    """A ``provider -> bruttó Ft`` szótár CSV szöveggé alakítása."""
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerow(_HEADER)
    for provider in sorted(summary):
        writer.writerow([provider, _format_amount(summary[provider])])
    return buffer.getvalue()
