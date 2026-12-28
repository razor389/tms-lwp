# L25-02 · Either trace and significant lower frequencies

25 December 2026 · [L25](L25.md) · [Notation](../notes/notation.md)
· Independent calculation for review

On a given smooth exact graph I obtain (L25.3), strict
improvement at size $c\Delta^{1/(2\beta)}$ and the weighted
substitute at equality. A shifted cutoff also gives (10) below
under the bootstrap. It constrains the time length and a lower
initial block when a single endpoint ratio is large.

## Inputs on one graph

Use the physical equation $\partial_{X^\alpha}(Q(d_X\phi)^{-1/2}
m^{\alpha\beta}\partial_{X^\beta}\phi)=0$, $Q(P)=1+m^{-1}(P,P)$,
in the fixed plane chart $(t,x)=C_p X$ of [L13](../tex/frame.tex).
Take $\phi=c_0+p\cdot X+F(C_pX)$, $|p|\le A_1$, $Q_p\ge q_1>0$,
$q=dF\in C(J,H^\infty)$, $J$ closed, $0<|J|\le1$.
For $\ell=C_p^{-T}p$ keep $\mathbf g=m+\ell\otimes q+q\otimes\ell+
q\otimes q$, $H_q=\mathbf g^{-1}$, $\Theta=Q(p+C_p^Tq)^{-1/2}\partial q$,
$T=-nH_q\,dt$, the shift and
$dV_{\mathbf g}=n\,dt\,d\mu_g=\sqrt{Q(p+C_p^Tq)/Q_p}\,dt\,dx$.
Norms use $dt,dx$ and positive components.

Take $2/3\le\gamma\le3/4$, $\mu_l=2^l$,
$P_l=\chi(-\mathrm i\partial_x/\mu_l)-\chi(-\mathrm i\partial_x/\mu_{l-1})$
for $l\ge1$, $P_0=\chi(-\mathrm i\partial_x)$ as in L13.
For closed $K\subseteq J$ of length $h>0$, write
$$
 \begin{aligned}
 q_l&=P_l q,\quad b_l=\mu_l\sup_K\|q_l\|_2+
          \sum_{\alpha=0}^3\sup_K\|\partial_\alpha q_l\|_2,
 \quad H_\gamma(K)=\|(\mu_l^\gamma b_l)_l\|_{\ell^2},\\
 \lambda&=2^j,\quad D_j(K)=\sum_l\min(1,\mu_l/\lambda)b_l,
 \quad c_j=\lambda^\gamma D_j(K),\\
 X_j&=\lambda^{2\sigma}\|q_j\|_{L^2_K L^\infty_x}^2,\quad
 X=X(K)=\sum_j X_j,\quad
 \mathcal I(K)=\int_K B^2\,dt,\quad B^2=\sum_l\mu_l\|q_l\|_\infty^2 .
 \end{aligned}                                                     \tag{1}
$$
The projected time row is $P_l\partial_t q$ with
$\partial_t q_{\rm t}=-(2H_q^{0i}\partial_i q_{\rm t}+
H_q^{ik}\partial_i q^{\rm sp}_k)/H_q^{00}$ and
$\partial_t q_i^{\rm sp}=\partial_i q_{\rm t}$.
The coefficients see the whole slope. There is no change to
the equation at an observation cut.

Assume temporarily $E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon_0$
and $X(J)\le1$, so $\mathcal I(J)\le1$ for $\sigma\ge1/2$.
In addition to the L13 thresholds choose $\varepsilon_0$ below
those of [L19](../tex/propagation.tex) at margin $1/8$ and
[L24](../tex/transfer.tex) at $C_0=2$, $p_t=2$, $\Pi=P_j$.
For extra observation pairs use the minimum over the fixed list.
Decrease $\varepsilon_0$ so $|Q(p+C_p^Tq)-Q_p|\le q_1/4$
and $-H_q^{00}\ge1/2$, possible by uniform chart bounds and
$\sum_l\|q_l\|_\infty\lesssim E$ by Bernstein.

