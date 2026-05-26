"""IT cooling load calculator."""
from __future__ import annotations

from dataclasses import dataclass, asdict

# 1 kW of electrical power dissipates as ~3412.142 BTU/hr
KW_TO_BTU_PER_HR = 3412.142
# 1 ton of refrigeration = 12000 BTU/hr
BTU_PER_TR = 12000.0


@dataclass
class CoolingLoad:
    it_load_kw: float
    additional_load_kw: float
    total_heat_kw: float
    btu_per_hour: float
    tons_of_refrigeration: float
    recommended_redundant_tr: float  # N+1 sizing suggestion

    def to_dict(self) -> dict:
        return asdict(self)


def cooling_btu(it_kw: float, extra_kw: float = 0.0, redundancy: float = 1.25) -> CoolingLoad:
    """Compute required cooling capacity for an IT load.

    Assumes electrical → heat is roughly 1:1 for IT equipment (no significant
    work output). Lighting, people, envelope gains are folded into `extra_kw`.

    Args:
        it_kw: IT load in kW.
        extra_kw: Non-IT heat sources (lighting, envelope, etc.) in kW.
        redundancy: Sizing factor for N+1/N+2. 1.25 ≈ 25% headroom.
    """
    if it_kw <= 0:
        raise ValueError("it_kw must be > 0")
    if extra_kw < 0 or redundancy < 1:
        raise ValueError("extra_kw must be ≥ 0 and redundancy ≥ 1")

    total_kw = it_kw + extra_kw
    btu = total_kw * KW_TO_BTU_PER_HR
    tr = btu / BTU_PER_TR
    recommended_tr = tr * redundancy

    return CoolingLoad(
        it_load_kw=it_kw,
        additional_load_kw=extra_kw,
        total_heat_kw=round(total_kw, 2),
        btu_per_hour=round(btu, 0),
        tons_of_refrigeration=round(tr, 2),
        recommended_redundant_tr=round(recommended_tr, 2),
    )
