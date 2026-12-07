"""Section 20: unified torus/sphere/cone geometric time histories.

Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT; research: CC BY 4.0.
"""
import numpy as np
import matplotlib.pyplot as plt
from reportlab.platypus import PageBreak


def unified_figure(tmp):
    fig=plt.figure(figsize=(8,2.6))
    for j,name in enumerate(('Torus','Sphere','Cone')):
        ax=fig.add_subplot(1,3,j+1,projection='3d')
        if name=='Torus':
            u,v=np.meshgrid(np.linspace(0,2*np.pi,55),np.linspace(0,2*np.pi,65))
            rho=np.exp(.55*np.sin(u));d=2.6+rho*np.cos(u)
            xyz=(d*np.cos(v),d*np.sin(v),rho*np.sin(u));color='#8a6db3'
        elif name=='Sphere':
            u,v=np.meshgrid(np.linspace(-np.pi/2,np.pi/2,45),np.linspace(0,2*np.pi,65))
            xyz=(np.cos(u)*np.cos(v),np.cos(u)*np.sin(v),np.sin(u));color='#267d80'
        else:
            s,v=np.meshgrid(np.linspace(0,1,35),np.linspace(0,2*np.pi,65))
            xyz=(1.5*s*np.cos(v),1.5*s*np.sin(v),2*(1-s));color='#c46d34'
        ax.plot_surface(*xyz,color=color,alpha=.9,linewidth=0,antialiased=True)
        ax.set(xlim=(-4.4,4.4),ylim=(-4.4,4.4),zlim=(-2,3))
        ax.set_box_aspect((1,1,.57));ax.view_init(35,35);ax.set_axis_off();ax.set_title(name,fontsize=11)
    fig.tight_layout();fig.savefig(tmp/'unified-three-presets.png',dpi=240,bbox_inches='tight');plt.close(fig)


