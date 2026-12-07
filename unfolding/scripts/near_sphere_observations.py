"""Plots and discussion of the author's inner-branch near-sphere sequence.

Copyright (c) 2026 Shaimaa Said Soltan. Code: MIT; research: CC BY 4.0.
"""
import math
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize_scalar, brentq
from reportlab.platypus import PageBreak


def controls(omega,t=6.4):
    phi=omega*t
    return (1-math.cos(phi))/2,(1-math.sin(phi/2))/2


def meridian(omega,u):
    m,eta=controls(omega);b=.55;R=2.6
    rho=np.exp(b*np.sin(u));rhom=np.exp((1-m)*b*np.sin(u));k=(1-np.cos(u))/2
    ds=(1-m)*R+rhom*np.cos(u);zs=rhom*np.sin(u)
    dc=(1-m)*(R+rho*np.cos(u))+m*1.5*k
    zc=(1-m)*rho*np.sin(u)+m*2*(1-k)
    return (1-eta)*ds+eta*dc,(1-eta)*zs+eta*zc


def minimum_d(omega):
    grid=np.linspace(0,2*np.pi,1601)
    d,_=meridian(omega,grid);j=int(np.argmin(d))
    lo=grid[max(0,j-1)];hi=grid[min(len(grid)-1,j+1)]
    sol=minimize_scalar(lambda u:float(meridian(omega,u)[0]),bounds=(lo,hi),method='bounded',options={'xatol':1e-13})
    return float(sol.fun),float(sol.x)


def make_plots(tmp):
    exact=math.pi/6.4;us=np.linspace(0,2*np.pi,4001)
    records=[]
    for omega in (.7,.6,.5):
        m,eta=controls(omega);d,z=meridian(omega,us)
        close=float(np.max(np.hypot(d-np.cos(us),z-np.sin(us))))
        records.append((omega,m,eta,close,minimum_d(omega)[0]))
    contact=brentq(lambda om:minimum_d(om)[0],.6,.7,xtol=1e-13)
    dc,uc=minimum_d(contact);_,zc=meridian(contact,uc)
    assert abs(dc)<1e-10

    fig,axes=plt.subplots(1,2,figsize=(8,2.85))
    omegas=np.linspace(.25,.8,501)
    ms=np.array([controls(o)[0] for o in omegas]);etas=np.array([controls(o)[1] for o in omegas])
    axes[0].plot(omegas,ms,color='#267d80',label='m')
    axes[0].plot(omegas,etas,color='#c46d34',label='eta')
    axes[0].legend(fontsize=8);axes[0].set(ylabel='Active control',title='Coupled controls at tc = 6.4')
    errors=[]
    for omega in omegas:
        d,z=meridian(omega,us)
        errors.append(np.max(np.hypot(d-np.cos(us),z-np.sin(us))))
    axes[1].plot(omegas,errors,color='#8a6db3')
    axes[1].set(ylabel='Max coordinate deviation / r0',title='Closeness to the sphere map')
    for ax in axes:
        ax.axvline(exact,color='#555555',ls='--',lw=.8)
        ax.grid(alpha=.15);ax.set_xlabel('omega')
    for omega,m,eta,close,mind in records:
        axes[0].scatter([omega,omega],[m,eta],color=['#267d80','#c46d34'],s=17,zorder=4)
        axes[1].scatter([omega],[close],color='#8a6db3',s=17,zorder=4)
    axes[1].scatter([exact],[0],color='#333333',s=20,zorder=5)
    fig.tight_layout();fig.savefig(tmp/'near-sphere-controls.png',dpi=240,bbox_inches='tight');plt.close(fig)

    fig,axes=plt.subplots(1,3,figsize=(8,3.1))
    inner=np.linspace(np.pi/2,3*np.pi/2,1201)
    for ax,omega,label,scheme in zip(axes,(.7,contact,.5),('Separated','Axis contact','Crossed / near-sphere'),(') (',')(','()')):
        d,z=meridian(omega,inner)
        ax.plot(d,z,color='#267d80',lw=1.8,label='signed +d branch')
        ax.plot(-d,z,color='#c46d34',lw=1.8,label='reflected branch')
        ax.axvline(0,color='#777777',lw=.7,ls=':')
        ax.set_aspect('equal');ax.grid(alpha=.13)
        ax.set(xlim=(-1.4,1.4),ylim=(-1.3,1.6),xlabel='Signed radial coordinate / r0')
        ax.set_title(f'{label}: {scheme}\nomega = {omega:.6f}',fontsize=9)
    axes[0].set_ylabel('Height / r0')
    axes[1].scatter([0],[zc],color='#333333',s=20,zorder=5)
    fig.tight_layout();fig.savefig(tmp/'near-sphere-inner-flip.png',dpi=240,bbox_inches='tight');plt.close(fig)

    checks=0
    for phi in np.linspace(-8*np.pi,8*np.pi,201):
        m=(1-math.cos(phi))/2;eta=(1-math.sin(phi/2))/2
        assert abs(m-(1-2*eta)**2)<1e-14;checks+=1
    d,z=meridian(exact,us)
    assert np.max(abs(d-np.cos(us)))<1e-13;checks+=1
    assert np.max(abs(z-np.sin(us)))<1e-13;checks+=1
    assert records[0][4]>0 and records[-1][4]<0;checks+=1
    assert records[0][3]>records[1][3]>records[2][3]>0;checks+=1
    checks+=1
    return records,contact,float(zc),checks


