# L24-02 · Observation of one-forms and the actual fields

25 December 2026 · [Card](L24.md) · [Conventions](../notes/notation.md)

**Conditional result.** Assume (L24.1) and its cell square sum on every
closed restriction of length at least $r$. Then (L24.2) holds, also
with (L24.3), including $L^{p_t,2}$ for every $2<p_t<\infty$. For the
latter I subtract a constant frame array at each observation point.
This allows direct use of (L24.1) even at $p_t>3$.

Use all graph, scale, norm and smallness hypotheses of [L24](L24.md).
In particular the slices are $y=C_pX=(t,x)$, $|p|\le A_1$,
$Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$ is exact,
$Q(p+C_p^Tq)\ge Q_p/2$ and $2/3\le\gamma\le3/4$. Write
$\mathcal V=(\lambda/M)\mathcal J$, $\delta_p=L_pE$ and
$\Pi=\Pi_\lambda$. We have $\lambda\ge\max(2,M)$,
$M(1+M|I|)\le C_0\lambda$, $r=\lambda^{-1}$ and
$E,D,\mathcal V,\mathcal I(I)\le\eta$.
Use positive component norms in $dx$, sources in $dt$ and
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$, $\varrho_q=a_0/a_q$.
Constants allow the plane bounds, $C_0$, fixed cutoffs and exponents.
The data band dependence will be displayed before absorption.

## Measures and the local error

Put $z=p_x$, $1/p_t+1/z=1/2$, allowing $(p_t,z)=(2,\infty)$.
Write $\theta=3/p_t$. On a piece $P$ use the restriction of the
observation measure, writing $m_T,m_r$ for its total mass and largest
mass in a closed interval of length $r$ (supremum). Set
$$
 \begin{aligned}
 O_P(U)^2&=2\int_0^\infty a\,
   \sigma\{t\in P:\|U(t)\|_z>a\}^{2/p_t}\,da,\\
 Z_P&=\lambda^\theta m_r^{1/p_t}
 \begin{cases}
  \sqrt{\log(1+m_T/m_r)},&p_t=2,\\
  1,&p_t>2.
 \end{cases}
 \end{aligned}                                                     \tag{1}
$$
Both vanish at zero mass. Dyadic layering gives the L23 Lorentz
convention up to fixed constants, and at $p_t=2$ this is the exact
norm. The square of $O$ on a finite cover is bounded by the sum of
the squares since $2/p_t\le1$. For two summands split the threshold
at $a/2$. These facts allow all shared atoms. Restriction decreases
$Z$ since $\log(1+x)\ge x/(1+x)$. L16 Lemma 1 gives continuity into
$L^2_x$, hence measurability even after observing the projected
spatial supremum.

Mixed Hölder with just $L^\infty_tL^2_x$ gives
$O_P(\Pi G)\lesssim\lambda^\theta m_T^{1/p_t}E_P$, where
$E_P=E_G(P)$ and $F_P=\mathcal F_G(P)$ in the card. This loses
the cell count at large $m_T/m_r$. On a single cell, convolution
on $|G|^2$ gives $\|\mathcal A_r G\|_z\lesssim\lambda^\theta\|G\|_2$.
In (L24.1) the main multiplier at variable $x$ is dominated by a
single integrable convolution kernel. On each half $P^\iota$ write
$H=G_*^\iota$. For $|P|\ge r$, (L24.1) bounds $\|\Pi G(t)\|_z$
by $C\|\Pi H(t)\|_z$ plus, on $C_b\cap P^\iota$,
$$
 C\lambda^\theta
 \left(L_p\omega_{jb}E_P+\int_{W_b}\|\Pi\mathcal H(s)\|_2\,ds\right).
                                                                    \tag{2}
$$
Here all windows use $P$. Keep the main term on the entire half.
For the errors use $m_r^{1/p_t}$ per cell, the square cover and
bounded overlap, giving cost
$C Z_P(L_p\sqrt{\mathcal I(P)}E_P+F_P)$. At $p_t=2$ use
$\log(1+m_T/m_r)\ge\log2$. On a common $P,G$ even the square sum
of the parentheses over cells and admissible $j$ has this last
energy factor squared as a bound, up to a constant. For the
source use Minkowski in $\ell^2_{j,b}$ inside the time integral,
bounded overlap of $W_b$ at each $j$ and spatial Plancherel with
bounded annular overlap.

