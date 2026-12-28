# L42-03e · Independent review of the integration corrections

26 December 2026 · [Card](L42.md) · [Outline](../publication/sections/introduction.tex) · [Earlier objection](L42-03c-scope.md)

**Disposition.** The corrected chord description, wave error, count and
strict summation agree with the reviewed modules. The tilted example
does disprove control by the second cost alone. The three other section
diffs preserve the estimates. Two hypotheses should stay explicit when
integrating the outline. Use $0<|I|\le1$ in normalized time and the
specific optical launch below. The stronger readings fail even on a
plane. The first estimate still awaiting proof in the article is the
propagation at line 101. This review leaves the claim status unchanged.

## Versions and section changes

SHA-256 prefixes compare [the submission](../review/2026-12-26-publication-01-submitted/sections/introduction.tex)
with [the revision](../publication/sections/introduction.tex) and their companion sections.

| Section | Submitted | Revised | Scope |
|---|---|---|---|
| introduction.tex | 2491B439C684 | CA4B4BE2E385 | Revised lines 71–203 |
| geometry.tex | 880BBB66E601 | 13622645D624 | Four hunks |
| traces.tex | FBF22C2D7262 | 651A0D6CA847 | Two hunks |
| energy.tex | 7F9D592BAC2C | 64824FCC7B06 | Operator and elapsed time |
| theorem.tex | 7BA10FD03844 | 7BA10FD03844 | Conventions only |

In geometry the harmonic scalar formula now explicitly assumes a
solution. Indeed $H^{\alpha\beta}\mathbf\Gamma^\rho_{\alpha\beta}
=U_q^\rho H^{\alpha\beta}\partial_\alpha q_\beta=0$.
The threshold wording concerns the smooth estimates in that section
and the energy section. The orientation assertion refers to $e^{(j)}$.
In traces the equation holds in the interior and the continuous
representatives supply the data up to included faces. This introduces
no assumption of differentiability at a face in the weak formulation.
In energy $\mathfrak L G=(\mathbf D^\alpha G_\alpha,dG)$ is consistent
throughout and distinct from the vertical $\mathcal L_q$. With elapsed
time $\sigma$ the boundary term remains
$\vartheta'(2D+\epsilon V\cdot x/|x|)\le0$ for either sign. No remaining
change in the three diffs affects the argument.

## Graph differences and the first deferred estimate

Use the whole smooth class with $J=I$ from geometry, including the
length restriction preceding eq:smooth-class, $q\in C(I,H^\infty)$,
$5/3\le r=1+\gamma\le7/4$, $E\le\varepsilon$, and temporarily
$\mathcal I(q,I)\le1$. At lines 90–95 the scalar entries are
$w_{ab}=\Theta(e_a,e_b)$. For displacement $z=R-P$ and $v=\mathsf S_jq(P)$
the chord equals
$\mathcal E_v z+Z(F(R)-F(P)-v(z))$. Its projected coordinates in
$e^{(j)}(P)$ replace $Z$ by $U_v$ and apply $(e^{(j)}(P))^{-1}$.
Subtracting the multiple of the auxiliary kernel makes the integral
zero in $\varrho_q(R)\,dt'\,dx'$. This permits the differences of
$w$ and its sources for fixed spacetime displacements. Trace and curl
remove $\mathbf D\Theta$ separately at each event by eq:scalar-source.
See [chords](../tex/chords.tex) B8FFB05CA7B9, eq:ch-ambient,
eq:ch-average, eq:ch-translations and eq:ch-source.

The stronger propagation needed for the observation is
$$
 \mu_j^\gamma D_j(I)\lesssim C_j,\qquad
 D_j(I)=\sum_l\min(1,\mu_l/\mu_j)
 \left(\mu_l\sup_I\|P_lq\|_2+\sum_{\alpha=0}^3\sup_I\|P_l\partial_\alpha q\|_2\right).
