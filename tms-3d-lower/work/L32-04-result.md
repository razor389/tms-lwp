# L32 · The time flux and uniqueness on one plane

26 December 2026 · [Card](L32.md) · [Manuscript](../tex/uniqueness.tex)
· [Offline copy](../review/2026-12-26-uniqueness.html)
· [Commutator](L32-01-commutator.md) · [Comparison](L32-02-comparison.md)
· [Fresh review](L32-03-audit.md) · [Independent dual check](L32-03b-dual.md)

**Verdict.** Accept Lemmas 1–5 and the sharpness claims in §4,
including (L32.1)–(L32.3). On one fixed plane the small
constructed solution is unique against any timelike solution
with continuous $H^{5/3}$ perturbation slope and equal initial
trace. This includes the strict construction and the construction
with $Z$ at equality. No weight or spacetime estimate is required
on that competitor. Existence for arbitrary unweighted data at
$8/3$ remains open.

## Traces and the two residual estimates

Use the full chart, signed flux and positive $dt,dx$ norms of
[§1](../tex/uniqueness.tex), $|p|\le A_1$, $Q_p\ge q_1>0$,
$w$ the perturbation slope, $r=1+\gamma$, $2/3\le\gamma\le3/4$,
$\Delta=\gamma-2/3$, $\mu_j=2^j$ including $j=0$.
On any compact nondegenerate interval $J$ take
$dw=0$, $\partial_\alpha\mathcal P^\alpha(w)=0$ distributionally,
$E=\operatorname{ess\,sup}_J\|w\|_{H^r}<\infty$ and a uniform
timelike margin. The spatial rows and the subtracted flux give
Lipschitz time traces in $L^2$. Invert the time flux with
$d\mathcal P_w=Q(P_w)^{-1/2}H_w$, strictly negative time entry.
The unique $L^2$-continuous representative is weakly continuous
in $H^r$, Lipschitz in $H^{r-1}$ and in $C H^b\cap C^1 H^{b-1}$
for $3/2<b<r$, also at $b=r$ given $C H^r$. The solved equation
$\partial_t w=\mathcal F(w)=\mathsf A^i(w)\partial_i w$ holds
through both faces and gives the converse for compatible slices.
No top strong continuity is inferred from weak continuity alone.

For small $E$ set $z_j=\mathsf S_j w$,
$f_j=\partial_t z_j-\mathcal F(z_j)$,
$d_l^r=\mu_l^r\|P_lw\|_2$ and
$D_j=\sum_l2^{-|l-j|/8}d_l^r$. On each slice,
$$
 \begin{aligned}
 \|f_j\|_2&\lesssim(|p|+E)\mu_j^{-(2\gamma-1/2)}D_j^2,\\
 \|f_j\|_{\dot H^{-1}}&\lesssim(|p|+E)\mu_j^{-11/6}E^2 .
 \end{aligned}                                                     \tag{1}
$$
Both norms are continuous in time. Center the coefficient
expansion at $z_j$. Its linear covariance involves
$\mathsf S_j(w\otimes\partial_i w)-z_j\otimes\partial_i z_j$.
Below output $\mu_j/4$ both inputs must exceed $\mu_j/2$.
Their $L^3,L^2$ costs are $\mu_j^{-7/6}E,\mu_j^{-2/3}E$.
For the Taylor remainder two $L^4$ differences of order
$\mu_j^{-11/12}E$ multiply an $L^3$ derivative.
The first audit (A3) also treats each separate summand in
eq:path-two in both norms. The second review tests low output
directly on exact tilted traces.

On the small trace balls in §4 the optimal $L^2$ order is
$(|p|+e_*)\mu_j^{-(2\gamma-1/2)} b_j^2$ with $e_*$ the Sobolev
radius and $b_j=e_*$ for $\Delta>0$. At equality use
$b_j=\min(e_*,z_*/\sqrt{1+j})$ for weight radius $z_*\ge e_*$.
Three compatible traces with a common low velocity isolate the
quadratic variation even for purely temporal tilt and give the
cubic size at $p=0$. Compact families give little-oh in these
orders with no uniform extra rate.

## One fixed target

For the construction norm $B_\gamma=e/\sqrt\Delta$ at positive
gap and $B_\gamma=e+Z$ at equality, take a uniformly small
compatible smooth spatial path $z\in C^1(J,H^\infty)$,
$|J|\le1$. Compare $\mathcal U(t-s)z(s)$ after one advance
from $s$, restarting within the spare radius. The upper right
derivative argument applied toward either target gives
$$
 \|z(t)-\mathcal U(t-t_0)z(t_0)\|_{\mathcal H}
 \lesssim\int_{[t_0,t]_*}\|\partial_s z-\mathcal F(z)\|_{\mathcal H}\,ds
 \quad(\mathcal H=L^2,\dot H^{-1}).                                \tag{2}
