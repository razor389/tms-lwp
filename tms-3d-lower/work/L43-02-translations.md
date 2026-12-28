# L43-02 · Displacements, output projections and the two weights

26 December 2026 · [L43](L43.md) · Independent derivation for §4

**Verdict.** The proposed source increments imply all the L15 bounds
through eq:tr-weighted. The fixed-displacement estimates and the
annular estimates use different source densities downstream. The
two weights needed for propagation are $1$ and $2^{-|l-k|/8}$,
uniformly in the center $k\ge0$. The mixed tail of L14 eq:src-mixed
can be omitted. A separate cutoff estimate for the later wave error
is given in (9) below. This is a calculation on a given graph and a
check of the required inputs, before review of the integrated text.

## Inputs and increment check

Use the original slices $y=C_pX=(t,x)$, $|p|\le A_1$, $Q_p\ge q_1>0$,
and a smooth exact graph with $q=dF\in C(J,H^\infty)$, $J$ closed,
$0<|J|\le1$. Put $r=1+\gamma$, $2/3\le\gamma\le3/4$,
$\delta=\gamma-1/2$, $E_t=\|q(t)\|_{H^r}$,
$E=\sup_J E_t\le\varepsilon$ as in §2. The slope ball keeps
$Q(P(v))\ge3Q_p/4$ and $-H_v^{00}\ge1/2$. Use increasing time,
one-sided at each included face, and positive component norms in
$dt,dx$. The graph measure is
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$,
$\varrho_v=a_0/a_v$. All constants are uniform in the indicated
plane family, $\gamma$, faces, intervals and higher norms, allowing
the fixed cutoff and explicit parameters. There is no mass assumption.

For $w_{ab}=\Theta(e_a,e_b)$ put
$\mathcal S=(m^{ca}e_c w_{ab},e_c w_{ab}-e_a w_{cb})$ (sum $c,a$
in the trace alone). In §3 eq:scalar-source the covariant derivative
of $\Theta$ drops out by symmetry and zero trace. Keep both
$\Theta(\mathbf D_{e_c}e_a,e_b)$ and
$\Theta(e_a,\mathbf D_{e_c}e_b)$ in the contractions. Mixed Hölder
first gives
$$
 \|F_{\rm src}\|_{L^1_I L^2_x}
 \lesssim\int_I B(t)^2\|\partial_x q(t)\|_2\,dt,\qquad
 F_{\rm src}\in\{\mathcal S,\varrho_q\mathcal S\}.
$$
Taking the two translated values separately loses the small
displacement power. To recover it write $s_l=\mathsf S_l q$,
$q_l=P_lq$, $\mu_l=2^l$ including $l=0$, and
$$
 \alpha_l=\mu_l\|q_l\|_2,\qquad
 \beta_l=\alpha_l+\sum_{\alpha=0}^3\|\partial_\alpha q_l\|_2,\qquad
 [U]_{l,p}=\|U\|_p+\mu_l^{-1}\sum_{\alpha=0}^3\|\partial_\alpha U\|_p .
$$
In the next estimates through (1) read each bracket as $[\,]^x$
and $v_l=\alpha_l$ when omitting the exterior time derivative,
or as $[\,]$ and $v_l=\beta_l$ for all four.

For $w^{[l]}$ use the frame $e^{(l)}$ and insert
$a_{s_l}(\partial_i s_l,A^i(s_l)\partial_i s_l)$ in the respective
spatial and time rows of the form. In $F_{\rm src}^{[l]}$ use these
same substitutions in the contracted terms, with density $1$ or
$\varrho_{s_l}$ inserted before subtraction. The full connection
uses $\partial_t s_l=\mathsf S_l\partial_tq$. Put
$V_l=A^i(s_l)\partial_i s_l$. Each of $w^{[l]},V_l$ has the form
$C^i(s_l,Y_l)\partial_i s_l$. Let $\Delta_l$ subtract the preceding
approximant, starting from zero for these fields and sources.

