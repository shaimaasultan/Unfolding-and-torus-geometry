"""Scan integer-cycle Gamma heights. No stored zero list or zetazero calls."""
import mpmath as mp
import csv
from pathlib import Path

mp.mp.dps = 55
pi = mp.pi
half = mp.mpf('.5')
def height(a):
    c = mp.cot(a/2)
    return c*(c+1)
def test(a):
    return mp.siegelz(height(a))

def scan(m, bottom=10, top=65):
    L = m*(m+1)
    prev = None
    for n in range(L-1,0,-1):
        a = n*pi/L
        t = height(a)
        if t < bottom:
            continue
        if t > top:
            break
        z = test(a)
        if prev and z*prev[2] < 0:
            yield n, a, prev[0], prev[1], t
        if z == 0:
            yield n,a,a,t,t
        prev = a,t,z

def solve(n,order):
    left,right = n,n+1
    start = test(left*pi/order)
    assert start*test(right*pi/order)<0
    for _ in range(145):
        mid = left+right
        left,right,order = 2*left,2*right,2*order
        if test(mid*pi/order)*start > 0:
            left=mid
        else:
            right=mid
    assert right-left==1
    return left+right,2*order

if __name__=='__main__':
    L=30
    a=pi/3
    w=mp.quad(lambda u:L*mp.sin(2*L*u)*mp.exp(-2j*L*u),[-a,0,a])
    assert abs(w+10j*pi) < mp.mpf('1e-48')
    print('resonance, Gamma, |zeta(1/2+60i)|, |zeta(1/2+i Gamma)|',
          *[mp.nstr(v,13) for v in (w,height(a),abs(mp.zeta(half+60j)),abs(mp.zeta(half+1j*height(a))))])
    for m in [5,11,23,47]:
        cells=list(scan(m))
        print('m, L, sign-changing cells, first height interval:',m,m*(m+1),len(cells),
              [mp.nstr(v,12) for v in cells[0][-2:]] if cells else [])
    out = Path(__file__).with_name('cycle_candidates.csv')
    with out.open('w',newline='',encoding='utf8') as f:
        writer=csv.writer(f)
        writer.writerow(['m','L','n','n_next','final_index','final_order','height_low','height_high','angle','candidate_height','abs_zeta','abs_eta'])
        L=m*(m+1)
        for n,a,b,lo,hi in cells:
            num,den=solve(n,L) if a!=b else (n,L)
            root=num*pi/den
            t=height(root)
            s=half+1j*t
            err=abs(mp.zeta(s))
            eta=abs(mp.altzeta(s))
            assert lo<=t<=hi and max(err,eta)<mp.mpf('1e-39')
            writer.writerow([m,L,n,n+1 if a!=b else n,num,den]+[mp.nstr(v,48) for v in [lo,hi,root,t,err,eta]])
            print(n,mp.nstr(root,14),mp.nstr(t,16),mp.nstr(err,4))

    # Reconstruct from the saved integers, without using the rounded angle.
    with mp.workdps(85), out.open(newline='',encoding='utf8') as f:
        errors=[]
        for row in csv.DictReader(f):
            n,k,L,p,q=(int(row[key]) for key in
                       ('n','n_next','L','final_index','final_order'))
            assert n*q <= p*L <= k*q
            if n!=k:
                assert test(n*pi/L)*test(k*pi/L)<0
            t=height(p*pi/q)
            assert abs(t-mp.mpf(row['candidate_height']))<mp.mpf('1e-46')
            s=half+1j*t
            errors.append((abs(mp.zeta(s)),abs(mp.altzeta(s))))
        assert errors and len(errors)==len(cells)
        worst=[max(values) for values in zip(*errors)]
        assert max(worst)<mp.mpf('1e-39')
        print('85-digit check, count, max |zeta|, max |eta|:',
              len(errors),*[mp.nstr(x,8) for x in worst])
