# December 29, 2026 numerical closeout: 144-slice transition flexibility

This versioned supplement reports the final modeled comparison for the Nichols and Akbari working study. The earlier December 15 supplement remains unchanged except for a link to this closeout. This package enables numerical checks of the reported study results, **not** an independent rerun of the PJM model or a validated forecast of market prices or reliability.

## What was tested

A one-region TIMES-OS, 2026–2040, capacity-expansion model (real 2025 USD, 4.5% discount rate). Twelve months × three dayparts × four load-duration bins (1, 9, 30 and remaining hours) represent 8,760 hours per year. The 144-slice representation does not retain chronological storage state of charge, internal transmission or full unit commitment. The synthetic scenarios replace modeled post-2026 embedded data-center increments with cohorts; the cohort reduction begins after five operating years. The three common-deck cases are persistent flat draw, 25% reduction in peak and annual energy, and same annual energy reduction with peak retained in high-load hours. The latter protects hours at or above 90% of the flat peak. None estimates an empirical data-center aging trajectory.

The transition sensitivity holds common commissioning gates, hydro and recurring pumped-storage limits. Generic CT cannot operate before September 2030, CC before March 2031; two optional 2030 named gas groups total 2.3781 GW. In 2027–2031 it expands allowed imports to 1 GW in the upper 40 represented hours of each month/daypart and DR to up to 3 GW in singleton stress slices beginning June 2027. Prior limits apply where not expanded. These bounds are illustrative; auction UCAP is not equivalent to deliverable energy and simultaneous availability is not established. All paths use the same supply assumptions and common near-zero represented shortage constraints from 2032.

## Final results

| Scenario | New generation through 2040 (GW) | Difference from flat (GW) | Fewer as % of flat | Modeled shortage (GWh) |
|---|---:|---:|---:|---:|
| Flat | 167.56 | — | — | 51.43 |
| Peak and energy decline | 143.30 | 24.27 | 14.5% | 51.43 |
| Energy-only decline | 144.95 | 22.62 | 13.5% | 51.43 |

The peak and energy case shows 16.9% *more* builds in flat relative to decline (different denominator from 14.5%). The worst represented shortfall is 5.22 GW in January 2031, not a predicted outage. 44.56 GWh of the shortage is concentrated in a July 2030 30-hour slice. Energy-only decline adds about 4.47 GW of generic CC while eliminating about 28.07 GW of new wind relative to flat. Thus aggregate build differences do not imply the same technologies or reduced coincident peak.

Locking the flat investment vintages and redispatching under realized decline gives $3.024668 billion more discounted system resource costs for peak-and-energy decline, versus $60.405 million for energy-only decline, relative to respective adaptive portfolios, at matched represented service within 0.00028 MWh per slice. Flat replay differs from the original objective by less than $0.00001 million (about $10). The 1.8536 GW new CT group runs at 20.6% calendar capacity factor under flat, about 10.0% under either decline in 2040, yet makes 1.644 GW at represented peak in all three. Resource-cost differences are not measured customer bills, investor losses, or proven financial stranding.

Earlier sensitivities remain relevant; compare like-with-like: 67-slice recurring-storage 11.3% vs 7.5% with later-period near-zero common constraint; duration-calibrated 144-slice 9.3% matched for peak-and-energy decline; hydro/storage 15.3% (service differs) and 14.0% energy-only (matched), with distinct exact-service fixed-fleet exposures of $2.99bn and $60.5m. Do not combine those results with this package as if a single sensitivity changed one parameter.

## Numerical audit

- `case-summary.csv`: six optimized/locked cases; cumulative candidate new nameplate additions, 2035/2040, objective, represented shortage and balance error.
- `annual-candidate-technology.csv`: original model outputs for six new-generation processes; GASCC/GASCT are generic gas, GASCCQ/GASCTQ are grouped 2030 candidates, WIND/SOLAR are generic renewables. Tiny near-zero numerical epsilons may appear. Does not redistribute inherited fleet, names of plants, or upstream load/price records.
- `annual-service.csv`: annual represented unmet energy and worst slice deficit (not chronological reliability).
- `discounted-model-costs.csv`, `cost-regret.csv`: objective decomposition (investment + fixed + variable − salvage), exact-service comparison, and independently audited max slice service discrepancy. Input/solution decks, raw slice quantities and solver binaries remain private.
- `fixed-fleet-ct-2040.csv`: the modeled aggregate CT group, not an existing unit.
- `private-code-fingerprints.csv`: SHA-256 of archived preparation, validation and extraction scripts (not executable publicly with this release). `verify.py` uses only this supplement and standard Python, checks annual new-build sums, shortage totals, cost arithmetic and reported percentage denominators. No solver is invoked.