L13 Lemma 1 gives $\|\mathbf D e(t)\|_\infty\lesssim B^2$
for the full orthonormal frame including the time row.
The curl of $\Theta(\cdot,e_b)$ contains
$\Theta_{\nu\delta}\mathbf D_\alpha e_b^\delta-
\Theta_{\alpha\delta}\mathbf D_\nu e_b^\delta$ by Codazzi.
A symmetric multiplier estimate alone leaves skew slots uncontrolled.
Set $w_{ab}=\Theta(e_a,e_b)$ and
$W_\gamma=\|(\mu_l^\gamma\sup_J\|P_lw\|_2)_l\|_{\ell^2}$.
To check the high return in the L19 flat residual, take a coefficient
difference $C$ of eq:pr-coeff, $\delta_p=E(|p|+E)$, $l>j$.
Then
$$
 P_j\partial_\alpha(C\partial_i q_l)=
 \partial_iP_j(C\partial_\alpha q_l)+
 P_j\big((\partial_\alpha C)\partial_i q_l-
               (\partial_i C)\partial_\alpha q_l\big).
$$
Use $\|C\|_\infty+\|\partial_{t,x}C\|_3\lesssim\delta_p$,
the derivative kernel in $L^1$ and the kernel in $L^{3/2}$
on the $L^{6/5}$ bracket. Both costs are $O(\delta_p\lambda b_l)$.
For $l\le j$ the original product rule costs $O(\delta_p\mu_l b_l)$
by spatial Bernstein. The sum costs $O(\delta_p\lambda D_j)$
including $\alpha=0$ and the ball. L19 uses this over shifts
of order $\lambda^{-1}$ and an averaged current for long intervals.
Absolute integration over $J$ would leave the factor $\lambda|J|$.

## Counting and the trace

Let $1/2\le\sigma<1$, $\beta=(1+\sigma)^{-1}$, $\alpha=2\beta-1$,
$\gamma_\sigma=\sigma+\alpha/2$, $r=2/(1-\beta)$.
For $M=2^k$, $0\le k\le j$, define
$$
 \Lambda_k=\sum_l\min(\mu_l,M)\|q_l\|_\infty,\quad
 \mathcal J_k=\int_K\Lambda_k^2/M\,dt,\quad A_k=M^{2\sigma-1}\mathcal J_k.
$$
The kernel on $\mu_l^\sigma\|q_l\|_\infty$ for $M^{\sigma-1}\Lambda_k$
is $2^{-(1-\sigma)(k-l)}$ for $l\le k$, $2^{-\sigma(l-k)}$ for $l>k$.
Thus $\sum_k A_k\lesssim_\sigma X$ by convolution before integration.
Cut from either end at small increments of $U+V+\mathcal I$ with
$U=hM^2/\lambda$, $V=\lambda\mathcal J_k/M$ restricted additively.
On each piece of length $d$ the optical cost squared is the product
of the restricted $U,V$ and $M(1+Md)\le2\lambda$. Pick an interior
anchor with $d\Lambda_k^2\le2M\mathcal J_k(\text{piece})$ by averaging.
Keep both signs and this same anchor on restrictions. The smooth
spatial output $\lambda P_j q$ of L24 eq:trf-slope gives after
division by $\lambda$ and summation over disjoint interiors
$$
 N_{j,k}\lesssim 1+U+V,\qquad
 X_j\lesssim c_j^2\lambda^{-2(\gamma-\sigma)}
       N_{j,k}\log(1+\lambda h/N_{j,k})\qquad(j\ge1).           \tag{2}
$$
Use $\mathcal I(K)\le1$, $D_j(\text{piece})\le D_j(K)$
and concavity. This adds observations on the same graph.

For $X>0$ the ratio $U/V=2^{3k-2j}h/\mathcal J_k$ increases
by factors in $[4,16]$ since $\Lambda_k\le\Lambda_{k+1}\le2\Lambda_k$.
If the initial ratio exceeds one take $k=0$, paying $U+V\le2h/\lambda$.
If the terminal ratio is at most one take $k=j$, paying at most
$2\mathcal J_j\lesssim_\sigma1$. Otherwise take the last $k$
with ratio at most one. It has ratio in $(1/16,1]$, hence at most
two preimages $j$ since the ratio drops by four per step in $j$.
Here $U+V\lesssim U^{1-\beta}V^\beta=\lambda^\alpha h^{1-\beta}A_k^\beta$.
Set $R_j=h^{1-\beta}A_k^\beta$ there and zero at the two boundaries.
At $X=0$ take $k=0$, $R_j=0$. This proves
$$
 N_j\lesssim_\sigma1+\lambda^\alpha R_j,\qquad
 \|R\|_{\ell^{1/\beta}}\lesssim_\sigma h^{1-\beta}X^\beta.       \tag{3}
