# L35 · Comparison, continuity and continuation of the physical flow

26 December 2026 · [Card](L35.md) · [Manuscript](../tex/flow.tex)
· [Offline copy](../review/2026-12-26-flow.html) · [Next](L36.md)

**Verdict.** Accept (L35.1)–(L35.4) and Lemmas 1–3 of the
manuscript under the reviewed inputs. The plane comparison
holds throughout a bounded admissible family. Its cost of
one spatial derivative is sharp in general. The flow is
continuous in the indicated strong norms. The state and
the interval observation have different uniform continuity
properties. The radial test below is a separate supplement.
The [joint audit](L36.md) of all standalone modules is pending.

## Physical theorem

On $X=(\tau,z)\in\mathbb R^{1+3}$ set $P=d_X\phi=(v,w)$,
$m=\operatorname{diag}(-1,1,1,1)$, $Q(P)=1+m^{-1}(P,P)$.
Use the graph metric $\mathbf g=m+P\otimes P$ on the fixed
physical foliation and positive norms in $d\tau,dz$.
Take finite $s=a+1$, $a\ge5/3$, $r=\min(a,7/4)$,
$\Delta=r-5/3$, $\rho=r-3/2$, $\mu_j=2^j$, $w_j=\sqrt{1+j}$.
Use the real traces and bounds
$$
 \begin{aligned}
 &(\phi_0,\phi_1)\in H^s\times H^a,\qquad
 G=(\phi_1,\partial_z\phi_0),\qquad Q(G)\ge q_0>0,\\
 &Z(G)=\|(w_j\mu_j^{5/3}\|P_jG\|_2)_{j\ge0}\|_{\ell^6},\qquad
 A_r(G)=\|G\|_{H^r}+\mathbf1_{\{\Delta=0\}}Z(G)\le M .
 \end{aligned}
$$
At $s=8/3$ include $Z$ also on data differences.
The slope satisfies $\partial_\alpha(Q(P)^{-1/2}m^{\alpha\beta}
P_\beta)=0$ in distributions. On $J=[-R/2,R/2]$ take dyadic
$0<R\le R_*\le1/2$ with $C_0 R_*^\rho(M+1)\le c_0\epsilon_r$,
$\epsilon_r=\Delta^{3/4}$ for $\Delta>0$ and $1$ at equality.
Fix constants with room for the bounded chart family,
cutoffs and restarts of L35 §§2, 4, 5. The common radius uses
only $M,q_0,r$ and profiles.

L34 constructs a solution with $Q(P)\ge3q_0/4$,
$\phi\in C(J,H^s)\cap C^1(J,H^a)$,
$P\in C(J,H^a)\cap C^1(J,H^{a-1})$. Uniqueness holds against
timelike distributional competitors with locally uniform
positive margin and locally essentially bounded $H^{5/3}$
slopes on compact subcylinders up to the included faces.
L35 gives a continuous local flow. In addition to the strong
time norms this includes $X_s(\phi)$, $X_b(P)$,
$X_{b-1}(\partial_X P)$ and $\mathcal M_b(P;J)$ for $b=r,a$,
and $Z_J(P)$ at equality. Here $X_b,Z_J$ use a time supremum
on each block inside the $H^b,Z$ sequence norms, respectively.
For closed intervals $K\subseteq J$ of positive length define
$$
 \begin{aligned}
 \mathcal I(V,K)&=\sum_{j\ge0}\mu_j
                   \|P_j V\|_{L^2_K L^\infty_z}^2,\qquad
 \mathcal M_b(V;J)^2=\sup_K\mathcal I(V,K)/F_b(|K|),\\
 F_b(h)&=\begin{cases}
 h^{1/3}/(1+\log_2(1/h))&b=5/3,\\
 h^{\min(2b-3,1)}&b>5/3.
 \end{cases}
 \end{aligned}
$$

For any two constructed solutions at common lower bounds set
$W=\phi^1-\phi^0$, $d=|\tau-\sigma|$, $\tau,\sigma\in J$.
At every physical ball $B_L$ with $L>d$,
$$
 \begin{aligned}
 \|d_X W(\tau)\|_{L^2(B_{L-d})}
   &\lesssim\|d_X W(\sigma)\|_{L^2(B_L)},\\
 \|W(\tau)-W(\sigma)\|_{L^2(B_{L-d})}
   &\lesssim d\,\|d_X W(\sigma)\|_{L^2(B_L)} .
 \end{aligned}                                                   \tag{1}
