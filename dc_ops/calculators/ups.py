"""UPS runtime estimator (simplified Peukert-style)."""
from __future__ import annotations

from dataclasses import dataclass, asdict


@dataclass
class UPSRuntime:
    battery_ah: float
    battery_voltage: float
    load_kw: float
    efficiency: float
    usable_capacity_kwh: float
    estimated_runtime_minutes: float
    runtime_category: str

    def to_dict(self) -> dict:
        return asdict(self)


def ups_runtime(
    battery_ah: float,
    load_kw: float,
    voltage: float = 480.0,
    efficiency: float = 0.92,
    depth_of_discharge: float = 0.8,
) -> UPSRuntime:
    """Estimate UPS runtime for a given battery bank and load.

    NB: This is a planning estimate. Real runtime depends on battery age,
    temperature, Peukert constant, and inverter behaviour under load.
    For commissioning decisions, validate with a discharge test.

    Args:
        battery_ah: Battery bank capacity in amp-hours (Ah).
        load_kw: Connected load in kW.
        voltage: Battery bank nominal voltage (V DC).
        efficiency: Inverter efficiency (0-1).
        depth_of_discharge: Usable fraction of nameplate Ah (0-1).
    """
    if battery_ah <= 0 or voltage <= 0 or load_kw <= 0:
        raise ValueError("battery_ah, voltage, load_kw must be > 0")
    if not (0 < efficiency <= 1):
        raise ValueError("efficiency must be in (0, 1]")
    if not (0 < depth_of_discharge <= 1):
        raise ValueError("depth_of_discharge must be in (0, 1]")

    raw_kwh = (battery_ah * voltage) / 1000.0
    usable_kwh = raw_kwh * depth_of_discharge * efficiency
    runtime_hours = usable_kwh / load_kw
    runtime_minutes = runtime_hours * 60.0

    if runtime_minutes >= 15:
        cat = "comfortable"
    elif runtime_minutes >= 5:
        cat = "adequate"
    elif runtime_minutes >= 1:
        cat = "tight"
    else:
        cat = "insufficient"

    return UPSRuntime(
        battery_ah=battery_ah,
        battery_voltage=voltage,
        load_kw=load_kw,
        efficiency=efficiency,
        usable_capacity_kwh=round(usable_kwh, 2),
        estimated_runtime_minutes=round(runtime_minutes, 2),
        runtime_category=cat,
    )
