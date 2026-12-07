"""Verify closure and the pullback/determinant formulas of Section 19.

Copyright (c) 2026 Shaimaa Said Soltan. MIT License.
These consistency tests do not verify the string equations of motion.
"""
import math
import numpy as np

rng=np.random.default_rng(1906);checks=0
for _ in range(250):
    n,p=rng.integers(-4,5,2)
    if n==p==0:p=1
    u,v=rng.uniform(-7,7,2);b=rng.uniform(-1,1)
    rho=math.exp(b*math.sin(u));R=math.exp(abs(b))+.5
    E=rho*rho*(1+b*b*math.cos(u)**2);G=(R+rho*math.cos(u))**2
    qd,hd=rng.normal(size=2);c=rng.uniform(.05,3)
    J=np.array([[1,0],[qd,n],[hd,p]])
    gamma=J.T@np.diag([-c*c,E,G])@J
    expected=np.array([[-c*c+E*qd*qd+G*hd*hd,E*n*qd+G*p*hd],
                       [E*n*qd+G*p*hd,E*n*n+G*p*p]])
    assert np.allclose(gamma,expected);checks+=1
    detformula=c*c*(E*n*n+G*p*p)-E*G*(p*qd-n*hd)**2
    assert np.isclose(-np.linalg.det(gamma),detformula);checks+=1
    assert (np.linalg.eigvalsh(gamma)[0]<0)==(detformula>0);checks+=1
    def xyz(u,v):
        r=math.exp(b*math.sin(u));d=R+r*math.cos(u)
        return np.array([d*math.cos(v),d*math.sin(v),r*math.sin(u)])
    assert np.allclose(xyz(u+2*math.pi*n,v+2*math.pi*p),xyz(u,v));checks+=1
    eps=1e-5
    tangent=(xyz(u+n*eps,v+p*eps)-xyz(u-n*eps,v-p*eps))/(2*eps)
    assert np.isclose(tangent@tangent,E*n*n+G*p*p,rtol=3e-7);checks+=1
    omega=rng.normal()
    tangential=c*c*(E*n*n+G*p*p)-E*G*(p*n*omega-n*p*omega)**2
    assert np.isclose(tangential,c*c*(E*n*n+G*p*p));checks+=1
for _ in range(120):
    t,sigma=rng.uniform(.1,4),rng.uniform(-5,5);c=rng.uniform(.1,2)
    def radius_height(t):
        H=(1+t)*math.log(1+t)/math.pi
        u=(1+.2*math.sin(t))*H;b=.3*math.cos(t)
        rho=math.exp(b*math.sin(u));R=2.5+.1*math.sin(.4*t)
        return R+rho*math.cos(u),rho*math.sin(u),H
    def embedding(t,sigma):
        d,z,H=radius_height(t)
        return np.array([c*t,d*math.cos(sigma+H),d*math.sin(sigma+H),z])
    eps=1e-5;d,z,H=radius_height(t)
    dp,zp,Hp=(np.array(radius_height(t+eps))-np.array(radius_height(t-eps)))/(2*eps)
    yt=(embedding(t+eps,sigma)-embedding(t-eps,sigma))/(2*eps)
    ys=(embedding(t,sigma+eps)-embedding(t,sigma-eps))/(2*eps)
    J=np.column_stack((yt,ys));gamma=J.T@np.diag([-1,1,1,1])@J
    expected=np.array([[-c*c+dp*dp+zp*zp+d*d*Hp*Hp,d*d*Hp],[d*d*Hp,d*d]])
    assert np.allclose(gamma,expected,rtol=2e-7,atol=2e-7);checks+=1
    detformula=d*d*(c*c-dp*dp-zp*zp)
    assert np.isclose(-np.linalg.det(gamma),detformula,rtol=5e-7,atol=5e-7);checks+=1
    assert (np.linalg.eigvalsh(gamma)[0]<0)==(dp*dp+zp*zp<c*c);checks+=1
    assert np.allclose(embedding(t,sigma+2*math.pi),embedding(t,sigma));checks+=1
print(f'{checks} checks passed: closed loops, metric pullbacks, determinants, signature, tangential relabelling and moving parallels.')
print('No claim of action stationarity or quantum consistency is tested.')
