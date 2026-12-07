"""Section 18: time slices, evolving frame parameters, metrics, and sphere maps.

Copyright (c) 2026 Shaimaa Said Soltan. Software: MIT; research content: CC BY 4.0.
"""
import math
import numpy as np
import matplotlib.pyplot as plt
from reportlab.platypus import PageBreak


def make_time_figures(tmp):
    purple, teal, orange = '#8a6db3', '#267d80', '#c46d34'
    u, v = np.meshgrid(np.linspace(0, 2*np.pi, 55), np.linspace(0, 2*np.pi, 65))
    fig = plt.figure(figsize=(8, 2.6))
    for j, b in enumerate((-.55, 0, .55)):
        ax = fig.add_subplot(1, 3, j+1, projection='3d')
        rho = np.exp(b*np.sin(u)); r = 2.6
        ax.plot_surface((r+rho*np.cos(u))*np.cos(v),
                        (r+rho*np.cos(u))*np.sin(v), rho*np.sin(u),
                        color=purple, linewidth=0, antialiased=True)
        ax.set(xlim=(-4.4, 4.4), ylim=(-4.4, 4.4), zlim=(-2, 2))
        ax.set_box_aspect((1, 1, .5)); ax.view_init(30, 35); ax.set_axis_off()
        ax.set_title(f'time slice {j+1}: B = {b:g}', fontsize=10)
    fig.tight_layout(); fig.savefig(tmp/'time-torus-slices.png', dpi=230, bbox_inches='tight'); plt.close(fig)

    u = np.linspace(0, 2*np.pi, 500)
    fig, axes = plt.subplots(1, 2, figsize=(8, 2.7))
    for b, col in zip((-.55, 0, .55), (teal, orange, purple)):
        r = np.exp(b*np.sin(u))
        axes[0].plot(2.6+r*np.cos(u), r*np.sin(u), color=col, label=f'B={b:g}')
    for r, col in zip((2.2, 2.8, 3.4), (teal, orange, purple)):
        rho = np.exp(.4*np.sin(u))
        axes[1].plot(r+rho*np.cos(u), rho*np.sin(u), color=col, label=f'R/r0={r:g}')
    for ax in axes:
        ax.set_aspect('equal'); ax.grid(alpha=.15); ax.legend(fontsize=8)
        ax.set(xlabel='Radial distance / r0', ylabel='Height / r0')
    axes[0].set_title('B changes the meridian shape', fontsize=10)
    axes[1].set_title('R moves the meridian outward', fontsize=10)
    fig.tight_layout(); fig.savefig(tmp/'time-radius-cases.png', dpi=230, bbox_inches='tight'); plt.close(fig)

    t = np.linspace(0, 1, 900)
    a = 1+.2*np.sin(2*np.pi*t); b = .4*np.cos(2*np.pi*t); phase = 2*np.pi*t
    z = math.e*(a+1j*b)+np.exp(math.pi+b*np.sin(a*phase))*np.exp(-1j*a*phase)
    w = z/math.exp(math.pi)  # Dimensionless display coordinate with explicit scale.
    den = 1+abs(w)**2
    sphere = np.array([2*w.real/den, 2*w.imag/den, (abs(w)**2-1)/den])
    fig = plt.figure(figsize=(8, 2.8)); ax = fig.add_subplot(121)
    ax.plot(w.real, w.imag, color=teal); ax.scatter([w[0].real], [w[0].imag], color=orange, s=25)
    ax.set_aspect('equal'); ax.grid(alpha=.15); ax.set(xlabel='Re W', ylabel='Im W', title='Moving A(t), B(t) in the plane')
    ax3 = fig.add_subplot(122, projection='3d')
    p, q = np.meshgrid(np.linspace(0, 2*np.pi, 24), np.linspace(0, np.pi, 14))
    ax3.plot_wireframe(np.cos(p)*np.sin(q), np.sin(p)*np.sin(q), np.cos(q), color='#aaaaaa', lw=.35, alpha=.5)
    ax3.plot(*sphere, color=teal, lw=2); ax3.scatter(*sphere[:, 0], color=orange, s=25)
    ax3.set_box_aspect((1, 1, 1)); ax3.set_axis_off(); ax3.set_title('The corresponding sphere trajectory', fontsize=10)
    fig.tight_layout(); fig.savefig(tmp/'time-planar-sphere.png', dpi=230, bbox_inches='tight'); plt.close(fig)