$$

Now $\gamma\ge\gamma_\sigma$ implies $\sigma\le(1+\sqrt{17})/8$.
In this range the preceding constants are uniform. Write
$\Delta=\gamma-\gamma_\sigma$, $\rho=2(\gamma-\sigma)=\alpha+2\Delta$.
We have $0<\inf\alpha\le\rho\le1/2$. The exact kernel from
$\mu_l^\gamma b_l$ to $c_j$ is $2^{-(1-\gamma)(j-l)_+-\gamma(l-j)_+}$.
Hence $\|c\|_2\lesssim H_\gamma(K)$, with each supremum
already taken. The ball costs $Ch b_0(K)^2$ by Bernstein.
Use $\lambda^{-\rho}\log(1+\lambda h)\lesssim h^\rho$
on the constant count and $\log(1+\lambda h)\lesssim1+j$ on
the excess. Hölder in (3) gives (L25.3) since $\beta+2/r=1$,
$$
 X\lesssim h^\rho H_\gamma(K)^2+
  h^{1-\beta}X^\beta
  \|(\sqrt{1+j}\lambda^{-\Delta}c_j)_j\|_{\ell^r}^2 .          \tag{4}
$$

For either face $t_0$ of $J$ set
$$
 e_{\rm in}=\|q(t_0)\|_{H^{1+\gamma}},\quad
 a_l^0=\mu_l^{1+\gamma}\|q_l(t_0)\|_2,\quad
 Z_{\rm in}=\|(\sqrt{1+l}\,\mu_l^{-\Delta}a_l^0)_l\|_{\ell^r}.
$$
Plancherel, finite overlap and $\sum P_l=1$ give
$\|a^0\|_2\simeq e_{\rm in}$ and $E\lesssim H_\gamma(J)$.
L19 eq:pr-after bounds $H_{\gamma,\omega}(J)+W_{\gamma,\omega}(J)$
by $C\exp(C\mathcal I(J)/\kappa)\|(\omega_l a_l^0)_l\|_2$,
where the weight multiplies each block in the respective sequence
norm and $\kappa$ is the margin in L19 eq:pr-weights.
Use $\omega=1$ first, then $\omega_l=2^{-|l-j|/8}$ separately
for each $j$. The margins are at least $1/8$. Cauchy–Schwarz
on the $j$th row of the kernel above after division by $\omega_l$
gives
$$
 H_\gamma(J)+W_\gamma\lesssim e_{\rm in},\qquad
 c_j(K)^2\lesssim\sum_l 2^{-|l-j|/4}(a_l^0)^2 .               \tag{5}
$$
This includes $K$ disjoint from the initial face. Since
$\Delta\le1/12$ and $(1+j)/(1+l)\le1+|j-l|$, the weighted
square kernel is bounded by $C(1+|j-l|)2^{-|j-l|/12}$.
Convolution in $\ell^{r/2}$ bounds the norm in (4) by $C Z_{\rm in}$.
Keeping the central entry gives the same control for the
corresponding weighted norms of $\mu_j^\gamma b_j$
and $\mu_j^\gamma\sup_J\|P_j w\|_2$.

For comparison $\omega_l=((8+\min(l,L))/(8+L))^{1/2}$
has forward ratio at most $\sqrt{9/8}<2^{1/8}$ and backward
ratio at most one. Multiply back by $\sqrt{8+L}$ and use
monotone convergence. This propagates the weighted square norm
at equality, a stronger hypothesis by the sequence $(1+l)^{-3/4}$
for $a_l^0$, since $r>4$.

## Strict improvement

