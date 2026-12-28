# L58-03b · Higher orders at the original trace threshold

27 December 2026 · Independent bounded review of publication 17 final

**Verdict.** Supported for the order transfer in Lemma 50, including
(19.5). For each fixed $5/3<a<\infty$ and every finite $b>a$, the
same choice of $R_*$ works at $r=\min(a,7/4)$. Constants in the higher
norms can grow with $b$. No order-dependent smallness or additional
data assumption appears in this inference. This review takes the
statements in §§2–12 as inputs and checks the use of the localized
data and synthesis at this interface. It assumes the lower-order slab
and agreement on overlaps. It does not audit the proof of uniqueness.

## A sufficient choice of constants

Use $\Delta=r-5/3\in(0,1/12]$. All trace thresholds $c_j$ below mean
$\|q_*\|_{H^r}\le c_j\sqrt\Delta$ in the fixed chart (2.2). Write
$C_{32}$ for a uniform bound on $\sup_I\|q(t)\|_{H^r}/\|q_*\|_{H^r}$
for nonzero traces, $I=[-1,1]$. Let $C_S$ be the embedding constant
from $H^{5/3}$ into $L^\infty$, and let the closed ball of radius
$\eta_0$ lie inside (2.3). For the spatial multipliers (1.2) put
$$
 B_\chi=\max(1,\|\chi\|_\infty),\qquad
 L_\chi=\max(1,\sup_{l\ge0}\|\mathsf S_l\|_{L^\infty\to L^\infty}).
$$
They are finite by Plancherel and rescaling the convolution kernel,
respectively. One sufficient sequence of choices is
$$
\begin{aligned}
c_+&\le c_{32} &&\text{for the first line of (14.1)},\\
c_{36}&\le c_+\min(1,(2C_{32})^{-1}),&
c_{39}&\le c_{36}/B_\chi,\\
c_{\rm time}&=\eta_0/(2 L_\chi C_S C_{32}),&
c_{41}&\le\min(c_{39},c_{\rm time}),\\
2c_{\rm cell}\Delta^{1/4}&\le\min(c_{39},c_{\rm time},c_{41}).
\end{aligned}
$$
Additional fixed reductions for (12.2) and the small mass are
understood below. The last inequality follows uniformly by taking
$2c_{\rm cell}$ at most the same minimum. The factor two permits the
common-plane data in §19. For Lemma 50 alone the unperturbed bound
$C_0(M+1)R_*^{r-3/2}\le c_{\rm cell}\Delta^{3/4}$ in (18.7)
suffices. The extra quarter power gives
$\Delta^{-3}(2c_{\rm cell}\Delta^{3/4})^4=(2c_{\rm cell})^4$
in the observation bound. The only small trace used in (14.18) at order $b$
is at the original $r$. Applying Proposition 41 anew with parameter
$b$ when $a<7/4$ would require smallness at $\min(b,7/4)>r$.

## Why the integer step has one threshold

**Propositions 32–33 and Lemma 34 are supported at this interface.**
On a smooth exact graph use $H=\mathbf g^{-1}$ and
$V_h=\mathbf D^{h-1}\Theta$. The covariant commutator acts on every
slot with $-\mathbf R^\rho{}_{i\mu\alpha}$. In
$H^{\mu\nu}(\mathcal R_{\mu\alpha}\Theta)_{\nu\beta}$ the two
contributions are $-(\Theta H\Theta H\Theta)_{\alpha\beta}$ and
$(\Theta H\Theta H\Theta)_{\alpha\beta}
-\operatorname{tr}(H\Theta H\Theta)\Theta_{\alpha\beta}$ by (2.8).
The trace is signed. In commuting $\square_{\mathbf g}$ with
$\mathbf D_\alpha Z$, the derivative slot gives
$\mathbf{Ric}^\rho{}_\alpha\mathbf D_\rho Z$. The other terms are
curvature acting on $\mathbf D Z$ and the contracted derivative of
curvature acting on $Z$, as in (13.7). From $Z=V_h$ these introduce
orders $(1,1,h+1)$ and $(1,2,h)$. Differentiating old triples raises
the total by one. Thus $\square_{\mathbf g}V_{d-1}$ has total $d+1$,
including at $d=2$.

