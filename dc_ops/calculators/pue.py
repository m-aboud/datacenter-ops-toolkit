"""Power Usage Effectiveness (PUE) calculator."""
from __future__ import annotations

from dataclasses import dataclass, asdict


@dataclass
class PUE:
    total_facility_kw: float
    it_load_kw: float
    overhead_kw: float
    pue: float
    rating: str
    dcie_percent: float  # Data Center infrastructure Efficiency = 1/PUE

    def to_dict(self) -> dict:
        return asdict(self)


def pue(total_kw: float, it_kw: float) -> PUE:
    """Compute PUE = total facility energy / IT energy.

    Industry guide (Uptime / The Green Grid):
      - < 1.2 : world-class
      - 1.2 – 1.5 : efficient
      - 1.5 – 2.0 : average
      - > 2.0 : poor
    """
    if total_kw <= 0 or it_kw <= 0:
        raise ValueError("total_kw and it_kw must be > 0")
    if it_kw > total_kw:
        raise ValueError("it_kw cannot exceed total_kw")

    p = total_kw / it_kw

    if p < 1.2:
        rating = "world-class"
    elif p < 1.5:
        rating = "efficient"
    elif p < 2.0:
        rating = "average"
    else:
        rating = "poor"

    return PUE(
        total_facility_kw=total_kw,
        it_load_kw=it_kw,
        overhead_kw=round(total_kw - it_kw, 2),
        pue=round(p, 3),
        rating=rating,
        dcie_percent=round((1 / p) * 100, 1),
    )