For $k=l-1,l$, the frame proof gives
$[s_k]_{l,\infty}+[Y_k]_{l,\infty}\lesssim1$ and
$[\partial_x s_k]_{l,\infty}\lesssim\Lambda_l$ by spatial
Bernstein on the first derivatives. In fact
$\|\partial Y_k\|_\infty\lesssim\Lambda_k$ by the unnormalized
connection estimate after eq:transport. Here
$\Lambda_l\lesssim\min(\mu_l E_t,\sqrt{\mu_l}B)$ by summing
$d_n=\|q_n\|_\infty$ and by Cauchy–Schwarz on
$\min(\mu_n,\mu_l)/\sqrt{\mu_n}$, respectively.
Spatial Bernstein also applies to $\partial_t q_l$ and gives
$[q_l]_{l,2}\lesssim v_l/\mu_l$,
$[\partial_xq_l]_{l,2}\lesssim v_l$ in the respective brackets.
The identity $\Delta_lY=-(U_{s_l}\otimes q_l)Y_{l-1}$ and the
integral of $dC^i$ between the consecutive pairs give
$[\Delta_l C^i]_{l,2}\lesssim v_l/\mu_l$. Their segment stays in a
fixed smooth neighborhood. Hence
$C_l^i\partial_i q_l+(\Delta_l C^i)\partial_i s_{l-1}$ costs
$O((1+\Lambda_l/\mu_l)v_l)$ and
$$
 [\Delta_l w]_{l,2}+[\Delta_l V]_{l,2}\lesssim v_l,\qquad
 [\Delta_l F_{\rm src}]_{l,2}\lesssim B^2v_l .                 \tag{1}
$$
The last bound is the proposed L14 input. To check its dependence
on the cutoff bound, let $D_k$ denote the unnormalized connection
in §2 eq:transport for this paragraph. After one more derivative
the recurrence costs at step $k$
$C(\Lambda_k^2+d_k\mu_k^{3/2}B)\lesssim\mu_k B^2$ if
$\|\partial^2s_k\|_\infty\lesssim\mu_k^{3/2}B$. Bounded subproducts
give $[D_k]_{l,\infty}\lesssim B^2$ for $k\le l$.
In the last step keep the explicit $q_l$ in the scaled $L^2$
bracket, giving $[\Delta_l D]_{l,2}\lesssim
(v_l/\mu_l)(B^2+\sqrt{\mu_l}B)$. Normalization is linear in $D_k$
with smooth coefficients. Differencing the bilinear expression in
$D_k,\partial_xs_k$ therefore costs
$$
 C v_l\left[B^2+(2B^2+\sqrt{\mu_l}B)\Lambda_l/\mu_l\right]
 \lesssim B^2v_l.
$$
This uses both bounds on $\Lambda_l$. On the fixed smooth graph
all these series converge absolutely through one derivative in
$C(J,L^2)$ by rapid decay of $\beta_l$ from the exact solved equation
and boundedness of $B$. The frame limit and $\lim V_l=\partial_tq$
identify the sums. The increments have no assigned Fourier support.

**Time row test.** On a plane with $\ell_{\rm sp}\ne0$, take compatible
face values $F=0$, $q_{\rm t}=V=A\psi(x)\cos(\lambda x_1)$ with
real Schwartz $\psi\ne0$ of Fourier radius $1/4$, $\lambda\ge4$,
$|A|\lambda^r$ small. Then $q_{\rm sp}=0$, $s_0=0$, and the solved
equation gives $\partial_t q_{\rm t}=\ell_{\rm sp}\cdot\partial_x(V^2)$
since the shift is $V\ell_{\rm sp}$. Thus
$(\partial_t s_0)_{\rm t}=(A^2/2)\ell_{\rm sp}\cdot\partial_x(\psi^2)$
is nonzero for $A\ne0$. Some
$\partial_t w^{[0]}_{i0}=a_0\partial_i(\partial_t s_0)_{\rm t}$
is nonzero despite $\alpha_0=0$. This tests the algebra of the
compatible jet. No existence theorem for these data is used.