For $W=V_{d-1}$ and $G_{A,\nu}=(\mathbf D_\nu W)(e_A)$ the curl is
$$
 (dG_A)_{\mu\nu}=(\mathcal R_{\mu\nu}W)(e_A)
   +(\mathbf D_\nu W)(\mathbf D_\mu e_A)
   -(\mathbf D_\mu W)(\mathbf D_\nu e_A).
$$
Here $e_A$ lists all $d$ arguments. The divergence contributes
$(\square_{\mathbf g}W)(e_A)+(\mathbf D^\nu W)(\mathbf D_\nu e_A)$.
The stress term in (3.4) sees the symmetric derivative of $e_0$.
The curl and divergence need **all** $\mathbf D_\mu e_a$, supplied
by (2.13) even for $\mu=0$. Products of inverse frame matrices cost
$C_d$ by (2.14). The slice density is $2S(T,e_0)(\varrho/n)\,dx$,
$T=-nHdt$, and the bulk measure is $\varrho\,dt\,dx$.

Using (2.6)–(2.7), every time derivative of a spatial slope factor
of order $s$ produces $\partial_x^s(A^i(q)\partial_iq)$.
Connection terms add one differentiated slope, including temporal
slots. This proves (13.9) inductively with bounded coefficient
derivatives of each fixed order on the same ball. For the worst
triple write $m$ for the number of differentiated factors, $m\ge3$.
On homogeneous input annuli $k\ge l\ge v\ge\cdots$ place the first
in $L^2$, leave one derivative on each of the next two and move the
remaining powers to $k$. The multiplier cost is at most
$C_d 2^{(d-1)k+l+v}$. With $\eta_l=2^{l/2}\|\dot P_lq\|_\infty$
the summed cost is
$$
 C_d D_d E^{m-3}
 \sum_k\left(\sum_{l\le k}2^{-(k-l)/2}\eta_l\right)^2
 \lesssim_d D_d B^2 .
$$
Indeed (13.10) includes $l\le0$ by applying $\dot P_l$ to
$(P_0+P_1)q$. This absolute sum includes ties and every low output.
The analogous upper bound for $V_h$ with $m\ge2$ costs
$C_hD_hE^{m-2}\sum_l\|\dot P_lq\|_\infty\sum_{k\ge l}2^{l-k}$.
The single factor costs $C_hD_h$.

Absorbing $C_d E D_d$ in the reverse inequality would leave an
order-dependent restriction. The proof avoids it. The kernel
$|x|^{-2}$ is locally in $L^{10/7}$ and in $L^2$ outside the unit
ball. Bernstein for $\partial_xq$ in $L^{10/3}$ costs $2^{8l/5}$
on positive blocks, summable against the $H^r$ bound since
$r-8/5\ge1/15$. Hence (13.12) survives the dilation to $D_d=1$
when $D_d>0$. The scaled $V_h$ retain their upper estimates by
homogeneity. Interpolation from $\dot H^{3/2}$ gives the required
$L^2$ norm for $2\le h<d$, and $V_1$ uses $L^3$.

Polar averaging bounds $\int_0^\infty|\partial_xq(x+s\omega)|\,ds$
on at least half the directions at each $x$. Integrating
$|\partial_\omega V_h|\le C_d(|V_{h+1}|+|\partial_xq||V_h|)$
backwards there costs at most $\exp(C_d)$, with no absorption.
For $p_h=2d/h$, $z_1=3$, $z_h=2$ for $h\ge2$, the averaged endpoint
term costs $R^{-3(1/z_h-1/p_h)}$. Young's reciprocal kernel exponent
for the integral is $1-1/(2d)>2/3$, giving $R^{1-3/(2d)}$.
Both decay and growth exponents are positive for $h<d$, even
$d=2,h=1$ where both are $1/4$. Optimizing and descending yields
$\|V_h\|_{p_h}\le C_d\|V_d\|_2^{\alpha_h}$ with $\alpha_h>0$.
Differentiating $\partial_iq_\nu=a_q^{-1}(V_1)_{i\nu}$ gives products
of total order $d$, hence reciprocal sum $1/2$. Their upper bounds
force $\|V_d\|_2\ge c_d>0$ in this normalization. Undoing the dilation
gives $D_d\lesssim_d\|V_d\|_2$. The zero case is immediate. Now
$|\mathcal E'|\le C_d B^2\mathcal E$ gives (13.3) in either time
direction. Orders zero and one use (3.6) directly.