$$
[Propagation](../tex/propagation.tex) 38C7D1A39BB5, Lemma 3,
applies with $\omega_l=2^{-|l-j|/8}$ from either initial face.
The margin is at least $1/8$. Cauchy–Schwarz after division by the
weight leaves decay exponents $1-\gamma-1/8$ and $\gamma-1/8$,
both positive uniformly. The diagonal gives line 101. Basic column
energy alone does not give this sum of separate suprema.

## Which parametrix has the stated wave error

At lines 106–124 the identity works for every future optical $u$ on
the coarse graph. At lines 141–144 use the family in
[rays](../tex/rays.tex) 652A7846F055, Lemmas 1–2, eq:ray-eik.
Write $M=M_k$, $A=\mathsf S_kF$, $\Lambda=\Lambda_k$ as in
eq:frame-sizes, $d_D=|D|$, $\mathcal J=\mathcal J_k(D)$ and
$D_0=\sqrt{M d_D\mathcal J}=\sqrt{U\mathcal V}$. The small sum on
the piece gives $M(1+Md_D)\le2\lambda$ and small $D_0$.
Choose an interior anchor $\tau_D$ with
$d_D\Lambda(\tau_D)^2\le2M\mathcal J$ and launch
$u(\tau_D,x,\omega)=x\cdot\omega$. This time is distinct in purpose
from the data face $t_*$ of the envelope.

For $\rho=|\xi|$, $\omega=\epsilon\xi/\rho$ and a fixed smooth
annular profile $\vartheta$, use
$$
 \psi_f=\frac{(2\pi)^{-3/2}}{\lambda}\sum_{\epsilon=\pm1}
 \int e^{i\epsilon\rho\widetilde u(t,x,\omega)}
 \vartheta(\xi/\lambda)f_\epsilon(\xi)\,d\xi,\qquad
 \sum_\epsilon\|f_\epsilon\|_{L^2_\xi}^2=1 .
$$
Here $d\xi=\rho^2d\rho\,d\omega$. The full spatial output on the exact
graph has symbol relative to the profile
$$
 -\frac{\rho^2}{\lambda}H_q(d\widetilde u,d\widetilde u)
 +i\frac{\epsilon\rho}{\lambda}\square_{\mathbf g}\widetilde u .
$$
The vertical decomposition gives $H_q(du+c\,dh)=V-(Vh)U_q$ with
$V=L'_v$, hence the normal square contributes $-a_q^2(Vh)^2$.
For $S=(\mathbf D^v)^2u$ the contraction $S(V,\cdot)=0$ gives
$dc(V)=a_v^2\partial^2 A(V,V)$. The wave row is
$H_q^{\alpha\beta}(S_{\alpha\beta}+2h_\alpha c_\beta+h c_{\alpha\beta})$
by $\square_{\mathbf g}F=0$, with ordinary coordinate subscripts on
$h,c$. Only the exact graph needs minimality.

Set $K_0=\Lambda(\tau_D)+M\mathcal J$, $R_0=\Lambda+K_0$.
Using [fixed time](../tex/fixedtime.tex) D1B68587F49D, Lemma 1,
and [error](../tex/error.tex) 8433DCA10741, eq:err-waves,
eq:err-signed through eq:err-cost, the two operator costs are
$O(\lambda\Lambda^2/M^2)$ and
$O(K_0+\Lambda R_0/M+\|h\|_\infty\|\partial_t^3 A\|_\infty)$.
The contraction above is taken before the operator estimate.
By the ray bounds, $d_DK_0\le\sqrt2D_0+D_0^2$,
$\int_D\Lambda\le D_0$, $\int_D R_0^2\lesssim M\mathcal J$ and
$\|h\|_\infty\|\partial_t^3 A\|_\infty\lesssim
\Lambda(\Lambda+E^6)/M$. Integration gives $O(D_0+\mathcal V)$ in
$L^1_D L^2_x$, as in eq:err-wave. No projection on output or small
$\lambda\|h\|_\infty$ enters.

