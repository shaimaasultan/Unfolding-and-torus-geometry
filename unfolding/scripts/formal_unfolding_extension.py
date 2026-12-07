"""Formal development for the expanded Unfolding and Torus Geometry note."""
import math
import numpy as np
import matplotlib.pyplot as plt
from reportlab.platypus import PageBreak


def make_figures(tmp):
    teal, orange, purple = '#267d80', '#c46d34', '#8a6db3'
    def save(fig, name):
        fig.savefig(tmp / name, dpi=240, bbox_inches='tight')
        plt.close(fig)

    ss = np.linspace(.001, 32, 1200)
    hh = ss * np.log(ss) / np.pi
    fig, axes = plt.subplots(1, 2, figsize=(8, 2.6))
    axes[0].plot(ss, hh, color=teal, label=r'$h(S)=S\ln S/\pi$')
    axes[0].plot(ss, ss, '--', color='#888888', label=r'$h=S$')
    axes[0].axvline(math.exp(math.pi), color=orange, lw=.8)
    axes[0].set(xlabel='S', ylabel='Phase parameter h', title=r'Crossover at $e^\pi$')
    axes[0].legend(fontsize=8)
    for n in (1, 2, 3):
        theta = np.linspace(0, 2*np.pi, 400)
        axes[1].plot(theta, np.sin(n*theta), lw=1, label=f'n={n}')
    axes[1].set(xlabel=r'Phase parameter $h$', ylabel=r'$\sin(nh)$', title='Integer phase alignments')
    axes[1].set_xticks([0, np.pi, 2*np.pi], ['0', r'$\pi$', r'$2\pi$'])
    axes[1].legend(fontsize=8)
    for ax in axes:
        ax.grid(alpha=.15)
    fig.tight_layout(); save(fig, 'formal-phase-crossover.png')

    t = np.linspace(0, 4*np.pi, 1500)
    phase = t
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.0))
    # Centered at each point's own frame shift, to expose scaling.
    for b, color in [(0, teal), (1, orange)]:
        zz = np.exp(math.pi + b*phase/9) * np.exp(-1j*phase)
        axes[0].plot(zz.real, zz.imag, color=color, lw=1.3, label=f'B={b}')
        for k in (0, 1, 2):
            z = math.exp(math.pi+b*2*np.pi*k/9)
            axes[0].scatter([z], [0], color=color, s=15)
    axes[0].set_title('Original complex map: circle and spiral', fontsize=10)
    axes[0].set_xlabel('Centered real displacement'); axes[0].set_ylabel('Centered imaginary displacement')
    axes[0].legend(fontsize=8)
    for b, color in [(0, teal), (1, orange), (2, purple)]:
        zz = np.exp(math.pi+b*np.sin(t)) * np.exp(-1j*t)
        axes[1].plot(zz.real, zz.imag, color=color, lw=1.2, label=f'B={b}')
    axes[1].scatter([math.exp(math.pi)], [0], color='black', s=18, zorder=4)
    axes[1].set_title('Revised radius: closed curves', fontsize=10)
    axes[1].set_xlabel('Centered real displacement'); axes[1].set_ylabel('Centered imaginary displacement')
    axes[1].legend(fontsize=8)
    for ax in axes:
        ax.set_aspect('equal'); ax.grid(alpha=.15)
    fig.tight_layout(); save(fig, 'formal-circle-spiral-return.png')

    # Frame intersections, not a fixed-S circle mistaken for a trajectory.
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.0))
    a_vals = np.linspace(6.5, 10.5, 160)
    b_vals = np.linspace(-1, 4, 180)
    s = .1; hp = s*math.log(s)/math.pi
    for sigma, ax in [(1, axes[0]), (-1, axes[1])]:
        def transform(a, b):
            return math.e*(a+1j*b)+np.exp(math.pi-sigma*b*hp)*np.exp(sigma*1j*a*hp)
        for b in range(5):
            z = transform(a_vals, b); ax.plot(z.real, z.imag, color=purple, lw=.7, alpha=.65)
        for a in range(7, 11):
            z = transform(a, b_vals); ax.plot(z.real, z.imag, color=purple, lw=.7, alpha=.65)
        for b in range(5):
            z = transform(9, b); ax.scatter(z.real, z.imag, color=orange, s=19)
        ax.set_title(('Earlier sign convention' if sigma == 1 else 'Current +ex grid') + ', S=0.1', fontsize=10)
        ax.set(xlabel='Real coordinate', ylabel='Imaginary coordinate')
        ax.set_aspect('equal'); ax.grid(alpha=.12)
    fig.tight_layout(); save(fig, 'formal-grid-tracking.png')

    # An explicit additional two-angle construction, not an inferred torus.
    fig = plt.figure(figsize=(8, 3.1))
    ax = fig.add_subplot(121)
    b = .55; r0 = 1.; major = 2.6
    u = np.linspace(0, 2*np.pi, 320)
    rho = r0*np.exp(b*np.sin(u))
    ax.plot(major+rho*np.cos(u), rho*np.sin(u), color=purple)
    ax.scatter([major], [0], color=orange, s=20)
    ax.set_aspect('equal'); ax.set(xlabel='Distance from revolution axis', ylabel='Height', title='Closed meridian')
    ax.grid(alpha=.15)
    ax3 = fig.add_subplot(122, projection='3d')
    u, v = np.meshgrid(np.linspace(0, 2*np.pi, 75), np.linspace(0, 2*np.pi, 90))
    rho = r0*np.exp(b*np.sin(u))
    ax3.plot_surface((major+rho*np.cos(u))*np.cos(v),
                     (major+rho*np.cos(u))*np.sin(v), rho*np.sin(u),
                     color=purple, alpha=.92, linewidth=0, antialiased=True)
    ax3.set_box_aspect((1, 1, .5)); ax3.set_axis_off(); ax3.view_init(elev=55, azim=35)
    ax3.set_title('Two-angle torus lift', fontsize=10)
    fig.tight_layout(); save(fig, 'formal-torus-lift.png')