$$
The constants use the bounded plane family and profiles,
uniformly in radii, tilt within the family, direction, cuts
and higher norms. A quantitative comparison for two unequal
traces uses two constructed graphs. L33 propagates equality
with a broader competitor.

## Review of the proof

[Changing planes](L35-01-planes.md) and its
[review](L35-03b-planes.md) give, for unit physical perturbations
$U(p,E)$ on planes $|p|\le A_1$, $Q_p\ge q_1>0$,
$$
 \|U(p',E')(\sigma)-U(p,E)(\sigma)\|_2
 \lesssim \|E'-E\|_2+|\sigma||p'-p|\|E\|_{H^1},
 \qquad |\sigma|\le1/2.                                         \tag{2}
$$
Keep $C_*^2\max(A_r(E),A_r(E'))\le c_*\epsilon_r$ as in
Lemma 2. A nonzero constant plane difference has infinite
global $L^2$ norm. Use $p'+U(p,E)$ instead. The solved first
row is $(2vw_i,Q\delta^{ij}-w_iw_j)/(1+|w|^2)$, smooth on
bounded sets. The lower rows are mixed curls. The $H^1$ cost
follows by reweighting the two tails of the slope envelope.
Relaunch toward a fixed target, compare in $L^2$ and use the
upper right derivative bound of eq:fl-increment, in either
orientation. The proof uses no data derivative of the flow.

For (L35.2), keep the lower launch threshold fixed while
propagating the higher tails. In eq:fl-count both kernel gaps
$2-b,b-1$ are positive for $5/3<b<2$. At $b=2$ use the
summable order two energy. At weighted equality use the
full convolution in eq:fl-weight. Control the omitted cells
by L34 before passing to a finite list. Use the chart time
Jacobians and translations in each cell, with the ball
included. The factor $h/F_b(h)$ stays bounded on arbitrarily
short intervals for the finite output lists.

[Physical comparison](L35-02-balls.md) and its
[review](L35-03-audit.md) give (1). In a cell, far planes
dominate the perturbations at both faces. For near planes
subtract one common plane and cut off the heights after
centering on $\Omega=B\cap B_{13/4}$, where $B$ is the
starting ball in unit coordinates. The segment variance
bound costs at most $(13/2)^2\int_0^{1/2}(1-\theta)^{-3}
d\theta=507/8$ on squared norms. No inradius enters.
L31 compares the launches on $B$. L33 identifies the
target inside $B_2$ after loss of at most one unit of
radius. Sum by bounded overlap and integrate the time row.
Covering the initial ball only by smaller balls with bounded
overlap can miss its contracted boundary.

On compact subintervals of the maximal interval the same
continuity holds by finite restarts. For $\mathcal M_b$ there
use $0<|K|\le1$. Higher regularity persists on exactly the
lower maximal interval by the bounds at the original threshold,
including from weighted equality. Data in every Sobolev order
give smooth solutions. At each finite maximal endpoint,
$$
 A_r(P(\tau))+\big(\inf_z Q(P(\tau,z))\big)^{-1}
      \longrightarrow\infty .                                    \tag{3}
$$
Even a bounded subsequence gives a common positive restart
radius, independent of any uniform bound on the height ball
or on higher norms.

## Sharpness and the observation supplement

Let $\lambda=2^j$ and $\delta_j=\delta$ in the strict case,
$\delta_j=\delta/w_j$ at equality. The exact tilted waves
$$
 \Phi_c=c y_1+\delta_j\lambda^{-a-1}
          \sin\big(\lambda(y_1-(1+c^2)^{-1/2}\sigma)\big)
$$
at $c>0$ small and $c'=c+\lambda^{-1}$ give a fixed phase
separation at each fixed positive time in the common slab.
Section 6.2 of the manuscript first cuts off the perturbation
traces to exclude $H^b$ for $b<1$ in (2). Cutting off the
full traces then rules out uniform continuity of the
time-slice state map on arbitrarily small data balls about
zero. Both tests use cone agreement and the latter keeps the
projected kernel tail. At equality the pulse of §6.1 also
shows that ordinary convergence and bounded $Z$ alone can
fail to yield convergence in $Z_J$ or $\mathcal M_{5/3}$.

The following classification concerns the distance
$\mathcal M_b(P^1-P^0;J)$ on a fixed common local slab,
for bounded order $a$ data with common margin, including
the weight when required. It combines eq:fl-split with the
[radial test](L35-03c-focus.md), its [fresh review](L35-03d-audit.md)
and [the plane review](L35-03b-planes.md) §4.

| Observation | Uniform continuity |
|---|---|
| $b=a$, $5/3\le a\le2$ | Fails on arbitrarily small balls about zero. |
| $b=a$, $a>2$ | Holds by (1), Bernstein and the order $a$ energy. |
| $b=r<a$ | Holds by a positive order gap and the spatial square sum. |

For the first line use two pure time planes with
$n_c=\sqrt{1-c^2}$, $n_{c'}=\sqrt{1-(c')^2}$ and a common
normalized radial pulse centered at $t_*=n_c\tau_*$ for
a fixed nonzero $\tau_*\in J$. Its slope size is
$A=\delta_j\lambda^{3/2-a}$. The free path has integrated
defect $O(A^2\lambda^{-3/2}\log(2+\lambda))$. L32 Lemma 4
and projection give $o(A)$ error in $L^\infty$.
Only the constant physical velocity is cut off. L33 and the
Schwartz tail identify the projected exact waves up to
$O_N(\lambda^{-N})$ near the center. At data distance
$O(\lambda^{-1})$ the chart times differ on the pulse scale
by $\lambda(n_{c'}-n_c)\tau_*\to-c\tau_*/n_c$.
Positivity of the annular Fourier profile gives separation
$\gtrsim A$ on $|K_j|=\kappa/\lambda$ for fixed small $\kappa$.
The single block contributes $\gtrsim\delta^2 F_a(|K_j|)$,
including both boundary orders. The review also constructs
the pulse by launching an exact graph backwards.

For $r<a$, choose $r<b_+<\min(a,2)$, $\eta=b_+-r$.
Reweight eq:fl-count at $r$ by $\mu_j^{2\eta}$ and use
L34 eq:asm-out with block order $1/2+\eta$. The dilation
cost $R^{-2\eta}$ in squared norms cancels with the cell
sum and time power since $2b_+-3=2r-3+2\eta$. By L35-03d
(R4)–(R5), for $D_b^i=\|G^i\|_{\dot H^b}+R^{-b}\|G^i\|_2$,
$$
 \mathcal M_r(P^1-P^0;J)^2
 \lesssim_{b_+}2^{4N}\|G^1-G^0\|_2^2+
       2^{-2\eta N}\sum_{i=0}^1(D_{b_+}^i)^2 .
$$
Choose $N$ large before taking the distance small.

## Remaining question

The first open line for general unweighted small normalized
data on the common smooth intervals is
$$
 \mathcal I(q,K)\stackrel{?}{\lesssim}
             |K|^{1/3}\|q(0)\|_{H^{5/3}}^2 .
$$
A single high block defeats $Z(q(0))\lesssim\|q(0)\|_{H^{5/3}}$.
It leaves this mass bound unresolved. The strict theorem
uses no such replacement.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L35.md) | (L35.1)–(L35.4) | F004FA6B44B4 |
| [Plane calculation](L35-01-planes.md) | §§1–5, (1)–(26) | 541863B605DD |
| [Physical calculation](L35-02-balls.md) | §§1–6, (1)–(12) | 0319D7B9D55E |
| [Physical review](L35-03-audit.md) | §§1–4, (A) and restart | 3D3433762B54 |
| [Plane review](L35-03b-planes.md) | §§1–5, (1)–(11) | FA15AC0B733A |
| [Radial test](L35-03c-focus.md) | (1)–(9) | 6FC39968A336 |
| [Observation review](L35-03d-audit.md) | (R1)–(R5) | 97FAEE1C6B52 |
| [Manuscript](../tex/flow.tex) | Lemmas 1–3, eq:fl-flow, eq:fl-change, eq:fl-count, eq:fl-balls, eq:fl-split, eq:fl-restart | 7D2DE3FFE08C |
| [Observation](../tex/counting.tex) | Lemmas 1–3, eq:cnt-opt, eq:cnt-block | 4B6C648D4DDB |
| [Higher tails](../tex/comparison.tex) | Lemma 3, eq:cmp-tail | 55FF8359763C |
| [Completion](../tex/completion.tex) | Lemmas 1–3, eq:lim-time, eq:lim-tail, eq:lim-balls | 7E3A111AEA50 |
| [Path](../tex/uniqueness.tex) | §6, eq:path-fixed | 6963A4D21C4D |
| [Physical cones](../tex/local.tex) | Lemmas 1, 4 and 7 | 3336B178A42D |
| [Assembly](../tex/assembly.tex) | Lemmas 1–4, eq:asm-square, eq:asm-out, eq:asm-logcell | A0A8C1491A0F |
