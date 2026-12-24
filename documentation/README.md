# Working with the Hermes models

## Change the mission inputs

Edit the two modules in `inputs/mission_analysis/`.

- `hermes_1.py` holds the orbit, total delta V and eclipse data for Hermes 1.
- `hermes_2.py` holds the same fields for Hermes 2.

Use the units in the parameter names. Eccentricity is dimensionless. The orbital elements and total delta V come from the external mission analysis. Leave missing eclipse values as `None`. A zero means the quantity was evaluated and found to be zero.

Run these commands from the repository root with Python 3.

```console
python run_all.py
python -m unittest discover -v
```

The first command displays the two spacecraft side by side. The tests check matching fields and basic numeric ranges. These checks do not validate the orbit design.

## Use the inputs

```python
from inputs.mission_analysis import hermes_1, hermes_2

for spacecraft in (hermes_1, hermes_2):
    print(spacecraft.orbital_period_h, spacecraft.total_delta_v_m_s)
```

## Where work belongs

| Directory | Contents |
| --- | --- |
| `system_engineering/` | Shared mission parameters and margins |
| `conops/` | Mission phases, operating modes and scenarios |
| `subsystems/` | Hardware data, design parameters, calculations and sources |
| `budgets/resource/` | Mass, power and energy, data, volume and the reserved delta V breakdown |
| `budgets/performance/` | Links, pointing, timing, navigation, laser ranging, latency and availability |
| `budgets/cost_budget/` | Reserved for the combined mission cost model |
| `ground_segment/` | Ground stations and mission control |
| `utilities/` | Shared constants, unit conversions and plotting |
| `tests/` | Checks for the input interface and future models |

Each model uses shared calculation code for both spacecraft. Budget output folders separate the spacecraft. Use `constellation/` for results that depend on both spacecraft, such as the inter-satellite link.

The subsystem and budget modules are placeholders for reviewed calculations. The notebooks are ready for visualisation once those calculations exist. No hardware, margins, cost estimates or generated CSV results have been assumed.