## Fixed translations and averages

Let $I\subseteq J$ be closed of positive length, $h=(\tau,z)$,
$I_\tau=I\cap(I-\tau)$, $\delta_h U(t,x)=U(t+\tau,x+z)-U(t,x)$.
Put
$$
 b_l(I)=\mu_l\sup_I\|q_l\|_2+\sum_\alpha\sup_I\|\partial_\alpha q_l\|_2,
 \qquad d_v(a)=\sum_l\min(1,a\mu_l)v_l,\qquad D_j(I)=d_{b(I)}(1/\mu_j).
$$
For every real $0<a\le1$, $C_0>0$, one has
$$
 \begin{aligned}
 \sup_{|h|\le C_0a}\sup_{t\in I_\tau}\|\delta_h w(t)\|_2
   &\lesssim_{C_0} d_{b(I)}(a),\\
 \mathcal D_I(a)=\sup_{|h|\le C_0a}
      \int_{I_\tau}\|\delta_h F_{\rm src}(t)\|_2\,dt
   &\lesssim_{C_0}\int_I B^2 d_{\beta(t)}(a)\,dt
   \le\mathcal I(q,I)d_{b(I)}(a).
 \end{aligned}                                                    \tag{2}
$$
Fix $h$ first. For $a\mu_l\le1$ integrate
$(\tau\partial_t+z\cdot\partial_x)U(t+s\tau,x+sz)$ in $0\le s\le1$
for the increment $U$. Otherwise use its two values. For the field,
spatial translation preserves the $L^2$ norm and (1) gives the
minimum in (2). For the source the same calculation before the time
integral has $B^2\beta_l$ evaluated along the segment or at its ends.
Every map $t\mapsto t+s\tau$ has Jacobian one and sends $I_\tau$
into $I$, by convexity. Integrating first costs at most
$C_{C_0}\min(1,a\mu_l)\int_I B^2\beta_l$. Sum and then take the
supremum. This works with either sign of $\tau$. If $|\tau|=|I|$
one must still estimate the field between the two included faces.
The source integral is zero there. Empty intersections cost zero.
No continuation of the graph across a face was used.

For kernels supported on the same pairs with $|K(t,x,h)|\le a^{-4}$,
Minkowski at fixed $h$ and displacement volume $O_{C_0}(a^4)$ give
$$
 \Big\|\int K\,\delta_h F_{\rm src}\,dh\Big\|_{L^1_I L^2_x}
 \lesssim_{C_0}\mathcal D_I(a).                                  \tag{3}
$$
For $w$ the analogous $L^\infty_I L^2_x$ bound costs $C_{C_0}d_{b(I)}(a)$.
Allowing a further kernel factor
$B(t)^2+B(t+\tau)^2+a^{-1}\int_{I\cap[t-a,t+a]}B^2$ gives an
$L^1_I L^2_x$ bound $C_{C_0}\mathcal I(q,I)d_{b(I)}(a)$, since its
time integral at each $h$ is at most $4\mathcal I(q,I)$ by Fubini.
In L18 take $I$ here to be the enlarged interval $I^+$ there,
restrict the output to its original subinterval, and use the
one-sided average of length $a/8$. Its cost is $\mathcal I(q,I^+)/8$.
The density is bounded in the kernel. Cancellation of constants
in graph volume still requires a proof there.

**Order checks.** On $[0,1]$ take just one abstract source increment
$U(t)=\psi((1-t)/\epsilon)f$ with $\psi$ smooth, supported in
$(-1,1)$, $\psi(0)=1$, and $\|f\|_2=1$, $\|\partial_x f\|_2\le1$.
With $\mu_l=1/\epsilon$ dyadic its bracket is bounded by a constant
on the last $\epsilon$ of time, zero elsewhere. At $C_0=1$ and
$\epsilon\ll a<1$, the fixed-shift integral costs $O(\epsilon)$.
Taking $\tau=1-t$ inside the integral costs at least $a-\epsilon$.
Reflection tests the opposite face. Independently, $N$ weighted
entries of height one on disjoint time supports give slice
$\ell^2$ supremum one and $\ell^2$ norm of the suprema $\sqrt N$.
These are tests of norm manipulations alone.