Fix $C\ge1$ sufficient for $E+H_\gamma(J)+W_\gamma\le C e_{\rm in}$
and the next inequality under the temporary bounds.
For $\Delta>0$ keep the logarithm with the excess in (4)
until using $\lambda^{-2\Delta}\log(1+\lambda h)\lesssim
\Delta^{-1}h^{2\Delta}$. For $y=\lambda h\le1$ use
$\log(1+y)\le y$ and otherwise maximize $y^{-2\Delta}\log y$.
Then by (5) and $\ell^2\subseteq\ell^r$
$$
 X\le C h^\rho e_{\rm in}^2+C h^{1-\beta}X^\beta U_*,
 \qquad U_*=
 \begin{cases}
 h^{2\Delta}\Delta^{-1} e_{\rm in}^2,&\Delta>0,\\
 Z_{\rm in}^2,&\Delta=0 .
 \end{cases}                                                     \tag{6}
$$
Either $X\le2C h^\rho e_{\rm in}^2$ or
$X^{1-\beta}\le2C h^{1-\beta}U_*$. With $C_1=(2C)^3$ this gives
$$
 X\le C_1\left[h^\rho e_{\rm in}^2+
 \begin{cases}
 h^{1+2\Delta/(1-\beta)}\Delta^{-1/(1-\beta)}e_{\rm in}^r,
       &\Delta>0,\\
 h Z_{\rm in}^{r},&\Delta=0 .
 \end{cases}\right] .                                          \tag{7}
$$

Fix $0<\eta\le1$ for the mass and take
$c=\min(1,\varepsilon_0/(2C),\sqrt{\eta/(4C_1)})$.
If $\Delta>0$ assume $e_{\rm in}\le c\Delta^{1/(2\beta)}$.
Then $e_{\rm in}^{r-2}\le\Delta^{1/(1-\beta)}$ and
$X\le2C_1h^\rho e_{\rm in}^2$. At equality assume
$e_{\rm in}, Z_{\rm in}\le c$ and keep both terms in (7).
Either way $E\le\varepsilon_0/2$ and $X(J)\le\eta/2$
under $E\le\varepsilon_0$, $X(J)\le\eta$. If only a small
mass is needed, $e_{\rm in}\le c\sqrt\Delta$ also suffices
in (7), with a gap cost in the quadratic conclusion.

For $\iota=+1$ at the left face and $-1$ at the right, use
the intervals $t_0+\iota[0,s]$, $0\le s\le|J|$. Initially
the quantities are $e_{\rm in}$ and zero. Both are continuous
by the assumed regularity. The integrand for $X$ converges
uniformly by Bernstein and a fixed higher Sobolev bound used
solely for continuity. A first positive $s$ of equality with
either threshold, including $s=|J|$, contradicts the improvements
on that closed interval. The timelike margin stays at least
$3Q_p/4$. Afterwards use arbitrary $K$ in (7) without a restart.
Constants survive smooth exact approximations obeying the data
bounds, uniformly in higher norms, frequencies, cut locations
and direction. This estimates an interval of smooth existence.
Construction and comparison between graphs are separate.

## Shifted counts and a bound involving earlier initial indices

Take $\sigma=1/2$, $\gamma=2/3$, still under the two temporary
bounds, with no weighted hypothesis. Put $r_j=1+j$,
$Y_j=h^{-1/3}X_j$, $F_j=Y_j/c_j^2$ (zero if $c_j=0$),
$G(v)=v^{-1/3}\log(1+v)$, $g_j=G(2^jh)$,
$w_d=2^{-|d|/2}$ for integer $d$ in this calculation only.
By (5) we can take $\sup c_j\le1$ by reducing $\varepsilon_0$
independently of the indices. Weighted Cauchy–Schwarz gives
$\mathcal J_k\le\|w_\cdot\|_{\ell^1}\sum_l w_{l-k} X_l$
on the full square including the cross terms. Thus (2) with
$z=M/\lambda^{2/3}$ gives for all $k\le j$, $j\ge1$,
$$
 F_j\le C\left[g_j+r_j h^{2/3}z^2+
                  r_j z^{-1}\sum_l w_{l-k}Y_l\right].             \tag{8}
$$
With $k=\max(0,\lfloor 2j/3-A\log_2 r_j\rfloor)$, $A>0$ fixed,
multiply back by $h^{1/3}$ and bound
$\lambda^{-1/3}\log(1+\lambda h)\lesssim_A r_j^{1-2A}$.
On the finitely many clipped indices use $N\log(1+\lambda h/N)
\le\lambda h$. This proves (B1.1),
$$
 X_j\lesssim_A c_j^2
 \left[r_j^{1-2A}+r_j^{1+A}\sum_l w_{l-k}X_l\right].              \tag{9}