## Model and source retrieval

- TIMES model: [ETSAP documentation](https://iea-etsap.org/the-official-documentation/); [TIMES-OS 1.5.0](https://pypi.org/project/times-os/1.5.0/); Julia 1.13.4; HiGHS 1.16.1 (git hash ae2dc9ee98) in the final reruns, simplex, two solver threads. Earlier sensitivity versions include HiGHS 1.16.0. Fresh upstream vendor demo via native TimesEq solver path: reference objective 25,271,809.42808876, reproduced 25,271,809.428088818, OPTIMAL. This checks installation consistency, not equivalence to GAMS or model validity.
- Inherited regional power-sector inputs: [Hopkins ICARUS PJM dataset](https://github.com/HopkinsICARUS/ICARUS-PJM-Dataset). The inherited local derivative needs upstream-commit/rights reconciliation; obtain from origin and verify the corresponding file-specific license. The older archived input project was not equated to current upstream HEAD.
- [PJM load forecasting](https://www.pjm.com/planning/resource-adequacy-planning/load-forecast-dev-process), January 2026 forecast report and Table B-9b; January 14 RTO Hourly Shape. Representative load profile L2024 selected from 39 complete candidate profiles by median-based duration/energy/peak features for four anchor years, then adjusted to prospective annual peak and energy.
- [EIA-930 Hourly Electric Grid Monitor](https://www.eia.gov/electricity/gridmonitor/), PJM balancing-authority demand and generation/interchange Jan–Nov 2026. Fixed UTC−05, hourly ending timestamps aligned to starting hours, one missing hour filled only for input; shape calibration preserves monthly forecast energy. December retained archived load shape.
- [EIA-860M](https://www.eia.gov/electricity/data/eia860m/), preliminary November 2026 Operating generator workbook, operating net-summer ratings for 2026 pumped storage. Modeled conventional hydro limit 3.2443 GW with monthly budgets preserved; pumped storage 5.0785 GW 2026 and 4.5 GW later; recurring 75% round trip, 6 h daily discharge-equivalent monthly throughput constraint, no chronological cycling.
- [PJM 2029/30 Base Residual Auction Results](https://www.pjm.com/-/media/DotCom/markets-ops/rpm/rpm-auction-info/2029-2030/2029-2030-bra-results-report.pdf), December 22, 2026, Tables 5 and 7 for illustrative DR/import scale. [PJM Manual 18](https://www.pjm.com/-/media/DotCom/documents/manuals/m18.ashx), revision 63 §4.3.1, and PJM's [DR rule-change description](https://insidelines.pjm.com/ferc-approves-expanded-role-for-demand-response-to-enhance-reliability/) inform timing; confirm effective rules, not firm hourly capacity.

### Historical benchmark and remaining limits

The 2026 metered-demand diagnostic solved with zero represented unserved demand in 2026 and the same 167.56 GW cumulative builds, but fuel output did not reconcile: e.g., modeled Jan–Nov coal 97.51 TWh versus observed 132.27 TWh, modeled gas (including the separate other-gas grouping) about 374.54 versus observed natural gas 334.43 TWh. Model and EIA reporting scopes differ. The alternate metered-demand-plus-net-export input deck passed preprocessing, **was not solved**, and 47 missing interchange observations were interpolated only for input. Observed complete-hour net-generation residual 14.88 TWh is unassigned. These checks do not establish chronological historical dispatch, reliability, scarcity pricing, or future cost recovery. Keep them as future research, not a correction to force the present result.

## Distribution and reproducibility boundary

The exact input decks, solver databases, native preprocessor output, and diagnostic scripts/archives are retained privately. This release contains model-generated aggregate results, explanatory documentation and numerical audit code only. It publishes neither raw nor transformed PJM Data Miner material, source workbooks or restricted source-derived input series, market prices, solver binaries, nor the manuscript. It does not grant any upstream data or software rights. The repository's existing path-specific license grants are unchanged; independent users must obtain upstream permission and reconcile dataset versions and source hashes before a standalone rerun can be claimed.
