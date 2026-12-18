# Cyber risk in European ports

**Scenario study: November 2026. Historical throughput baseline: 2024.**

This research brief estimates conditional operational consequences of a hypothetical IT disruption in Rotterdam, Antwerp-Bruges and Hamburg. It is not an assessment of attack likelihood, port vulnerabilities, or actual economic losses.

## Key findings

- Rotterdam and Antwerp-Bruges have similar absolute exposure under equivalent modelled disruptions. Hamburg's lower estimated backlog reflects its smaller throughput baseline, not greater cybersecurity.
- Mean modelled delay costs are €26.3m, €25.8m and €14.9m, respectively. The results depend on the hypothetical input distributions.
- Median additional recovery time is 9.6 days; the 95th percentile is 23.3 days.
- The one-at-a-time Rotterdam sensitivity analysis ranks outage duration first (cost range €59.4m), followed by capacity lost (€43.4m), daily cost (€21.1m) and recovery capacity (€20.1m). These are differences between unrounded endpoint costs; the ranking depends on the assumed ranges.

## Figures

**Figure 1 — Potential cargo backlog (TEUs)**

![Mean and 95th-percentile modelled cargo backlog by port](european-ports-cargo_backlog.png)

Source: author calculations, 100,000 hypothetical draws per port; HHLA 2024 throughput. P95 is exceeded in approximately 5% of the simulated scenarios.

**Figure 2 — Rotterdam delay cost sensitivity (€ millions)**

![One-at-a-time sensitivity by outage duration, capacity lost, daily cost and recovery capacity](european-ports-cost_sensitivity.png)

Blue indicates lower costs, rust indicates higher costs; the vertical line is the €21.1m fixed-parameter base case, not the Monte Carlo mean (€26.3m). Endpoints are rounded to one decimal place.

## Reproduce the calculations

Install Python, NumPy and Matplotlib:

```bash
python -m pip install numpy matplotlib
python European_Ports_Cyber_Risk.py --output figures
```

Tested with NumPy 2.3.5 and Matplotlib 3.10.8.

The self-contained script uses the published annual 2024 throughput figures (13.8, 13.5 and 7.8 million TEU, divided by 366 days). It generates both PNGs and two CSV summaries. NumPy's default_rng with seed 42 is used to generate 100,000 scenarios; the same scenario draws are applied to each port.

Assumptions: triangular outage duration (2, 3, 7 days: min, mode, max); independent uniform capacity loss (20–80%), extra recovery capacity (10–30%), and delay cost (€20–60 per TEU per day). No opening backlog or diversion is modelled. Delay cost integrates a simplified linear accumulation and clearance of backlog. No incident calibration or attack probability is included.

The fixed sensitivity case uses 4 days of downtime, 50% capacity loss, 20% extra recovery capacity, and €40 per TEU per day. One factor is varied at a time to its range endpoints.

## Sources

1. [HHLA Annual Report 2024 — Sector](https://report.hhla.de/annual-report-2024/management-report/economic-report/economic-environment/sector.html) — historic full-port throughput data.
2. [Shen attack: Cyber risk in Asia Pacific ports (2019)](https://www.lloyds.com/shenattack) — Cambridge Centre for Risk Studies, CyRiM and Lloyd's; contextual scenario reference, not input data or calibration.

Source links accessed 18 December 2026.

Full HHLA source URL: https://report.hhla.de/annual-report-2024/management-report/economic-report/economic-environment/sector.html

For the original directory structure and reproducible scripts, download the [research package](european-ports-research-package.zip).
