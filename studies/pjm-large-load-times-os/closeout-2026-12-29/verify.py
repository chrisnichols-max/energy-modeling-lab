"""Numerical checks of public aggregate results (not a rerun)."""
import csv, math
from pathlib import Path
p = Path(__file__).resolve().parent
def rows(f):
    with (p/f).open() as handle:
        return list(csv.DictReader(handle))
def near(a,b,tol=1e-6):
    assert math.isclose(float(a),float(b),abs_tol=tol,rel_tol=0),(a,b)
s=rows('case-summary.csv'); c=rows('discounted-model-costs.csv')
a=rows('annual-candidate-technology.csv'); e=rows('annual-service.csv')
f=lambda r:(r['fleet'],r['scenario'])
assert len(s)==6 and len(set(map(f,s)))==6
flat=next(float(r['cumulative_new_2040_GW']) for r in s if f(r)==('Foresight-optimized','Flat'))
for r in s:
    cap=float(r['cumulative_new_2040_GW']); key=f(r)
    ar=[i for i in a if f(i)==key]
    er=[i for i in e if f(i)==key]
    assert {int(i['year']) for i in er}==set(range(2026,2041)) and len(er)==15
    near(sum(float(i['new_GW']) for i in ar),cap)
    near(sum(float(i['new_GW']) for i in ar if int(i['year'])<=2035),r['cumulative_new_2035_GW'])
    near(flat-cap,r['avoided_GW_vs_adaptive_flat']); near(100*(flat-cap)/flat,r['avoided_pct_of_adaptive_flat'])
    near(sum(float(i['unserved_GWh']) for i in er),r['unserved_GWh'])
    near(max(float(i['worst_slice_deficit_GW']) for i in er),r['worst_slice_GW'])
    assert r['solver_status']=='OPTIMAL'
    cr=next(i for i in c if f(i)==key)
    near(cr['objective_MUSD25'],r['objective_MUSD25'])
    near(sum(float(cr[k]) for k in ('investment_MUSD25','fixed_MUSD25','variable_MUSD25'))-float(cr['salvage_credit_MUSD25']),cr['objective_MUSD25'],.001)
for r in rows('cost-regret.csv'):
    q=lambda fleet:next(i for i in c if f(i)==(fleet,r['scenario']))
    fixed=q('Flat fleet locked'); adaptive=q('Foresight-optimized')
    near(float(fixed['objective_MUSD25'])-float(adaptive['objective_MUSD25']),r['fixed_minus_adaptive_objective_MUSD25'])
    assert r['same_represented_service_within_0.25_MWh']=='True'
    assert float(r['max_slice_service_delta_MWh'])<.001
    near(r['fixed_unserved_GWh'],r['adaptive_unserved_GWh'])
print('Verified six case summaries, 2035/2040 new-build sums, service totals and cost arithmetic. Equal slice-level service is an archived audit statistic; raw slice results are not published.')