**Lemma 35 and restart.** The cutoff evolution (13.16) is a changed
equation, with mixed defect $(J_R^2-1)\partial_l v_{\rm t}$. For
$w=\partial_x^\alpha v$, $m=|\alpha|\ge1$, the worst commutator is
$$
 [\partial_x^\alpha,A^i(v)]\partial_iJ_Rv
 =\sum_{0<\beta\le\alpha}\binom{\alpha}{\beta}
 (\partial_x^\beta A^i(v))\,\partial_i\partial_x^{\alpha-\beta}J_Rv .
$$
For $m>1$ the top fractions on $\partial_x A^i(v)$ and
$\partial_xJ_Rv$ are $(|\beta|-1)/(m-1)$ and $(m-|\beta|)/(m-1)$.
They sum to one. By (13.17) and the chain rule the cost is
$C_m U\|\partial_x^m v\|_2$, $U=\|\partial_xv\|_\infty$, also for
$m=1$ directly. The $[J_R,\mathsf M]w$ term costs $C R^{-1}U\|w\|_2$
against $CR\|w\|_2$, and $\|\partial_t\mathsf M\|_\infty\le CU$
by (13.16). The real even cutoff gives self-adjointness. The matrix
$\mathsf M$ is positive on the normalized ball and $\mathsf M A^i$
is symmetric with mixed entries $H^{ij},H^{li}$ as in (13.14).
Only energies through order three determine $c_*$ in (13.15).
The error (13.19) tends to
zero for each fixed smooth trace. Uniform higher bounds for that
trace and (13.20) give the exact smooth limit before applying (12.2).

On each existing half from zero of length at most one, (12.2) gives
$E\le Cc_{32}\sqrt\Delta$ and $\mathcal I\le C(c_{32}^2\Delta+c_{32}^6)$.
Choose $c_{32}$ within Proposition 29 so that (2.10) holds, the mass
is at most one, and $\|q\|_\infty\le\eta/4$ for the local construction.
The $H_\gamma$ bound controls separate block suprema by (4.11),(6.1).
Order three of (13.3) permits restart with step bounded below by
$c_* /(1+C_3\|q_*\|_{H^3})$. This step can shrink along smooth
approximants. Each exact solution reaches both unit faces and its
order-$d$ bound uses $C_d\exp(C_d)$ independently of the approximant.

## Comparison and the two different truncations

**Propositions 36 and 39.** In Lemma 37 the graph reciprocals
$a_1,a_2$ and scalar reciprocal $a_3$ start at $(2,2,3)/7$.
Shifting $1/28$ from the largest index to the smallest leaves
$a_3>1/3$ for the ball and $2a_i/3\ge\Delta$ for $i=1,2$.
Lemma 31 applies to these finitely many reciprocals on a half with
mass at most one. After (12.9), the powers are $7a_i/3-2/3$
and $7a_3/3-1$, giving $2^{-(\max-\min)/12}$ times
$h^{2\gamma-1}c_i(K)c_l(K)\mathcal E_K(dZ)$. Summing first the two graph factors
against $2^{-|i-j|/24}$ and $2^{-|l-j|/24}$ costs
$C\|c(K)\|_{\ell^2}^2$ after the sum in $j$. By (12.10) the
absorption in Lemma 38 uses only $C E^2$. The scalar vertical
linearization is $\partial_\alpha(a_q H^{\alpha\beta}\partial_\beta v)$
with coordinate density, equal to the normal Jacobi operator on
$a_qv$ by (2.9). The conversion uses $L^3$ derivatives of $a_q^{\pm1}$
and $L^6$ after removing one constant from the vertical field.

