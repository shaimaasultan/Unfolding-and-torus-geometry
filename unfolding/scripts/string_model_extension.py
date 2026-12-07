"""Section 19: proposed classical string embedding on the torus stack.

Copyright (c) 2026 Shaimaa Said Soltan. Code: MIT; research content: CC BY 4.0.
"""
import numpy as np
import matplotlib.pyplot as plt
from reportlab.platypus import PageBreak


def string_figure(tmp):
    fig = plt.figure(figsize=(8, 2.6))
    u,v=np.meshgrid(np.linspace(0,2*np.pi,45),np.linspace(0,2*np.pi,55))
    def xyz(u,v):
        rho=np.exp(.3*np.sin(u));d=2.6+rho*np.cos(u)
        return d*np.cos(v),d*np.sin(v),rho*np.sin(u)
    sigma=np.linspace(0,2*np.pi,800)
    for j,(n,p) in enumerate(((1,0),(0,1),(1,1))):
        ax=fig.add_subplot(1,3,j+1,projection='3d')
        ax.plot_surface(*xyz(u,v),color='#8a6db3',alpha=.2,linewidth=0)
        ax.plot(*xyz(n*sigma+.6,p*sigma+.4),color='#c46d34',lw=2.4)
        ax.set_box_aspect((1,1,.5));ax.view_init(45,35);ax.set_axis_off()
        ax.set_title(f'(n, p) = ({n}, {p})',fontsize=10)
    fig.tight_layout()
    fig.savefig(tmp/'string-winding-loops.png',dpi=240,bbox_inches='tight');plt.close(fig)


