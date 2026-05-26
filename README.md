<h1 align="center">🏢 Data Center Ops Toolkit</h1>

<p align="center">
  <strong>Practical CLI calculators, readiness checklists, and operational templates for data center teams.</strong>
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white" />
  <img alt="CLI" src="https://img.shields.io/badge/CLI-argparse-4EAA25?style=flat-square" />
  <img alt="Tests" src="https://img.shields.io/badge/Tests-pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white" />
  <img alt="License" src="https://img.shields.io/badge/License-MIT-green?style=flat-square" />
</p>

---

## 🎯 Purpose

Data center teams need **repeatable**, **auditable**, and **easy-to-use** tools for infrastructure health checks and operational governance. This toolkit provides:

- 🔌 **Capacity calculators** — generators, UPS, rack power, cooling (BTU), PUE
- ✅ **Readiness checklists** — generators, planned maintenance windows
- 📝 **Operational templates** — incident RCA, change records
- 🖥️ **Unified CLI** — single entrypoint: `dc-ops <command>`

## 🚀 Quick Start

```bash
# Install
git clone https://github.com/mohammedabood/datacenter-ops-toolkit.git
cd datacenter-ops-toolkit
pip install -e .

# Use the CLI
dc-ops --help
dc-ops generator-margin --kw 1000 --current 620 --additional 90
dc-ops ups-runtime --battery-ah 200 --load-kw 30 --voltage 480 --efficiency 0.92
dc-ops rack-capacity --circuit-a 30 --voltage 400 --phases 3 --pf 0.9 --derate 0.8
dc-ops cooling-btu --it-kw 250 --extra-kw 20
dc-ops pue --total-kw 1200 --it-kw 950
```

Or use as a library:

```python
from dc_ops.calculators import generator_load_margin, ups_runtime

print(generator_load_margin(generator_kw=1000, current_load_kw=620))
print(ups_runtime(battery_ah=200, load_kw=30, voltage=480))
```

## 📦 What's Included

### Calculators (`dc_ops/calculators/`)

| Command | Purpose |
|---|---|
| `generator-margin` | Generator load margin & utilization before/after additional load |
| `ups-runtime` | UPS runtime estimate from battery capacity, load, voltage, efficiency |
| `rack-capacity` | Rack power capacity (single/three-phase) with derating |
| `cooling-btu` | Required cooling capacity (BTU/hr & TR) for IT load |
| `pue` | Power Usage Effectiveness from total vs IT load |

### Checklists (`checklists/`)

- `generator_readiness.md` — pre-test checklist for diesel generators
- `planned_maintenance.md` — go/no-go criteria for maintenance windows

### Templates (`templates/`)

- `incident_rca_template.md` — structured root-cause analysis
- `change_record_template.md` — change-management record

## 🧪 Tests

```bash
pytest tests/ -v
```

## 🗺️ Roadmap

- [ ] Add cooling tonnage → CRAC unit sizing
- [ ] Add hot/cold aisle temperature delta checker
- [ ] Add CSV import for equipment inventory
- [ ] Add Streamlit dashboard for visual reporting
- [ ] Add audit evidence export template

## 📄 License

[MIT](LICENSE) © Mohammed Aboud