def append_unified_sections(*,story,p,h,eq,fig,table,tmp):
    unified_figure(tmp)
    def page(title):story.append(PageBreak());h(title)
    def bold(s):return '<font name="TNRB">'+s+'</font>'

    page('20. A unified torus-sphere-cone geometric model')
    p('The two GeoGebra deformations can be combined into one time-dependent family. The scalar m∈[0,1] controls deformation progress, while η∈[0,1] blends the sphere-directed and cone-directed meridians. This is a unified model of evolving spatial surfaces and their histories; it is not asserted to be a general physical spacetime.')
    p('Let a,g,R<sub>c</sub>,H<sub>c</sub> be positive, let B be real, and let ℓ be a fixed length unit. At each time, define')
    eq('r₀=aℓe<super>π</super>, &nbsp; R<sub>start</sub>=r₀[e<super>|B|</super>+g], &nbsp; k(u)=(1-cos u)/2,')
    eq('ρ(u)=r₀e<super>B sin u</super>, &nbsp; ρ<sub>m</sub>(u)=r₀e<super>(1-m)B sin u</super>. &nbsp; (20.1)')
    p('The sphere-directed meridian is')
    eq('d<sub>S</sub>=(1-m)R<sub>start</sub>+ρ<sub>m</sub>cos u, &nbsp; z<sub>S</sub>=ρ<sub>m</sub>sin u. &nbsp; (20.2)')
    p('The cone-directed meridian is')
    eq('d<sub>C</sub>=(1-m)(R<sub>start</sub>+ρ cos u)+mR<sub>c</sub>k(u),')
    eq('z<sub>C</sub>=(1-m)ρ sin u+mH<sub>c</sub>[1-k(u)]. &nbsp; (20.3)')
    p('Blend the two meridians and revolve them:')
    eq('d(t,u)=[1-η(t)]d<sub>S</sub>(t,u)+η(t)d<sub>C</sub>(t,u),')
    eq('z(t,u)=[1-η(t)]z<sub>S</sub>(t,u)+η(t)z<sub>C</sub>(t,u),')
    eq('T(t,u,v)=(d cos v,d sin v,z), &nbsp; X(t,u,v)=(ct,T(t,u,v)). &nbsp; (20.4)')
    p('The angles u,v are periodic modulo 2π. Controls in (20.1)-(20.3) may be prescribed as suitable time functions. For example, m(t) and η(t) can vary while the starting radii and deformation B remain fixed. Every angular seam matches because the coordinate formulas are periodic.')
    p(bold('Recovery of the earlier constructions.')+' At η=0, (20.4) is exactly the previous torus-to-sphere family. At η=1, it is exactly the previous torus-to-cone family. At m=0, both meridians coincide with the original Section 17 torus for every η. These are algebraic identities, not similarities inferred from a rendered outline.')

    page('20.1. Exact endpoints and a prescribed time cycle')
    table([
        ['Controls', 'Spatial surface image'],
        ['m=0, any η', 'Original torus, with R_start&gt;r₀ exp(|B|).'],
        ['m=1, η=0', 'Exact sphere: x²+y²+z²=r₀².'],
        ['m=1, η=1', 'Exact cone: (x²+y²)/R_c²=(1-z/H_c)², 0≤z≤H_c.'],
    ],[143,361])
    fig('unified-three-presets.png',480,'Figure 14. The three exact presets at a common spatial scale: r₀=1, B=0.55, R_start=2.6, R_c=1.5 and H_c=2. The cone is its lateral surface with an open base. Endpoint plots use suitable sphere/cone parametrizations.')
    p('A chosen clock law connects these examples:')
    eq('m(t)=[1-cos(ωt)]/2, &nbsp; η(t)=[1-sin(ωt/2)]/2, &nbsp; ω&gt;0. &nbsp; (20.5)')
    table([
        ['Time', 'm', 'η', 'Surface image'],
        ['0', '0', '1/2', 'Torus'],
        ['π/ω', '1', '0', 'Sphere'],
        ['2π/ω', '0', '1/2', 'Torus'],
        ['3π/ω', '1', '1', 'Cone'],
        ['4π/ω', '0', '1/2', 'Torus'],
    ],[126,70,70,238])
    p('With all other controls fixed, this prescribed spatial family repeats after 4π/ω. This is imposed kinematic periodicity, not a solved free-string motion. The separate marked-point law u=Ah(S(t)), v=h(S(t)) need not return with the geometry; its phase and label conditions still have to be checked.')
    p('The limiting full-angle maps cease to be one-to-one torus charts: the sphere is covered twice and the cone generator is retraced. Intermediate blends may pinch, fold or self-intersect. The cone apex is a geometric singularity, while sphere pole coordinate degeneracies can be removed with sphere charts. This construction does not demonstrate a regular embedded-torus topology change.','small')

    page('20.2. Time-history metric and GeoGebra implementation')
    p('For the ambient interval -c²dt²+dx²+dy²+dz², differentiate the actual embedding (20.4). All subscripts below denote partial derivatives holding the other parameters fixed:')
    eq('E=d<sub>u</sub><super>2</super>+z<sub>u</sub><super>2</super>, &nbsp; G=d<super>2</super>, &nbsp; K=d<sub>t</sub>d<sub>u</sub>+z<sub>t</sub>z<sub>u</sub>, &nbsp; V<super>2</super>=d<sub>t</sub><super>2</super>+z<sub>t</sub><super>2</super>. &nbsp; (20.6)')
    eq('ds<sub>ind</sub><super>2</super>=(-c<super>2</super>+V<super>2</super>)dt<super>2</super>+2K dt du+E du<super>2</super>+G dv<super>2</super>. &nbsp; (20.7)')
    p('On a regular parameter patch, d≠0 and E&gt;0. Completing the square gives')
    eq('ds<sub>ind</sub><super>2</super>=E(du+Kdt/E)<super>2</super>+Gdv<super>2</super>+[-c<super>2</super>+V<super>2</super>-K<super>2</super>/E]dt<super>2</super>.')
    p('Consequently, this induced metric is Lorentzian precisely when')
    eq('V<super>2</super>-K<super>2</super>/E&lt;c<super>2</super>. &nbsp; (20.8)')
    p('A clock animation need not obey this speed condition. Noninjective maps, pinches, and singular limits also prevent interpreting the whole rendered image as one regular spacetime manifold. If B(t) crosses zero, the |B| in R_start can introduce a corner; a smooth radius bound as in (18.7), or a piecewise-smooth treatment, must be specified when time derivatives are required.')
    p('This model has two surface coordinates plus time: a '+bold('2+1-dimensional geometric history')+' represented with four ambient coordinates. A general 3+1-dimensional physical spacetime would require another independent spatial coordinate as well as field equations and consistency conditions. No such completion is established here.')
    h('Saved construction and controls')
    p('The file <b>geogebra_torus_sphere_cone_time_3D.ggb</b> implements (20.1)-(20.5). preset=0,1,2 selects torus, sphere, cone. drive=0 uses manual controls m_0 and eta_0; drive=1 uses the clock t_c. The cone dimensions are height and width in units r₀. The file shows a native sphere or a separately parametrized cone at the exact endpoint, avoiding the limiting charts\' repeated coverage.')
    p('The GeoGebra clock is dimensionless. Physical time may be assigned as t=t₀t_c with t₀&gt;0; its omega control then represents ωt₀. The saved marked-point rule is S=1+t_c. Optional tension_ratio=tension_floor+(1-m)² is the effective T_s/T₀ readout from Section 19, not a solution for the geometry or the string. Exact presets may be preferable to slider animation, which can sample near the endpoint times.')
    p('create_unified_space_time_geogebra.py generates the native file. Its 1,780 checks verify angular seams, all three presets, recovery of both earlier morph families, cone height range, and the induced time-history metric, determinant and signature. The file was also opened in GeoGebra and the presets and driven clock were checked. The mathematical guide is geogebra_torus_sphere_cone_time_README.txt.','small')

    from near_sphere_observations import append_near_sphere_sections
    append_near_sphere_sections(story=story,p=p,h=h,eq=eq,fig=fig,table=table,tmp=tmp)

    from meridian_parallel_extension import append_curve_sections
    append_curve_sections(story=story,p=p,h=h,eq=eq,fig=fig,table=table,tmp=tmp)

    page('20.8. Reversing the deformation: sphere to torus')
    p(bold('Starting from the sphere and reversing the prescribed deformation produces the torus.')+' The unified model contains both exact shapes as different parameter states. Reversing the order of those states is allowed by the coordinate construction; it does not require identifying their topologies.')
    p('For example, hold η=0 and the other geometric controls fixed, and let a progress parameter λ increase from 0 to 1:')
    eq('m=1-λ, &nbsp; η=0, &nbsp; 0≤λ≤1.')
    p('At λ=0 the image is the exact sphere. At λ=1 it is the original torus. This retraces the sphere-directed branch (20.2) in reverse. Alternatively, continuing the driven clock (20.5) takes the sphere at t=π/ω to the torus at t=2π/ω, along the prescribed coupled-control path.')
    p(bold('A family containing both shapes is different from one surface containing the other.')+' The endpoint identities establish that the model includes sphere and torus states, and the parameter path connects them. They do not establish that an individual torus surface contains a sphere surface as a subset, or that the two surfaces have the same topology.')
    p('Opening or closing the torus hole cannot occur through a deformation that remains a smooth family of regular embedded closed surfaces throughout. The construction allows singular, pinched, or self-intersecting intermediate stages and noninjective parametrizations. The sphere endpoint itself is a smooth surface when described with suitable sphere charts, even though the limiting torus-angle map has repeated coverage and pole degeneracies.')
    p(bold('Formal interpretation.')+' The model connects sphere and torus states through a reversible prescribed deformation, allowing singular or noninjective intermediate stages. Here reversible means that the parameter path can be traversed in either direction; no dynamical time-reversal law is derived.')
