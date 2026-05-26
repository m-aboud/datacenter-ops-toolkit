"""Generator load margin calculator."""
from __future__ import annotations

from dataclasses import dataclass, asdict


@dataclass
class GeneratorMargin:
    generator_kw: float
    current_load_kw: float
    additional_load_kw: float
    total_load_kw: float
    utilization_percent: float
    remaining_margin_kw: float
    headroom_status: str  # "safe", "tight", "overload"

    def to_dict(self) -> dict:
        return asdict(self)


def generator_load_margin(
    generator_kw: float,
    current_load_kw: float,
    additional_load_kw: float = 0.0,
    safe_threshold: float = 70.0,
    tight_threshold: float = 85.0,
) -> GeneratorMargin:
    """Compute load margin and utilization for a diesel/gas generator.

    Args:
        generator_kw: Generator nameplate continuous rating (kW).
        current_load_kw: Current measured load (kW).
        additional_load_kw: Planned additional load (kW).
        safe_threshold: ≤ this utilization → "safe".
        tight_threshold: ≤ this utilization → "tight"; > → "overload".

    Returns:
        GeneratorMargin with utilization, margin, and headroom status.
    """
    if generator_kw <= 0:
        raise ValueError("generator_kw must be > 0")
    if current_load_kw < 0 or additional_load_kw < 0:
        raise ValueError("load values cannot be negative")

    total = current_load_kw + additional_load_kw
    util = (total / generator_kw) * 100.0
    margin = generator_kw - total

    if util <= safe_threshold:
        status = "safe"
    elif util <= tight_threshold:
        status = "tight"
    else:
        status = "overload"

    return GeneratorMargin(
        generator_kw=generator_kw,
        current_load_kw=current_load_kw,
        additional_load_kw=additional_load_kw,
        total_load_kw=round(total, 2),
        utilization_percent=round(util, 2),
        remaining_margin_kw=round(margin, 2),
        headroom_status=status,
    )