## Averaging and trace selection

Write $g_a=G(e_a)$ and $\mathcal Rg=(m^{ca}e_cg_a,e_cg_a-e_ag_c)$.
This equals $(f,\Omega(e_c,e_a))$ plus
$(m^{ca}G(\mathbf D_{e_c}e_a),G([e_c,e_a]))$.
The same terms are subtracted on reassembly. L13 bounds both by
$CB^2|G|$. In the graph volume the kernel of $[e_c,\mathcal T_j^\iota]$
is the simultaneous derivative of the kernel plus its product with
the input $\operatorname{div}_{\mathbf g} e_c$. L18 Section 3
bounds it by $Cr^{-4}$ times
$B(t)^2+B(t+\tau)^2+r^{-1}\mathcal I(P\cap[t-r,t+r])$ for displacement
$(\tau,y')$ in $|(\tau,y')|<r/3$, $r/64<\iota\tau<r/8$.
Inputs stay strictly inside $P$, even for $|P|=r$, so local $C^1$
regularity through the faces suffices. Integrate in $t$ at fixed
displacement, then pay volume $O(r^4)$. The undifferentiated
kernel costs $Cr^{-4}$. Applying these bounds to
$\mathcal R\mathcal T g=\mathcal T\mathcal Rg+[\mathcal R,\mathcal T]g$
gives, for arbitrary input frequencies and all six curls,
$$
 E_H(P^\iota)\lesssim E_P,\qquad
 \mathcal F_H(P^\iota)\lesssim F_P+\mathcal I(P)E_P .             \tag{3}
$$

Let $\mathsf P$ be the sharp spatial data projection to
$b_0\lambda\le|\xi|\le b_1\lambda$, $0<b_0<1/4$, $b_1>4$.
The L18 coordinate kernel difference and the two frame factors
give $H(t)=\int\zeta(a)\psi_r*G(t+\iota ra)\,da+O_{L^2}(\delta_p E_P)$,
where $\psi=-\Delta g_*$ is the spatial chord profile. Its multiplier
is bounded by $C\min((r|\xi|)^2,(r|\xi|)^{-2})$. Hence uniformly
at every trace
$$
 \|(1-\mathsf P)H(t)\|_2
 \lesssim (b_0^2+b_1^{-2}+\delta_p) E_P .                        \tag{4}
$$
This includes all low returns, also when a band edge crosses the ball.

Use scalar matching only for $b_0\lambda|P|\ge1$. On each half
choose an interior $s$ with
$\|d_x H_{\rm sp}(s)\|_2\le4\mathcal F_H(P^\iota)/|P|$ by averaging
in $dt$. Set $w_1=\mathsf P H_0(s)$ for the coordinate time component
and $\widehat w_0=-\mathrm i|\xi|^{-2}\xi\cdot
\widehat{\mathsf P H_{\rm sp}(s)}$ on the band, zero outside.
The identity $\sum_{i<l}|\xi_i z_l-\xi_l z_i|^2
=|\xi|^2|z|^2-|\xi\cdot z|^2$ controls both transverse modes.
Thus
$$
 \|\mathsf P H_{\rm sp}(s)-\partial_x w_0\|_2
 \le \frac{4\mathcal F_H(P^\iota)}{b_0\lambda|P|}
 \le4\mathcal F_H(P^\iota),\qquad
 \|d_s\|_2\lesssim b_0^{-1}E_P,\quad d_s=(\lambda w_0,\mathrm i w_1).
                                                                    \tag{5}
$$
Only the second cost has a band loss.

## Scalar comparison and absorption