## Outputs and weights

For an increment $U_l$ and $j\ge0$,
$$
 \|\Pi_jU_l\|_2\lesssim\min(1,\mu_l/\mu_j)[U_l]^x_{l,2} .        \tag{4}
$$
Use $\Pi_j=P_j$ or any uniformly bounded symbol supported in a
fixed rescaled annulus, allowing its bound and annulus in the
constant. The ball $P_0$ always uses the value bound. For $j>l$
invert one spatial derivative on the output annulus by Plancherel.
At a real annular radius $\lambda\ge1$ the same proof uses
$\min(1,\mu_l/\lambda)$. Both remote tails count. Applying (4) to
(1), using $\partial_t q_j=P_j\sum_l\Delta_l V$ and spatial
Bernstein on $q_j$, gives
$$
 \begin{aligned}
 \beta_j(t)+\|\Pi_j w(t)\|_2&\lesssim d_{\alpha(t)}(1/\mu_j),\\
 \|\Pi_jF_{\rm src}(t)\|_2&\lesssim B(t)^2 d_{\alpha(t)}(1/\mu_j).
 \end{aligned}                                                   \tag{5}
$$
There is no almost orthogonality assertion on the increments.
For later low subtraction, set $w^0=\mathsf S_{j-4}w(t)$ for $j\ge4$,
zero otherwise. The symbols $1-\chi(\xi/\mu_{j-4})$ and
$\mu_j^{-1}i\xi\chi(\xi/\mu_{j-4})$ are bounded by
$C\min(1,|\xi|/\mu_j)$, with the fixed gap included in $C$.
Apply this to each increment as in (4) and use (2) for the change
in time. For $s,t\in I$, $|s-t|\le\mu_j^{-1}$ this yields
$$
 \|w(s)-w^0\|_2+\mu_j^{-1}\|\partial_x w^0\|_2\lesssim D_j(I).
                                                                    \tag{6}
$$
At $j<4$ the minimum in $D_j$ is at least $1/8$.

For $0<\omega_j\le1$, $\omega_j/\omega_l\le
2^{\nu_+(j-l)_++\nu_-(l-j)_+}$, $\nu_\pm\ge0$, put
$g_j=\omega_j\mu_j^\gamma$, $\sigma=1-\gamma-\nu_+$,
$\eta=\gamma-\nu_-$, $\kappa=\min(\sigma,\eta)>0$.
Use $\|v\|_{\gamma,\omega}=\|gv\|_{\ell^2}$ and
$E_{\gamma,\omega}(t)=\|\alpha(t)\|_{\gamma,\omega}$.
For $0<\theta\le1$, the matrix taking $gv$ to
$(g_j d_v(\theta/\mu_j))_j$ has majorant at $m=l-j$
$$
 k_m=
 \begin{cases}
 \theta 2^{\sigma m}, &m\le0,\\
 2^{-\eta m}\min(1,\theta 2^m), &m>0 .
 \end{cases}
 \qquad
 \|k\|_{\ell^1}\lesssim\frac{\theta}{\sigma}
                            +\frac{\theta^\eta}{\eta}.           \tag{7}
