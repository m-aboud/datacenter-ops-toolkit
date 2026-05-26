"""Tests for dc-ops calculators."""
from __future__ import annotations

import pytest

from dc_ops.calculators import (
    cooling_btu,
    generator_load_margin,
    pue,
    rack_capacity,
    ups_runtime,
)


class TestGenerator:
    def test_safe_headroom(self):
        r = generator_load_margin(1000, 500)
        assert r.utilization_percent == 50.0
        assert r.headroom_status == "safe"

    def test_tight_headroom(self):
        r = generator_load_margin(1000, 800)
        assert r.headroom_status == "tight"

    def test_overload(self):
        r = generator_load_margin(1000, 900, 100)
        assert r.headroom_status == "overload"
        assert r.remaining_margin_kw == 0

    def test_invalid_generator(self):
        with pytest.raises(ValueError):
            generator_load_margin(0, 100)

    def test_negative_load(self):
        with pytest.raises(ValueError):
            generator_load_margin(1000, -10)


class TestUPS:
    def test_baseline_runtime(self):
        r = ups_runtime(battery_ah=200, load_kw=30, voltage=480, efficiency=0.92)
        # 200 * 480 / 1000 = 96 kWh raw
        # * 0.8 dod * 0.92 eff = ~70.66 kWh usable
        # / 30 kW = ~2.355 h = ~141 min
        assert 130 < r.estimated_runtime_minutes < 150
        assert r.runtime_category == "comfortable"

    def test_insufficient_runtime(self):
        # tiny battery, big load → < 1 minute runtime
        r = ups_runtime(battery_ah=5, load_kw=200, voltage=480)
        assert r.runtime_category == "insufficient"

    def test_invalid_efficiency(self):
        with pytest.raises(ValueError):
            ups_runtime(100, 10, efficiency=1.5)


class TestRack:
    def test_single_phase(self):
        r = rack_capacity(circuit_a=20, voltage=230, phases=1, power_factor=1.0, derate=1.0)
        assert r.real_power_kw == 4.6  # 230 * 20 / 1000

    def test_three_phase(self):
        r = rack_capacity(circuit_a=30, voltage=400, phases=3, power_factor=1.0, derate=1.0)
        # sqrt(3) * 400 * 30 / 1000 ≈ 20.78 kVA
        assert 20.5 < r.apparent_power_kva < 21.0

    def test_derating_applied(self):
        full = rack_capacity(circuit_a=20, voltage=230, phases=1, derate=1.0).real_power_kw
        derated = rack_capacity(circuit_a=20, voltage=230, phases=1, derate=0.8).derated_real_power_kw
        # Both values rounded to 2 decimals — accept that tolerance
        assert derated == pytest.approx(full * 0.8, abs=0.01)

    def test_invalid_phases(self):
        with pytest.raises(ValueError):
            rack_capacity(circuit_a=20, phases=2)  # type: ignore[arg-type]


class TestCooling:
    def test_one_kw_is_3412_btu(self):
        r = cooling_btu(it_kw=1.0, extra_kw=0, redundancy=1.0)
        assert abs(r.btu_per_hour - 3412) < 1

    def test_ton_calculation(self):
        # 12000 BTU/hr = 1 TR; 1 TR ≈ 3.517 kW
        r = cooling_btu(it_kw=3.517, redundancy=1.0)
        assert abs(r.tons_of_refrigeration - 1.0) < 0.01

    def test_redundancy_factor(self):
        r = cooling_btu(it_kw=100, redundancy=1.25)
        assert r.recommended_redundant_tr == pytest.approx(r.tons_of_refrigeration * 1.25, rel=1e-3)


class TestPUE:
    def test_world_class(self):
        r = pue(total_kw=1100, it_kw=1000)
        assert r.pue == 1.1
        assert r.rating == "world-class"

    def test_average(self):
        r = pue(total_kw=1800, it_kw=1000)
        assert r.rating == "average"

    def test_poor(self):
        r = pue(total_kw=2200, it_kw=1000)
        assert r.rating == "poor"

    def test_it_exceeds_total_raises(self):
        with pytest.raises(ValueError):
            pue(total_kw=900, it_kw=1000)