Keep the one L20 anchor $t_*\in I^\circ$,
$|I|\Lambda_k(t_*)^2\le2M\mathcal J$. Take $A=\mathsf S_k F$,
$v=dA$, $h=F-A$, $u(t_*)=x\cdot\omega$ with future eikonal branch,
$V=L'_v=H_vdu$, $b_vV=T_v+N_v$, $c=(\ell+v)(V)$.
For the original smooth radial plateau $\vartheta$ extended over
both edges of the chosen band, use
$$
 \psi_f=(2\pi)^{-3/2}\lambda^{-1}\sum_{\epsilon=\pm1}
 \int e^{\mathrm i\epsilon\rho(u+hc)(t,x,\epsilon\xi/\rho)}
 \vartheta(\xi/\lambda) f_\epsilon(\xi)\,d\xi,\quad
 d\xi=\rho^2\,d\rho\,d\omega .
$$
The two signs have separate $L^2_\xi$ inputs with squared norms
added. The packet aperture $\min(1,(\lambda |I|)^{-1/2})$ gives
radius $\max(r,\sqrt{|I|/\lambda})\lesssim M^{-1}$.

For clarity, differentiate first. The rows of $(\lambda\psi_f,d\psi_f)$
carry $1,\mathrm i\epsilon(\rho/\lambda)d(u+hc)$. On a cap of area
$O(\alpha^2)$ Cauchy–Schwarz costs
$C_\vartheta(\int_{\rho\sim\lambda}\rho^2d\rho\,\alpha^2)^{1/2}
\lesssim_\vartheta\lambda^{3/2}\alpha$. In the same-sign kernel
two radial integrations and the L23 angular bound give the alternative
$C_\vartheta\lambda^3/(1+\lambda(|t-s|+|x-y|))$. Sum squared angular
masks forming a partition of one **inside** that kernel before
estimating the whole sphere. The direct sum pairs equal signs only.
L23 Lemma 2 at $\alpha=1$ gives $O_{P^\iota}(\Pi d\psi_f)
\lesssim_{\rm band} Z_P\|f\|_2$ by the spatial $L^1$ kernel bound.
This representation uses no characteristic flux. The current below
uses the spacelike flux $2\int_{\Sigma_t}S(T,e_0)d\mu_g$, with
$T=-nH_qdt$ and the original shift.

Use exactly the L22 Lemma 1 lift $f_s=\mathcal A_s^*\mathsf P
(\mathsf P\mathcal A_s\mathcal A_s^*\mathsf P)^{-1}d_s$,
$\mathcal A_s f=(\lambda\psi_f,\mathrm i\partial_t\psi_f)(s)$.
Require $\eta_*=C_\vartheta(E+D)\le b_0^2$. The two rows match
after projection, as does the gradient by differentiation.
With $D_0=\operatorname{diag}(1,|D_x|/\lambda)$,
$$
 \begin{aligned}
 \|f_s\|_2&\le\|D_0^{-1}d_s\|_2\lesssim b_0^{-1} E_P,\\
 \|(1-\mathsf P)(\lambda\psi_{f_s},d\psi_{f_s})(s)\|_2
 &\le\eta_*\|D_0^{-2}d_s\|_2\lesssim\eta_* b_0^{-2}E_P,\\
 \|\square_{\mathbf g}\psi_{f_s}\|_{L^1_I L^2_x}
 &\lesssim_\vartheta (D+\mathcal V)\|f_s\|_2 .
 \end{aligned}                                                      \tag{6}
$$
The first line uses the compression lower bound $D_0^2$, the
last uses L22 Lemma 2. No frequency projection follows the force.
The smooth plateau is essential to this argument at both edges
by L22 Section 2.1.

The difference $R=H-d\psi_{f_s}$ is locally $C^1$ up to the
faces by the compact label support and has source
$(f_H-\square_{\mathbf g}\psi_{f_s},dH)$. L16 Lemma 1 from $s$
in both directions, summing real and imaginary currents, costs
$C e^{C\mathcal I(I)}$. By (3)–(6)
$$
 \mathcal E_{P^\iota}(R)\le C F_P+\tau_* E_P,\qquad
 \tau_*=C(b_0^2+b_1^{-2}+\delta_p+\mathcal I(I))
             +C_{\rm band}(E+D+\mathcal V).                      \tag{7}
$$
Here $C$ is independent of the band and its plateau. The spatial
curls remain in the source.