$$
A single such rule loses information. At $h=1$, $j_0=R-1$,
$j_{i+1}=k(j_i)$ for $i=0,1$, take numbers
$a_{j_i}^0=\mu_{j_i}^{2/3}b_{j_i}=R^{-1/4}$,
$X_{j_i}=\delta R^{-i(1/2+A)}$, zero elsewhere.
Here $c_{j_i}^2\simeq R^{-1/2}$. The next entry pays (9)
twice and $R^{1/2-2A}$ pays the last entry, although
$\sum X_j/H_{2/3}^2\gtrsim\delta R^{1/2}$.
This tests (9) for that $A$ alone.

For any fixed $P\ge3$ the freedom in (8) gives the refinement
$$
 F_j\lesssim_P g_j+r_j^{-P}
  +h^{2/3}r_j^3
   \max_{0\le n\le9j/10}
     \left(\frac{1+n}{r_j}\right)^P(a_n^0)^4 .                   \tag{10}
$$
In particular $F_j$ above a fixed sufficiently large constant
requires $h\gtrsim e_{\rm in}^{-6}r_j^{-9/2}$ and, for some
$n\le9j/10$,
$$
 a_n^0\gtrsim_P F_j^{1/4}h^{-1/6}r_j^{-3/4}
                       (r_j/(1+n))^{P/4}
$$
with the threshold depending on $P$. This index need not
be the immediate successor in a significant chain.

**Proof.** Equations (2)–(3) imply $F_j\lesssim r_j$ since
$\mathcal J_k\lesssim1$. The ball has $F_0\lesssim h^{2/3}$.
Consequently $\mathcal J_k\lesssim h^{1/3}r_j$ for $k\le j$
by the summable kernel with a finite first moment. At the selected
cutoff of (3) this implies
$F_j\lesssim g_j+r_j^{5/3}h^{2/9}$, with only $g_j$
needed at the boundaries. Thus $h<2^{-j/4}$ gives (10) directly.

First prove (10) with the maximum replaced by
$V_j=\max_{0\le l\le4j/5}(r_l/r_j)^P c_l^4$.
For $h\ge2^{-j/4}$ let $S_j=[j/2,4j/5]\cap\mathbb Z$ and
$b=\max(2^{-j/64},\max_{l\in S_j}c_l^2)$.
Choose $M$ by rounding $\lambda^{2/3}A r_j b$ down to a dyadic,
with a large constant $A\ge1$ to be fixed. For all large
$j\ge j_*(A)$ this puts $5j/8\le k\le17j/24$. Then
$$
 \frac1b\sum_{l\notin S_j}w_{l-k}Y_l
 \lesssim r_j 2^{j/64-(4/5-17/24)j/2},\qquad
 \frac1b\sum_{l\in S_j} w_{l-k}Y_l
 \le \|w_\cdot\|_{\ell^1}\max_{l\in S_j} F_l .