**Scope test.** The outline describes a construction. If lines 141–144
were read as uniform for arbitrary future optical functions from line
108, take $q=0$ and launch $u(0,x,\omega)=x\cdot\omega+\eta a(x)$
with $a$ smooth compactly supported, $a(0)=da(0)=0$ and
$(a_{22}+a_{33})(0)\ne0$. Small fixed $\eta$ gives global spatial
ray maps on a short piece since the straight ray velocity has
derivative $O(\eta)$. At zero the eikonal equation implies
$\square_m u=\eta(\Delta a-\partial_{\omega\omega}a)$.
A cap input as below gives a nonzero error although $\mathcal V=0$.
Specifying the launch on each piece removes this ambiguity.

## Independent test of the tilted example

[L42-03c](L42-03c-scope.md) D40AF5B7F62C, lines 123–160, is supported.
Fix an admissible $p=(0,p_1,0,0)$, $p_1\ne0$, so
$n_p=1$, $\ell_1=p_1/\sqrt{1+p_1^2}$. Use $M=1$ and fixed dyadic
$\lambda\ge2$. Take a smooth nonnegative nonzero radial Fourier bump
for $\widehat f$ in $|\xi|<1/2$, so $(f_{22}+f_{33})(0)<0$.
For amplitude $\alpha>0$ the data are $(\alpha f,0)$ in the chart.
Already
[construction](../tex/construction.tex) CF0679C22C1B, Lemma 3,
eq:sm-local, gives a common short interval and $O_m(\alpha)$ slope
in each fixed $H^m$. Thus $Q\ge3Q_p/4$ for small $\alpha$.
The solved system gives the same slope bounds after any fixed
number of time derivatives, allowing higher spatial orders.
Bernstein then gives
$|\Lambda_0(t)-\Lambda_0(0)|\lesssim\alpha|t|$ with
$\Lambda_0(0)=\alpha\|\partial_x f\|_\infty>0$. Choose a fixed
short symmetric piece with good anchor zero and $U$ small.
Then $\mathcal V\asymp\alpha^2$, and $k=0$ is the lower boundary
choice since $|D|/(\lambda^2\mathcal J_0(D))\to\infty$.

An independent calculation uses the first variation. Write
$F=\alpha F_1+O(\alpha^2)$, where $\square_m F_1=0$ with data
$(f,0)$. The remainder holds in every fixed finite $C^l$ on the
piece by flat energy on $\square_m F=(m^{-1}-H_q)\partial^2 F$
with zero remainder data and the above bounds. As $F_1$ stays
in the cutoff plateau, $h=O(\alpha^2)$. Put $V_0=(1,\omega)$,
$c_0'=\ell(V_0)$, $u_0=x\cdot\omega-t$. Expanding the future
eikonal equation gives
$$
 V_0 u_1=c_0' V_0 F_1,\qquad u_1(0)=0,\qquad
 u_1=c_0'\big(F_1(t,x)-f(x-t\omega)\big).
$$
Indeed $H_v=m^{-1}-m^{-1}(\ell\otimes v+v\otimes\ell)m^{-1}
+O(\alpha^2)$. The ray equations and their spatial derivatives
through order two differ from the flat ones by $O(\alpha)$ by
Gronwall, including the inverse position map. The future root
then controls time derivatives of $du$ to the same order. Thus
the quadratic remainder in the transport equation is $O(\alpha^2)$
in $C^2$, and integration along $V_0$ gives the expansion of $u$
in $C^2$ uniformly on fixed boxes and in $\omega$. Consequently
$$
 \square_{\mathbf g}\widetilde u
 =-\alpha c_0'(\Delta f-\partial_{\omega\omega}f)(x-t\omega)
   +O(\alpha^2).