On this fixed graph and fixed $I,\lambda,\Pi,p_t$, let $\mathfrak C$
be the supremum of $O_K(\Pi G)/(Z_K\mathcal E_K(G))$ over all
admissible $K,G,\sigma$ with positive denominator. The first Hölder
bound and $m_T/m_r\le1+\lambda|K|$ give finiteness before absorption.
On $b_0\lambda|P|<1$ they already suffice at cost
$C(1+b_0^{-1})^{1/2} Z_P E_P$. On longer pieces use (2) on $G$
and insert $H=d\psi_{f_s}+R$ using (7) on each half. Combining gives
$$
 O_P(\Pi G)\le Z_P\big(C_{\rm band}(E_P+F_P)
                  +C\mathfrak C(F_P+\tau_* E_P)\big).
$$
Divide $K$ into $n_*$ positive length closed pieces with equal
integrals of $\|\mathcal LG(t)\|_2\,dt$ by continuity, using equal
lengths at zero source. Shared atoms of $\sigma$ affect only the
square cover. Since $\sum E_P^2\le n_* E_K^2$ and
$\sum F_P^2=F_K^2/n_*$, taking the supremum yields
$$
 \mathfrak C\le C_{\rm band}\sqrt{n_*}
     +C(n_*^{-1/2}+\sqrt{n_*}\tau_*)\mathfrak C .                  \tag{8}
$$
Take $n_*$ large for the first coefficient to be below $1/6$,
widen the band for the two tails together to cost below $1/6$,
fix the plateau, then shrink $\eta$ for all hypotheses and the
remaining cost below $1/6$. This proves (L24.2). Each comparison
uses the original phases even when $t_*$ is outside $P$.

## Low subtraction for all exponents

Set $w_{ab}=\Theta(e_a,e_b)$, $D_j=D_j(K)$,
$b_l=b_l(K)$ as in (L24.3). Except for $\lambda q$, all desired
arrays are $\mathsf A(q,e)w$, with $\mathsf A$ given by $I$,
$e^{-T}$ on the first slot, both inverse frames, or both times
$a_q^{-1}$. The frame trace and curl $\mathcal S=\mathcal Rw$
include both terms
$$
 M_{ca,b}=\Theta(\mathbf D_{e_c}e_a,e_b)
                +\Theta(e_a,\mathbf D_{e_c}e_b),\qquad
 \mathcal S=(m^{ca}M_{ca,b},M_{ca,b}-M_{ac,b}).
$$
Use the L14–L15 increments with the solved time row in
$w^{[l]}$ and actual $\partial_t s_l$ in the connection. They give
$$
 \|\Delta_l w\|_2+\mu_l^{-1}\|\partial_{t,x}\Delta_l w\|_2
 \lesssim b_l,\qquad
 \|\Delta_l\mathcal S\|_2+\mu_l^{-1}\|\partial_x\Delta_l\mathcal S\|_2
 \lesssim B^2 b_l .                                              \tag{9}
$$
For any smooth bounded coefficient $\mathsf C(q,e)$ here,
$\|\partial_x\mathsf C\|_3\lesssim1$ by L17 Lemma 1 and Bernstein
summed with gap $\gamma-1/2$. Thus for either increment $U_l$,
putting its right side in (9) equal to $u_l$,
$$
 \|\Pi(\mathsf C U_l)\|_2\lesssim\min(1,r\mu_l)u_l .               \tag{10}
$$
Indeed the spatial derivative of the product costs $C\mu_l u_l$
by $L^3L^6\subset L^2$ in space and $\|U_l\|_6\lesssim
\|\partial_x U_l\|_2$. Invert one derivative only on the output
annulus. For $l>j$ use the value, including all high returns.
For $\mathsf A$ the L17 coefficient increments through two
spatial derivatives give
$$
 \|\Pi\mathsf A\|_2
 \lesssim L_p\sum_l\min(1,(r\mu_l)^2)\|q_l\|_2
 \lesssim L_p r D_j .                                           \tag{11}
$$
The derivative in $q$ at fixed frame costs $O(L_p)$, and each
frame increment carries $U_{s_l}=O(L_p)$ before normalization.
The constant is killed by $\Pi$. One spatial derivative alone
would lose the factor $r\mu_l$ on low inputs.

