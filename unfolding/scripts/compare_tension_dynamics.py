"""Numerical free circular-string comparison for Section 19.8.

Copyright (c) 2026 Shaimaa Said Soltan. MIT License.
Dimensionless units: initial radius=1, c=1, tension reference=1.
"""
from pathlib import Path
import csv
import json
import math
import numpy as np
from scipy.integrate import solve_ivp

ROOT=Path(__file__).resolve().parents[1]
NAMES=('constant','positive_floor','periodic')
LABELS={'constant':'Constant tension','positive_floor':'Positive-floor morph','periodic':'Periodic exponential'}


def tension(t,kind):
    if kind=='constant':return 1.,0.
    if kind=='positive_floor':
        m=(1-math.cos(2*t))/2;mp=math.sin(2*t)
        T=.25+.75*(1-m)**2
        return T,-1.5*(1-m)*mp/T
    if kind=='periodic':return math.exp(.5*math.sin(2*t)),math.cos(2*t)
    raise ValueError(kind)


def solve(kind,*,rtol=1e-10,atol=1e-12):
    # v=tanh(w) keeps |v|<1. log energy is integrated independently.
    def rhs(t,y):
        r,w,logenergy=y;v=math.tanh(w);k=tension(t,kind)[1]
        return (v,-1/r-k*v,k/(math.cosh(w)**2))
    def stop(t,y):return y[0]-.02
    stop.terminal=True;stop.direction=-1
    result=solve_ivp(rhs,(0,8),(1,0,0),events=stop,dense_output=True,
                     rtol=rtol,atol=atol,max_step=.01)
    assert result.success,result.message
    assert len(result.t_events[0])==1,'Radius threshold was not reached in the comparison interval.'
    return result


def comparison(tmp,root=ROOT):
    import matplotlib.pyplot as plt
    tmp=Path(tmp);tmp.mkdir(parents=True,exist_ok=True)
    out=Path(root)/'data';out.mkdir(parents=True,exist_ok=True)
    records=[];summary={};checks=0
    colors=('#777777','#267d80','#c46d34')
    fig,axes=plt.subplots(1,3,figsize=(8,2.8))
    for name,color in zip(NAMES,colors):
        sol=solve(name);tight=solve(name,rtol=2e-12,atol=2e-14)
        end=float(sol.t[-1]);assert abs(end-tight.t[-1])<1e-8;checks+=1
        ts=np.linspace(0,end,500);r,w,le=sol.sol(ts);v=np.tanh(w)
        T=np.array([tension(float(t),name)[0] for t in ts])
        # Integrated energy balance vs independently evaluated canonical energy.
        assert np.allclose(le,np.log(T*r*np.cosh(w)),atol=2e-8,rtol=2e-8);checks+=len(ts)
        assert np.all(r>0) and np.all(abs(v)<1);checks+=2
        if name=='constant':
            assert np.max(abs(r-np.cos(ts)))<1e-8;checks+=len(ts)
            assert abs(end-math.acos(.02))<1e-8;checks+=1
        axes[0].plot(ts,T,color=color,label=LABELS[name])
        axes[1].plot(ts,r,color=color);axes[2].plot(ts,v,color=color)
        for i,t in enumerate(ts):records.append((name,float(t),float(T[i]),float(r[i]),float(v[i])))
        summary[name]={'stop_time':end,'radius':float(r[-1]),'velocity':float(v[-1]),'tension':float(T[-1])}
    for ax in axes:ax.grid(alpha=.15);ax.set_xlabel('Time tau = ct / d0')
    axes[0].set(ylabel='Tension / reference',title='Prescribed tension')
    axes[1].set(ylabel='Radius / initial radius',title='Solved circle radius',ylim=(0,1.05))
    axes[2].set(ylabel='Radial speed / c',title='Solved radial velocity',ylim=(-1.05,.05))
    axes[0].legend(fontsize=7,loc='best')
    fig.tight_layout();fig.savefig(tmp/'tension-dynamics-comparison.png',dpi=240,bbox_inches='tight');plt.close(fig)
    with (out/'tension_dynamics_comparison.csv').open('w',newline='',encoding='utf-8') as f:
        writer=csv.writer(f);writer.writerow(('law','tau','normalized_tension','normalized_radius','velocity_over_c'));writer.writerows(records)
    (out/'tension_dynamics_summary.json').write_text(json.dumps({'assumptions':'Free flat-space circle at fixed height; initial radius=1 and radial velocity=0. Integration stops at radius=0.02; no continuation through collapse.','laws':summary,'checks':checks},indent=2),encoding='utf-8')
    return summary,checks


if __name__=='__main__':
    summary,checks=comparison(ROOT/'tmp/torus-note')
    print(json.dumps(summary,indent=2));print(f'{checks} checks passed: analytic constant-tension solution, energy balance, subluminality and solver convergence.')
