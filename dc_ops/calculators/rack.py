"""Rack power capacity calculator (single- or three-phase)."""
from __future__ import annotations

import math
from dataclasses import dataclass, asdict
from typing import Literal


@dataclass
class RackCapacity:
    circuit_amps: float
    voltage: float
    phases: int
    power_factor: float
    derating: float
    apparent_power_kva: float
    real_power_kw: float
    derated_real_power_kw: float
    rated_per_circuit_w: int

    def to_dict(self) -> dict:
        return asdict(self)


def rack_capacity(
    circuit_a: float,
    voltage: float = 230.0,
    phases: Literal[1, 3] = 1,
    power_factor: float = 0.95,
    derate: float = 0.8,
) -> RackCapacity:
    """Compute usable rack power capacity per circuit.

    NEC / IEC convention: continuous loads should not exceed 80% of breaker
    rating, hence `derate=0.8` default.

    Args:
        circuit_a: Breaker rating in amps.
        voltage: Line voltage. For three-phase, this is line-to-line.
        phases: 1 (single-phase) or 3 (three-phase).
        power_factor: PF of the load (0-1). 0.95 is typical for modern PSUs.
        derate: Continuous-load derating (0-1). 0.8 = 80% rule.
    """
    if circuit_a <= 0 or voltage <= 0:
        raise ValueError("circuit_a, voltage must be > 0")
    if phases not in (1, 3):
        raise ValueError("phases must be 1 or 3")
    if not (0 < power_factor <= 1):
        raise ValueError("power_factor must be in (0, 1]")
    if not (0 < derate <= 1):
        raise ValueError("derate must be in (0, 1]")

    if phases == 1:
        va = voltage * circuit_a
    else:
        va = math.sqrt(3) * voltage * circuit_a

    kva = va / 1000.0
    kw = kva * power_factor
    derated_kw = kw * derate

    return RackCapacity(
        circuit_amps=circuit_a,
        voltage=voltage,
        phases=phases,
        power_factor=power_factor,
        derating=derate,
        apparent_power_kva=round(kva, 2),
        real_power_kw=round(kw, 2),
        derated_real_power_kw=round(derated_kw, 2),
        rated_per_circuit_w=int(derated_kw * 1000),
    )