Assume $|K|\ge r$. Directly putting the full form in the error
of (L24.1) loses the low gain. Even $\|\partial_x q_l\|_z
\lesssim\mu_l^\theta b_l$ on $l\le j$ loses
$(\lambda/\mu_l)^{1-\theta}$ when $p_t>3$.
Fix a cell, let $t_b$ minimize $\Lambda_j$ on $W_b$, and abbreviate
$\omega=\omega_{jb}$. At the evaluation point $x$ put
$$
 v_x=s_j(t_b,x),\qquad A_x=e^{(j)}(t_b,x),\qquad
 c_x=(\mathsf S_j w^{[j]})(t_b,x),\qquad Z_x(s,y)=w(s,y)-c_x .
$$
All four parameters indexed by $x$ are frozen in $(s,y)$.
For $s\in W_b$, denote the local norm $\mathcal A_r$ in $y$
evaluated at $x$ by $[\,\cdot\,]_x$. Then
$$
 \|c_\cdot\|_\infty\lesssim\omega/r,\qquad
 \|[Z_x(s)]_x\|_{L_x^z}\lesssim\lambda^\theta D_j .               \tag{12}
$$
The first uses the solved expression $w^{[j]}=C_j\partial_x s_j$
at $t_b$. By (9), $\|w(s)-c_\cdot\|_2\lesssim D_j$ using the
tail above $j$, $|s-t_b|\le9r$ on lower increments, and
$\|(1-\mathsf S_j)w^{[j]}\|_2\lesssim r\|\partial_x w^{[j]}\|_2$.
Apply local averaging to this difference. For $c_y-c_x$ use
$\|\partial_x c_\cdot\|_z\lesssim\lambda^{1+\theta}D_j$ by (9)
and Bernstein. Integrate the translation estimate in the local
weight by Minkowski in $L^{z/2}$, using its second moment $O(r^2)$.

We detail the coefficient control needed in passing to all arrays.
For $s\in W_b$,
$$
 [q(s)-v_x]_x\lesssim\omega,\qquad [e(s)-A_x]_x\lesssim L_p\omega .
                                                                    \tag{13}
$$
Indeed set $z'=q-v_x$, $R=\varrho_q-\varrho_{v_x}-d\varrho_{v_x}(z')$.
The L16 Section 3 calculation gives conservation of
$\delta^\alpha_0R-z'_0\partial_{q_\alpha}R$ by closure and
the divergence of $\partial_q\varrho_q$. Its time density is
$(2Q_p)^{-1}|z'|^2+O(E|z'|^2)$ and the flux costs $C|z'|^2$.
Integrate against the local weight, whose derivative costs $12/r$
times itself, with a large cutoff removed by boundedness. The
weighted energy propagates by a fixed factor in time $9r$.
Initially $|z'(t_b,y)|\lesssim\omega(1+|y-x|/r)$ by Bernstein and
the absolute tail. Thus $\sup_x[q(s)-q(t_b)]_x\lesssim\omega$.
This supremum bound passes to every $\mathsf S_l$ by convolution
and translation of the center. For the frame product of L13,
subtract the products at $s,t_b$, telescoping one factor at a
time. Differences of $U_{s_l}$ cost $CE\omega$ after summing their
multipliers $\|q_l(t_b)\|_\infty$. The other terms are
$M_l(\Delta s_l-\Delta s_{l-1})$ for time differences $\Delta$,
where $M_l$ inserts $-U_{s_l(s)}$ and the varying covector between
the two partial products. Its supremum is $O(L_p)$, its total
variation in $l$ is $O(E)$ by summing the adjacent slope blocks
of both slices. Summation by parts, then smooth Gram normalization
with slope derivative $O(L_p)$, gives the time difference
$O(L_p\omega)$ in the local norm. At $t_b$ use the absolute tail
and $\|\partial_x e^{(j)}\|_\infty\lesssim L_p\Lambda_j(t_b)$ by
the L17 increment formula. This proves (13).

