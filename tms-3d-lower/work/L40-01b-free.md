# L40-01b · Free scalar estimate by comparison of two graphs

26 December 2026 · [Card](L40.md) · [Stability supplement](../tex/stability.tex)
· [Conventions](../notes/notation.md)

This is an independent calculation for review. It uses one
spatial truncation of the **initial graph** at each output
frequency and the negative norm comparison of L29.

## 1. Statement and base bounds

Use (together with the profiles) the plane bounds of L39,
$|p|\le A_1$, $Q_p\ge q_1>0$, on the fixed slices
$(t,x)=C_p X$. Put $r=7/4$, $\gamma=3/4$, $I=[-1,1]$,
$\ell=C_p^{-T}p$. Take a smooth exact L27 solution $q=dF$
with $\|q(0)\|_{H^r}\le c$, for a single sufficiently small
$c$ including room for the spatial cutoff on the data.
The metric, lapse and measure are
$$
 \begin{aligned}
 \mathbf g_q&=m+\ell\otimes q+q\otimes\ell+q\otimes q,\quad
 H_q=\mathbf g_q^{-1},\qquad U_q=H_q(\ell+q),\\
 T&=-n H_q dt,\qquad n=(-H_q^{00})^{-1/2},\qquad
 \partial_t=nT+\beta_{\rm sh},\\
 n\,dt\,d\mu_g&=\sqrt{Q(p+C_p^Tq)/Q_p}\,dt\,dx .
 \end{aligned}
$$
The margin is at least $3Q_p/4$. Use positive component
norms with $dx,dt$ and the L39 spatial blocks including zero.
Write $\Box_q=H_q^{\alpha\beta}\partial_{\alpha\beta}$ by
harmonicity and $D_q=(H_q^{00})^{-1}\Box_q$.
For a closed subinterval $K\subseteq I$ of length at most one
in either half, $u\in K$, let
$$
 D_a^*=\|dy(u)\|_{H^a}+\|D_q y\|_{L^1_K H^a},\qquad
 Q_a^*=\|q(u)\|_{H^a}.
$$
For every finite $b>\gamma$ I obtain
$$
 \|dy\|_{X_b(K)}
   \lesssim_b D_b^*+Q_{b+1}^*D_\gamma^* .                          \tag{1}
$$
Here and below constants also allow the fixed plane and profile
bounds. They are independent of higher data, $K,u$ and the cutoff
index. It suffices to solve the homogeneous problem at arbitrary
$u$. The inhomogeneous assertion follows at the end. We may
restart L27, L29, L31 and L39 at $u$ with room for one low
cutoff. Indeed their lower thresholds are fixed, L27 controls
the restarted $H^r$ norm and uniqueness identifies the original
solution where the time intervals overlap. In particular L29
and L31 control
$$
 \|q\|_{X_a(K)}+\|\partial q\|_{X_{a-1}(K)}
 \lesssim_a Q_a^*\quad(a\ge r),\qquad \int_K B^2dt\le1 .           \tag{2}
$$
For any homogeneous free scalar on this graph, set $V=dy$,
$Z_j=\mu_j^{-1/2}\|P_jV(t)\|_\infty$, $Z=\|(Z_j)\|_2$.
The L39 free estimates eq:st-free, eq:st-observe give
$$
 \|V\|_{X_\gamma}+\|Z\|_{L^2_K}\lesssim D_\gamma^*,\qquad
 \|P_j V\|_{L^2_K L^\infty}
      \lesssim \sqrt{1+j}\,\mu_j^{5/12} D_\gamma^* .               \tag{3}
$$
The exponent is $7/6-3/4$. This observation uses both signs
and the original interval counts. A separate $L^2$ estimate
for a gradient with arbitrary divergence and zero curl is
L16, Lemma 1. We use its full frame derivative
$\|\mathbf D e\|_\infty\lesssim B^2$ from L13.

## 2. Integer energy with an extra graph derivative

First let $\Box_q y=0$. For every integer $N\ge1$,
$$
 \sup_K\|V\|_{H^N}\lesssim_N
       D_N^*+Q_{N+1}^*D_\gamma^* .                                \tag{4}