$$
The negative estimate requires a continuous residual there.
Mixed curl errors count in the residual. The constant occurs
once. Apply (2) before removing the cutoff. Under the small
essential $B_\gamma$ bound this identifies $w$ with the
constructed flow from any one of its slices, including strong
continuity at top order.

## A competitor without the weight

It suffices on a segment starting at one shared trace to have both slopes essentially small in $H^{5/3}$ and
only the reference $q$ small in
$\sup_{t,l}\sqrt{1+l}\,d_l^{5/3}(q(t))$.
Choose
$$
 16/9<\theta<11/6,\qquad 2/3<a<a'<3\theta/8,\qquad 1<b<3a/2 .
$$
For smooth starts use $R_j$ of eq:path-window on intervals
of length $h_j=1/(1+j)$. This weights indices through $aj$,
then tapers, and penalizes returns above $j$. With $X_l$
the squared mass of block $l$, L25 at $\lfloor2l/3\rfloor$
and $2b/3<a$ give for $Y=\max_{l\le aj}(1+l)X_l$
$$
 Y\lesssim R_j(v)^2(1+Y),\qquad \sum_l X_l\lesssim R_j(v)^2
$$
after absorption and summation past $bj$. L29 on these branches
gives (2) in both norms, with the shorter duration and one
uniform reduction for restarts.

While $D(t)=\|w(t)-q(t)\|_{\dot H^{-1}}\le2^{-\theta j}$,
the weighted block differences through $a'j$ cost at most
$C\sqrt{1+j}\,2^{(8a'/3-\theta)j}=o(1)$. Both truncated traces
therefore meet this restart threshold. For $|t-s|\le h_j$,
$$
 D(t)\le C_0 D(s)+C_0(2^{-8j/3}+|t-s|2^{-11j/6}).                \tag{3}
$$
The tail is taken only at the target, with (1) on the full
residual. On duration $\tau_*$ with
$\tau_*\log_2 C_0<11/6-\theta$, at most $1+(1+j)\tau_*$
steps from zero distance give $o(2^{-\theta j})$.
Continuity excludes a first exit. Let $j$ grow and repeat.
L31 supplies the reference bound for small $B_\gamma$ traces
since $\sup_l\sqrt{1+l}\,2^{-\Delta l}\lesssim\Delta^{-1/2}$
at positive gap. A continuous competitor is small locally at
every time of agreement. The agreement set is open and closed
in $[-1,1]$. A common height trace fixes the additive constant.

## First local question

The scalar cutoff in §8 follows from [review (A9)](L32-03-audit.md).
For two rough physical slopes $P^i=d_X\phi^i$ in the local
strict class, the next module must justify
$$
 \|P^1(\tau)-P^0(\tau)\|_{L^2(B_{R-|\tau-\tau_0|})}
 \stackrel{?}{\lesssim}
 \|P^1(\tau_0)-P^0(\tau_0)\|_{L^2(B_R)}.                           \tag{4}
$$
Test compatible extension and an interior mollification at
one fixed physical target in [L33](L33.md). The global norm
in (3) cannot start at zero from agreement on one ball.
Separately, L32-02 (22) remains open without any trace weight.
A block of size $(1+j)^{-1/4}$ rules out inferring the
reference hypothesis from unweighted smallness.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L32.md) | (L32.1)–(L32.3) | 053DA8156A17 |
| [Manuscript](../tex/uniqueness.tex) | §§1–8, Lemmas 1–5 | 6963A4D21C4D |
| [Residual](L32-01-commutator.md) | (1)–(12) | B78E08E80328 |
| [Short comparison](L32-02-comparison.md) | (1)–(22) | 8026692AE7E5 |
| [Audit](L32-03-audit.md) | §§1–7, (A3), (A8)–(A9) | F58002367804 |
| [Dual check](L32-03b-dual.md) | §§1–5, (D1)–(D3) | 0BC07D56FD6F |
| [Count](../tex/counting.tex) | Lemmas 1–2 | 4B6C648D4DDB |
| [Comparison](../tex/comparison.tex) | §§2–3 | 55FF8359763C |
| [Strong limit](../tex/completion.tex) | Lemmas 1–2 | 7E3A111AEA50 |