$$
The principal row is $O_\lambda(\alpha^2)$ or smaller. The wave
coefficient at $(0,0)$ has constant nonzero sign near $\omega=e_1$
since $c_0'=\ell_1\omega_1$. Put the entire unit norm into a smooth
nonnegative positive-sign bump in this cap within the plateau.
The normalized error divided by $\alpha$ converges uniformly on a
fixed box by the compact frequency support and the integrable
majorant $C_\lambda |f_+(\xi)|$. Its limiting imaginary part at zero
is nonzero by the factor $\rho/\lambda$. On a fixed smaller box
this gives $\|\square_{\mathbf g}\psi_f\|_{L^1_D L^2_x}
\gtrsim_\lambda\alpha$. This defeats the former isolated cost and
agrees with the revised joint cost.

## Observation and summation

[Dispersion](../tex/dispersion.tex) DB6E57711D97, Lemmas 1–2,
uses $(EM^{-(\gamma-1/2)})^2\mathcal V\lesssim1$, automatic here.
The full angular kernel for rows $T_\epsilon,\lambda^{-1}\partial
T_\epsilon$ costs $C\lambda^3/(1+\lambda|t-t'|)$ by eq:disp-kernel.
Direct sum inputs pair the same signs. Lebesgue time integration
costs $C\lambda^2\log(1+\lambda|D|)$. [Transfer](../tex/transfer.tex)
CD946C94DD26, Lemmas 2–3, observes $\Pi G$ for unrestricted $G$
at cost $\sup_K\|G\|_2+\|\mathfrak L G\|_{L^1_K L^2_x}$ times
the observation factor. For $\Pi(\lambda q)$ the cost is $D_j(K)$
times that factor.
Here $\Pi=P_j$ in the application. Divide the last row by $\lambda$
and sum squares over pieces before using concavity of the logarithm.
This gives exactly $\lambda^{1-2\gamma}=\lambda^{3-2r}$ in line 163.

[Counting](../tex/counting.tex) 4B6C648D4DDB, Lemmas 1–3 at $\sigma=1/2$,
uses $\sum_k\mathcal J_k(K)\lesssim\mathcal I(q,K)$ by convolution.
For positive mass the ratio $2^{3k-2j}d/\mathcal J_k(K)$ grows by a factor in $[4,16]$
in $k$ and falls by four in $j$. For the last crossing below one
the ratio lies in $(1/16,1]$, so each $k$ occurs at most twice.
This gives $R_j=d^{1/3}\mathcal J_k(K)^{2/3}$ there and zero at
the two boundary choices. The additive cuts allow arbitrarily many
separated concentrations. Keep $|I|\le1$ explicit at line 77.
Without it a plane has $R=0$ but the first cost forces
$N_j\gtrsim d/\lambda$ for fixed $\lambda$ and unbounded $d$.

For $0<\Delta=r-5/3\le1/12$ the logarithm bound in lines 172–173
and $\|C\|_6\le\|C\|_2\lesssim e$ give the excess
$C\Delta^{-1}d^{1/3+2\Delta}\mathcal I(q,K)^{2/3}e^2$.
Young gives the stated $\Delta^{-3}d^{1+6\Delta}e^6$.
The energy and mass thresholds improve for $e\le c\sqrt\Delta$,
with continuity from either face. At equality one must instead use
$\|(\sqrt{1+j}C_j)\|_6^2$ against $\|R\|_{3/2}$, as stated.

Lines 187–203 preserve the separation of construction, comparison,
completion and local uniqueness. Matching inputs are
[construction](../tex/construction.tex) Lemma 4,
[comparison](../tex/comparison.tex) 55FF8359763C Lemma 1,
[balls](../tex/balls.tex) 349BA2C1F077 Lemma 3,
[completion](../tex/completion.tex) 7E3A111AEA50 Lemma 1,
[assembly](../tex/assembly.tex) A0A8C1491A0F eq:asm-primitive and
[local](../tex/local.tex) 3336B178A42D Lemmas 3–7.
This is a dependency check only. No literature or downstream proof
was reaudited.