def append_formal_sections(*, story, p, h, eq, fig, table, tmp, root):
    make_figures(tmp)
    def page(title):
        story.append(PageBreak()); h(title)
    def claim(name, text):
        p('<b>' + name + '.</b> ' + text)
    def proof(text):
        p('<i>Proof.</i> ' + text)

    page('7. Definitions, terminology, and model versions')
    p('This extension formalizes the author\'s subsequent GeoGebra constructions. The terms <i>frame of reference</i>, <i>folding</i>, <i>unfolding</i>, <i>dimensionality parameter</i>, and <i>synchronization</i> are retained, with their mathematical meanings specified below. Statements are proved for the displayed maps, rather than inferred from a silhouette.')
    eq('w = A + iB, &nbsp; A, B ∈ ℝ; &nbsp; c<sub>A,B</sub> = ew; &nbsp; r<sub>0</sub> = e<super>π</super>. &nbsp; (7.1)')
    p('The frame coordinates A and B label the preimage of a point; they are kept fixed while S changes, except in the explicit moving-label extension of Section 18. A vertical frame line means fixed A and varying B in this parameter plane. Its transformed image need not remain a straight vertical line. Initially the reference frame is shifted by r<sub>0</sub>, so the physical starting position is ew + r<sub>0</sub>. All angles are in radians. Unless explicitly extended, S &gt; 0.')
    table([
        ['Symbol / term', 'Definition used in this extension'],
        ['S', 'Positive folding or dimensionality parameter; a scalar model parameter, not a proved change in topological dimension.'],
        ['h(S)', 'S ln(S)/π, the logarithmically defined phase parameter.'],
        ['q<sub>A</sub>(S)', 'A h(S), the angular variable for column A; q = 9h in the supplied return simulation.'],
        ['Phase synchronization', 'Equality of directions after subtraction of each point\'s own centre; scale may differ.'],
        ['Row alignment', 'At a specified phase, points lie on their frame-height lines Im Z = Be.'],
        ['Positional return', 'Equality of the complex coordinates at two parameter values.'],
        ['Full continuous frame', 'All real pairs (A,B); distinct from integer columns with continuous B.'],
    ], [126, 378])
    p('Three changes must remain explicit: replacement of the amplitude e<super>e</super> by e<super>π</super>; replacement of S in the phase by h(S); and the later replacement of a growing amplitude by a periodic one. The last change creates a new return model. It is not an identity satisfied by the earlier complex-input map.')

    page('8. Logarithmic wrapping and the e<super>π</super> crossover')
    eq('h(S) = S ln(S)/π, &nbsp; h′(S) = [ln(S) + 1]/π. &nbsp; (8.1)')
    claim('Proposition 8.1', 'h(1) = 0; h is strictly increasing on [1,∞), with image [0,∞). It extends continuously to S = 0 with h(0) = 0, although its written logarithmic expression is undefined there. Its minimum on (0,∞) occurs at S = e<super>-1</super>, with value -1/(eπ).')
    proof('Differentiate (8.1), and use lim<sub>S→0+</sub> S ln(S) = 0. The derivative changes sign at e<super>-1</super>.')
    eq('h(S)/S = ln(S)/π; &nbsp; h(e<super>π</super>) = e<super>π</super>. &nbsp; (8.2)')
    p('Thus h(S) &lt; S for 1 &lt; S &lt; e<super>π</super>, and h(S) &gt; S for S &gt; e<super>π</super>. The value e<super>π</super> ≈ 23.14069263 is a crossover of these two parameter values. It is not a bound on the magnitude of the complex-frame map and is not its first synchronization value.')
    p('The harmonic/wrapping note [3] uses a different input u &gt; 0 and the selected argument W(θ) ∈ (-π,π]. Its principal complex-power construction is')
    eq('F(u) = [exp(-i ln u)]<super>-i</super> = exp[W(-ln u)] = e<super>2πN(u)</super>/u, &nbsp; (8.3)')
    eq('N(u) = floor[(ln u + π)/(2π)], &nbsp; e<super>-π</super> &lt; F(u) ≤ e<super>π</super>.')
    p('The first wrap threshold above u = 1 is u = e<super>π</super>; further thresholds are e<super>(2m+1)π</super>. A phase shift θ changes the threshold inputs to u = e<super>θ+(2m+1)π</super>. The number 24 is a sample just beyond the unshifted first threshold, not a universal cutoff. This branch-dependent range bound for F and the crossover in (8.2) are distinct statements sharing angle reduction modulo 2π.')
    p('For a rotating factor exp(π + inS), its principal logarithm is π + iW(nS). This is an exact logarithmic description of phase wrapping, even though the exponential itself is continuous and requires no magnitude threshold. Retaining an integer turn count restores the unwrapped angle.','small')

    page('9. Consecutive indices, f(T,n), and synchronization')
    p('The original marked nodes can be written with a signed integer index n as z<sub>n</sub>(S) = en + R exp(inS), with R = e<super>e</super> or e<super>π</super>. They sample the original minus-linear map at x = -n. At S = 0 their spacing is e. More generally,')
    eq('z<sub>n+1</sub> - z<sub>n</sub> = e + R exp(inS)[exp(iS) - 1]. &nbsp; (9.1)')
    p('Their common indexing explains dependence between the nodes without requiring the moving spacing to stay constant. At S = 2πk all phase factors equal 1 and the spacing is again e. At odd multiples of π the phases split into even/odd classes. At π/2 there are four phase classes. Spatial shifts and nonzero amplitude factors preserve these phase identities; arbitrary changes of phase rates do not.')
    p('After substituting h(S) for S in the phase, the zero-phase reference is S = 1. The displayed example S = 3/π ≈ 0.95493 is near that reference, giving approximate alignment of finitely many nodes, rather than exact synchronization.','small')
    p('For h(S)=2πk, the first four positive-turn slider values are approximately 8.988796730153, 14.691067073931, 19.825367753374, and 24.640268851273. These common integer-column phase values differ from the faster A=9 single-column returns tabulated in Section 15.','small')
    p('The fixed-coefficient identity in [3], for integer n ≥ 2 and β = -1, is')
    eq('f(T,n) = (-1)<super>n</super>β<super>n</super> - 1 + T Σ<sub>j=2</sub><super>n-1</super> (-1)<super>j</super>β<super>j</super> = T(n - 2). &nbsp; (9.2)')
    proof('Each product (-1)<super>j</super>β<super>j</super> equals 1. The first two terms cancel, and the sum has n - 2 terms. The empty sum for n = 2 is zero.')
    p('For T ≠ 0, explicitly assigning the normalized phase exp[i h(S) f(T,n)/T] gives exp[i(n - 2)h(S)], hence synchronization at h(S) = 2πk. Using f(T,n) without dividing by T instead gives phase rates T(n - 2), so the recurrence scale depends on T. This identifies the phase map connecting the harmonic sum to the frame; the sum identity alone does not force an arbitrary complex map to return.')
    fig('formal-phase-crossover.png', 480, 'Figure 5. Left: the exact h(S) crossover. Right: integer phases align at multiples of π and fully agree at multiples of 2π. The horizontal variable in the right panel is h, not S.')

    page('10. Tracking every point of the complex frame')
    p('To follow a grid intersection, substitute its full complex preimage w = A + iB into the grid transformation. Adding a separately rotating offset is generally a different map. Both sign conventions used during the GeoGebra development are included in')
    eq('F<sub>σ</sub>(S; w) = ew + e<super>π</super> exp[σ iwh(S)], &nbsp; σ ∈ {+1,-1}. &nbsp; (10.1)')
    claim('Proposition 10.1', 'For every real A,B and S &gt; 0, the image of the fixed frame intersection (A,B) is')
    eq('Z<sup>σ</sup><sub>A,B</sub>(S) = e(A + iB) + e<super>π-σBh(S)</super>e<super>σiAh(S)</super>. &nbsp; (10.2)')
    proof('Expand σ i(A + iB)h = σ iAh - σ Bh in (10.1). The real exponential factor controls magnitude; the imaginary factor controls rotation. At S = 1 the exponential is e<super>π</super> for every A,B.')
    table([
        ['Version', 'Meaning and resulting formula'],
        ['Earlier reflected-input convention, σ = +1', 'e(A+iB) + exp(π - Bh) exp(iAh). This is the original minus-linear grid evaluated at x = -w.'],
        ['Current +ex construction, σ = -1', 'e(A+iB) + exp(π + Bh) exp(-iAh). This is a(x)=ex+exp(π-ixh) at x=w.'],
    ], [160, 344])
    fig('formal-grid-tracking.png', 480, 'Figure 6. The same fixed preimage column A = 9 is tracked under the two sign conventions. Orange points are B = 0,1,2,3,4. Each point is on the transformed intersection of its two preimage frame lines.')
    p('The signs in the linear part, phase, and Bh term must be changed consistently. Changing only -ex to +ex changes the fixed linear placement; it does not by itself make the positive half rotate and the negative half stay fixed. A rule with a stationary half-plane would require a separate, explicitly defined map.','small')

    page('11. Each vertical frame line shares angular cycles')
    p('Use the current sign convention from now on:')
    eq('Z<sub>A,B</sub>(S) = c<sub>A,B</sub> + e<super>π+Bh(S)</super>e<super>-iAh(S)</super>. &nbsp; (11.1)')
    claim('Theorem 11.1: angular synchronization', 'For fixed A, every real height B has the same centered direction exp[-iAh(S)]. The centre c<sub>A,B</sub> = e(A+iB) depends on the frame point; the radius is R<sub>B</sub>(S) = exp[π + Bh(S)].')
    eq('(Z<sub>A,B</sub> - c<sub>A,B</sub>)/|Z<sub>A,B</sub> - c<sub>A,B</sub>| = e<super>-iAh(S)</super>. &nbsp; (11.2)')
    proof('The radius in (11.1) is positive real, so division by it removes only magnitude. It is never zero.')
    p('For A ≠ 0, a full angular turn has |Δh| = 2π/|A|. On S ≥ 1, increasing S makes Δh positive; the radius is multiplied by exp(2πB/|A|) each turn. Thus B = 0 gives a circle; B &gt; 0 gives an outward logarithmic spiral, and B &lt; 0 gives an inward spiral. A = 0 has no angular motion, although the original radius can still vary with S.')
    eq('ln[R<sub>B</sub>/r<sub>0</sub>] = Bh = -(B/A)θ, &nbsp; θ = -Ah, &nbsp; A ≠ 0. &nbsp; (11.3)')
    fig('formal-circle-spiral-return.png', 480, 'Figure 7. Left: original centered trajectories, with dots after successive angular turns (A = 9). Right: the revised periodic-radius trajectories of Section 13. Each plot uses equal axis scales. Different B values have their own frame centres; these centres have been subtracted for comparison.')
    p('Zooming out can reveal higher-scale revolutions without changing or normalizing the actual point. A circular-looking grid line in a fixed-S image varies A while holding B and S fixed; a trajectory varies S while holding A,B fixed. These are different parameter slices.','small')

    page('12. Row alignment, normalization, and non-return')
    claim('Proposition 12.1: row synchronization', 'For integer A and any real B, h(S) = kπ implies Im Z<sub>A,B</sub>(S) = Be. At h(S) = 2πk the row has horizontal spacing e, with a B-dependent horizontal shift.')
    eq('Im Z<sub>A,B</sub> = Be - e<super>π+Bh</super> sin(Ah); &nbsp; Z<sub>A,B</sub>|<sub>h=2πk</sub> = Ae + e<super>π+2πkB</super> + iBe. &nbsp; (12.1)')
    proof('For integer A, sin(Akπ) = 0; at even multiples the cosine is 1. Row alignment need not be positional return.')
    claim('Theorem 12.2: obstruction to exact return in (11.1)', 'If B ≠ 0 and Z<sub>A,B</sub>(S<sub>2</sub>) = Z<sub>A,B</sub>(S<sub>1</sub>), then h(S<sub>2</sub>) = h(S<sub>1</sub>). On S ≥ 1 this forces S<sub>2</sub> = S<sub>1</sub>.')
    proof('Taking magnitudes about the fixed centre gives exp[B(h(S<sub>2</sub>) - h(S<sub>1</sub>))] = 1. Its exponent is real and B ≠ 0, so the h values agree. Use strict monotonicity on [1,∞). On the full positive domain, two distinct S values can share a negative h; that is retracing, not a later cycle on S ≥ 1.')
    p('For a chosen starting S<sub>0</sub>, a separate scale-normalized marker is')
    eq('N<sub>A,B</sub>(S;S<sub>0</sub>) = c<sub>A,B</sub> + e<super>B[h(S₀)-h(S)]</super>[Z<sub>A,B</sub>(S)-c<sub>A,B</sub>]. &nbsp; (12.2)')
    p('It returns when A[h(S)-h(S<sub>0</sub>)] ∈ 2πℤ, but it is not the original moving grid point. In the verified example A = 9, B = 1, S<sub>0</sub> = π, the starting point is approximately -21.9791389735 + 58.6474854050i. The next same-direction value is S ≈ 4.101855427; the actual point is then -68.8869691166 + 115.1356413731i. Only its normalized marker coincides with the starting marker.')
    p('A value S = 2π is not necessarily an angular return: the angle is Ah(S), not S. If S<sub>0</sub> = π, a full revolution is A[h(S)-ln π] = 2π. This distinction remains even when the display is zoomed out.')

    page('13. Constructing exact off-axis positional returns')
    p('To obtain exact returns with B &gt; 0, the scale must repeat with the angle. A fixed-height radius R(B) = exp(π+B) gives circles centred at e(A+iB), but changes their initial radii. To preserve every original starting position, use the revised periodic-radius construction')
    eq('Z*<sub>A,B</sub>(S) = e(A+iB) + e<super>π+B sin(Ah(S))</super>e<super>-iAh(S)</super>. &nbsp; (13.1)')
    eq('q<sub>A</sub> = Ah(S), &nbsp; R*<sub>A,B</sub>(S) = exp[π+B sin(q<sub>A</sub>)]. &nbsp; (13.2)')
    claim('Theorem 13.1: exact individual and vertical-line returns', 'For all real A,B, Z*<sub>A,B</sub>(1) = e(A+iB)+e<super>π</super>. If A ≠ 0, a point returns between S<sub>1</sub> and S<sub>2</sub> if and only if A[h(S<sub>2</sub>)-h(S<sub>1</sub>)] ∈ 2πℤ. This condition is independent of B. For A = 0 the point is stationary for all S.')
    proof('The initial phase is zero. A phase difference 2πk resets both sin(q<sub>A</sub>) and exp(-iq<sub>A</sub>), giving sufficiency. Conversely, equality after subtracting the same centre gives equality of two nonzero complex numbers whose radii are positive. Their directions agree, hence their angles differ by 2πk. For A = 0 both factors are constant.')
    p('For fixed nonzero A, every point with real B has a closed cycle, and all those points return simultaneously. The domain S ≥ 1 traverses infinitely many complete cycles, because h is unbounded and strictly increasing there. The rate in S is nonlinear.')
    p('<b>Model change.</b> Equation (13.1) replaces the growing factor exp(Bh) in (11.1) by exp[B sin(Ah)]. It is a designed exact-return model, not a derived identity for the earlier exponential map. Its transformed frame must use (13.1) as well if points are to remain attached to its intersections. The earlier holomorphic map and this real-coordinate-dependent construction have different geometry.')
    p('Fixed frame labels track preimages; they do not by themselves prove that the full planar transformation is one-to-one or nonsingular. No global diffeomorphism of the continuous frame is asserted.','small')

    page('14. Geometry of the revised closed cycles')
    p('For fixed B, subtract the centre and let θ run through one revolution:')
    eq('γ<sub>B</sub>(θ) = ρ<sub>B</sub>(θ)e<super>-iθ</super>, &nbsp; ρ<sub>B</sub>(θ) = e<super>π+B sin θ</super>. &nbsp; (14.1)')
    claim('Proposition 14.1: a regular simple closed curve', 'γ<sub>B</sub> is smooth, nonzero, and 2π-periodic, with matching derivatives at the seam. It is one-to-one modulo 2π and has no stationary tangent.')
    eq('|γ′<sub>B</sub>(θ)|<super>2</super> = ρ<sub>B</sub>(θ)<super>2</super>[1+B<super>2</super>cos<super>2</super>θ] &gt; 0. &nbsp; (14.2)')
    proof('Differentiate ρ: ρ′ = B cos(θ)ρ. Then γ′ = ρ exp(-iθ)[B cos θ-i], proving (14.2). Equality of two values of γ forces equality of their directions, hence θ values equal modulo 2π. Positivity of ρ prevents crossing the centre. Periodicity of the exponential and sine proves the seam conditions.')
    eq('e<super>π-|B|</super> ≤ ρ<sub>B</sub>(θ) ≤ e<super>π+|B|</super>. &nbsp; (14.3)')
    p('For B = 0 the curve is the reference circle of radius e<super>π</super>. For B ≠ 0 it is generally not a circle about the frame centre: the radius varies periodically, returning after each revolution. The maximum-to-minimum radial ratio is exp(2|B|). In this revised family, “same cycle with different scaling” means shared angular phase and a B-dependent periodic radial law.')
    p('The phase origin and scale should not be confused. A point initially at 1+i has magnitude √2 and argument π/4; multiplying it by exp(-iθ) preserves that fixed initial phase offset while giving the same phase increment as a point initially at 1. Dividing by the initial nonzero displacement removes that offset for a relative-phase comparison. Neither operation changes the physical position unless used to define a new point.')
    p('The word <i>dimensionality</i> here continues to describe the author\'s scalar folding parameter S. Each individual orbit in (14.1) is a one-dimensional closed curve in a two-dimensional plane. A torus requires a further independent parameter; Section 17 provides such a construction explicitly.')

    page('15. Return times and the full-grid quantifier')
    p('For returns from S = 1 on the branch S ≥ 1, the phase condition is |A|h(S) = 2πk. For A ≠ 0 and integers k ≥ 0,')
    eq('S ln(S) = 2π<super>2</super>k/|A|, &nbsp; S<sub>k</sub> = exp{W₀[2π<super>2</super>k/|A|]}. &nbsp; (15.1)')
    p('W₀ is the nonnegative real inverse of v exp(v) on v ≥ 0. Formula (15.1) follows by substituting v = ln S; it is also computable by monotone bisection without a Lambert-W implementation. For the simulation column A = 9:')
    table([
        ['Complete turns k', 'S<sub>k</sub> (approximately)', 'q<sub>9</sub> = 9h(S<sub>k</sub>)'],
        ['0', '1.000000000000', '0'], ['1', '2.448855271938', '2π'],
        ['2', '3.500808057460', '4π'], ['3', '4.424423161848', '6π'],
        ['4', '5.275288830069', '8π'],
    ], [130, 188, 186])
    claim('Theorem 15.1: which frames have a common return?', 'For a set of columns E ⊆ ℝ and any nonempty set of heights, a nonzero phase step H returns every point of (13.1) precisely when AH ∈ 2πℤ for every A ∈ E. Integer columns admit H = 2π. Columns A ∈ αℤ admit H = 2π/|α| for α ≠ 0. Two nonzero columns with irrational ratio have no nonzero common return.')
    proof('Apply the necessary and sufficient condition of Theorem 13.1 to every column. If two nonzero columns returned, their ratio would be the ratio of two nonzero integer turn counts, hence rational.')
    claim('Corollary 15.2: no simultaneous return of the entire continuous plane', 'For E = ℝ, no nonzero H works. Given any H ≠ 0, choose A = π/H. Its phase step is π and its B = 0 member reaches the opposite point of its reference circle.')
    p('The quantifiers therefore matter: <i>every point has return times</i> and <i>each vertical line has shared return times</i> are proved. <i>There is one later S &gt; 1 returning every real A,B to its S = 1 position</i> is false for (13.1). Equal h values on different parts of 0 &lt; S &lt; 1 merely retrace the same complete frame state. To impose a nonzero common phase period on all real columns, replace Ah(S) everywhere in (13.1) by a shared h(S); this changes the angular-rate law.')

    page('16. GeoGebra implementation and reproducibility')
    p('The file <b>geogebra_exact_return_B_positive.ggb</b> implements (13.1) with A = 9. Its saved definitions are:')
    eq('h = S ln(S)/π, &nbsp; q = 9h, &nbsp; r = e<super>π+B sin q</super>; &nbsp; (16.1)')
    eq('Z<sub>0</sub> = 9e + e<super>π</super>e<super>-iq</super>, &nbsp; Z<sub>B</sub> = 9e + iBe + re<super>-iq</super>.')
    p('The constants P<sub>0</sub> = 9e+e<super>π</super> and P<sub>B</sub> = 9e+e<super>π</super>+iBe mark the initial positions. D = |Z<sub>B</sub>-P<sub>B</sub>| is the return-distance readout. S moves continuously through the motion; B chooses the frame height; k jumps to the computed S<sub>k</sub> in the return-time table in Section 15. After manual movement of S, k remains a jump control, not a continuously updated turn counter. h and q are exposed in the Algebra panel.')
    p('The fixed closed path is parametrized independently by θ ∈ [0,2π]:')
    eq('x(θ) = 9e + e<super>π+B sin θ</super>cos θ, &nbsp; y(θ) = Be - e<super>π+B sin θ</super>sin θ. &nbsp; (16.2)')
    p('This curve and the moving point use the same radial law. The first two nonzero returns were checked in the application; the independent verifier checks B = 0,1,2,3,4 and additional heights numerically against the algebraic return condition. A displayed zero for D is rounded; the exact equality follows from Theorem 13.1, with computed S values subject to floating-point error.')
    h('Initial offsets and exponent placement')
    p('An initial offset +2ie is represented by B = 2 and e<super>η</super> = e, hence η = 1 in iB exp(η). If B is fixed at 1 instead, η = ln(2e) = 1+ln2. These constants encode the initial spatial shift; they do not alone define the later folding trajectory.')
    p('In the earlier σ = +1 example with A = 9, B = 2, S = 0.1, the correctly tracked point is approximately 45.637505413 - 10.983740660i. Replacing its real attenuation exponent -2h by -2ih gives 44.625843981 - 5.921840035i, a different location. In the current σ = -1 grid the corresponding tracked point is 40.257288121 + 17.684340002i. This sign-sensitive comparison is why the entire grid map, rather than a visually plausible added offset, determines the intersection.')

    page('17. An explicit torus lift of the revised closed curve')
    p('A closed planar cycle alone is not a torus surface. An additional independent angle provides a precise torus construction. Reflect the centered clockwise cycle to use a counterclockwise meridian. Fix B, let r<sub>0</sub> = e<super>π</super>, and set ρ(u) = r<sub>0</sub> exp(B sin u). Choose a major radius R<sub>M</sub> &gt; r<sub>0</sub> exp(|B|). Define')
    eq('T<sub>B</sub>(u,v) = ((R<sub>M</sub>+ρ(u)cos u)cos v, &nbsp; (R<sub>M</sub>+ρ(u)cos u)sin v, &nbsp; ρ(u)sin u), &nbsp; (17.1)')
    eq('u,v ∈ ℝ/(2πℤ).')
    claim('Proposition 17.1: a smooth embedded torus', 'Equation (17.1) has matching values and derivatives on both angular seams, is regular everywhere, and is one-to-one on the two-angle domain. At B = 0 it is the standard ring torus.')
    proof('The meridian (ρ cos u, ρ sin u) is a regular simple closed curve by the same positive-polar-radius argument as Proposition 14.1. Its revolution radius R<sub>M</sub>+ρ cos u is strictly positive. The squared norm of the cross product of the u and v derivatives is (R<sub>M</sub>+ρ cos u)<super>2</super>[(ρ′)<super>2</super>+ρ<super>2</super>] &gt; 0. The cylindrical angle recovers v, and the simple meridian recovers u, proving injectivity modulo the seams. Smooth periodic functions give seam compatibility.')
    fig('formal-torus-lift.png', 480, 'Figure 8. A dimensionless illustration of (17.1): r₀ = 1, B = 0.55, R_M = 2.6. The figure rescales the same construction for readability. An independent revolution angle creates the surface; it is not inferred from the original grid silhouette.')
    p('This is an explicit optional lift of the revised periodic-radius cycle. It does not identify the earlier unbounded complex-frame image with a torus, nor imply that its full continuous grid returns. The author\'s visual description “hodge donut shape” is retained as a description; no identification with a particular Hodge-theoretic object is established by these calculations. The capsule projection result of Sections 2-3 concerns the standard circular-tube model and must not automatically be transferred to every deformed meridian.')

    from winding_return_extension import append_winding_sections
    append_winding_sections(story=story,p=p,h=h,eq=eq,table=table)

    from time_torus_extension import append_time_sections
    append_time_sections(story=story, p=p, h=h, eq=eq, fig=fig, table=table, tmp=tmp)

    from string_model_extension import append_string_sections
    append_string_sections(story=story, p=p, h=h, eq=eq, fig=fig, table=table, tmp=tmp)

    from unified_geometry_extension import append_unified_sections
    append_unified_sections(story=story, p=p, h=h, eq=eq, fig=fig, table=table, tmp=tmp)

    from hodge_elliptic_extension import append_hodge_sections
    append_hodge_sections(story=story,p=p,h=h,eq=eq,table=table)

    page('Appendix A. Page-referenced manuscript change map')
    p('N denotes <i>Unfolding Technique for Manifold in complex plane .pdf</i> (33 PDF pages; embedded date February 4, 2023). O denotes <i>Complex plane manifold and unfolding to Euclidian plane_Complete.pdf</i> (90 PDF pages; embedded date November 16, 2022). Page positions include the cover. The following are definite content differences; the mathematical issues are separated in Appendix B.')
    table([
        ['Topic / status', 'Older draft O', 'Newer draft N'],
        ['Frame of reference: retained and reframed', 'ix, base-10 square, symmetry and transformations, pp. 2-14.', 'Retains the frame; adds observation point T₀ and forward/backwards interpretation, pp. 2-3, 9.'],
        ['Trigonometric explanation: changed', 'Sin θ ± i Cos θ, Euler\'s Identity comparison, pp. 6-9.', 'Si and Ci, opposite rotations and base [e], pp. 3-8.'],
        ['Unfolding examples: replaced', 'Fractional scaling, reciprocal powers, odd/even patterns, π/e harmonization, pp. 15-28.', 'A raised to ix; translations and scaled/shifted examples, pp. 10-20.'],
        ['Parameter S: changed role', 'Power folding such as (x+i)<super>S</super>, dimensionality narrative, pp. 40-66.', 'Exponential phase folding, first fold, sign changes and synchronization, pp. 21-28.'],
        ['Detailed sections: omitted', 'Coordinate systems, base-10 line maps, 0.5 intercepts, pole-at-N=1 discussion, pp. 35-80.', 'No corresponding detailed derivations.'],
        ['Proof section: omitted; claim retained', '“Axiomatic proof” and reciprocal comparisons, pp. 81-89.', 'The section is absent; Results still claim a proof of Riemann hypothesis, p. 33.'],
        ['Seed 12.5: added', 'No corresponding sequence.', 'Synchronization examples 12.5/d and odd-number caption, pp. 29-33. References also change (O p. 90; N p. 33).'],
    ], [112, 195, 197])
    p('The logarithmic h(S) and periodic-radius models formalized in Sections 8-17 are subsequent GeoGebra developments. They should be presented as such, rather than attributed retrospectively to either manuscript without an updated derivation.','small')

    page('Appendix B. Notation and derivation audit')
    p('<b>Definite errors in N p. 8.</b> Under ordinary complex notation, exp(iπ) = -1, not i. Dividing by sin(0) is invalid, and 0/0 cannot be assigned the value 1. The displayed “dual state” argument therefore does not establish its conclusion.')
    p('<b>Domains and branches.</b> N pp. 2-10 and 13-22 need explicit domains for x and A and definitions of Si, Ci and the frame map. For A &gt; 0 and real x, A<super>ix</super> = exp(ix ln A) has modulus 1. Other bases require appropriate exclusions and logarithm choices. A fixed i is one selected root of -1; the two roots ±i do not make that selected value variable. Radians and degrees should be distinguished (N pp. 6-7).')
    p('<b>Identities versus representation rules.</b> The equation iex+1 = ex+exp(ix·0) on N p. 21 is not an identity for general x. If it denotes equivalent displays, the equivalence must be defined. Adding -ex is a translation term; it is not algebraically the same operation as multiplication by 1/e (N p. 22).')
    p('<b>Synchronization approximations.</b> N pp. 24-32 list 6.285, 12.285, 25.3 and Seed 12.5. For the original integer phases the exact parameters are multiples of 2π. For the later logarithmic phase, solve h(S)=2πk or A[h(S)-h(S₀)]=2πk as appropriate. Approximation error is amplified by the index: |exp(inδ)-1| ≤ min(2,|nδ|), so a near alignment for finitely many nodes is not uniform over all integers.')
    p('<b>Odd-number caption.</b> The literal equation 12.5 × Odd number = Odd number + 0.5 (N p. 33) is false. For odd integer m, 12.5m is an integer plus 0.5; that integer need not be odd.')
    p('<b>Reciprocal comparison.</b> In O p. 82, at the displayed S=-1, the line and reciprocal graph have intersections at x=0 and x=2. Thus the claimed uniqueness at x=0 is false. Negative-base real powers and their branches also need care in the surrounding comparisons. The expression x(1-1/x) in O pp. 29-30 equals x-1 for x≠0; using its value at zero requires a declared removable extension.')
    p('<b>Unproved implications.</b> Neither phase synchronization nor the closed-cycle model proves a statement about all non-trivial zeros of ζ(s). A connection to ζ and a valid implication to Re(s)=1/2 are still required (O pp. 81-87; N p. 33). The fields φ(i), φ(i,e), φ(i,e,π) mentioned in N p. 33 require definitions, including a base field, before they can be used in an argument. The geometric results proved here do not supply that missing argument.')
    p('<b>Screenshot ambiguity resolved by the file.</b> The saved formula in geogebra-export_pi_ln_S.ggb multiplies S by ln(S)/π. It is not the power S<super>ln(S)/π</super>. Consequently h(1)=0 and h(0+)=0. Claims based on the alternative power expression, including reciprocal-S symmetry, do not apply to the saved model.','small')

    page('Sources, files, and verification record')
    p('<b>[3]</b> Shaimaa Said Soltan, <i>Reciprocal Maps from Complex Powers and Logarithmic Wrapping</i>, local source reciprocal_wrapping_shaimaa_said_soltan.tex, under C:/math_operation/Logarithmic_Wrapping. The definitions and exact wrapping formula, fixed-coefficient sum, and angle-dependent thresholds were checked against that source. Its input variable is renamed u here to distinguish it from the GeoGebra parameter S.')
    p('<b>[4]</b> Shaimaa Said Soltan, <i>Complex plane manifold and unfolding to Euclidian plane_Complete.pdf</i>, supplied older manuscript. The title printed inside begins “Riemannian geometry manifold and unfolding using complex plane imaginary unit i as a frame of reference using axiomatic method”. PDF page positions are used in the appendices.')
    table([
        ['Local construction', 'Role in this development'],
        ['Page_22_Points.ggb', 'Original marked nodes with amplitude exp(e) and phase proportional to S.'],
        ['geogebra-export_pi.ggb', 'Amplitude changed to exp(π); phases at 0, π/2, π, 2π and 4π inspected.'],
        ['geogebra-export_pi_ln_S.ggb', 'Saved product h(S)=S ln(S)/π establishes the intended logarithmic phase.'],
        ['geogebra-export_pi_ln_S3.ggb', 'Current +ex grid and corrected Z₁-Z₅ tracking at A=9, B=0,1,2,3,4.'],
        ['geogebra_exact_return_B_positive.ggb', 'Separate revised periodic-radius simulation; h and q visible, exact-return jump control and distance readout.'],
    ], [230, 274])
    p('The scripts create_torus_note.py and formal_unfolding_extension.py generate this PDF and its figures. verify_unfolding_models.py verifies the sign conventions, explicit grid substitutions, branch wrapping away from cuts, harmonic reindexing, spiral turn factor, periodic-radius returns, counterexamples to a universal continuous-grid return, and the torus regularity condition. Numerical checks support the exposition; they do not replace the proofs.')
    p('The return simulation was checked in GeoGebra with B=1, at an intermediate value S=1.5, and at the first two exact-return controls. Computed S values are floating-point approximations to (15.1). No theorem of full continuous-plane recurrence is asserted. The author\'s frame interpretation, the exact algebraic consequences, and the explicit later model changes are distinguished throughout.')
    p('Section 18 and its figures are generated by time_torus_extension.py. verify_time_torus.py checks time derivatives, spatial metric coefficients, the induced metric and its Lorentzian condition, radius bounds, moving-parameter endpoint returns, and stereographic identities. These are numerical consistency checks alongside the displayed derivations.','small')
    p('Section 19: string_model_extension.py; verify_string_model.py checks loop closure, the pullback metric, its determinant, and tangential relabelling. It does not test action stationarity or quantum consistency.','small')
    p('<b>Author:</b> Shaimaa Said Soltan. <b>AI assistance:</b> OpenAI ChatGPT (Codex), for calculations, exposition, figures, and document preparation. Updated December 7, 2026. Research: CC BY 4.0; software: MIT, as specified in the repository.','small')