$$
Sum the increasing part on $0<m\le\log_2(1/\theta)$ using
$1-\eta\ge1/4$. The positive tail is geometric with ratio
$2^{-\eta}$. Extend the input by zero for $l<0$ and sum the shift
norms. Use $\theta=1$ in (5). For (2) use Minkowski in time after
the fixed-shift bound, then (7) on $\beta(t)$ at each time. Thus
$$
 \begin{aligned}
 \|\beta(t)\|_{\gamma,\omega}
   +\|(\|\Pi_jw(t)\|_2)_j\|_{\gamma,\omega}
   &\lesssim \kappa^{-1} E_{\gamma,\omega}(t),\\
 \|(\|\Pi_j F_{\rm src}(t)\|_2)_j\|_{\gamma,\omega}
   &\lesssim \kappa^{-1} B(t)^2 E_{\gamma,\omega}(t),\\
 \|(\mathcal D_I(\theta/\mu_j))_j\|_{\gamma,\omega}
   &\lesssim_{C_0}\kappa^{-2}\theta^\eta
        \int_I B^2 E_{\gamma,\omega}(t)\,dt .
 \end{aligned}                                                     \tag{8}
$$
The analogous field bound uses (7) once on $b(I)$. The displayed
gap dependence in (8) is sufficient, with no optimality assertion.
For unit weights the slice size is equivalent to $E_t$ by the
partition of unity and finite overlap.

For $\omega_l=2^{-|l-k|/8}$ one can take $\nu_\pm=1/8$ by the
triangle inequality. Then $\sigma\ge1/8$, $\eta\ge13/24$.
At output $k$ the row in (7) for $\theta=1$ has uniformly bounded
square sum. Cauchy–Schwarz gives $\mu_k^\gamma D_k(I)
\lesssim\|b(I)\|_{\gamma,\omega}$, even for $k=0$. **Only after**
propagation from a face $t_*$ under the mass bound will the square
of this last norm cost $C\sum_l 2^{-|l-k|/4}\mu_l^{2r}\|q_l(t_*)\|_2^2$.
For the positive matrix at $\theta=1$, $\sigma=0$ is tested by
$\omega_j=2^{-(1-\gamma)(N-j)_+}$ on $0\le l\le j\le N$,
and $\eta=0$ by $\omega_j=2^{-\gamma j}$ on $0\le j\le l\le N$.
Each corresponding triangle has entries one. Taking $gv$ one
on $[0,N]$ and zero elsewhere forces a norm ratio of order at
least $N$. This concerns the absolute sum, without any claim of
failure for the projected PDE fields at those margins.

**Fourier normalization check.** This argument uses spatial
multipliers only. Under the unitary convention an annulus at
$\mu$ in a cap of aperture $\vartheta\le1$ has volume
$O(\mu^3\vartheta^2)$ from $\rho^2\,d\rho\,d\omega$. Its $L^2$
to $L^\infty$ cost is $C\mu^{3/2}\vartheta$ by inversion and
Cauchy–Schwarz, attained in order at $x=0$ by the normalized
indicator of such a sector. The $O(\vartheta^{-2})$ caps of a
bounded-overlap partition cost $O(\vartheta^{-1})$ on summing
their norms by Cauchy–Schwarz. This recovers the full Bernstein
power with no angular gain. There is no half-wave representation
or characteristic flux input in (1)–(8).

## Which cutoff bound is needed later

For $M=\mu_j$, the solved equation gives the divergence and
$\mathcal R$ in L43 by differentiating $A^i(q)\partial_i q$ once
and moving $\partial_i$ outside $A^i\partial_t q$.
The divergence costs $CM\Lambda_j$ by the §2 integration by parts
on $G(q)\partial_i q$ with $G=A^iA^h$, followed by Bernstein.
After substitution $\mathcal R$ has bounded coefficients times
two spatial derivatives. Set $f_l=\mu_l^r\|q_l\|_2$,
$c_l=\sqrt{\mu_l}d_l$. Both inputs $\le M$ cost at most
$C\sqrt M B\,M^{1-\delta}E_t$ by Bernstein. For
$\mu_n\le\mu_l$, $\mu_l>M$, the $L^2$ kernel and $L^2,L^\infty$
inputs cost
$CM^{3/2}\sum_{l>j}\mu_l^{-\delta} f_l
 \sum_{n\le l}2^{-(l-n)/2}c_n
\lesssim M^{3/2-\delta}E_t B$
by convolution. This permits both placements and all coefficient
frequencies down to $M=1$. Thus the cutoff input used in (1) holds.

