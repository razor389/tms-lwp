# D19a · Construction in a fixed harmonic chart

23 December 2026 · [Question](D19.md) · [Smooth graphs](D14-energy.md) · [Stability](D18-segment.md)

## 1. The solution selected by smooth data

Fix $|p|\le A_1$, $Q_p\ge q_1>0$ in the normalized harmonic
chart of the conventions at the end. Let $I=[-1,1]$,
$\mathcal H^s=H^s_x\times H^{s-1}_x$ and $F[t]=(F,F_t)(t)$.
For $D=(D_0,D_1)$ put
$$
 q[D]=(D_1,\partial_xD_0),\qquad
 E_\gamma(D)=\|q[D]\|_{H^{1+\gamma}},\qquad
 \mathcal U_s=\{D\in\mathcal H^s:E_{1/3}(D)<c\}.
$$
Use $dt,dx$ on the full spatial plane. Keep $p$ and the
chart fixed throughout.

**Proposition.** Assume the smooth estimates of D14 and
D18 with their dependencies, including D10a. There is a
single $c>0$ for every real $s\ge7/3$ such that on
$\mathcal U_s$ the smooth solution map has a continuous
extension with
$$
\begin{aligned}
 &F\in C(I,H^s)\cap C^1(I,H^{s-1})\cap C^2(I,H^{s-2}),\\
 &F[0]=D,\qquad q=dF,\qquad Q(p+C^Tq)\ge Q_p/2,\\
 &\partial_\alpha(\varrho U_q^\alpha)=0 .
\end{aligned} \tag{1}
$$
The equation is distributional in the interior. All traces
extend to the two faces. Every sequence of smooth Sobolev
data converging in $\mathcal H^s$ to $D$ gives the same
limit. The extension is compatible for different $s$.

There is stronger convergence in the norms of §2. The
proof also gives a fourth norm estimate for the ordinary
velocity of a difference. At $p=0$ the extension into the
top norm is nowhere Fréchet differentiable, and uniform
continuity fails on every nonempty open subset of
$\mathcal U_s$. See D19f.

This is a construction and a continuity statement.
Uniqueness among distributional competitors, and passage
to large data in physical coordinates, remain separate.

## 2. Order of the norms

Use the spatial projections $P_k$ of the conventions,
$\mu_k=2^k$, $k\ge0$. In frequency subscripts $k$ denotes
an index. Let $K$ run over closed subintervals of $I$
of length $0<h\le1$. To retain the gain on short intervals
set
$$
 M_k(h)=\min\big(h\mu_k^{2/3},\,
                     \mu_k^{-1/3}+h+h^{2/3}\big)^{1/4}.
$$
This fixed weight dominates D18c (1) after decreasing
$c$. For $k\ge i$ it satisfies
$$
\begin{aligned}
 h^{1/4}&\le M_k(h)\lesssim h^{1/12},\\
 2^{-(k-i)/12}&\le M_k(h)/M_i(h)\le2^{(k-i)/6}.
\end{aligned} \tag{2}
$$
The first branch is active for $h\mu_k\le1$. Above this
scale use the second branch for the upper bound. Both
branches give the ratios, and for $h'\le Ch$, $C\ge1$,
$M_k(h')\le C^{1/4}M_k(h)$.

For any component array define
$$
\begin{aligned}
 Z_{k,r}(f;K)&=\mu_k^r\sup_I\|P_k f(t)\|_2
      +\frac{\mu_k^{r-5/6}}{M_k(h)}\|P_k f\|_{L^4_K L^\infty_x},\\
 Z_{k,r}(f)&=\sup_K Z_{k,r}(f;K),\qquad
 \|f\|_{\mathcal Z^r}=\| (Z_{k,r}(f))_k\|_{\ell^2},\\
 \mathcal W_{k,s}(F)&=Z_{k,s}(F)+Z_{k,s-1}(dF).
\end{aligned}
$$
The time supremum in the first term always uses $I$.
The fourth norm takes time outermost. The interval
supremum precedes the spatial square sum. In particular
$\mathcal W_{k,s}$ controls $W_k$ in the question by (2).

With $\gamma=s-2$, $w_{ab}=\Theta(e_a,e_b)$ in the D08a
frame, and $V=(\partial q,\Theta,w,\mathbf\Gamma)$, we prove
$$
\begin{aligned}
 \|q\|_{\mathcal Z^{s-1}}+\|V\|_{\mathcal Z^{s-2}}
   &\lesssim_s E_\gamma(D),\\
 \|F\|_{\mathcal Z^s}&\lesssim_s\|D_0\|_2+E_\gamma(D).
\end{aligned} \tag{3}
$$
Each displayed map is continuous in these norms. Constants
may depend on $s$, plane bounds and fixed cutoffs. The
smallness threshold is independent of $s$ and of the
$L^2$ height.

## 3. A direct check below the original upper order

First take $7/3\le s<23/8$. Write $s_+=23/8$, $d=s_+-s$,
$F^l$ for the D14a solution from $S_lD$, $F^{-1}=0$ and
$f=F^l-F^{l-1}$. Choose $c$ to allow all truncations,
using their common multiplier bound on $H^{4/3}$. Set
$$
 c_l=\|P_lD\|_{\mathcal H^s},\qquad
 \widetilde c_l=\sum_{j\le l}2^{-d(l-j)}c_j .
$$
In this section only, use $h^{1/12}$ in place of $M_k(h)$
in the definitions, writing $Z'$, $\mathcal W'$.

D14a (2)–(3) at $s_+$ on each of the two solutions give
$$
 \mathcal W'_{k,s}(f)+Z'_{k,s-2}(\partial_t^2 f)
       \lesssim 2^{d(l-k)}\widetilde c_l . \tag{4}
$$
Indeed their data at $s_+$ cost at most
$C\sum_{j\le l}\mu_j^d c_j$. Each interval crossing zero
can be split at zero. At $k\le l$ use D18f (4) and D18c (2)
on the data difference $P_lD$. Finite overlap gives
$$
 Z'_{k,s}(f)+\mu_k^{s-1}\sup_I\|P_k df\|_2
           \lesssim 2^{-A(l-k)}c_l,\qquad A=s-1/6 .
$$
D18a (2) alone gives $A=s-1/2$.

Let $|r|=(2\mu_k)^{-1}2^{-\beta(l-k)}$. Choose the sign
towards the longer gap between $K$ and an exterior face
of $I$. That gap has length at least $1/2$. Use
$$
 f_t(t)=\frac{f(t+r)-f(t)}r
              -\int_0^r(1-z/r)f_{tt}(t+z)\,dz . \tag{5}
$$
This is an oriented integral. All translates of $K$
used here have length $h$ and stay in $I$. Project and
apply Minkowski. Up to constants the velocity term costs
$$
        2^{-(A-\beta)(l-k)}c_l+
        2^{-(\beta-d)(l-k)}\widetilde c_l .
$$
With $\beta=(A+d)/2$ the gain is $s-73/48$, at least
$13/16$. With D18a alone it is $s-27/16$. Together
with (4) this proves the proposed estimate. At $d=0$
the high output sum in (4) loses decay. D19b–d give
a stronger argument that also treats this case.