On a fixed segment of smooth data (13.2) at orders zero and five
controls the coefficients in (14.10). The remainder (14.11) costs
$C_{\rm pair}\delta^2$ in both norms of (14.12), including the time
row by (13.20). For mesh size $1/N$ its total is $C_{\rm pair}/N$.
Take this limit for each fixed smooth pair. For the negative norm
the restart at $s$ spends at most $C_{32}c_{36}\sqrt\Delta$ before
the terminal perturbation. With $A_q=a_qH$ the momentum is
$-A_q^{0\beta}\partial_\beta v$. Multiplication by its coefficients
and $1/A_q^{00}$ is bounded on $\dot H^{-1}$ by duality using
$L^\infty$ and $\partial_x$ in $L^3$. The time component of
$w A_qdv-v A_qdw$ equals $v\pi_q(w)-w\pi_q(v)$. The error in the
terminal test tends to zero for fixed step, time and test before
taking suprema and sending the mesh size to zero. Thus neither the
pair constants nor a uniform perturbation size enter (14.1).

For each output $j$, solve from $\mathsf S_jq_*$ with the same
physical plane. The $H^r$ norm grows by at most a factor $B_\chi$, even for
sign-changing $\chi$. The discarded trace is supported in
$|\xi|\ge\mu_j$. The second line of (14.1) gives the squared cost
$C\sum_{l>j}2^{-2(l-j)}\|P_lq_*\|_2^2$ on output $j$, including
$j=0$. On the retained solution, (13.2) at $k=\lfloor b\rfloor+1$
and finite input overlap give
$C_k\sum_{l\le j}2^{-2k(j-l)}\|P_lq_*\|_2^2$ for $j\ge1$.
Use order zero at the ball. Multiplying by $\mu_j^{2b}$ yields
(14.18) with decay rates $k-b$ and $1+b$. Summing over $j\ge L$
gives (14.21). For this positive $b$, the first line of (14.1)
alone would still give a summable high-input rate $b$. The sharper
rate in (14.18) uses the negative norm.

**Proposition 41 and (15.7).** In a fixed cell the outer smoothing
$v_{i,N}=\eta(D_x/N)v_i$ is contractive at both orders, preserves
compatibility and converges in $H^b$. The order-$b$ trace tails are
dominated by those of $v_i$. Apply Proposition 41 at $a$ for lower
convergence, and (14.18),(14.21) at $b$ for the smooth slopes $q_N$.
The separate truncations $s_l=\mathsf S_l q_N$ of the evolved field
lie with their line segments in the coefficient ball since
$\|s_l\|_\infty\le L_\chi C_S C_{32}c_{\rm time}\sqrt\Delta$.
There is no need for $s_l$ to solve the equation.

Indeed $\partial_t s_l=\mathsf S_l\mathcal F(q_N)$,
$\mathcal F(w)=A^i(w)\partial_iw$. Telescope $\mathcal F(q_N)$
from zero using the exact difference
$$
 A^i(s_l)\partial_iP_lq_N+
 \int_0^1 dA^i(s_{l-1}+\theta P_lq_N)[P_lq_N]\,
                  \partial_i s_{l-1}\,d\theta .