For the later optical argument, a second split avoids a tilt
expansion. For any $X\ge M$,
$$
 \|\partial^2_{t,x}s_j\|_\infty\lesssim
 M\Lambda_j+M^{1/2}\Lambda_j E_t X^{1-\gamma}
                +M^3 E_t^2 X^{-2\gamma}.                       \tag{9}
$$
In fact the two lower inputs cost $\Lambda_j^2\lesssim M\Lambda_j$.
For $\mu_l>M$, $\mu_n\le\min(X,\mu_l)$ the lower derivative
sums to $C\min(X,\mu_l)\Lambda_j/M$ in $L^\infty$. The upper
derivative costs $\mu_l^{-\gamma} f_l$ in $L^2$. The $L^2$ kernel
costs $CM^{3/2}$ and the $\ell^2$ norm of
$\mu_l^{-\gamma}\min(X,\mu_l)$ is $O(X^{1-\gamma})$.
Above $X$ on both inputs use the $L^\infty$ kernel of size $CM^3$
and both $L^2$ derivatives, each summing to $O(E_t X^{-\gamma})$.
The same $M\Lambda_j$ covers every mixed derivative with a spatial
index. At $E_t>0$ take $X=(\sqrt M/E_t)^{1/(1-\gamma)}\ge M$.
The last cost becomes
$M^{(3-4\gamma)/(1-\gamma)}E_t^{2/(1-\gamma)}\le M E_t^6$.
At zero slope size all terms vanish. This gives
$\|\partial_t^3\mathsf S_j F\|_\infty\lesssim M(\Lambda_j+E^6)$
with scaled spatial derivatives by Bernstein.

In L22 eq:err-cost use $M^2\|F-\mathsf S_j F\|_\infty\lesssim\Lambda_j$.
The product with the third derivative integrates to at most
$C(\mathcal J_j+E^6\sqrt{M|I|\mathcal J_j}/M)$, sufficient for
the integrated bound at $\lambda\ge M$. Even the refined input at
L22 lines 460–468 follows from (9). At $0<\Lambda_j\le1$ take
$X=(M/\Lambda_j)^{1/(2(1-\gamma))}$. After division by $M$ the
last two costs are $O(E_t\sqrt{\Lambda_j}+E_t^2\Lambda_j^2)$
since $\gamma/(1-\gamma)\ge2$. At $\Lambda_j>1$ use the previous
choice. Neither step needs the sharper mixed tail. This concerns
the coefficient estimate alone, without a wave operator assertion.

## Dependencies and first remaining line

SHA-256 prefixes refer to the checked bytes. The [card](L43.md)
is E8B45FAB0579. The article inputs are [blocks and paths](../publication/sections/theorem.tex)
7BA10FD03844 eq:blocks–eq:paths, [geometry](../publication/sections/geometry.tex)
13622645D624 eq:chart–eq:slices, eq:solved, eq:smooth-class and
prop:frame through eq:transport and its proof, and [energy](../publication/sections/energy.tex)
64824FCC7B06 eq:column-source–eq:scalar-source. The comparison
targets are [L14](../tex/source.tex) 002E316EA05A eq:src-residual,
eq:src-mixed, eq:src-product and eq:src-main, and
[L15](../tex/translations.tex) 1738BD775796 eq:tr-increment through
eq:tr-weighted. The later modules below specify uses only.