def append_time_sections(*, story, p, h, eq, fig, table, tmp):
    make_time_figures(tmp)

    def page(title):
        story.append(PageBreak()); h(title)

    page('18. Time as a stack of torus surfaces')
    p('This section introduces an explicit time extension of Section 17. The author\'s phrase <i>stacked torus</i> means a continuous family of torus surfaces indexed by time, not a pile of surfaces translated along an existing spatial axis. The underlying parameter space is I × T², with coordinates (t,u,v), where I is a time interval and each angle is taken modulo 2π. It has two spatial dimensions and one temporal dimension.')
    p('Ordinary relativistic spacetime has three spatial dimensions and one temporal dimension [5]. Here the torus surface is a two-dimensional spatial model embedded in three-dimensional space. Adding its time coordinate gives a three-dimensional history in a four-coordinate ambient representation. No identification with the full physical spacetime is assumed.')
    eq('H(t) := h(S(t)) = S(t) ln S(t)/π, &nbsp; S(t) &gt; 0. &nbsp; (18.1)')
    p('S(t) specifies how the author\'s folding or dimensionality parameter is driven by time; it is an additional choice, not a consequence of h. Assume the functions used below are smooth unless a piecewise-smooth example is stated. All angles and A, B, S are dimensionless. Let ℓ be a fixed length unit, r₀ = ℓe<super>π</super>, and let c &gt; 0 have units of length/time. Setting ℓ = 1 recovers the earlier numerical coordinates.')
    eq('ρ(u,t) = r₀ exp[B(t) sin u], &nbsp; d(u,t) = R(t)+ρ(u,t)cos u. &nbsp; (18.2)')
    eq('T(t,u,v) = (d cos v, d sin v, ρ sin u), &nbsp; X(t,u,v) = (ct,T(t,u,v)). &nbsp; (18.3)')
    p('At each fixed time, require R(t) &gt; r₀ exp(|B(t)|). The proof of Proposition 17.1 then applies to that slice: both angular seams match and the surface is a regular embedded torus. Its shape may evolve without changing its torus topology.')
    fig('time-torus-slices.png', 480, 'Figure 9. Three time slices, shown separately at a common scale: r₀ = 1, R = 2.6 and B = -0.55, 0, 0.55. These are snapshots of a possible history, not three extra spatial translations.')

    page('18.0. Overview: stacked torus equations at a glance')
    p('The model can be extended into a continuous <b>stack of torus surfaces</b>, with each surface representing one time slice. A torus surface has two spatial coordinates, so adding time gives a <b>2+1-dimensional model</b>. Ordinary relativistic spacetime has three spatial dimensions and one time dimension [5].')
    p('Using the Section 17 construction, and taking the length unit ℓ = 1 for this overview, define')
    eq('ρ(u,t)=e<super>π+B(t)sin u</super>, &nbsp; R(t)&gt;e<super>π+|B(t)|</super>.')
    eq('X(t,u,v) = (ct, [R(t)+ρ(u,t)cos u]cos v,')
    eq('[R(t)+ρ(u,t)cos u]sin v, ρ(u,t)sin u).')
    p('Here u and v are the two independent periodic angles, and t labels the time slices. The factor c converts time into length units; the temporal direction remains distinct from the spatial directions.')
    p('<b>Fixed B and R:</b> every slice has the same torus geometry, while points can move around it. <b>Time-dependent B(t) or R(t):</b> the torus itself changes shape or size. The clock law S(t) specifies how the folding parameter depends on time.')
    eq('h(S)=S ln(S)/π, &nbsp; u(t)=A h(S(t)), &nbsp; v(t)=h(S(t)), &nbsp; A ∈ ℝ.')
    p('For the demonstration A=9, this is u(t)=9h(S(t)). On fixed geometry, Δh=2πk returns both angles and hence the spatial position. For general fixed real A, require both Δh∈2πℤ and AΔh∈2πℤ. The return occurs at a later time and is therefore a different spacetime event. Section 18.6 treats the more general return conditions.')
    p('A further ingredient makes the stack a spacetime geometry rather than only a sequence of shapes: a rule for measuring intervals. One possible mathematical choice is')
    eq('ds<super>2</super>=-c<super>2</super>dt<super>2</super>+ρ<super>2</super>[1+B(t)<super>2</super>cos<super>2</super>u]du<super>2</super>')
    eq('+[R(t)+ρ cos u]<super>2</super>dv<super>2</super>.')
    p('This defines a toroidal spatial geometry evolving through time. It is a proposed extension of the model; a physical spacetime interpretation would require evolution equations for B(t) and R(t), together with their relationship to matter and energy. For a changing surface, this prescribed metric must also be distinguished from the metric inherited from its ambient embedding, as derived in Sections 18.4-18.5.')

    page('18.1. Case map: which parameter changes what?')
    p('The roles must be separated: A selects the meridian phase of a tracked point; B shapes the meridian; R sets its distance from the revolution axis. In the planar frame, A and B also set the point\'s shift. Making a frame label time-dependent extends the earlier fixed-label interpretation.')
    table([
        ['Case', 'Choice', 'Geometric interpretation'],
        ['I: reference', 'A=A₀, B=0, R=R₀', 'A point moves on a fixed torus with a circular tube.'],
        ['II: fixed B', 'A=A₀, B=B₀, R=R₀', 'A fixed deformed tube; A₀H(t) and H(t) drive motion.'],
        ['III: B(t), fixed R', 'A=A₀, B=B(t), R=R₀', 'Tube shape changes; its reference meridian centre stays at R₀. Requires a uniform radius bound.'],
        ['IV: B(t), coupled R(t)', 'A=A₀; R determined from B(t)', 'Tube deforms and moves outward/inward according to the chosen radius rule.'],
        ['V: A(t), fixed geometry', 'A=A(t), B=B₀, R=R₀', 'Changes the tracked point\'s angular motion; the torus shape stays fixed.'],
        ['VI: A(t) and R(t)', 'A=A(t), B=B₀', 'Changes angular motion and major radius; meridian shape remains fixed.'],
        ['VII: A(t), B(t), fixed R', 'A=A(t), B=B(t), R=R₀', 'Changes motion and tube shape, with the revolution centre radius held fixed.'],
        ['VIII: all three vary', 'A=A(t), B=B(t), R=R(t)', 'Changes motion, tube shape, and major radius; these laws may be independent or coupled.'],
    ], [103, 150, 251])
    p('<b>Terminology correction.</b> In the present model, A(t) does not itself change the shape of the torus\'s tube. When A(t) and B(t) both vary, B(t) supplies the shape change and A(t) supplies the changing trajectory. A shape dependence on A would be an additional model choice, not an implication of (18.2).')
    p('The two requested alternatives for R are therefore both valid: hold R constant if the whole interval satisfies the bound, or prescribe R(t) independently or through B(t). The equations below spell out those options.')

    page('18.2. B(t): tube deformation and choices for R(t)')
    eq('ρ(π/2,t) = r₀e<super>B(t)</super>, &nbsp; ρ(3π/2,t) = r₀e<super>-B(t)</super>, &nbsp; ρ(0,t) = ρ(π,t) = r₀. &nbsp; (18.4)')
    p('Positive B expands the upper meridian radius and contracts the lower one; negative B reverses this deformation. B = 0 gives a circle. The ratio of the maximum to minimum polar radius is exp(2|B|). These statements describe the sequence of shapes, not a material stretching law. R changes the position of the meridian relative to the revolution axis, rather than directly changing its polar shape.')
    fig('time-radius-cases.png', 480, 'Figure 10. Independent geometric roles of B and R. Left: B varies at fixed R/r₀ = 2.6. Right: R varies at fixed B = 0.4. In both panels, curves are meridian sections, and the revolution axis has radial coordinate zero.')
    h('Fixed R: bounded deformation')
    eq('|B(t)| ≤ M &nbsp; on I, &nbsp; R₀ &gt; r₀e<super>M</super>. &nbsp; (18.5)')
    p('For example, B(t)=b sin(ωt), R₀=r₀(e<super>|b|</super>+g), with g&gt;0. A(t) may be fixed or variable. If B is unbounded on I, no finite fixed R can satisfy this sufficient global bound for the entire interval.')
    h('Coupled R: maintain a positive gap')
    eq('R(t) = r₀[e<super>|B(t)|</super>+g], &nbsp; g &gt; 0. &nbsp; (18.6)')
    p('This is a convenient rule, not a derived physical law. It makes R(t)-max<sub>u</sub>ρ(u,t)=r₀g. Since |B(t)| may have a corner at a zero crossing, a smooth alternative is')
    eq('R(t) = r₀{exp[√(B(t)<super>2</super>+ε<super>2</super>)]+g}, &nbsp; ε &gt; 0. &nbsp; (18.7)')
    p('An independent smooth R(t) is equally admissible if the pointwise inequality R(t)&gt;r₀exp(|B(t)|) is checked. The inequality preserves regular torus slices; it does not by itself impose a relativistic speed bound.')

    page('Worked case: fixed A and time-dependent B(t)')
    p('This worked case collects the evolving-torus equations for any fixed real A, with B replaced by B(t). Use the length unit ℓ = 1, choose constants g&gt;0 and c&gt;0, and define')
    eq('H(t) := h(S(t)) = S(t)ln S(t)/π, &nbsp; S(t)&gt;0.')
    p('The angles and radii along the tracked point are')
    eq('u<sub>A</sub>(t)=AH(t), &nbsp; v(t)=H(t), &nbsp; A ∈ ℝ,')
    eq('ρ<sub>A</sub>(t)=e<super>π+B(t)sin(AH(t))</super>, &nbsp; R(t)=e<super>π</super>[e<super>|B(t)|</super>+g].')
    p('Its trajectory through the torus stack is Γ<sub>A</sub>(t)=(ct,x<sub>A</sub>(t),y<sub>A</sub>(t),z<sub>A</sub>(t)), where')
    eq('x<sub>A</sub>(t)=[R(t)+ρ<sub>A</sub>(t)cos(AH(t))]cos H(t),')
    eq('y<sub>A</sub>(t)=[R(t)+ρ<sub>A</sub>(t)cos(AH(t))]sin H(t),')
    eq('z<sub>A</sub>(t)=ρ<sub>A</sub>(t)sin(AH(t)).')
    p('The <b>whole torus at time t</b> instead uses independent angles u and v:')
    eq('ρ(u,t)=e<super>π+B(t)sin u</super>,')
    eq('X(t,u,v)=(ct, [R(t)+ρ(u,t)cos u]cos v,')
    eq('[R(t)+ρ(u,t)cos u]sin v, ρ(u,t)sin u).')
    p('The positive gap g ensures R(t)-max<sub>u</sub>ρ(u,t)=e<super>π</super>g&gt;0 at every time. Substituting u=AH(t), v=H(t) into X gives Γ<sub>A</sub>. Thus the single trajectory and the two-angle surface are distinct objects.')
    p('<b>Exact spatial returns.</b> It is sufficient that both angular increments are multiples of 2π and B(t₂)=B(t₁). For this coupled radius rule, equality of B also gives R(t₂)=R(t₁). Angular synchronization alone generally does not suffice when B changes. If R is chosen independently, its endpoint values must be checked separately. A return at a later time remains a different spacetime event.')
    p('<b>Smooth evolution.</b> Smooth B(t) can still produce a corner in R(t) through |B(t)| at a zero crossing. With fixed ε&gt;0, a smooth alternative is')
    eq('R(t)=e<super>π</super>{exp[√(B(t)<super>2</super>+ε<super>2</super>)]+g}.')
    p('This alternative also lies strictly above the maximum tube radius. For smooth B(t), it gives smooth R(t) and retains the same sufficient return test. These are radius choices for the geometric model, not physical evolution equations.')

    page('18.3. A(t): trajectories on fixed or evolving slices')
    p('For any real-valued A(t), define the moving point by substituting its angles into the surface. The value 9 in the GeoGebra demonstration is only one constant example.')
    eq('q(t) = A(t)H(t), &nbsp; u(t)=q(t), &nbsp; v(t)=H(t). &nbsp; (18.8)')
    eq('ρ<sub>A</sub>(t) = r₀ exp[B(t) sin q(t)], &nbsp; Γ(t) = (ct,T(t,q(t),H(t))). &nbsp; (18.9)')
    eq('x(t) = [R(t)+ρ<sub>A</sub>(t)cos q(t)]cos H(t),')
    eq('y(t) = [R(t)+ρ<sub>A</sub>(t)cos q(t)]sin H(t), &nbsp; z(t)=ρ<sub>A</sub>(t)sin q(t).')
    p('With fixed B and R, varying A changes which meridian angles the point visits and its angular speed, while the full two-angle surface stays unchanged. With B(t) varying, it also samples a deforming meridian. With R(t) varying, the reference meridian centre moves radially as well. These effects can be switched on independently, as in Cases V-VIII.')
    eq('H′ = [ln S(t)+1]S′(t)/π, &nbsp; q′ = A′H + AH′. &nbsp; (18.10)')
    eq('d[ln ρ<sub>A</sub>]/dt = B′ sin q + B cos q · q′. &nbsp; (18.11)')
    p('Primes denote derivatives with respect to t. Equation (18.11) separates deformation of the surface (the B′ term) from motion through its existing radial profile (the q′ term). Even on a fixed deformed torus, the radius sampled by a moving point can change without the torus itself changing shape.')
    h('A concrete family of choices')
    eq('A(t)=A₀+a sin(ωt), &nbsp; B(t)=B₀+b cos(ωt). &nbsp; (18.12)')
    p('A fixed admissible radius is R₀=r₀[e<super>|B₀|+|b|</super>+g]. Alternatively use (18.7), or an independent bounded R(t) whose minimum exceeds r₀exp(|B₀|+|b|). The clock S(t) remains a separate law; for example S(t)=1+t/t₀ for t≥0 and t₀&gt;0.')
    p('<b>Seam caution.</b> Replacing sin u by sin(A(t)u) in the whole surface is not the same operation as tracking u=A(t)H(t). For general real A(t), sin(A(t)(u+2π)) differs from sin(A(t)u), so that proposed shape law fails the angular seam condition. No such replacement is made here.')

    page('18.4. The metric on the torus stack')
    p('The factor c converts time units into length units; it does not convert time into a spatial direction. A negative temporal term distinguishes the Lorentzian metric from a positive-definite spatial metric. No value of c or physical light-speed interpretation is derived by this construction.')
    eq('ρ<sub>u</sub> = ρB(t)cos u, &nbsp; E = |T<sub>u</sub>|<super>2</super> = ρ<super>2</super>[1+B(t)<super>2</super>cos<super>2</super>u],')
    eq('F = T<sub>u</sub>·T<sub>v</sub> = 0, &nbsp; G = |T<sub>v</sub>|<super>2</super> = [R(t)+ρ cos u]<super>2</super>. &nbsp; (18.13)')
    p('At a fixed t these coefficients give the induced spatial metric E du²+G dv². One possible spacetime metric on the parameter stack is then prescribed as')
    eq('ds<sub>stack</sub><super>2</super> = -c<super>2</super>dt<super>2</super> + E du<super>2</super> + G dv<super>2</super>. &nbsp; (18.14)')
    p('Because c², E and G are positive, (18.14) has one negative and two positive directions. Its time-dependent coefficients allow spatial geometry to evolve while choosing zero time-space cross terms in these coordinates. This is an explicit metric choice, not automatically the metric inherited from the ambient embedding (ct,T).')
    h('Motion through the stack')
    eq('ds<sub>stack</sub><super>2</super>/dt<super>2</super> = -c<super>2</super> + E q′<super>2</super> + G H′<super>2</super>. &nbsp; (18.15)')
    p('The coefficients are evaluated at u=q(t), v=H(t). A tracked path is timelike in this chosen metric only if E q′²+G H′²&lt;c²; equality gives a null path. An arbitrarily fast slider law need not meet that condition. Proper time along a timelike path is dτ = √[1-(E q′²+G H′²)/c²]dt.')
    p('The torus time slices are two-dimensional Riemannian surfaces. Their stack equipped with (18.14) is a 2+1-dimensional Lorentzian model. It has not been shown to satisfy Einstein\'s equations, to represent matter or energy, or to provide a string-theoretic dynamics. Closed curves and torus geometry alone do not establish those physical interpretations.')

    page('18.5. Metric inherited from an evolving embedding')
    p('If instead the ambient four-coordinate space is assigned the metric -c²dt²+dx²+dy²+dz², differentiate the actual embedding (18.3). Primes denote ordinary derivatives with respect to t. All partial time derivatives below hold u and v fixed; they are distinct from the total derivative along Γ.')
    eq('dT = T<sub>t</sub>dt + T<sub>u</sub>du + T<sub>v</sub>dv, &nbsp; ρ<sub>t</sub>=ρB′(t)sin u. &nbsp; (18.16)')
    eq('V<super>2</super> := |T<sub>t</sub>|<super>2</super> = R′<super>2</super>+2R′ρ<sub>t</sub>cos u+ρ<sub>t</sub><super>2</super>,')
    eq('K := T<sub>t</sub>·T<sub>u</sub> = R′(ρ<sub>u</sub>cos u-ρ sin u)+ρ<sub>t</sub>ρ<sub>u</sub>,')
    eq('T<sub>t</sub>·T<sub>v</sub> = 0. &nbsp; (18.17)')
    p('The time and meridian derivatives lie in the same meridian plane, whereas T<sub>v</sub> is perpendicular to it. Expanding the ambient interval therefore gives')
    eq('ds<sub>ind</sub><super>2</super> = (-c<super>2</super>+V<super>2</super>)dt<super>2</super> + 2K dt du + E du<super>2</super> + G dv<super>2</super>. &nbsp; (18.18)')
    p('This formula includes the displacement of the changing surface itself. V is the speed of a fixed-(u,v) surface label in the ambient spatial coordinates; that label is not automatically a material particle. A deformation history must satisfy a further condition if this inherited metric is to remain Lorentzian:')
    eq('V<super>2</super>-K<super>2</super>/E &lt; c<super>2</super>. &nbsp; (18.19)')
    p('To see this, complete the square: ds²=E(du+Kdt/E)²+Gdv²+[-c²+V²-K²/E]dt². Thus (18.19) is necessary and sufficient for one negative direction. The stronger inequality V²&lt;c² is sufficient. The torus radius-gap condition alone does not imply either speed condition.')
    h('Meaning of “reduces exactly”')
    p('If B and R are constant, then ρ<sub>t</sub>=0 and R′=0, so V=K=0. Equation (18.18) becomes precisely (18.14), with the same E and G. The moving point can still have nonzero q′ and H′; the <i>surface</i> has stopped deforming, not the trajectory. Varying A(t) alone changes that trajectory and does not create explicit time dependence in the surface metric.')

    page('Geometric interpretation: shape, radius, and a fixed surface')
    p('<font name="TNRB">B(t) changes the shape of the torus\'s tube, while R(t) changes its distance from the central axis.</font> In the length unit ℓ=1, the meridian radius is')
    eq('ρ(u,t)=e<super>π+B(t)sin u</super>.')
    p('At each time:')
    p('• At u=π/2, the radius is e<super>π+B(t)</super>.')
    p('• At u=3π/2, it is e<super>π-B(t)</super>.')
    p('• At u=0,π, it remains e<super>π</super>.')
    p('Increasing positive B(t) expands the upper part of the meridian and contracts the lower part. Negative B(t) reverses this deformation. At B(t)=0, the meridian is a circle. This describes a sequence of shapes; interpreting it as stretching material requires specifying how material points move.')
    p('The major radius R(t) controls how far the tube\'s reference meridian centre sits from the axis of revolution. Increasing R(t) moves the tube outward. With the chosen rule')
    eq('R(t)=e<super>π</super>[e<super>|B(t)|</super>+g], &nbsp; g&gt;0,')
    p('the major radius follows the deformation so the surface retains a clear central opening. That coupling is a construction choice.')
    p('<font name="TNRB">“It reduces exactly to the displayed metric”</font> means the following algebraic simplification. Write the spatial surface as T(t,u,v). A small displacement is')
    eq('dT=T<sub>t</sub>dt+T<sub>u</sub>du+T<sub>v</sub>dv.')
    p('If B and R are constant, the surface has no explicit time dependence:')
    eq('T<sub>t</sub>=0.')
    p('Consequently, the extra dt², dt du and dt dv contributions from surface deformation vanish. In this axisymmetric family the dt dv cross term is already zero, even during deformation. Using')
    eq('|T<sub>u</sub>|<super>2</super>=ρ<super>2</super>(1+B<super>2</super>cos<super>2</super>u), &nbsp; |T<sub>v</sub>|<super>2</super>=(R+ρ cos u)<super>2</super>,')
    eq('T<sub>u</sub>·T<sub>v</sub>=0,')
    p('the induced metric becomes precisely')
    eq('ds<super>2</super>=-c<super>2</super>dt<super>2</super>+ρ<super>2</super>(1+B<super>2</super>cos<super>2</super>u)du<super>2</super>+(R+ρ cos u)<super>2</super>dv<super>2</super>.')
    p('<font name="TNRB">Points can still move around this fixed torus:</font> their coordinates u(t) and v(t) change, even though the surface itself stays unchanged.')

    page('18.6. Exact returns with time-dependent parameters')
    p('An exact spatial return compares positions at t₁ and t₂. It is never the same spacetime event when t₂≠t₁, because the first coordinate ct differs. Angular return and geometric return must be checked separately.')
    eq('H(t₂)-H(t₁) ∈ 2πℤ, &nbsp; q(t₂)-q(t₁) ∈ 2πℤ. &nbsp; (18.20)')
    p('If B(t₂)=B(t₁) and R(t₂)=R(t₁), the two times have the same surface map; then (18.20) is necessary and sufficient for the tracked torus point to have the same spatial position, by injectivity of Proposition 17.1. If the two surfaces differ, coincident positions may still occur, but (18.20) alone is neither a complete test nor a general guarantee.')
    h('Constant A on fixed geometry')
    eq('ΔH = 2πn, &nbsp; AΔH = 2πm, &nbsp; m,n ∈ ℤ. &nbsp; (18.21)')
    p('For A=p/q in lowest terms, q&gt;0, the least positive phase increment returning both angles is 2πq, including A=0 with q=1. For irrational A there is no nonzero exact angular return. If H continuously traverses an unbounded interval, that irrational-slope trajectory is dense on the fixed torus. These statements concern the two-angle lift; the planar cycle of Section 13 needs only AΔH∈2πℤ and returns for every nonzero real A.')
    h('A(t), B(t), and a constructed endpoint return')
    p('Periodicity of A(t) and B(t) alone is insufficient because q=A(t)H(t) also involves the clock. For a constructive common return, choose a time period P&gt;0, an integer n&gt;0 and S(t)≥1 implicitly by')
    eq('H(t)=2πnt/P, &nbsp; t≥0; &nbsp; A(t)=p/n+a sin(2πt/P),')
    eq('B(t)=B₀+b sin(2πt/P), &nbsp; p ∈ ℤ. &nbsp; (18.22)')
    p('Take either a valid fixed R or a rule R=R(B). Then H(0)=0, H(P)=2πn, q(0)=0 and q(P)=2πp, while B and R reset. The point therefore returns spatially at P even though both frame parameters can vary in between. On S≥1, h is strictly increasing and unbounded, so the implicit clock exists uniquely.')
    p('This example proves an endpoint return from t=0 to P. It does not generally make the entire trajectory P-periodic: q(t+P)-q(t)=2πnA(t), which need not be an integer multiple of 2π at intermediate times. This distinction prevents a single verified return from being mistaken for full periodic dynamics.')

    page('18.7. A(t) and B(t) directly in the complex frame')
    p('<font name="TNRB">Making both frame coordinates time-dependent directly in the complex-plane formula</font> gives')
    eq('Z(t)=e[A(t)+iB(t)]+e<super>π+B(t)sin(q(t))</super>e<super>-iq(t)</super>,')
    eq('q(t)=A(t)S(t)ln S(t)/π, &nbsp; S(t)&gt;0. &nbsp; (18.23)')
    p('Here:')
    p('• e[A(t)+iB(t)] is the <font name="TNRB">moving frame-of-reference shift</font>.')
    p('• e<super>π+B(t)sin q(t)</super> is the changing radius around that shift.')
    p('• -q(t) is the rotation angle.')
    p('<font name="TNRB">No torus major radius R(t) is needed for this planar model.</font> Because the centre now moves, a complete angular cycle alone generally does not return Z(t) to its previous position.')
    p('This also gives a direct connection to the <font name="TNRB">Riemann sphere through stereographic projection</font>. Write Z(t)=x(t)+iy(t), using dimensionless coordinates. Its corresponding point on the unit sphere is')
    eq('P(t) = (2x(t)/(1+|Z(t)|<super>2</super>), &nbsp; 2y(t)/(1+|Z(t)|<super>2</super>),')
    eq('(|Z(t)|<super>2</super>-1)/(1+|Z(t)|<super>2</super>)). &nbsp; (18.24)')
    p('These coordinates satisfy')
    eq('P₁(t)<super>2</super>+P₂(t)<super>2</super>+P₃(t)<super>2</super>=1.')
    p('Thus <font name="TNRB">the evolving complex point becomes a trajectory on the Riemann sphere</font>, with the point at infinity corresponding to the north pole.')
    p('This establishes a spherical representation of Z(t). A single chosen trajectory does not establish that the model covers the entire sphere; that would require analysing the range of the allowed A,B,S values and including infinity.')
    p('The scaled coordinate W and its explicit forward and inverse relations with P₁,P₂,P₃ are given on the following page.')

    page('W and sphere coordinates: forward and inverse maps')
    p('To retain a freely chosen display scale, define the <font name="TNRB">scaled complex coordinate</font>')
    eq('W(t)=Z(t)/κ=ξ(t)+iη(t), &nbsp; κ&gt;0,')
    eq('ξ(t)=Re Z(t)/κ, &nbsp; η(t)=Im Z(t)/κ.')
    p('For this page, let (P₁,P₂,P₃) denote the sphere image of W. Choosing κ=1 gives W=Z and recovers (18.24). For a different κ, the same planar point generally has a different sphere image, so the scale must be stated.')
    eq('P₁(t)=2 Re W(t)/(1+|W(t)|<super>2</super>),')
    eq('P₂(t)=2 Im W(t)/(1+|W(t)|<super>2</super>),')
    eq('P₃(t)=(|W(t)|<super>2</super>-1)/(1+|W(t)|<super>2</super>). &nbsp; (18.24a)')
    p('The <font name="TNRB">inverse relation</font>, away from the north pole, is')
    eq('W(t)=[P₁(t)+iP₂(t)]/[1-P₃(t)], &nbsp; P₃(t)≠1,')
    eq('Z(t)=κ[P₁(t)+iP₂(t)]/[1-P₃(t)]. &nbsp; (18.24b)')
    p('Indeed, P₁+iP₂=2W/(1+|W|²) and 1-P₃=2/(1+|W|²), so their quotient is W. Also, with s=|W|², the unit-sphere identity follows from 4s+(s-1)²=(s+1)². The point W=0 maps to (0,0,-1); infinity corresponds to the north pole (0,0,1), where the finite-coordinate inverse is undefined.')
    fig('time-planar-sphere.png', 430, 'Figure 11. A moving-frame example and its sphere representation using W=Z/κ, κ=e^π: H=2πt, A=1+0.2sin(2πt), B=0.4cos(2πt), 0≤t≤1. The example has an endpoint return; neither curve fills its whole surface.')
    p('Uppercase W here is the scaled planar coordinate. It is distinct from the lowercase w used for the Weierstrass sphere image in Section 18.8.','small')

    page('18.8. Torus-to-sphere maps and limits of interpretation')
    p('The Riemann sphere is a genus-zero surface, whereas each regular torus slice has genus one. Their Euler characteristics are 2 and 0, respectively. Changing B and R while retaining regular embedded torus slices does not remove the handle. A time stack also has three parameter dimensions, rather than the sphere\'s two. Neither construction identifies the stack with a Riemann sphere.')
    h('A separate branched mapping of each time slice')
    p('Choose an auxiliary complex structure τ with Im τ&gt;0 and put ζ=(u+τv)/(2π). The angular seams identify ζ with ζ+1 and ζ+τ. The Weierstrass elliptic function for this lattice gives the standard map [6,7]')
    eq('℘: ℂ/(ℤ+τℤ) → ℂ ∪ {∞}, &nbsp; w=℘(ζ;τ). &nbsp; (18.25)')
    p('This is a degree-two branched map: it identifies ζ with -ζ and has four branch points. A torus trajectory therefore maps to')
    eq('w(t)=℘([q(t)+τH(t)]/(2π);τ). &nbsp; (18.26)')
    p('The choice of τ is additional data. In general ζ is an auxiliary angular complex coordinate; no claim is made that it is conformal for the induced metric of the deformed torus. Relating τ to that metric requires a separate conformal-coordinate construction. A sphere-image return can identify two different torus points and therefore does not establish a torus return.')
    h('What is established and what remains a proposal')
    p('The displayed equations define a smooth time-indexed family under their stated bounds, distinguish moving points from changing shapes, derive two different metric choices, and give explicit sufficient returns. They also provide two distinct sphere connections: stereographic representation of a planar point and a branched map of an auxiliary complex torus. A physical evolution law for A,B,R,S, a matter model, and a connection to string dynamics remain to be supplied. Similarity of periodic geometry does not prove those physical identifications.')
    p('<b>[5]</b> Max Planck Institute for Gravitational Physics, Einstein Online, “spacetime”. <link href="https://www.einstein-online.info/en/explandict/spacetime/" color="#245e84">Einstein Online glossary</link>.','small')
    p('<b>[6]</b> Yum-Tong Siu, <i>Elliptic Functions (Approach of Weierstrass)</i>, Math 213a, Harvard University, Fall 2024, PDF p. 27 (two-sheeted sphere covering and branch points). <link href="https://people.math.harvard.edu/~siu/math213a/elliptic_function_weierstrass_approach_oct8_2024.pdf" color="#245e84">Lecture notes</link>.','small')
    p('<b>[7]</b> NIST Digital Library of Mathematical Functions, Sections 23.2 and 23.20, Weierstrass elliptic functions and complex tori. <link href="https://dlmf.nist.gov/23.20" color="#245e84">DLMF 23.20</link>. The remaining formulas in Section 18 are explicit constructions and calculations for this note.','small')
