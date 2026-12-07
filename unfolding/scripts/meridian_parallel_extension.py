"""Explicit meridian/parallel curves of the unified family, Sections 20.6-20.7.

Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT; research: CC BY 4.0.
"""
import math
import numpy as np
import matplotlib.pyplot as plt
from reportlab.platypus import PageBreak


def profile(m,eta,u,b=.55,r0=1,R=2.6,Rc=1.5,Hc=2):
    rho=r0*np.exp(b*np.sin(u));rhom=r0*np.exp((1-m)*b*np.sin(u))
    Q=(1-eta)*rhom+eta*(1-m)*rho
    return (1-m)*R+Q*np.cos(u)+eta*m*Rc*(1-np.cos(u))/2, Q*np.sin(u)+eta*m*Hc*(1+np.cos(u))/2


def xyz(m,eta,u,v):
    d,z=profile(m,eta,u)
    return d*np.cos(v),d*np.sin(v),z


def make_figure(tmp):
    fig=plt.figure(figsize=(8,4.3));theta=np.linspace(0,2*np.pi,600)
    u0=np.pi/4;v0=np.pi/6
    cases=((0,0,'Torus'),(.6,.5,'Intermediate blend'),(1,0,'Sphere'),(1,1,'Cone'))
    for j,(m,eta,name) in enumerate(cases):
        ax=fig.add_subplot(2,2,j+1,projection='3d')
        if m==1 and eta==0:
            u,v=np.meshgrid(np.linspace(-np.pi/2,np.pi/2,35),np.linspace(0,2*np.pi,45))
        elif m==1 and eta==1:
            u,v=np.meshgrid(np.linspace(0,np.pi,35),np.linspace(0,2*np.pi,45))
        else:
            u,v=np.meshgrid(np.linspace(0,2*np.pi,45),np.linspace(0,2*np.pi,55))
        ax.plot_surface(*xyz(m,eta,u,v),color='#8a6db3',alpha=.18,linewidth=0)
        ax.plot(*xyz(m,eta,theta,v0),color='#c46d34',lw=2)
        ax.plot(*xyz(m,eta,u0,theta),color='#267d80',lw=2)
        ax.scatter(*xyz(m,eta,u0,v0),color='#222222',s=14)
        ax.view_init(30,-55);ax.set_box_aspect((1,1,.65));ax.set_axis_off()
        ax.set_title(f'{name}: m={m:g}, eta={eta:g}',fontsize=9)
    fig.tight_layout();fig.savefig(tmp/'unified-meridian-parallel.png',dpi=240,bbox_inches='tight');plt.close(fig)


def verify():
    rng=np.random.default_rng(2007);checks=0
    for _ in range(200):
        m,eta=rng.random(2);u,v=rng.uniform(-8,8,2);b=rng.uniform(-1,1)
        r0=rng.uniform(.5,1.5);R=r0*(math.exp(abs(b))+.8);Rc=1.5*r0;Hc=2*r0
        d,z=profile(m,eta,u,b,r0,R,Rc,Hc)
        rho=r0*math.exp(b*math.sin(u));rm=r0*math.exp((1-m)*b*math.sin(u));k=(1-math.cos(u))/2
        db=(1-eta)*((1-m)*R+rm*math.cos(u))+eta*((1-m)*(R+rho*math.cos(u))+m*Rc*k)
        zb=(1-eta)*rm*math.sin(u)+eta*((1-m)*rho*math.sin(u)+m*Hc*(1-k))
        assert np.allclose((d,z),(db,zb));checks+=1
        x,y=d*math.cos(v),d*math.sin(v)
        assert abs(x*x+y*y-d*d)<1e-10;checks+=1
        assert abs(-x*math.sin(v)+y*math.cos(v))<1e-12;checks+=1
        # Shared parameter point and angular seams of each selected curve.
        assert np.allclose(xyz(m,eta,u,v),xyz(m,eta,u+2*math.pi,v+2*math.pi));checks+=1
    return checks