| Checked module and locator | What §4 must supply |
|---|---|
| [L17](../tex/reconstruction.tex) A3C6ECB7473C eq:rec-norms, eq:rec-main, eq:rec-kernel | Separate block suprema including the time row and the initial ball. Its multiplier proof is independent of (8) and even allows zero gaps. |
| [L18](../tex/chords.tex) B8FFB05CA7B9 eq:ch-kernel–eq:ch-source | (2) for $w,\mathcal S$ on the enlarged interval. The kernel argument (3) can be done there in place of a separate lemma. |
| [L19](../tex/propagation.tex) 38C7D1A39BB5 eq:pr-input, eq:pr-move, eq:pr-leak–eq:pr-error | (7) on $b(I)$ with $\theta=1$. The initial comparison has better rates $2-\gamma-\nu_+$ and $2+\gamma-\nu_-$ from its own symbol. Use direct evolution for the ball. |
| [L20](../tex/rays.tex) 652A7846F055 eq:ray-coarse–eq:ray-min, [L21](../tex/fixedtime.tex) D1B68587F49D eq:ft-jets, [L22](../tex/error.tex) 8433DCA10741 eq:err-input, eq:err-cost–eq:err-third | The divergence identity and (9) suffice. The sharp tilt powers and the $B_{>j}$ alternative are unnecessary. |
| [L24](../tex/transfer.tex) CD946C94DD26 eq:trf-increments–eq:trf-subtract, eq:trf-w | Keep (1) for the field in full and the densitized source in spatial brackets, (5) on unrestricted inputs with smooth annular output and (6). The separate coefficient estimate in eq:trf-tails needs two scaled spatial derivatives from L17. |
| [L25](../tex/counting.tex) 4B6C648D4DDB eq:cnt-prop, [L32](../tex/uniqueness.tex) 6963A4D21C4D eq:path-envelope | Unit and centered weights suffice down to $\gamma=2/3$. Later weights in L32 lines 524–528 act after the envelope. |
| [L26](../tex/higher.tex) A0BFF4CCCF0C eq:hi-mixed, eq:hi-absorb, [L28](../tex/jacobi.tex) 6EC8BB96984C eq:jac-prop, [L31](../tex/completion.tex) 7E3A111AEA50 eq:lim-top | Higher energies and Jacobi use the propagated unit norm or its $D_j$ sum. L31 at $5/3<a<2$ applies the numerical kernel at $\gamma=a-1$ to already established higher path norms. |

The other L17–35 files have no direct additional use of L14–15.
The weighted slice $\beta$ bound in (8) supplies the version of the
source difference estimate with $\int B^2 E_{\gamma,\omega}$. For
the strict proof (2) with $\mathcal I(q,I)d_{b(I)}$ suffices. The
full time input $\beta_l$ in (1) and the separate suprema in $b_l$
remain necessary for this derivation.

The first line beyond these estimates for the article is the inverse
reconstruction, with $t_*\in I$,
$$
 \|b(I)\|_{\gamma,\omega}\,\stackrel{?}{\lesssim}\,
 \omega_0\|P_0q(t_*)\|_2+
 \|(\sup_I\|P_jw(t)\|_2)_j\|_{\gamma,\omega}.                    \tag{10}
$$
For the two required weights there is a short check. Multiplication
by the inverse coefficient in
$\partial q=a_q^{-1} e^{-T}w e^{-1}$ has block cost
$C2^{-|j-l|}$ by §2's $L^\infty\cap\dot W^{1,3}$ coefficient
argument (lines 235–245), using eq:frame-first, the solved row and
the smooth matrix inverse. For $j>l$ take one derivative of the
product and use $L^3_x\cdot L^6_x\subset L^2_x$, and for $j<l$ dualize
with an enlarged annular identity on input $l$. After conjugation
the rates are $\sigma$ and $1+\eta$. Take each time supremum
before Young's inequality. Invert the spatial derivative only at
$j\ge1$ and integrate $P_0\partial_t q$ from $t_*$ using $|I|\le1$.
This checks (10) for fixed positive gaps. The next stronger line
left to §5, if keeping L17 eq:rec-comm for the inverse coefficient
$A$, is
$$
 \|(\omega_j\mu_j^{\gamma+\delta}\sup_I\|[P_j,A]w\|_2)_j\|_{\ell^2}
 \stackrel{?}{\lesssim}\delta_p\|(\sup_I\|P_jw\|_2)_j\|_{\gamma,\omega}.
$$
The simple multiplication estimate has no such gain. The coefficient
tails for L24 and propagation of separate suprema from a face require
their respective arguments in §§5–6.