def append_near_sphere_sections(*,story,p,h,eq,fig,table,tmp):
    rows,contact,contact_z,checks=make_plots(tmp)
    def page(title):story.append(PageBreak());h(title)
    def bold(s):return '<font name="TNRB">'+s+'</font>'

    page('20.3. The observed approach near omega = 0.5')
    p('The author describes the inner branches as <b>) (</b>, then <b>)(</b>, then <b>()</b> as they approach, meet, and cross in the displayed deformation. The supplied screenshots record drive=1 and t_c=6.4, while omega decreases from 0.7 to 0.6 to 0.5. Appendix C.12-C.14 preserves this sequence; C.11 records the earlier near-sphere view.')
    table([['omega','Active m','Active eta']]+[[f'{o:.1f}',f'{m:.8f}',f'{eta:.8f}'] for o,m,eta,close,mind in rows],[130,187,187])
    p(bold('At this fixed clock value, the screenshots demonstrate an approach to the sphere.')+' As m approaches 1, the sphere-directed branch approaches its endpoint; as eta approaches 0, the cone contribution disappears. The active controls, rather than the inactive manual m_0 and eta_0 values, determine the surface in driven mode.')
    eq('φ=ωt_c, &nbsp; m=(1-cos φ)/2, &nbsp; η=[1-sin(φ/2)]/2. &nbsp; (20.9)')
    p('For the last screenshot, φ=0.5×6.4=3.2, close to π. Hence m≈0.99914739 and η≈0.00021320: the image is near-spherical, rather than the exact endpoint. The sphere is selected exactly by')
    eq('φ=π+4πk, &nbsp; k∈ℤ; &nbsp; m=1, &nbsp; η=0. &nbsp; (20.10)')
    eq('t_c=6.4: &nbsp; ω<sub>*</sub>=π/6.4≈0.4908738521;')
    p(bold('First exact sphere starting from t_c=0.')+' For a fixed positive ω, the first sphere phase is ωt_c=π. Therefore')
    eq('t<sub>c,first</sub>=π/ω; &nbsp; ω=1/2: t<sub>c,first</sub>=2π≈6.2831853072.')
    p('At that time m=1 and η=0 exactly. Thus ω=0.5 gives an exact sphere at t_c=2π, while its displayed state at t_c=6.4 is only near-spherical. The combined phase ωt_c, rather than ω alone, selects the sphere.')
    p('Thus omega=1/2 is not a universal sphere threshold. It is close to the first sphere phase for the particular t_c shown. Decreasing omega further at fixed t_c does not keep closing the shape: as omega approaches zero, the active m approaches zero and the geometry approaches its torus state again.')
    p('The visual language describes a changing meridian appearance. It does not identify a regular torus with a sphere, nor prove a regular topology change. The contact and crossing stages are examined with explicit signed-coordinate curves in Section 20.5.')

    page('20.4. Coupled controls and quantitative closeness')
    p('There is an exact algebraic relationship between the driven controls. Since m=sin²(φ/2) and sin(φ/2)=1-2η,')
    eq('m=(1-2η)<super>2</super>, &nbsp; 1-m=4η(1-η). &nbsp; (20.11)')
    p('Along this imposed control path, η approaches 0 and m approaches 1 at the sphere endpoint. The other endpoint, η=1, also gives m=1 but selects the cone. At η=1/2, m=0 and both branches give the torus. These statements explain the observed coupled-control mechanism; the two controls remain independently adjustable in manual mode.')
    fig('near-sphere-controls.png',480,'Figure 15. Left: the driven controls at fixed t_c=6.4, with the three screenshot omega values marked. Right: maximum coordinate deviation from the unit sphere parametrization, using the saved default geometry. The dashed line is the exact first sphere value omega=pi/6.4. Decreasing omega past it moves away from this sphere endpoint.')
    p('For this plot r₀=1, B=0.55, R_start=2.6, R_c=1.5 and H_c=2. The coordinate deviation is')
    eq('D(ω)=max<sub>u∈[0,2π]</sub> √{[d(ω,u)-cos u]<super>2</super>+[z(ω,u)-sin u]<super>2</super>}. &nbsp; (20.12)')
    table([['omega','D(omega), approximately']]+[[f'{o:.1f}',f'{close:.8f}'] for o,m,eta,close,mind in rows],[180,324])
    p('Equation (20.12) compares the same angular labels, with v shared on both maps. It is a coordinate-wise uniform deviation, not an equality of topology or curvature and not a computed Hausdorff distance. Numerical maxima use a dense angular sample; D(ω*)=0 follows algebraically from the endpoint identities.')
    p('Writing φ=π+δ gives 1-m=sin²(δ/2) and η=sin²(δ/4), so both approach zero quadratically: 1-m≈δ²/4 and η≈δ²/16. This explains the close visual agreement near the endpoint without making a nonzero phase error an exact sphere.','small')

    page('20.5. Inner branches: separation, contact, and flip')
    p('A meridian cross-section through the revolution axis includes (d(u),z(u)) and its reflection (-d(u),z(u)). To isolate the author\'s inner-branch picture, follow the original inner angular half π/2≤u≤3π/2. The signed d coordinate retains which parametrized branch is being followed even after it passes through the axis.')
    fig('near-sphere-inner-flip.png',480,'Figure 16. Computed inner-branch sequence: ) ( to )( to (). Teal follows +d; orange follows its reflected branch. The middle panel uses a numerically determined axis-contact value, not the screenshot at omega=0.6. These symbols are schematic labels for the section appearance, not surface classifications.')
    p(f'For the saved default geometry at t_c=6.4, an axis contact in the interval 0.6&lt;omega&lt;0.7 is approximately omega={contact:.9f}, at height z/r₀={contact_z:.9f}. It is obtained by solving min<sub>u</sub>d(omega,u)=0. The omega=0.7 sample has a positive minimum d; the omega=0.5 sample includes negative d, so the tracked inner branches have crossed the axis.')
    p('Once d becomes negative, (d cos v,d sin v) represents the same planar location as positive radial magnitude |d| at angle v+π. Thus a change of signed branch can appear as a flip or overlap in a rendered section. At the sphere endpoint, the original inner half supplies one semicircle and its reflection supplies the other, giving the appearance ().')
    p(bold('Scope of the comparison.')+' The supplied screenshots show the active controls, but do not expose all the geometric sliders. The computed curves assume the saved defaults stated in Section 20.4. They demonstrate the mechanism in that specified model; they do not reconstruct undisplayed parameter changes from a screenshot.')
    p('A zero of d collapses a full revolution circle in the limiting parametrization. Its regularity and any self-intersection must be checked from the actual map; passing through a contact stage does not prove a smooth change of genus. The model deliberately allows singular or noninjective stages, as already stated in Section 20.1.')
    p(f'near_sphere_observations.py generates Figures 15-16 and the numerical tables. {checks} checks verify the coupled-control identity, exact sphere coordinates, decreasing deviations for the three examples, and the signed-coordinate contact/crossing tests. The screenshot originals are preserved separately and reproduced without alteration.','small')


if __name__=='__main__':
    from pathlib import Path
    tmp=Path(__file__).resolve().parents[1]/'tmp/torus-note';tmp.mkdir(parents=True,exist_ok=True)
    rows,contact,z,checks=make_plots(tmp)
    print(rows);print('Contact:',contact,'height:',z,'checks:',checks)