def append_string_sections(*,story,p,h,eq,fig,table,tmp):
    string_figure(tmp)
    def page(title):story.append(PageBreak());h(title)
    def bold(s):return '<font name="TNRB">'+s+'</font>'

    page('19. A proposed classical string extension')
    p(bold('The stacked torus can be used as a background on which a closed string moves.')+' This is a candidate classical construction, not an established solution of string theory. The point trajectory Γ in Section 18 has only a time parameter. A string requires a second parameter σ∈ℝ/(2πℤ), running along the closed curve; its time history is a two-dimensional worldsheet [8].')
    eq('H(t)=S(t)ln S(t)/π, &nbsp; q(t)=A(t)H(t), &nbsp; S(t)&gt;0,')
    eq('u(t,σ)=nσ+q(t), &nbsp; v(t,σ)=pσ+H(t), &nbsp; n,p∈ℤ. &nbsp; (19.1)')
    eq('Y(t,σ)=(t,u(t,σ),v(t,σ)), &nbsp; X<sub>spatial</sub>(t,σ)=T(t,u(t,σ),v(t,σ)). &nbsp; (19.2)')
    p('At least one of n,p must be nonzero. Periodicity of both torus angles proves X<sub>spatial</sub>(t,σ+2π)=X<sub>spatial</sub>(t,σ). The spacetime representation is (ct,X<sub>spatial</sub>). The two integers describe winding in the meridian and revolution directions; relatively prime n,p give a primitive loop, while a common divisor gives multiple traversal.')
    table([
        ['Parameter', 'Role in the proposed extension'],
        ['n, p', 'Integer winding numbers, required for angular closure of this ansatz.'],
        ['A(t), S(t)', 'Prescribe the time-dependent phases q(t) and H(t).'],
        ['B(t)', 'Deforms the background meridian or tube profile.'],
        ['R(t)', 'Changes the background major radius.'],
    ],[105,399])
    p('Background deformation is distinct from vibration of a string within that background. Some phase changes merely relabel points on the same curve: for a meridian loop (n,p)=(1,0), shifting q alone does this at fixed time. The scalar B(t) is not identified with the antisymmetric tensor B-field used in string theory.')
    fig('string-winding-loops.png',480,'Figure 12. Three candidate closed strings on a torus slice, with r₀=1, B=0.3, R=2.6 and phase offsets q=0.6, H=0.4. These illustrate winding and closure; no dynamical string solution is asserted.')

    page('19.1. Induced worldsheet geometry')
    p('Choose the prescribed stack metric (18.14) as the target-space metric. Here target space means the space in which the string moves. Its two-dimensional spatial geometry has coefficients')
    eq('ds<sub>target</sub><super>2</super>=-c<super>2</super>dt<super>2</super>+E du<super>2</super>+G dv<super>2</super>,')
    eq('E=ρ<super>2</super>[1+B(t)<super>2</super>cos<super>2</super>u], &nbsp; G=[R(t)+ρ cos u]<super>2</super>,')
    eq('ρ=r₀ exp[B(t)sin u]. &nbsp; (19.3)')
    p('Evaluate these coefficients at u=nσ+q(t), v=pσ+H(t). Pulling this target metric back by Y gives the worldsheet metric γ. Primes denote time derivatives:')
    eq('γ<sub>tt</sub>=-c<super>2</super>+E q′<super>2</super>+G H′<super>2</super>,')
    eq('γ<sub>σσ</sub>=En<super>2</super>+Gp<super>2</super>, &nbsp; γ<sub>tσ</sub>=Enq′+GpH′. &nbsp; (19.4)')
    p('Expanding the determinant and cancelling the E² and G² terms yields')
    eq('-det γ=c<super>2</super>(En<super>2</super>+Gp<super>2</super>)-EG(pq′-nH′)<super>2</super>. &nbsp; (19.5)')
    p('Since E,G&gt;0 and (n,p)≠(0,0), the spatial string tangent has positive squared length. The history is a regular timelike worldsheet precisely when')
    eq('EG(pq′-nH′)<super>2</super>&lt;c<super>2</super>(En<super>2</super>+Gp<super>2</super>). &nbsp; (19.6)')
    p('Equality makes the worldsheet metric degenerate. Notice that its determinant depends on the angular motion transverse to the winding direction. If q′=nω and H′=pω, this contribution vanishes: that simultaneous phase change is tangential relabelling of the same instantaneous closed curve, rather than transverse motion.')
    p(bold('Metric choice matters.')+' For evolving B,R, using the ambient embedding metric from (18.18) would add the surface-deformation terms. Equations (19.3)-(19.6) specifically use the prescribed stack metric; they must not be presented as its ambient-induced counterpart. The spatial illustration alone does not choose between these metrics.')
    p('The distinction in dimensions is therefore explicit: a spatial string is one-dimensional, its worldsheet is two-dimensional, the chosen torus stack is a 2+1-dimensional target space, and (ct,T) is a representation in four ambient coordinates. The complete stack is not itself a string worldsheet.')

    page('19.2. String tension, dynamics, and scope')
    p('To connect the candidate embedding to classical string dynamics, introduce a positive string tension T<sub>s</sub>, with units of energy per unit length, and the Nambu-Goto action [8]. With physical time t and σ dimensionless, write')
    eq('S<sub>NG</sub>=-(T<sub>s</sub>/c) ∫dt ∫₀<super>2π</super>dσ √(-det γ), &nbsp; δS<sub>NG</sub>=0. &nbsp; (19.7)')
    p('The square root has units of length²/time, so the displayed action has units of energy × time. In units c=1 it has the familiar tension-times-worldsheet-area form. Stationarity must be imposed on the full string embedding, with the relevant boundary conditions; substituting a restricted family first generally tests only restricted variations.')
    p(bold('The missing dynamical step.')+' Arbitrarily chosen A(t), B(t), R(t), and S(t) generally will not solve the resulting equations of motion. The closure conditions and positive determinant establish kinematic admissibility, not action stationarity. The Polyakov formulation provides a classically equivalent description with an independent worldsheet metric and its constraints [8]. Neither formulation has yet been solved for this proposed family.')
    p('There are two further distinctions:')
    p('• '+bold('Spatial torus versus toroidal worldsheet.')+' The torus used here is the spatial background. A toroidal worldsheet in closed-string loop calculations has a different role. Spatial recurrence alone does not identify the time coordinate periodically or produce the Euclidean worldsheet construction [9].')
    p('• '+bold('Geometric morphs versus string processes.')+' The separate GeoGebra torus-to-sphere and torus-to-cone files prescribe changes of a displayed spatial surface, allowing degenerate limiting parametrizations. They do not establish string interactions, string equations of motion, or quantum consistency. Applying this target metric through a singular morph endpoint requires additional analysis.')
    p('A quantum string interpretation would also require the appropriate background-consistency conditions and quantum field content [10]. The 2+1-dimensional classical target introduced here is not by itself a complete critical string background. No physical spectrum, particle interpretation, or gravity equation follows from the present geometric calculations.')
    p(bold('Supported description: “A proposed classical closed-string embedding on the model\'s evolving toroidal background.”'))
    p('[8] David Tong, <i>String Theory</i>, University of Cambridge (2009), Sections 1.2-1.4, Nambu-Goto and Polyakov actions and classical string constraints. <link href="https://www.damtp.cam.ac.uk/user/dt281/string/string1.pdf" color="#245e84">The classical string</link>.','small')
    p('[9] David Tong, <i>String Theory</i>, Section 6.4, toroidal worldsheets and one-loop amplitudes. <link href="https://www.damtp.cam.ac.uk/user/dt281/string/string6.pdf" color="#245e84">String interactions</link>.','small')
    p('[10] David Tong, <i>String Theory</i>, Section 7.1 and following, background fields and consistency conditions. <link href="https://www.damtp.cam.ac.uk/user/dt281/string/string7.pdf" color="#245e84">Low energy effective actions</link>. Equations (19.1)-(19.6) are the explicit ansatz and pullback calculation for this note.','small')

    page('19.3. Extension through parallel circles in time')
    p(bold('Following a parallel circle through time gives a more direct string construction.')+' Instead of evolving the entire two-dimensional torus surface as the object being tracked, follow one closed curve on that surface. At each time, choose a meridian angle u<sub>*</sub>(t). A parallel is the circle obtained by varying v while holding that chosen angle fixed.')
    p('The existing folding phase can be retained:')
    eq('u<sub>*</sub>(t)=A(t)H(t), &nbsp; H(t)=S(t)ln S(t)/π, &nbsp; S(t)&gt;0. &nbsp; (19.8)')
    p('Using the length unit ℓ=1, define the circle\'s radius and height:')
    eq('ρ<sub>*</sub>(t)=e<super>π+B(t)sin u<sub>*</sub>(t)</super>,')
    eq('d(t)=R(t)+ρ<sub>*</sub>(t)cos u<sub>*</sub>(t), &nbsp; z<sub>*</sub>(t)=ρ<sub>*</sub>(t)sin u<sub>*</sub>(t). &nbsp; (19.9)')
    p('The history of this parallel circle is')
    eq('Y<sub>parallel</sub>(t,σ)=(ct, d(t)cos[σ+H(t)],')
    eq('d(t)sin[σ+H(t)], z<sub>*</sub>(t)), &nbsp; σ∈ℝ/(2πℤ). &nbsp; (19.10)')
    p('Each fixed t gives a closed circle. Together these circles form a two-dimensional worldsheet. The torus may still supply the geometry in which the circles are selected; it is the tracked object whose dimension changes in this alternative description.')
    table([
        ['Construction', 'Object followed through time', 'Dimension of its history'],
        ['Torus stack', 'Entire torus surface', '2+1'],
        ['Parallel-circle evolution', 'One closed string', '1+1'],
    ],[135,220,149])
    p('Choosing u<sub>*</sub>(t)=u₀ instead keeps the same parallel label. Choosing u<sub>*</sub>(t)=A(t)H(t) lets the circle migrate between parallels. The σ coordinate runs around the complete circle; it is not a single moving point. The word <i>parallel</i> here means a torus parallel, not parallel transport defined by a connection.')

    page('19.4. Metric of the moving parallel worldsheet')
    p('For this subsection, use the ambient interval -c²dt²+dx²+dy²+dz² and differentiate the actual embedding (19.10). This choice includes changes of the surface itself, unlike the prescribed stack-metric calculation in Section 19.1. With primes denoting time derivatives, the induced metric is')
    eq('ds<super>2</super>=[-c<super>2</super>+d′<super>2</super>+z<sub>*</sub>′<super>2</super>+d<super>2</super>H′<super>2</super>]dt<super>2</super>')
    eq('+2d<super>2</super>H′ dt dσ+d<super>2</super>dσ<super>2</super>. &nbsp; (19.11)')
    p('The determinant simplifies because the tangential phase terms cancel:')
    eq('-det γ=d(t)<super>2</super>[c<super>2</super>-d′(t)<super>2</super>-z<sub>*</sub>′(t)<super>2</super>]. &nbsp; (19.12)')
    p('Thus a regular timelike worldsheet requires')
    eq('d(t)&gt;0, &nbsp; d′(t)<super>2</super>+z<sub>*</sub>′(t)<super>2</super>&lt;c<super>2</super>. &nbsp; (19.13)')
    p('The positive revolution-radius bound of Section 18 guarantees d&gt;0 on regular torus slices. The second inequality is an additional speed condition. Equality makes the worldsheet metric degenerate; d=0 collapses the circle and also lies outside this regular case.')
    p(bold('H′ cancels from the determinant.')+' Shifting all labels around a complete circular loop does not change the circle as a geometric set. Its angular phase can be removed by the worldsheet coordinate change σ̃=σ+H(t). Changes in d(t) or z<sub>*</sub>(t), however, move the circle itself. If d and z<sub>*</sub> are constant, the loop is geometrically stationary even when marked labels move around it.')
    p('Substituting (19.12) into the Nambu-Goto action and integrating around the circle gives')
    eq('S<sub>circle</sub>=-(2πT<sub>s</sub>/c) ∫dt d(t)√[c<super>2</super>-d′<super>2</super>-z<sub>*</sub>′<super>2</super>]. &nbsp; (19.14)')
    p('This supplies a concrete circular-string candidate, not a solved dynamics. The tension-based equations of motion and boundary conditions must still be imposed. In particular, one must specify whether the string is constrained to stay on the prescribed torus or is free to move in the ambient space; those are different dynamical problems.')
    p('When B and R are fixed, the ambient and stack metrics agree. Then this is the (n,p)=(0,1) case of Section 19.1, with d′²+z<sub>*</sub>′²=E u<sub>*</sub>′². If B or R evolves, the ambient calculation above also includes their deformation velocities.','small')

    page('19.5. Coupling the morph parameter to string tension')
    p(bold('The multiplier 1-m can be used as a dimensionless tension scale.')+' Introduce a positive reference tension T₀, with units of energy per unit length, and propose')
    eq('T<sub>s</sub>(t)=T₀[1-m(t)], &nbsp; T₀&gt;0, &nbsp; 0≤m(t)&lt;1. &nbsp; (19.15)')
    p('• m=0 gives the reference tension T₀.')
    p('• Increasing m decreases the tension.')
    p('• As m approaches 1, the tension approaches zero.')
    p('This is a '+bold('proposed coupling')+', not a tension law derived from the GeoGebra geometry. In the constructions, 1-m weights the starting torus geometry. Assigning the same parameter to the tension adds a new modelling rule:')
    eq('geometry = T<sub>m(t)</sub>(u,v), &nbsp; tension = T₀[1-m(t)]. &nbsp; (19.16)')
    p('T<sub>m</sub> here denotes the chosen spatial morph, whereas T₀ and T<sub>s</sub> denote tension. Specifying m as a function of target-space time supplies an external coupling law. No equation determining m, or a mechanism transferring energy to or from it, has yet been supplied.')
    p('For the parallel-circle worldsheet of Sections 19.3-19.4, the circular-string action becomes')
    eq('S<sub>circle</sub>=-(2πT₀/c) ∫dt [1-m(t)]d(t)')
    eq('× √[c<super>2</super>-d′(t)<super>2</super>-z<sub>*</sub>′(t)<super>2</super>]. &nbsp; (19.17)')
    p('The circle radius d(t) and height z<sub>*</sub>(t) may also depend on m(t) through the chosen morph; their derivatives must then include that dependence. If the chosen morph has additional explicit time dependence, it must be differentiated as well. Positivity of the tension does not replace the timelike and regularity conditions in (19.13).')
    p(bold('Constant versus time-varying m.')+' If m is constant and only multiplies the action, its positive value rescales energies but leaves the classical equations of motion unchanged. This statement compares the same geometry and the same admissible variations. If changing m also changes the geometry, that geometric change can alter the equations. If m(t) varies, derivatives of 1-m(t) enter the equations of motion and can affect the motion.')
    p(bold('The endpoint m=1 requires a separate limit.')+' Simply setting the prefactor of (19.17) to zero does not supply a complete tensionless-string dynamics. The tensionless limit requires additional analysis and an appropriate formulation [11]. The geometric sphere or cone endpoint is not automatically a physical tensionless-string solution.')
    p(bold('Proposed interpretation: “We couple the geometric morph parameter to an effective string tension through T<sub>s</sub>=T₀(1-m). The resulting dynamics must be derived from the modified action.”'))
    p('[11] J. Isberg, U. Lindström, B. Sundborg and G. Theodoridis, <i>Classical and Quantized Tensionless Strings</i>, arXiv:hep-th/9307108 (1993). <link href="https://arxiv.org/abs/hep-th/9307108" color="#245e84">Tensionless-string formulation</link>. Equation (19.15) is the proposed coupling in this note, not a result attributed to that reference.','small')

    page('19.6. Alternative effective tension laws')
    p('Useful parameters for the parallel-circle model include a positive tension floor, modulation amplitude, frequency, phase, and relaxation rate. The following are proposed effective laws for exploration, rather than consequences of the torus geometry. All reference, initial, final and minimum tensions shown here are positive; time-dependent tension is also studied in existing string-loop research [12].')
    table([
        ['Tension law', 'Parameters and intended control'],
        ['T<sub>s</sub>=T<sub>min</sub>+T₀(1-m)<super>α</super>', '0≤m≤1; α a positive integer. Positive floor and sensitivity to the morph weight.'],
        ['T<sub>s</sub>=T₀exp[ε sin(ωt+φ)]', 'Dimensionless amplitude ε, frequency ω, phase φ. Periodic positive modulation.'],
        ['T<sub>s</sub>=T<sub>f</sub>+(T<sub>i</sub>-T<sub>f</sub>)exp(-λt)', 't≥0, λ&gt;0. Smooth relaxation between specified initial and final tensions.'],
        ['T<sub>s</sub>=T₀(1+t/τ₀)<super>-α</super>', 't≥0, τ₀&gt;0, α&gt;0. Gradual decrease without a zero at finite time.'],
    ],[245,259])
    p('For several parallel strings indexed by j, a combined law is')
    eq('T<sub>j</sub>(t)=T<sub>min</sub>+T₀[1-m(t)]<super>α</super>exp[ε sin(ωt+φ<sub>j</sub>)]. &nbsp; (19.18)')
    p('The quantities m,α,ε,φ<sub>j</sub> are dimensionless; ω and λ have units of inverse time, and τ₀ is a time scale. The scalar m(t) retains the proposed morph coupling, while φ<sub>j</sub> permits different tension phases for different circles. Equal driving frequencies alone do not establish synchronization; that requires suitable initial conditions or an interaction law between the strings.')
    p(bold('Two starting cases.')+' The positive-floor morph law and periodic exponential law give a controlled first comparison. A positive floor avoids vanishing tension, but does not regularize a collapsing geometric surface. Periodic tension also does not guarantee periodic radius or exact positional return; those are properties to determine from the motion equations.')
    p('[12] F. Revello and G. Villa, <i>Cosmic (super)strings with a time-varying tension</i>, JCAP 04 (2025) 049, arXiv:2411.04186. <link href="https://arxiv.org/abs/2411.04186" color="#245e84">Published study and manuscript</link>. The specific effective laws above are modelling choices in this note, not formulas attributed to that paper.','small')

    page('19.7. From a tension law to circular motion')
    p('To obtain dynamics, solve for the circle\'s radius rather than prescribe a radius animation. In this subsection, assume an unconstrained circle in flat ambient spacetime, constant height z<sub>*</sub>, positive tension T<sub>s</sub>(t), d&gt;0, and |d′|&lt;c. The tension is an externally prescribed function of time, independent of d in the variation.')
    eq('L(t,d,d′)=-(2π/c)T<sub>s</sub>(t)d√(c<super>2</super>-d′<super>2</super>). &nbsp; (19.19)')
    p('The Euler-Lagrange equation gives')
    eq('d/dt{T<sub>s</sub>d d′/√(c<super>2</super>-d′<super>2</super>)}+T<sub>s</sub>√(c<super>2</super>-d′<super>2</super>)=0,')
    eq('d d″+(c<super>2</super>-d′<super>2</super>)+(T<sub>s</sub>′/T<sub>s</sub>)d d′(1-d′<super>2</super>/c<super>2</super>)=0. &nbsp; (19.20)')
    p('Thus the fractional tension-change rate enters the radius equation directly:')
    eq('k<sub>T</sub>(t)=T<sub>s</sub>′(t)/T<sub>s</sub>(t). &nbsp; (19.21)')
    eq('Periodic exponential: &nbsp; k<sub>T</sub>=εω cos(ωt+φ).')
    eq('Positive-floor morph: &nbsp; k<sub>T</sub>=-αT₀(1-m)<super>α-1</super>m′/[T<sub>min</sub>+T₀(1-m)<super>α</super>].')
    p('A constant positive tension already gives nontrivial free-loop dynamics. From d(0)=d₀&gt;0 and d′(0)=0, the constant-tension solution before collapse is d(t)=d₀cos(ct/d₀). The tension magnitude cancels from that classical radius equation; varying k<sub>T</sub> changes the equation. This does not establish a periodic continuation through the degenerate zero-radius event.')
    p(bold('Free versus torus-constrained circles.')+' The free equation (19.20) does not automatically hold for a prescribed circle selected from an evolving torus. If d(t) and z<sub>*</sub>(t) must remain tied to given A,B,R,S, either those functions must satisfy compatible equations or constraint forces must be included. If T<sub>s</sub> also depends on d, its radius derivative contributes additional terms. These cases require separate variations.')
    p('For numerical integration, put v=d′/c=tanh w, r=d/d₀ and τ=ct/d₀. With k=d(ln T<sub>s</sub>)/dτ, the equivalent regular equations before r=0 are')
    eq('dr/dτ=tanh w, &nbsp; dw/dτ=-1/r-k tanh w. &nbsp; (19.22)')

    page('19.8. Numerical comparison of two tension choices')
    from compare_tension_dynamics import comparison
    summary,checks=comparison(tmp)
    p('As a first test, solve (19.22) with r(0)=1 and v(0)=0 for three tension histories. Tension is measured relative to its common initial value, and τ=ct/d₀. The circle is free at fixed height; the geometric torus morph is not simultaneously imposed in this comparison.')
    eq('Control: T=1; &nbsp; floor: T=0.25+0.75(1-m)<super>2</super>, &nbsp; m=(1-cos 2τ)/2;')
    eq('Periodic: T=exp[0.5sin(2τ)]. &nbsp; (19.23)')
    fig('tension-dynamics-comparison.png',480,'Figure 13. Prescribed tension, solved radius, and solved radial velocity. Each curve stops when its radius first reaches 0.02 of the initial radius; no continuation through collapse is computed. The periodic tension law does not produce a radius return in the displayed interval.')
    rows=[['Tension history','Time to r=0.02','Radial velocity / c']]
    for key,label in [('constant','Constant control'),('positive_floor','Positive-floor morph'),('periodic','Periodic exponential')]:
        s=summary[key];rows.append([label,f"{s['stop_time']:.9f}",f"{s['velocity']:.9f}"])
    table(rows,[205,145,154])
    p('For these parameters, all three circles contract monotonically over the computed interval. The positive-floor example reaches the stopping radius first, the constant control next, and the periodic exponential example last. This is a comparison of particular laws and initial conditions, not a universal ordering or proof of collapse at a specified time.')
    p('The solver uses a rapidity variable to retain |v|&lt;1 and stops before the radius degeneracy. A tighter integration checks the stopping times; the constant case is checked against r=cos τ. Canonical energy E/(2πT<sub>reference</sub>d₀)=T r cosh w is also checked against its independently integrated balance, d(ln E)/dτ=k(1-v²).')
    p(f'compare_tension_dynamics.py generates this figure and exports the sampled trajectories and summary under data. {checks} consistency checks passed for analytic agreement, energy balance, subluminality, and solver convergence. These numerical checks do not establish synchronization, a constrained-torus solution, or quantum string consistency.','small')
