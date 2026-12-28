# D29 · The immersion chord and the mass of a fixed profile

23 December 2026 · [Question](D29.md) · [PDF](../review/D29.pdf#page=40) · [Reader](../review/D29.html#sec:immersionchord) · [Expanded TeX](../review/D29.tex) · [Next](D30.md)

## Scope and dependencies

On the given smooth exact graph assume only [(11.1)](../review/D29.pdf#page=32).
Use the same compact plane family $|p|\le A_1$, $Q_p\ge q_1$,
normalized chart, spatial cutoffs and orthonormal frames as in
§§2 and 11. All constants are uniform in the interval, $r$, the
trace, the higher norms and both time directions. Fix the profile box
before choosing $C_0$, $c_*$ and the smallness of $\varepsilon$.
There is no bound on $\mathcal I(J)$ or optical input here.
No new result from a paper is used.

| Conclusion | Location | Inputs |
|---|---|---|
| Slab, two separate profiles, original question (12.9) | [§12.4](../review/D29.pdf#page=39) | $j\ge1$, $r=2^{-j}\le c_*|J|$, $C_0c_*\le1/4$, $t,t'\in J$ |
| Stronger kernel estimate (13.1) | [Proposition 13.1](../review/D29.pdf#page=40) | (13.10) and support in §13.4 |
| Propagation from a constant slope (13.2)–(13.5) | [§13.1](../review/D29.pdf#page=40) | (2.4), (2.5), (5.4), spatial gradient compatibility |
| Partial connection and two tails (13.6)–(13.9) | [§13.2](../review/D29.pdf#page=41) | (11.3), (11.4), (11.7), Gram normalization, (13.2) |
| Full endpoint derivatives (13.10)–(13.15) | [§13.3](../review/D29.pdf#page=42) | (11.6), (11.12), (13.7)–(13.9) |
| Coverage, signed Jacobian and box integral (13.16)–(13.19) | [§13.4](../review/D29.pdf#page=44) | Rank one determinant, (2.4), (13.5), (13.11)–(13.13) |
| Map at fixed $\theta$ and null wave (13.20) | [§13.5](../review/D29.pdf#page=45) | Joint frame bound, (13.10), (13.16) |
| Mass and derivative (13.21)–(13.22) | [Corollary 13.3](../review/D29.pdf#page=45) | (13.2), (13.10), (13.15)–(13.19), fixed smooth profile |

## Comparison with the earlier argument

Write $z=r\theta$, $W=J\cap[t-C_0r,t+C_0r]$, $D=r^{-1}\int_W B$,
$B_*=\min_W B$, $B_P=B(t)$, $B_R=B(t')$. The proof first
recovers the two bounds in [D08b (1)](D08-chord.md), in fact
with smaller coefficients. Here is a separate check of the
older route using (11.3). It explains the choice of path there.

* Pick $\sigma\in W$ with $B(\sigma)=B_*\le D$.
  Integrating $\|\partial_t w_k\|_\infty\lesssim\sqrt{\mu_k}B$
  from $\sigma$ costs at most $Cr D\sqrt{\mu_k}$ per block.
  Taking the weighted square sum for $k\le j$ gives
  $\sup_W B_{\le j}\lesssim B_*+r D(\sum_{k\le j}\mu_k^2)^{1/2}\lesssim D$.
  Cauchy–Schwarz in (11.7) gives $|\mathsf A_j(l)|\lesssim D B(l)$.
  For $k=j+n>j$, use also $d_k(l)\le\mu_k^{-1/2}B(l)$.
  Sum the lesser of $\sqrt r\,2^{n/2}D$ and
  $\sqrt r\,2^{-n/2}B(l)$ to get $T_j(l)\lesssim\sqrt{r D B(l)}$.
* Go from $(t,x)$ to $(\sigma,x)$, then $(\sigma,y)$ and
  finally $(t',y)$. On $|R-P|\le C_0r$ the length is $O(r)$
  and $\int B\,|dh|\le 2\int_W B+|x-y|B_*\lesssim rD$.
  Integrate $\partial s_j$ against this path and use
  $|q-s_j|\lesssim\sqrt r B$ for the height. This proves
  $\sup|s_j-v|+|\epsilon_F|/r\lesssim\sqrt r D$ even when $t=t'$.
  Hence the partial projected frame varies by at most $CrD^2$.
  Its full tail at $R$ costs $C(\sqrt r D\,T_j(R)+T_j(R)^2)
  \lesssim rD(D+B_R)$ after projection. At $P$ the tail and
  (13.15) each cost $CrD B_P$. This checks [D08b (2)–(6)](D08-chord.md).
* Putting the spatial leg at $t'$ replaces $D$ in the path
  bound by $D+B_R$. The resulting product $rB_P B_R$ can be
  absorbed for (12.9) by the two squares, but that argument
  loses the small factor $D$ in the first endpoint estimate.
  Also $D^2\le2C_0\mathcal A_r(B^2)(t)$. Converting an integral
  along the straight segment to a time integral would divide
  by $|t'-t|$. That step is unavailable on the whole ball.

### What improves in §13

The new input is the exact current relative to a constant slope.
The negative temporal square of $D^2\varrho_0=a_0^2m^{-1}$ is
reversed by $-\Delta q_0\Delta\mathsf J^0$ in (13.3).
The spatial flux has a plus divergence on the right. A ball
shrinking faster than its absolute flux divided by the energy
density works in either time direction. For $M=2^l$ and
$V=\Lambda_l(\sigma)/M$ the $k$th spatial annulus contributes
$O(2^{-6k}V^2)$ to the square in (13.5). Integration by parts
in (5.4) costs $O(MV)$ on the kernel and $O(M\varepsilon V)$ on
the coefficient. This covers unit output from high inputs.
There is no global integration of the nonzero constant slope.

Use the same minimizing $\sigma$ for every $k\le j$ before
taking the square sum. For $k>j$ minimize separately on the
window of radius $\mu_k^{-1}$ about the relevant endpoint.
These windows have length at least $\mu_k^{-1}$ even at
a face. Thus $B_*\le D_A\le\min(B_A,D)$ in (13.6) for
$A=P,R$. The extra $\mu_k^{-1}$ in the height tail makes
the growing branch of (13.8) summable by itself. Integrate
only the low part of the height along the straight segment.
This removes the time denominator. The connection costs
$O(B_*^2)$ uniformly on $W$.

**First failed bound.** Taking an absolute norm on the full
frame tail before projection gives $O(\sqrt r B_A)$ in the
displacement, or $O(r^{-1/2}B_A)$ in the coefficient of
$r^{-3}$. This does not imply a quadratic bound. Project the
normal in (11.12) first. Its tangential projection carries
$s_k(A)-v$ by (13.13). The sum is bounded by
$C(|s_j(A)-v|T_j(A)+T_j(A)^2)$. In (13.15) the differentiated
projection has tangent sign minus and its normal term retains
$\epsilon_F$. Hence the errors from $P,R$ respectively are
at most
$$
 Cr(B_P D_P+B_*D_R),\qquad CrB_R D_R .
$$
Their sum is bounded both by $Cr(B_P^2+B_R^2)$ and by
$CrD(B_P+B_R)$. The opposite constant columns cancel before
taking norms. This gives (13.1) after the factor $r^{-4}$
and removes the window average of $B^2$ in (12.9).

If $D=0$ the continuous nonnegative function $B$ vanishes
on $W$. For $0\le B\le M_1$ there with
$\int_W B\le r\eta M_1$, $0<\eta<1$, a spike at either or
both endpoints costs $O(\eta M_1^2)$ in the coefficient.
With $B_P,B_R\le\eta M_1$ the cost is $O(\eta^2 M_1^2)$.
The number of components of the spike set is immaterial.
These are tests of the estimate for any admissible graph,
without prescribing an arbitrary time history for a solution.

## Support, orientation and differentiated mass

At fixed $P$, $h\mapsto h+U_v\epsilon_F$ differs from the
identity by a map with Lipschitz constant $O(\varepsilon)$.
The ball in §13.4 maps into itself and lies within the slab.
Indeed $\iota h^0\ge cr/2$ and $|h|\le C_0r\le |J|/4$,
whereas at least half the interval is available on the chosen
side. Thus every point of the profile box has exactly one
preimage, even at the midpoint or a face. At fixed $\theta$
the map in the opposite variable has volume ratio $\det M$
in the two full frames. The $O(\varepsilon r^{1/3})$ bound on
its coordinate derivative minus identity gives injectivity
on each convex half. At the midpoint use separate traces.
Even on a flat graph the forward and backward kernels need
not agree there.

With $w=q(R)$, $\zeta=w-v$, the positive factor converting
$r^{-3}\varrho_w\,dt'\,dy$ to $d\theta$ is
$$
 \mathfrak J=\frac{\varrho_w}{\varrho_v(1+\zeta(U_v))}
             =\frac{1}{\bar m(\nu_v,\nu_w)},\qquad
 \mathfrak J^2-1=\frac{a_v^2 H_v(\zeta,\zeta)}
                            {(1+\zeta(U_v))^2}.
$$
The sign of the last numerator can change. For $p=v=0$
the density is below one for pure time and above one for
pure space. On a single parallel null wave the density is
one while (13.15) contributes $\sigma'\epsilon_F$ in the
null direction, as computed in [§13.5](../review/D29.pdf#page=45).
That test has infinite transverse norm. The next test uses
Schwartz data.

The pointwise error in (13.18) may involve $B_R$. In the
integral over $\theta$ one constant comparison works on
every slice. Take $q_*=q(\sigma,x)$, $B(\sigma)=B_*$.
The weight in (13.5) dominates a constant times $r^{-2}$
on $|y-x|\le C_0r$ and the spatial cutoff has unit mass.
This gives $|v-q_*|\lesssim r\Lambda_j(\sigma)$ and
$r^{-2}\int_{|y-x|\le C_0r}|q(l,y)-v|^2\,dy\lesssim
r^2\Lambda_j(\sigma)^2$ for every $l\in W$. Using $|W|\le2C_0r$
gives (13.19).

Differentiating $\mathfrak J(P,\Phi_\theta(P))$ directly
exposes the full slope derivative at $R$. Instead differentiate
at fixed $R$, then split $\mathfrak J=1+(\mathfrak J-1)$ in
(13.22). The second part costs $Cr\Lambda_j(\sigma)^2$
times the profile norm by (13.19). Against density one the
constant column gives zero and the tangent term has integral
$(\operatorname{tr} A)\int K=0$. The remaining term is
$$
 -\int K(\theta)\,\frac{\zeta\widehat e\,c_b}
                          {1+\zeta(U_v)}\,d\theta .
$$
Use $|c_b|\lesssim\Lambda_j(\sigma)$ and Cauchy–Schwarz in
(13.19). Thus (13.21) has coefficient $B_*^2$, improving
the $D(D+B_P)$ of [D08c (5)](D08-current.md) for fixed profiles.

## Localized tests and the powers of the scale

We extend [D08d §§1–3](D08-tests.md) to each allowed base
plane, either sign and any fixed box with $H_*>c>0$.
Fix $c<s<H_*$ and $L\ge\max(1/c_*,2H_*,1)$ before letting
$r$ decrease. Choose real Schwartz $f$ with $f(0)=1$ and
smooth nonnegative Fourier transform even in each coordinate,
supported in $3<|\xi|<4$ away from $\xi_1=0$. Write
$$
 a_{\rm lin}(\tau)=(\cos(\tau|D_x|)f)(0).
$$
Concentrate the support near a radius $\rho$ with
$0<|\cos(s\rho)|<1$ and $\cos(2s\rho)\ne0$. Then
$0<|a_{\rm lin}(s)|<1$ and both $(a_{\rm lin}^2)'$ and $(a_{\rm lin}^2)''$ are nonzero
at $\pm s$, by approximation of the cosine and its first two
derivatives. Put $\widehat{f_1}=\widehat f/(i\xi_1)$, so $\partial_1 f_1=f$.

In unit variables take Cauchy data $\alpha(0,f)$ for $b=0$
and $\alpha(f_1,0)$ for $b=1$. Use only the smooth construction
in [D02 §9 (16)–(17)](D02-01.md) through its regularized
limit. The symmetrizer $\operatorname{diag}(-H^{00},(H^{ij}))$
is close to identity. The commutator with the outer cutoff
gains its inverse frequency against the differentiated inner
cutoff. Hence $|\mathcal H_3'|\lesssim\mathcal H_3^{3/2}$ by
spatial embedding, and higher energies propagate by (17).
For $\alpha L$ small the exact solution $F^\alpha$ exists
on $[-L,L]$ with $Q\ge q_1/2$ and slope $q^\alpha$ of size
$O_L(\alpha)$ in $C H^5$. The frozen system at zero is the
flat wave system. Its forcing on $q^\alpha$ is
$(\mathsf A^i(q^\alpha)-\mathsf A^i(0))\partial_i q^\alpha
=O_L(\alpha^2)$ in $C H^4$. Flat energy gives
$$
 q^\alpha=\alpha q_{\rm lin}+O_L(\alpha^2)
             \quad\text{in }C H^4\cap C^1 H^3 ,
$$
where $q_{\rm lin}$ is the unit amplitude linear slope.
In particular the estimates hold uniformly with one derivative
on every fixed compact box. This construction uses no estimate
at rough regularity.

Set $F_r(t,x)=r F^\alpha(t/r,x/r)$, $\alpha=c_1\varepsilon r^{1/3}$,
$I=J=[-Lr,Lr]$. The equation is preserved. Spatial scaling,
Fourier $L^1$ and bounded overlap give
$$
 \sup_I\|q\|_{H^{4/3}}\lesssim_L\alpha r^{-1/3},\qquad
 \sum_k d_k(t)\lesssim_L\alpha,\qquad
 B(t)\lesssim_L\alpha r^{-1/2}.
$$
For the last bound sum the weighted squares below $r^{-1}$
and use $d_k(t)\lesssim_L\alpha(\mu_k r)^{-2}$ above it by
three spatial derivatives in $L^2$. Choose $c_1$ small.
Then (11.1) and the interval constraint hold uniformly.
The integral of $B^2$ is $O_L(\alpha^2)$.

Take $P=(0,0)$, $R=(\pm rs,0)$, using the corresponding
one-sided profile at the common midpoint. Parity gives,
with $x^0=t$,
$$
 q(P)=\alpha\,dx^b,\qquad
 q(R)=\alpha a_{\rm lin}(s)\,dx^b+O_L(\alpha^2).
$$
At $P$ all partial slopes through $j$ vanish since the
Fourier supports of the cutoffs miss the initial annulus.
Also $r|\partial s_j(P)|\lesssim_L\alpha^2$ since the linear
time derivative has the same annular support.
Thus $v=0$, $\widehat e=I_3$, $\mathsf A_j(P)=0$ by the
projection recurrence and Gram formula. The moving projection
term is $O_L(\alpha^3)$ by (13.15) since
$|\epsilon_F|\lesssim_L r\alpha$. We have
$\theta=(\pm s,0)+O_L(\alpha)$ in the interior of the box.

For $S=P,R$ write $M_S=\pi_P\bar e(S)=I_3+O_L(\alpha^2)$
by (13.10) and the preceding projection estimate.
The full frame is $I_3+O_L(\alpha)$ by summing its increments.
Orthonormality in the ambient splitting at zero yields
$$
 M_S^T m M_S=m-a_0^2(q(S)e(S))^T(q(S)e(S)).
$$
Read off the $bb$ entry. With $d=m^{bb}a_0^2\alpha^2/2$
and no sum on $b$, this gives
$$
 (e_b^P z^b+1,\ e_b^R z^b-1,\ \mathfrak J-1)
     =\big(d,-d a_{\rm lin}(s)^2,d a_{\rm lin}(s)^2\big)+O_L(\alpha^3).
$$
Use (13.17) for the last entry. A fixed profile with gradient
$d\theta^b$ near the limiting point therefore gives
$$
 |(e_b^P+e_b^R)\mathcal K[K]|
          \gtrsim_L r^{-4}\alpha^2
          =c_1^2\varepsilon^2 r^{-10/3}.
$$
A disjoint bump can impose zero integral. This tests the
simultaneous bound as well as both separate derivatives.

For the mass use the temporal data $b=0$. Let
$H(\theta)=m^{-1}(q_{\rm lin}(\theta),q_{\rm lin}(\theta))$.
Uniformly in the box, $\Phi_\theta(0)/r=\theta+O_L(\alpha)$
and $\mathfrak J=1+a_0^2\alpha^2H/2+O_L(\alpha^3)$.
In (13.22) the constant column is $-\mathbf u_0+O_L(\alpha^2)$,
$\mathsf A_j(e_0(P))=0$ there and $c_0\epsilon_F=O_L(\alpha^3)$.
Consequently, for fixed $K$,
$$
 \left(m_K-\int K,\ r e_0m_K\right)(0)
     =\frac{a_0^2\alpha^2}{2}
          \int K(\theta)(H,\partial_0 H)(\theta)\,d\theta
       +O_{K,L}(\alpha^3).
$$
The error before integration is bounded by
$C_L\alpha^3(|K|+|\partial_\theta K|)$ after the exactly
vanishing constant terms are removed. On the time axis
$H(\tau,0)=-a_{\rm lin}(\tau)^2$. Take the difference of two smooth
unit bumps close to distinct nearby times around $\pm s$
on this axis. Since both first and second derivatives there
are nonzero, the two integrals stay nonzero for sufficiently
small fixed supports. This gives $|m_K|\gtrsim\alpha^2$
for a mean-zero profile and $|e_0m_K|\gtrsim\alpha^2/r$.
By (13.21) this forces $B_*\gtrsim\alpha/\sqrt r$.
Together with the upper bound, all window weights in this
example are comparable at their respective orders. The
nonzero mass error also bounds the left side of (13.19)
from below by a constant times $\alpha^2$. The powers in
(13.1), (13.10), (13.18), (13.19) and (13.21) are thus
attained. These examples leave open the relative optimality
of the window weights, the sharpness of operator norms after
further cancellation and the sharpness of local well-posedness
in this or any other gauge.

## Review and handoff

Independent derivations treated the projected frame, propagation
at the cutoff scale and localized tests. Three fresh adversarial
reviews examined the local energy and cutoff argument, the two
endpoint estimates, and the maps, signs and examples. Follow-up
checks covered the stronger box integral and mass derivative,
including the two-bump lower bound on tilted planes. The draft
now spells out the input time $t'\in J$ and distinguishes
positivity of the normal pairing from the sign of the quadratic
contraction. No remaining gap was identified through (13.22)
under (11.1) in these internal checks.

The [local checks](../tools/check.py) test the moving projection,
signed determinant, relative energy flux, connection trace and
inverse derivative on 75 rational jets, together with window
and dyadic inequalities. They check identities and powers only.
The linked PDF was printed from the offline reader. Native TeX
compilation remains unchecked.

The first pending manuscript bound is
[(13.23)](../review/D29.pdf#page=46) for the kernel of
$[e_b,\mathcal T[K]]$ in graph volume.
[D30](D30.md) asks for this estimate and its application to the
divergence and curl of an averaged one-form. Recovery of a spatial
projection from variable profiles, the projected spacetime bound
and the nonlinear theorem are still pending in this manuscript.