$$
After $m'$ spatial derivatives keep the displayed block in $L^2$,
all truncated factors in $L^\infty$. For $m'=0,k$ the bound is
$C_k\mu_l^{1+m'}\sup_I\|P_lq_N\|_2$ by rescaling the smooth kernels.
Use annular inversion on output $j>l$ and the zeroth bound otherwise.
With $d_j^b$ as in §15 this gives
$$
 d_j^{b-1}(\partial_t q_N)\lesssim_k
 \sum_{l<j}2^{-(k+1-b)(j-l)}d_l^b(q_N)
 +\sum_{l\ge j}2^{-(b-1)(l-j)}d_l^b(q_N).
$$
For $j\ge L$ the inputs $l<L/2$ cost at most
$C_b2^{-(k+1-b)L/2}\|v_i\|_{H^b}$ in $\ell^2_j$ by the restricted
$\ell^1$ kernel. The other inputs cost their $\ell^2$ tail times
$C_b$. This handles all low returns and both time directions, with
the time supremum taken **inside** each output. For $b=r$ one can
take $k=2$ uniformly. For general $b$ the gap $k-b$ in (14.21)
can shrink as $b$ approaches an integer from below. This affects
constants only. Fixed outputs converge at order $b$ by the lower
convergence. The tails prove (19.5) and strong time continuity,
with uniform estimates in $N$ and in the plane family. Uniform tail
decay uses vanishing trace tails. A bounded family of traces supported
on successively higher annuli can already fail it at time zero.

## Return to the physical slab

**Lemma 50 is supported.** In (18.3) the higher-order square sum
uses (18.4) at $b>3/2$ and at most $\lceil b\rceil-1\le b$
derivatives of the slope in the cutoff error. Hence
$A_b(\mathbb Z^3)\le C_b R^{b-3/2}D_b$ with $D_b$ as in §18.
The chart (18.6) preserves the slices, with bounded Fourier overlap.
The time derivative of $U_i$ includes both $n_p\partial_t$ and
$(D_p\beta_p)\cdot\partial_x$. Synthesis (18.10) at $b,b-1>0$
costs $R^{3/2-b}$ and $R^{-1}R^{3/2-(b-1)}$ respectively. These
coincide and cancel the power in $A_b$. Omitted cells tend to zero
by the same square sum. The derivatives of the partition cancel
in the full sum by agreement. Integrating the velocity on $P_0$
and inverting the spatial gradient on the annuli proves (19.4).
The later finite mesh uses the lower-order data at each restart.
No unresolved inference was found in this transfer.

## Sources

The numbering uses [main.tex](../review/2026-12-27-publication-17-final/main.tex)
lines 10–12, 42–62 (SHA-256 prefix 3E142EB18A4E) and
[krs.sty](../../tex/krs.sty) lines 4–31 (96D39B73944D).

| Source | Locator | SHA-256 prefix |
|---|---|---|
| [theorem](../review/2026-12-27-publication-17-final/sections/theorem.tex) | (1.2)–(1.5), Theorem 1 | 7BA10FD03844 |
| [geometry](../review/2026-12-27-publication-17-final/sections/geometry.tex) | (2.2)–(2.14), Proposition 2 | 13622645D624 |
| [energy](../review/2026-12-27-publication-17-final/sections/energy.tex) | (3.1)–(3.6), Lemma 4, Proposition 5 | 64824FCC7B06 |
| [sources](../review/2026-12-27-publication-17-final/sections/sources.tex) | (4.11) | F56409F9D2C0 |
| [propagation](../review/2026-12-27-publication-17-final/sections/propagation.tex) | (6.1) | 45392886B548 |
| [transfer](../review/2026-12-27-publication-17-final/sections/transfer.tex) | Proposition 26, lines 12–53 | 5B2DAD19D718 |
| [counting](../review/2026-12-27-publication-17-final/sections/counting.tex) | Proposition 29, Lemma 31, (12.2)–(12.3), (12.8)–(12.10) | 740662B9B540 |
| [smooth](../review/2026-12-27-publication-17-final/sections/smooth.tex) | Propositions 32–33, Lemmas 34–35, lines 19–512 | 98B7E6FD008C |
| [comparison](../review/2026-12-27-publication-17-final/sections/comparison.tex) | Propositions 36, 39, Lemmas 37–38, (14.1)–(14.21) | 19407752ACB0 |
| [completion](../review/2026-12-27-publication-17-final/sections/completion.tex) | Proposition 41, lines 190–288, (15.5)–(15.7) | 61C5D5860187 |
| [assembly](../review/2026-12-27-publication-17-final/sections/assembly.tex) | Lemmas 48–49, (18.3)–(18.13) | 93D1647589AA |
| [flow](../review/2026-12-27-publication-17-final/sections/flow.tex) | lines 12–19, Lemma 50, (19.4)–(19.5), lines 245–252 | A80940747C9A |