def append_curve_sections(*,story,p,h,eq,fig,table,tmp):
    make_figure(tmp);checks=verify()
    def page(title):story.append(PageBreak());h(title)
    def bold(s):return '<font name="TNRB">'+s+'</font>'

    page('20.6. Explicit meridian and parallel formulas')
    p('The meridian and parallel curves make the relationship between m, eta and the unified model explicit. At a fixed time, use the radii and profiles of (20.1). Combining (20.2)-(20.4) gives a compact profile coefficient')
    eq('Q(t,u)=[1-η(t)]ρ<sub>m</sub>(t,u)+η(t)[1-m(t)]ρ(t,u),')
    eq('ρ=r₀e<super>B sin u</super>, &nbsp; ρ<sub>m</sub>=r₀e<super>(1-m)B sin u</super>. &nbsp; (20.13)')
    p('This Q is a profile coefficient, not the major radius. The signed revolution radius and height are')
    eq('d(t,u)=(1-m)R<sub>start</sub>+Q cos u+(ηmR<sub>c</sub>/2)(1-cos u),')
    eq('z(t,u)=Q sin u+(ηmH<sub>c</sub>/2)(1+cos u). &nbsp; (20.14)')
    p('All controls in (20.14) are evaluated at the same time t. The terms (1-m)R_start and Q carry the torus/sphere-directed contribution; the terms proportional to ηm introduce the cone generator.')
    p(bold('Meridian: fix the revolution angle v=v₀ and vary u.'))
    eq('M<sub>v₀</sub>(t,u)=(d(t,u)cos v₀, d(t,u)sin v₀, z(t,u)). &nbsp; (20.15)')
    p('It lies in the plane -x sin v₀+y cos v₀=0. For the initial torus, d&gt;0 and it is a closed deformed meridian. During the morph, d can change sign and the curve can degenerate or retrace, as in Section 20.5. A negative d places its point at cylindrical angle v₀+π.')
    p(bold('Parallel: fix the meridian label u=u₀ and vary v.'))
    eq('L<sub>u₀</sub>(t,v)=(d(t,u₀)cos v, d(t,u₀)sin v, z(t,u₀)). &nbsp; (20.16)')
    eq('x<super>2</super>+y<super>2</super>=d(t,u₀)<super>2</super>, &nbsp; z=z(t,u₀).')
    p('Thus every noncollapsed parallel is a circle of radius |d(t,u₀)| in a horizontal plane. It collapses to a point when d(t,u₀)=0. Changing m or eta changes both this circle\'s radius and its height through (20.14); it does not change its circular form.')
    p('The two selected curves share the parameter-labelled point')
    eq('M(t)=M<sub>v₀</sub>(t,u₀)=L<sub>u₀</sub>(t,v₀)=T(t,u₀,v₀). &nbsp; (20.17)')
    p('In noninjective stages there can be additional geometric intersections, so (20.17) identifies the shared labelled point without claiming uniqueness. The separately marked point P in the GeoGebra file uses u=Ah(S), v=h(S); it coincides with this selected point when those phases match u₀,v₀ modulo 2π.','small')

    page('20.7. How the selected curves change with m and eta')
    table([
        ['Controls', 'Meridian profile', 'Parallel at u=u₀'],
        ['m=0, any η', 'Q=ρ; d=R_start+ρ cos u; z=ρ sin u. Original torus meridian.', 'Radius R_start+ρ(u₀)cos u₀, height ρ(u₀)sin u₀.'],
        ['m=1, η=0', 'Q=r₀; d=r₀cos u; z=r₀sin u. A circular sphere meridian.', 'Radius r₀|cos u₀|, height r₀sin u₀; collapses at the poles.'],
        ['m=1, η=1', 'Q=0; d=R_c k(u); z=H_c[1-k(u)]. A cone generator, traced twice.', 'Radius R_c k(u₀), height H_c[1-k(u₀)]; collapses at the apex.'],
    ],[105,205,194])
    fig('unified-meridian-parallel.png',420,'Figure 17. Orange: fixed-v₀ meridian; teal: fixed-u₀ parallel; black: their shared parameter-labelled point. Here u₀=π/4, v₀=π/6 and the default normalized radii of Figure 14 are used. Panels use their own plotting scale. The intermediate blend is not asserted to be a regular embedded torus.')
    p('The GeoGebra objects meridian and parallel use (20.15) and (20.16), respectively. Their selectors u_0 and v_0 choose these curves independently. Holding the labels fixed while the controls evolve follows the same labelled point of the prescribed morph. Choosing u₀=u<sub>*</sub>(t) instead follows the moving parallel of Sections 19.3-19.4; its time history uses (ct,L<sub>u₀(t)</sub>(t,v)).')
    p(f'meridian_parallel_extension.py generates Figure 17. {checks} checks compare the compact profile with the original two-branch blend, verify the parallel-circle identity, the meridian plane relation, and angular seam compatibility. No new dynamical or topology claim follows from these coordinate identities.','small')