$$
Use $G_{A,\nu}=(\mathbf D_\nu\mathbf D^{N-1}V)(e_A)$,
where $e_A$ runs through ordered frame lists of length $N$.
Gauss gives $\mathbf{Ric}=-\Theta H_q\Theta$,
$\Theta=Q(p+C_p^Tq)^{-1/2}\partial q$.
The gradient identity $\Box_{\mathbf g}V=\mathbf{Ric}\cdot V$
and the differentiated commutator eq:hi-slot show
$$
 |\operatorname{div}_{\mathbf g}G|+|dG|
 \lesssim_N B^2|G|+
  \sum_{\substack{a,c'\ge1,\ t'\ge0\\a+c'+t'=N+1}}
  |\mathbf D^{a-1}\Theta|\,|\mathbf D^{c'-1}\Theta|
                       \,|\mathbf D^{t'}V| .                      \tag{5}
$$
Indeed each differentiated curvature distributes among the
two second forms, with one derivative counted on each. Curl
uses the curvature action on $\mathbf D^{N-1}V$. Derivatives
of the frame columns use the bound after (3). No projected
connection derivative occurs.

On a slice, all coordinate expressions for
$\mathbf D^k V$ are sums with smooth coefficients of $q$ times
$$
 (\partial_x^{s_1}q)\cdots(\partial_x^{s_l}q)\partial_x^t V,
 \qquad s_i\ge1,\quad \sum s_i+t=k .                               \tag{6}
$$
Use the solved spatial rows of L26 for $q$, and for $V$
use closure and $H_q^{\alpha\beta}\partial_\alpha V_\beta=0$.
This proves (6) by induction, including repeated time
differentiation. For the $N$ spatial derivative slots the
leading term is precisely $\partial_x^N V$. Likewise each
second form factor expands by eq:hi-products. In (5) every
expanded product has at least two differentiated $q$ factors.

For (6) at order $N$ with $l\ge1$, order the blocks by largest
index $k$ and use $L^2$ there. If $V$ is highest, retain one
derivative on one lower $q$ and bound the others after moving
all remaining powers to the highest frequency. The lower
derivative costs $C\mu_k^{3/4} Q_r^*$ in supremum by Bernstein
and (2), the other normalized sums cost $C Q_r^*$ each.
Summing the high block gives $C_N\|V(t)\|_{H^{N-1/8}}$
by the spare $1/8$ power. If a $q$ is highest, put all powers
there and bound the lower $V$ in supremum up to $k$ by
$C\mu_k^{3/4}D_\gamma^*$. This costs $C_N Q_{N+1}^*D_\gamma^*$
after summation. These products have no output restriction.
Inverting the frame pointwise, interpolating $H^{N-1/8}$
between $H^\gamma,H^N$ with an arbitrarily small coefficient
on $H^N$, and using (3) yields
$$
 \|V(t)\|_{H^N}\lesssim_N
    \|G(t)\|_2+D_\gamma^*+Q_{N+1}^*D_\gamma^* .
$$
At $u$ the direct bound on $G$ costs
$C_N(D_N^*+Q_{N+1}^*D_\gamma^*)$. The small coefficient here
comes from interpolation, so the threshold on $Q_r^*$ stays fixed.

For (5) let $b_k^*=\sum_{i\le k}2^{-(k-i)/2}b_i$,
$b_i=\sqrt{\mu_i}\|P_i q\|_\infty$, and similarly $Z_k^*$
from $Z_i$. With $V$ highest, leave one derivative on each
of two lower graph factors. Their supremum sums cost at most
$C\mu_k(b_k^*)^2$ together. All other powers cost
$\mu_k^{N-1}$. With a graph block highest, leave one
derivative on another graph block and retain $V$ with no
derivative. The lower sums cost $C\mu_k b_k^* Z_k^*$,
with $\mu_k^N$ for the other powers. The unused lower graph
blocks cost $O(Q_r^*)$ each. Thus summing in $k$ on each slice
costs
$$
 C_N\left(B^2\|V(t)\|_{H^N}+ B Z Q_{N+1}^*\right).
$$
This includes $t'=0$, the unit ball and comparable high
indices. L16 on the columns now gives (4) by Gronwall with
$C_N B^2$ and $\int_K BZ\lesssim D_\gamma^*$. The argument
does not require absorption of $C_N\mathcal I(K)$.

## 3. Cost of a smooth background replacement

At output $j\ge1$ put $\lambda=\mu_j$. Use the exact graph
$s'=dF'$ from $\mathsf S_j q(u)$ at $u$. In this section put
$f=F-F'$, $\delta=df=q-s'$,
$T_j=\|(1-\mathsf S_j)q(u)\|_2$.
Let $z$ solve $\Box_{s'} z=0$ with $dz(u)=\mathsf S_j V(u)$.
By L29, Lemmas 1–2,
$$
 \|\delta\|_{L^\infty_K L^2}
   +\lambda\|f\|_{L^\infty_K L^2}\lesssim T_j
   \lesssim\lambda^{-7/4} Q_r^* .                                 \tag{7}
$$
For the second term choose the actual high height difference
at $u$, then integrate the velocity difference. It stays in
$L^2$ and $\|f(t)\|_2=\|\partial_x f(t)\|_{\dot H^{-1}}$.
The initial difference has spatial frequencies at least $\lambda$.
Also
$$
 \|\delta\|_{L^2_K L^\infty}\lesssim \lambda^{-7/16}.               \tag{8}
$$
Indeed use Bernstein from (7) up to $\lambda^{7/8}$ and
the two integrated $B$ bounds above it.

For the truncated launches take $0<\varepsilon<1/48$ and
$\eta=5/12+\varepsilon$. For $a=0,1,2$ we use
$$
 \begin{aligned}
 \|\partial^a dz\|_{L^\infty_K L^\infty}&\lesssim
                  \lambda^{a+3/4}D_\gamma^*,&
 \|\partial^a dz\|_{L^2_K L^\infty}&\lesssim
                  \lambda^{a+\eta}D_\gamma^*,\\
 \|\partial^{a+1}s'\|_{L^\infty_K L^\infty}&\lesssim
                  \lambda^{a+3/4},&
 \|\partial^{a+1}s'\|_{L^2_K L^\infty}&\lesssim
                  \lambda^{a+1/2+\varepsilon}.
 \end{aligned}                                                       \tag{9}
$$
To verify the spatial bounds, (2) and (4) give
$C_N\lambda^{N-\gamma}$ for $H^N$ of both $\partial_x s'$ and
$dz$, with the factor $D_\gamma^*$ for the latter. This uses
$N+1-r=N-\gamma$. Below $\lambda$ use Bernstein from (2)–(3)
for the first column, and above it sum the $H^N$ bounds with
$N>a+3/2$. For the second column split at $\lambda^{1+\xi}$
with $\xi>0$ fixed sufficiently small in terms of $\varepsilon$.
Below the split use (3) and the integrated $B$ bound for $s'$.
The dyadic sums cost at most
$C\sqrt{1+j}\lambda^{(1+\xi)(a+5/12)}$ for the wave, and
$C\lambda^{(1+\xi)(a+1/2)}$ for the graph. Above it the
Bernstein sum costs $C_N\lambda^{a+3/4-\xi(N-a-3/2)}$.
Choose $N$ sufficiently large once. For time rows expand as
in (6), applying the $L^2$ bound to the wave factor or, for
the graph alone, to one differentiated slope. Every other
positive order $l$ on $s'$ costs $O(\lambda^{l-1/4})$ in
supremum. These products fit (9). The same graph bounds apply
to derivatives of smooth coefficients of $s'$.

The direct error $(H_q-H_{s'}):\partial^2 z$ would cost
$O(T_j\lambda^{1+\eta}D_\gamma^*)$ by (7),(9). Instead put
$$
 w=U_{s'}^\rho\partial_\rho z,\qquad \widetilde z=z+fw .
$$
The exact inverse difference gives
$$
 \begin{aligned}
 H_q-H_{s'}&=-H_q\left((\ell+s')\otimes\delta+
 \delta\otimes(\ell+s')+\delta\otimes\delta\right)H_{s'},\\
 (H_q-H_{s'}):\partial^2 z
 &=-2H_q^{\alpha\beta}\delta_\alpha U_{s'}^\rho
                     \partial_{\beta\rho}z+O(|\delta|^2|\partial^2 z|).
 \end{aligned}
$$
The leading term cancels in $\Box_q\widetilde z$. The identities
$\Box_q f=-(H_q-H_{s'}):\partial s'$ and
$\Box_{s'}\partial_\rho z=-(\partial_\rho H_{s'}):\partial^2 z$
use the exact harmonic graph equations. Thus
$$
 \begin{aligned}
 |\Box_q\widetilde z|\lesssim{}&
 |\delta|^2|\partial dz|+|\delta||\partial s'||dz|\\
 &+|f|\big((|\partial^2s'|+|\partial s'|^2)|dz|
              +|\partial s'||\partial dz|+|\delta||\partial^2 dz|\big).
 \end{aligned}                                                      \tag{10}
$$
All derivatives here include the time slots. In particular the
third derivative on $z$ still carries $\delta$ in addition to $f$.

The differentiated correction has $L^\infty_K L^2$ cost
$C\lambda^{3/4}T_jD_\gamma^*$ by (7),(9). In (10) take
$L^\infty_K L^2$ on one $\delta$ or on $f$, then the two
$L^2_K L^\infty$ bounds. In the squared slope derivative
term put the extra $\partial s'$ in supremum at cost
$\lambda^{3/4}$. After factoring $T_jD_\gamma^*$ the powers
of $\lambda$ in order are
$$
 1+\eta-7/16,\quad 1/2+\varepsilon+\eta,\quad
 1/2+\varepsilon+\eta,\quad 1/4+\varepsilon+\eta,\quad
 1/2+\varepsilon+\eta,\quad 1+\eta-7/16 .
$$
Each is less than one. The first and last use $7/16-5/12=1/48$.
Apply L16 to $d(y-\widetilde z)$ with the actual mismatch
at $u$ and (10) as divergence, then remove the correction.
This gives
$$
 \sup_K\|d(y-z)\|_2\lesssim
       \|(1-\mathsf S_j)V(u)\|_2+\lambda T_jD_\gamma^* .           \tag{11}
$$

## 4. Output summation and sources

Apply (4) to $z$ with integer $N>b$, then project at $j$.
Combining with (11), and writing
$d_l=\mu_l^b\|P_l V(u)\|_2+\mu_l^{b+1}\|P_l q(u)\|_2 D_\gamma^*$,
we get for $j\ge1$
$$
 \mu_j^b\sup_K\|P_jV\|_2\lesssim_N
   \sum_{l\le j}2^{-(N-b)(j-l)}d_l+
   \sum_{l>j}2^{-b(l-j)}d_l .
$$
The graph term in the last sum actually has exponent $b+1$.
Use (3) for the ball. Young's inequality proves (1) including
integer $b$. Only the data are cut. The exact lower and
higher waves retain all generated frequencies.

For $D_q y=g$ integrate homogeneous waves launched at each
$v$ between $u,t$ with zero height and velocity $g(v)$,
reversing orientation for $t<u$. The moving height endpoint
vanishes and $D_q$ has unit second time coefficient.
The construction and smooth justification are in L39 §2.
Use the homogeneous result on $K$ for each impulse before
restricting it. By (2) at $b+1$,
$\sup_K\|q(v)\|_{H^{b+1}}\lesssim_b Q_{b+1}^*$.
Minkowski in the separate block suprema proves (1).
No time derivative of $g$ is required in the estimate.

The next step is to bound the transformed Jacobi source in
$L^1_K H^b$ with the same two input sizes. Formula (1)
alone makes no such claim.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L40.md) | (L40.1), first step | 106394EE7625 |
| [Frame](../tex/frame.tex) | Lemma 1 | B24472725A08 |
| [Current](../tex/current.tex) | Lemma 1 | 726E074326D3 |
| [Higher jets](../tex/higher.tex) | eq:hi-gauss, eq:hi-slot, eq:hi-columns, eq:hi-products | A0BFF4CCCF0C |
| [Construction](../tex/construction.tex) | Lemma 4 | CF0679C22C1B |
| [Comparison](../tex/comparison.tex) | eq:cmp-energy, eq:cmp-dual, eq:cmp-orders | 55FF8359763C |
| [Completion](../tex/completion.tex) | eq:lim-time, Lemma 1 | 7E3A111AEA50 |
| [Free wave](../tex/stability.tex) | eq:st-free, eq:st-observe, Sections 2–3 | 8EB95FB7CF9D |