$$
The far estimate uses $Y_l\lesssim r_l$ and covers the ball,
upward jumps and returns. Also
$b^2\le2^{-j/32}+2^P V_j$. Set
$T_j=g_j+r_j^{-P}+h^{2/3}r_j^3 V_j$. Equation (8) now gives
$F_j\le C_{P,A}T_j+(C'/A)\max_{l\in S_j}F_l$.
For $l\in S_j$, $g_l\lesssim r_j2^{-j/12}$ and
$V_l\le2^P V_j$, so $T_l\le C_P T_j$. Fix $A>2C'C_P$.
Induction on $j$ gives $F_j\le C''_{P,A}T_j$ by taking
$C''_{P,A}\ge2C_{P,A}$ and covering the finite initial range
and the small $h$ case above. For $l\le4j/5$, the terms
$n>9j/10$ in (5) cost $O(2^{-j/40})$. On the others
$r_l/r_n\le1+|n-l|$, absorbed by the geometric kernel.
Squaring (5) and multiplying by $(r_l/r_j)^P$ proves (10),
since $r_j^3 2^{-j/20}\lesssim_P r_j^{-P}$.

## Significant chains

Here is a separate descent using (8) with prescribed shifts.
Take $a=3/2$, $B_i=3(a^i-1)$, $p_i=(B_i+1)/2$,
$M_{D,m}=(D+1)a^{2D}+a^D m$ for integers $D,m\ge1$.
Suppose $R=1+j\ge C_* M_{D,m}$ and $F_j>L$ for fixed
sufficiently large constants. By (10) at $P=3$ we can use
$h\gtrsim R^{-9/2}$. Start at $j_0=j$. At depth $i<D$,
given $F_{j_i}\ge L R^{-B_i}$, take
$k_i=\lfloor 2j_i/3-p_i\log_2 R\rfloor$.
The location estimates justified below give $j_i\asymp R/a^i$,
$0\le k_i\le j_i\le j$ and
$g_{j_i}\lesssim R^{5/2}2^{-j_i/3}\le R^{-B_i}$.
Since $r_{j_i}h^{2/3}z^2\le R^{-B_i}$ and
$B_{i+1}=B_i+1+p_i$, (8) implies
$$
 \sum_l w_{l-k_i}Y_l\ge c_* L R^{-B_{i+1}} .
$$
Outside $|l-k_i|\le 2(B_{i+1}+2)\log_2R$ the sum costs
$O(R^{-B_{i+1}-1})$ by $Y_l\lesssim r_l$ and the geometric
tail (the window is smaller than $R$). Inside, the fixed
kernel sum gives **one** $j_{i+1}$ with
$Y_{j_{i+1}}\ge c' L R^{-B_{i+1}}$ for a uniform $c'>0$.
Take $\sup c_l^2\le c'$ via (5) by a further fixed reduction
of $\varepsilon_0$. This pays the induction hypothesis for
$F_{j_{i+1}}$ without a loss at each step.

For $1\le i\le D$, $F_{j_i}\lesssim R$ implies
$c_{j_i}^2\gtrsim L R^{-2p_i}$. In (5) the part
$|n-j_i|> 8(p_i+1)\log_2 R$ costs $O(R^{-2p_i-2})$.
The remaining kernel has bounded sum, so taking $L$ large
gives an individual $n_i$ with $a_{n_i}^0\ge R^{-p_i}$.
To verify the locations, each transition error from $j_i/a$
is at most $C a^{i+1}\log_2 R$ by the shift and window.
Summing with the successive contractions gives
$|j_i-R/a^i|+|n_i-R/a^i|\le C' a^i\log_2 R$
(omit $n_0$). Taking $C_*$ large makes
$R/(a^{2D}\log_2 R)$ and $R/(ma^D)$ as large as needed,
since $R/\log_2 R$ is increasing here. Thus all relative
errors can be taken below $1/100$, also for prospective
successors. This gives the claimed cutoff and exponential
bounds at each step. In particular $n_i\ge m$ and
$$
 a_{n_i}^0\ge [2a^i(1+n_i)]^{-p_i},\qquad
 \tfrac12\le n_{i+1}/n_i\le\tfrac45,\qquad
 |n_{i+1}-2n_i/3|\lesssim a^{i+1}\log_2(2+n_i).                 \tag{11}
$$
We used $\log R\lesssim\log(2+n_i)$ by the same lower bound on $R$.
Without (11), $F_j\lesssim M_{D,m}$ follows, using
$F_j\lesssim r_j$ below the cutoff. Thus
$X\lesssim M_{D,m} h^{1/3}H_{2/3}(K)^2$ by the kernel in (4).
The first-exit argument applies with
$e_{\rm in}\le c_2\sqrt{\eta/M_{D,m}}$ for sufficiently small
fixed $c_2$. In particular $N$ initial index intervals of
diameter at most $w$ plus indices $[0,w]$ exclude (11) at
$D=N+1$, $m>5(w+1)$, allowing for cutoff overlap. For
unbounded ratios along a family every fixed depth and lower
cutoff are eventually forced along a diverging subsequence.
No infinite chain on one trace follows.

## Test of (10) and the first unresolved estimate

For a numerical test at $\sigma=1/2$ use time-independent entries
on $[0,1]$, fixed $0<\delta<1/4$ and $1\le i\le L$. Set
$$
 S_i=\delta\,64^{i-L},\quad j_1=2,\quad
 j_{i+1}=\left\lceil 3j_i/2+\tfrac12\log_2(1/S_i)\right\rceil,
 \quad
 x_{j_i}^2=S_i,\quad (a_{j_i}^0)^2=S_i^{1/3}/r_{j_i}.          \tag{12}
$$
Use zero elsewhere. Set $X_l=h x_l^2$,
$\mu_l^{2/3}b_l=a_l^0$ and replace $\|q_l\|_\infty$
by $\mu_l^{-1/2}x_l$ in the budgets. The total mass is
at most $64\delta/63$. For $j=j_{i+1}$, $\mu=2^{j_i}$,
$\lambda^{2/3}\simeq\mu S_i^{-1/3}$. On any admissible
piece of length $d$ with $M\le\mu$, the single preceding
entry gives $V\ge d(\lambda/\mu)S_i$. For $M>\mu$ use
$M^2d\le2\lambda$. Both imply $d\le d_*=C\lambda^{-1/3}S_i^{-2/3}$
with $C\ge1$. Since $d/\log(1+\lambda d)$ increases and
$\log(1+\lambda d_*)\gtrsim r_j$,
$$
 d x_j^2/\log(1+\lambda d)\lesssim
 \lambda^{-1/3}S_{i+1} S_i^{-2/3}/r_j
 \lesssim\lambda^{-1/3}(a_j^0)^2 .
$$
At the first frequency use $d\le1$, $\lambda=4$ directly.
This checks the scalar slope inequality at every cutoff and
every length on an admissible piece. Also
$x_j^2\lesssim\lambda^{2/3}(a_j^0)^2$ by exponential growth
of $\lambda^{2/3}/r_j$, so the Bernstein test holds.

Write $R=1+j_L$. Unrolling the recurrence gives
$j_i\asymp_\delta L(3/2)^{i-2}$ for $2\le i\le L$ as $L$
grows, from the first increment and a geometric upper sum.
Thus $\|a^0\|_2^2\simeq_\delta\delta^{1/3}/R$ since the
ratios of the entries squared to the last are bounded by
$C_\delta(3/8)^{L-i}$ for $i\ge2$ and by
$C_\delta L(3/8)^{L-1}$ at $i=1$. The central entry and
the upper kernel bound give $c_{j_L}^2\simeq_\delta\delta^{1/3}/R$.
Consequently
$$
 F_{j_L}\simeq_\delta h^{2/3}R^3\|a^0\|_2^4 .
$$
The immediately preceding entry has size comparable to the last,
so the maximum in (10) has this order after the indicated factors.
The final $D$ indices in reverse meet (11) for each fixed $D,m$
and large $L$. This tests both the size and the time power in (10)
at large ratios. It gives no matching Cauchy traces or graph solving
the equation. For a single smooth exact graph under the temporary
bounds the first unresolved estimate at $\gamma=2/3$ remains
$$
 \sum_{j\ge0}2^j\|P_jq\|_{L^2_JL^\infty_x}^2
       \stackrel{?}{\lesssim} H_{2/3}(J)^2 .
$$
The shift argument permits the significant chains and large earlier
blocks in (12). An estimate across cuts for one evolution would
have to constrain the repeated observations.

## Versions

Only the reviewed modules in the first three rows and elementary
estimates enter as inputs. The others are comparisons and leads.
Independent referee review and project checks belong to the L25 cycle.

| Local source | Locator | SHA-256 prefix |
|---|---|---|
| [L13](../tex/frame.tex) | Section 1, Lemma 1 | B24472725A08 |
| [L19](../tex/propagation.tex) | eq:pr-coeff, eq:pr-move, eq:pr-weights, eq:pr-after, eq:pr-env | 38C7D1A39BB5 |
| [L24](../tex/transfer.tex) | eq:trf-budget, eq:trf-goal, eq:trf-slope, ball | CD946C94DD26 |
| [L25](L25.md) | (L25.1)–(L25.3) | 7AC6EBBE6EA7 |
| [L7](L7-04-result.md) | (1)–(9), capped weights | 8BC8E2A85622 |
| [L7 endpoint](L7-02-endpoint.md) | (2)–(7), sparse model | 4A7842805A0A |
| [B1](M0.B1-04-result.md) | (1)–(4) | EFA6717DDDEB |
| [B1 shifted](M0.B1-01-cascade.md) | (6)–(14), three indices | C76160A9BE8D |