Apply (L24.1) columnwise to $G_x=e^{-T}Z_x$ with the same fixed
$x$ throughout the input. This is legitimate by first multiplying
$c_x$ by a spatial cutoff equal to one on $|y|\le R$ and vanishing
past $2R$. Let $R\to\infty$ after using the common kernel envelope
on the main term. The cutoff derivative is $O(|c_x|/R)$, and
dominated convergence uses bounded smooth fields on this fixed
graph, integrable local weights and compact chord support. No
global energy of the constant is estimated. Since $\mathcal T1=0$,
the output average is exactly $H^\iota=e^{-T}\mathcal T_j^\iota w$.
For the source, $\mathcal R Z_x=\mathcal S$. Reassembly gives
$$
 \mathcal H(G_x)=\mathsf C(q,e)\mathcal S+\mathsf D Z_x,\qquad
 |\mathsf D|\lesssim B^2 ,
$$
where $\mathsf C$ multiplies the trace by $-\varrho_q$ and converts
the frame curl to its coordinate $0i$ rows by both inverse frames.
The remaining two terms are the trace connection and the bracket
from (3). For the first term use (10) before local averaging.
For the second use $[\Pi(\mathsf D Z_x)]_x\lesssim B^2[Z_x]_x$
since a translation by $h'$ in the local $L^2$ norm costs at most
$(1+|h'|/r)^6$ and the kernel is Schwartz at scale $r$.
The integrated source error thus costs
$C\lambda^\theta\mathcal I(W_b)D_j$ in $L^z_x$.

To recover $\Pi(\mathsf A w)(t,x)$ apply the frozen map
$Z\mapsto\mathsf A(v_x,A_x)(A_x^T Z)$ to $\Pi G_x(t,x)$.
The difference is bounded by
$$
 C L_p\omega[Z_x(t)]_x+|(\Pi\mathsf A)(t,x)c_x|
$$
by (13) and Cauchy–Schwarz in the projection kernel. The latter
term costs $C\lambda^\theta L_p\omega D_j$ by (11), (12) and
output Bernstein. Therefore
$$
 \|\Pi(\mathsf A w)(t)\|_z
 \lesssim\|\Pi H^\iota(t)\|_z+
 \lambda^\theta(L_p\omega_{jb}+\mathcal I(W_b))D_j .              \tag{14}
$$
L18 Lemma 2 bounds $\mathcal E_{K^\iota}(H^\iota)$ by
$C(1+\mathcal I(K))D_j$ for the four columns. Apply (L24.2)
there and square-sum just the errors in (14) as for (2).
Recover $\lambda\Pi q$ from $\Pi\partial_i q$ with multipliers
$-\mathrm i\zeta_i/|\zeta|^2$ at $\zeta=\xi/\lambda$, smoothly
enlarged around the annulus, summed in $i$. For $|K|<r$ use
(10) on the fields, the same inversion, and Bernstein since
$m_T=m_r$. For the ball $P_0$ use the absolute $L^2$ sum with
$D_0(K)$ including $\|q_0\|_2$ and unit Bernstein. This proves
(L24.3) in both norms.

## Checks and the count

* For $d\sigma=\mathbf1_{K'}dt$, $d'=|K'|$, use
  $m_r\le\min(d',r)$ in (1). The two costs are bounded by
  $C\lambda\sqrt{\log(1+\lambda d')}$ and
  $C_{p_t}\lambda^{2/p_t}\min(1,(\lambda d')^{1/p_t})$.
  One sample per closed cell has $m_r\le3$ with multiplicities.
  In particular
  $$
   \lambda\|P_jq\|_{L^2_KL^\infty_x}^2
      \lesssim \lambda\log(1+\lambda|K|)D_j(K)^2 .                \tag{15}
  $$
* On any normalized plane use $I=J=[0,1]$, $M=1$ and large
  $\lambda$. Let $g$ be a unit Schwartz spatial field with a
  transverse Fourier bump in a patch where $\pi\ne0$, and set
  $G=(0,\lambda^{3/2}g(\lambda x))$. Its divergence and mixed
  curls vanish. Its observations in ordinary time have orders
  $\lambda^{3/2},\lambda^{3/p_t}$, violating the two estimates
  if spatial curls are omitted. Multiply by a smooth time cutoff
  equal to one through $r/4$ and zero beyond $r/2$ at scale $r$.
  The full source costs $O(1)$ while $H(0)$ retains order-one
  transverse energy by L19 Section 3's positive spatial multiplier.
  The first bound of (5) fails at a prescribed face. Reflect for
  the other face.
* Flat gradients test the atom power and the logarithm. In a
  smaller nonzero patch divide one half-wave input by
  $-\mathrm i(\rho/\lambda)\pi(\xi/\lambda)$ to recover the value
  row as the projected time derivative. The unitary scaling of a
  fixed bump gives $\lambda^\theta$ at a single atom. L23 Section
  3.1's walk test in a rotated box gives the interval logarithm.
  L23 Section 3.2 also gives compatible real slopes on exact
  graphs, with amplitude allowed to shrink with frequency.
  On a parallel profile of $x\cdot\omega-t$ the two L22 errors
  vanish because the correction is a function of this same null
  coordinate, including its tilt term.

The source cuts in (8) are internal. With $N_j$ separate optical
intervals the positive sum of (15) costs at most
$C\lambda(1+j)N_jD_j(J)^2$. At unit weights
$$
 \lambda^\gamma D_j(J)=\sum_l
 2^{-(1-\gamma)(j-l)_+-\gamma(l-j)_+}\mu_l^\gamma b_l(J).
$$
The kernel is in $\ell^1$ and L19 Lemma 3 controls the right
side in $\ell^2_j$ from one trace under $\mathcal I(J)\le1$.
For example, with $\nu=\lambda^{1/3}$, $M\in(\nu^2/2,\nu^2]$,
increments $c_0/\nu$ of $(1+B^2)dt$ give $N_j\lesssim_{c_0}1+\nu$,
$D+\mathcal V\lesssim c_0$ since $\Lambda_k^2/M\le3B^2$,
and $M(1+Md)/\lambda\le1/\nu+c_0$. Use small $c_0$, high $j$
and Bernstein on the finite remainder. The factor
$(1+j)\lambda^{-2(\gamma-2/3)}$ is bounded for $\gamma>2/3$.
At equality this argument loses $1+j$. This check concerns the
whole interval and supplies no sharp power on short restrictions.

## D3 alone · A sufficient operator bound and an aggregate variant

For $\gamma=2/3$ under the same unit mass bootstrap, set $m=1+j$,
$M\in(\nu^2/(2m^2),\nu^2/m^2]$ and use increments $c_0m/\nu$
of $(1+B^2)dt$, with a final remainder. Then
$N_j\le1+2\nu/(c_0m)$, $D\le\sqrt3 c_0$,
$M(1+Md)/\lambda\le1/(\nu m^2)+c_0/m^3$,
$\mathcal V\le6c_0m^3$. For $\Gamma=E M^{-1/6}$,
$(\Gamma+\Gamma^2)\mathcal V=o(1)$ uniformly. L23 applies and (6)
through the leakage bound persists. Use (L24.1) in its local
form independent of $\mathcal V$. The signed symbol in L22 gives
$$
 \mathcal P_I f=\sum_{\epsilon=\pm1}T_\epsilon\left[
  \vartheta(\xi/\lambda)\frac{\rho^2}{\lambda}
   \big(a_q^2(Vh)^2-2h a_v^2\partial^2 A(V,V)\big)\right] f_\epsilon,
 \qquad Vh=b_v^{-1}L_vh .
$$
Here $T_\epsilon$ includes the original corrected phase and unitary
factor as in L22. The two other real terms cost
$C_{\rm band}(\Gamma+\Gamma^2)\mathcal V$ per unit label since
$(\Lambda_k+\Lambda_k(t_*)+M\mathcal J)/M\lesssim\Gamma$.
The imaginary terms in L22 (eq:err-cost) cost
$C_{\rm band}(D+\mathcal J)$ by $M^2\|h\|_\infty\lesssim\Lambda_k$,
$\|\partial_t^3A\|_\infty\lesssim M(\Lambda_k+E^6)$ and (eq:err-input).
The first unresolved sufficient estimate on the general grid is
$$
 \sup_{s\in I,\ \|d_s\|_2=1}
       \|\mathcal P_I f_s\|_{L^1_I L^2_x}\ \stackrel{?}{\le}\ \delta_* .
                                                                    \tag{16}
$$
Use all band data, both signs and matched launches at fixed anchor.
In (7) replace $C_{\rm band}\mathcal V$ by
$C\delta_*/b_0+C_{\rm band}(\mathcal J+(\Gamma+\Gamma^2)\mathcal V)$.
After $n_*$ and the band, choose $\delta_*$ small, then $E,c_0$
small and $j$ large. This would absorb and make
$m N_j/\nu$ bounded in (15). Neither the positive $O(m^3)$
majorant nor a bound on a single good derivative proves (16).

An alternative sufficient condition pays for subdivisions.
Put $A_I=\|\mathcal P_I\|_{L^2_\xi\oplus L^2_\xi\to L^1_I L^2_x}$
on all labels and write $A_I(P)$ for time restriction to $P$.
For disjoint subinterval interiors $P_a\subset I$,
$$
 \sum_a A_I(P_a)^2\le A_I^2 .                                    \tag{17}
$$
Indeed take unit nearly norming inputs $f_a$ and independent
random signs $\epsilon_a$. For nonnegative $c_a$, on $P_a$
condition on $\epsilon_a$ and apply convexity to the sum input
$\sum_h\epsilon_h c_h f_h$. Summing the expected output norms
gives a lower bound $\sum_a c_a\|\mathcal P_I f_a\|_{L^1_{P_a}L^2}$
and an upper bound $A_I\|c\|_{\ell^2}$ by Hilbert orthogonality
in expectation. This proves (17) by duality. The restricted norms
are continuous in the endpoints by L22's integrable absolute
operator majorant. Cut greedily at $A_I(P)=b_0\delta_*$ with a
last remainder. The count is at most $1+(A_I/(b_0\delta_*))^2$.
The force is needed only on $P$ and all restrictions retain the
anchor. Since $\|f_s\|_2\le b_0^{-1}\|d_s\|_2$, (8) works on each
new piece. Thus $\sum_I A_I^2\lesssim 1+\nu/m$ would suffice.
The same counting works with (17) replaced by an assumed bound
on the sum over $I$ of the supremal squared packing of restricted
matched norms (launch supremum over $I$). Random signs need a
common linear input space. They need not preserve the union of
different matched ranges. No such graph bound is proved here.

## Version and cross-check

The absorption agrees with L6-02 (C2)–(C12) and L6-04 (10)–(15).
The constant subtraction in (12)–(14) avoids a second conservative
evolution for the frame entries in L6-01 (C2)–(C7). L6 serves as
a comparison only. The D3 aggregate argument is a separate
conditional calculation for review.

| Local input | Locator | SHA-256 prefix |
|---|---|---|
| [L24](L24.md) | (L24.1) and cell sum assumed | B2EFD5DCE86C |
| [Frame](../tex/frame.tex) | Lemma 1, frame product | B24472725A08 |
| [Source](../tex/source.tex) | Section 1.2, Lemma 2 | 002E316EA05A |
| [Translations](../tex/translations.tex) | Lemma 1 | 1738BD775796 |
| [Current](../tex/current.tex) | Lemma 1, Section 3 | 726E074326D3 |
| [Reconstruction](../tex/reconstruction.tex) | Lemma 1, eq:rec-increment | A3C6ECB7473C |
| [Chords](../tex/chords.tex) | Section 3, Lemma 2 and proof | B8FFB05CA7B9 |
| [Propagation](../tex/propagation.tex) | Sections 3–4 | 38C7D1A39BB5 |
| [Cauchy](../tex/error.tex) | Sections 1–3, eq:err-leak, eq:err-signed, eq:err-cost | 8433DCA10741 |
| [Observation](../tex/dispersion.tex) | Lemmas 1–2, Section 3 | DB6E57711D97 |
| [Earlier recovery](L6-01-recovery.md) | (C2)–(C7) | A82A1237A6F9 |
| [Earlier transfer](L6-02-transfer.md) | (C2)–(C12) | 875EDD822692 |
| [Earlier result](L6-04-result.md) | (1)–(19) | 314073B00788 |
| [D3 question](M0.D-22-grid.md) | (1)–(5) | E0A3E91E59F0 |
| [Shared arithmetic](../../tools/scales.py) | $s=8/3$, $\sigma=1/2$ | 3C2D7010F297 |
