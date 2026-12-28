# L36 · Independent audit of the smooth mass estimate

26 December 2026 · [Card](L36.md) · [Calculation](L36-01-mass.md)

**Finding.** The specified L13–25 texts support (L36.1) on
their common class of exact graphs with $q=dF\in C(J,H^\infty)$.
The estimates before closure are strong enough for L26, L28,
L31 and the short smooth paths of L32. The observation supremum
in L36-01 lines 498–503 must range over the input form as well
as the interval. L24 supplies this quantifier. Section 3 below
spells out the repair to a reading with fixed input.
I derived the bounds and checked the later hypotheses from the
fixed modules before reading L36-01. No earlier verdict enters.

## 1. A trace and its envelope

Fix $|p|\le A_1$, $Q_p\ge q_1>0$, the L13 cutoff and the L18
profiles. Work on the original graph slices in $y=C_p X=(t,x)$
of L13 lines 51–84. Here $P=p+C_p^Tq$, $Q(P)=1+m^{-1}(P,P)$,
$\ell=C_p^{-T}p$, $\mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v$,
$H_v=\mathbf g_v^{-1}$, $a_v=Q(p+C_p^Tv)^{-1/2}$ and
$\varrho_v=a_0/a_v$. The graph has $T=-nH_qdt$,
$\partial_t=nT+\beta_{\rm sh}$, $\Theta=a_q\partial q$ upward and
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$.
Use positive component norms in $dt,dx$. The chart preserves
the time orientation. On a physical slice $\xi_z=D_p^T\xi_x$,
$dx=(\det D_p)\,dz$ and $dt=n_p\,d\tau$. At fixed time the
translation is an isometry. The bounded matrices $D_p^{\pm1}$
leave only boundedly many overlaps of the two block families,
including the ball. For a derivative in physical time retain
$n_p\partial_t+D_p\beta_p\cdot\partial_x$. This also checks the
squared mass factor $n_p^{-1}$ on returning to physical time.

Let $0<|J|\le1$ be closed, $t_0$ either face, $r=1+\gamma$ in
$[5/3,7/4]$, $\delta=r-3/2$, $\Delta=r-5/3$ and
$\vartheta=2r-3=1/3+2\Delta$. Write $\mu_l=2^l$ and use L25
lines 67–101 at $\sigma=1/2$, including the separate time
suprema in $b_l,H_\gamma,W_\gamma$ and the time component of
$\partial q_l$. Set $E=\sup_J\|q\|_{H^r}$, $e=\|q(t_0)\|_{H^r}$,
$a_l^0=\mu_l^r\|P_lq(t_0)\|_2$ and
$Z=\|(\sqrt{1+l}\mu_l^{-\Delta}a_l^0)_l\|_{\ell^6}$.
Take $E\le\varepsilon_0$, $\mathcal I(J)=\int_J B^2\,dt\le1$
temporarily. All bounds below are uniform in this range, the
planes, indices, interval positions, lengths and higher norms.
The finite list of exponents and auxiliary cutoffs is fixed below.

On a slice $\sum_l(d_l+\|\partial_xq_l\|_3)\lesssim E$ by
Bernstein and $\sum_l\mu_l^{-2\delta}\lesssim1$, where
$d_l=\|q_l\|_\infty$. Thus $Q(P)\ge3Q_p/4$ for small
$\varepsilon_0$, also at $s_k=\mathsf S_kq$. Closedness and
the trace give L13 lines 128–138. In
$\partial_t s_k=\mathsf S_k(A^i(q)\partial_iq)$, an input $l>k$
costs $CMd_l$, $M=\mu_k$, by moving the spatial derivative
to the kernel or using its $L^{3/2}$ norm against
$\|\partial_x A^i\|_3$. For the second derivative the residual
after the divergence is
$$
 dA^i[\partial_tq]\partial_iq-dA^i[\partial_i q]\partial_tq .
$$
Replace both time rows on the exact slope. In the high return
$n\le l$, $l>k$ the two derivatives cost at most
$$
 CM^{3/2}\mu_l^{-\delta}(\mu_l^r\|q_l\|_2)
     2^{-(l-n)/2}\sqrt{\mu_n}d_n
$$
after the $L^2$ kernel, summing to $CM^{3/2-\delta}EB$.
L14 lines 229–278 handle the lower inputs and divergence.
This allows $M=1$. At a time tilt the replacement by the
solved equation at the cutoff itself fails, as tested in §5.

Write $\mathsf e$ for the limiting frame. With
$\Lambda_k=\sum_l\min(M,\mu_l)d_l$, L13 Lemma 1 gives the
full connection increment $O(d_k\Lambda_k)$ using the
projection recurrence and metric normalization. The kernel of
$\Lambda_k/\sqrt M$ on $\sqrt{\mu_l}d_l$ is $2^{-|l-k|/2}$.
Thus $\|\mathbf D\mathsf e\|_\infty\lesssim B^2$, including
antisymmetric entries, and the connection tail costs
$CB B_{>k}$. For $w_{ab}=\Theta(e_a,e_b)$ keep both differentiated
slots in L14 lines 124–169. The algebraic approximant of
$\Theta_{0\beta}$ uses $a_{s_k}(A^i(s_k)\partial_i s_k)_\beta$.
The connection uses the true $\partial_t s_k$. Differentiating
its recurrence costs $C(\Lambda_k^2+d_kM^{3/2}B)\lesssim MB^2$
beyond the transported derivative. In the final difference the
undifferentiated block beside two time derivatives is available
in $L^2$ by L14 lines 438–450. The source increments in L14
Lemma 2 and the field increments in L15 Lemma 1 give, for each
fixed displacement $|\zeta|\lesssim\mu_j^{-1}$ on the overlap,
$$
 \|\delta_\zeta w\|_{L^\infty_K L^2_x}\lesssim D_j(K),\qquad
 \|\delta_\zeta(\omega\mathcal S)\|_{L^1_K L^2_x}
   \lesssim \mathcal I(K)D_j(K),\qquad \omega=1,\varrho_q .
$$
Here $D_j(K)=\sum_l\min(1,\mu_l/\mu_j)b_l(K)$.
Time integration precedes any supremum in $\zeta$.

For a real one-form $G$ use $S=G\otimes G-\mathbf g H_q(G,G)/2$,
$\mathfrak j^\alpha=-S^\alpha{}_\beta e_0^\beta$. Direct
differentiation gives
$$
 \mathbf D_\alpha\mathfrak j^\alpha
 =-G(e_0)\mathbf D^\alpha G_\alpha-G^\alpha e_0^\beta(dG)_{\alpha\beta}
   -S^\alpha{}_\beta\mathbf D_\alpha e_0^\beta .
$$
The upper face carries $+2S(T,e_0)d\mu_g=2\varrho_q\mathfrak j^0dx$.
Writing $z_a=G(e_a)$ gives
$2\mathfrak j=|z|^2e_0-2z_0 z_i e_i$. The normalized speed is at
most two including the shift. L16 lines 228–285 justify exhaustion
and the coefficient one on the starting frame norm, summing real
stresses also for complex inputs.

In L18 the chord is projected at the first point onto the
$s_j$ tangent frame. Its simultaneous frame derivative costs
$C(B(t)^2+B(t')^2+\mu_j\mathcal I([t,t']_*))$ at displacement
$O(\mu_j^{-1})$. The moving normal pairs with the height remainder
and the fixed projection kills the initial normal. The signed
Jacobian correction in lines 451–475 is quadratic. Normalize to
zero mean in graph volume on each closed half. The input adjoint
contributes $+\operatorname{div}_{\mathbf g} e_c$ in the commutator.
Use the displacement estimates with $\omega=1$ and reassemble the
trace and curl as in L18 lines 532–610. With
$\delta_p=(|p|+E)E$, this gives L36-01 (2), separately up to
each midpoint trace.

At $\mu_j|K|\le1$ use the projected flat residual in L19
lines 221–271, also for $j=0$. Its high return moves one spatial
derivative outside $C\partial_\alpha q_l$ and bounds both remaining
products in $L^{6/5}$, also when $\alpha=0$. Otherwise the two
flat tests in L19 lines 316–379 have equal norms on the full
spectrum $\pm|\xi|,0,0$, by conjugacy on each eigenspace.
Compare the norms at the midpoint before inverting on the annulus.
L17 lines 226–271 give the weighted maps and keep
$\omega_0\|P_0q(t_0)\|_2$. After the weight ratios the separated
commutator decays at rates at least $1/2$ for low inputs and
$1+\gamma$ for high inputs.

Use weights $1$ and $2^{-|l-j|/8}$ in L19 Lemma 3. The margins
$\kappa=\min(1-\gamma-\nu_+,\gamma-\nu_-)$ of L19 lines 111–120
are at least $1/8$, so the common partition for a given weight
has boundedly many pieces at mass $\kappa/(4C_0)$, with
$\delta_p\le\kappa/(4C_0)$. Sum piece suprema before taking
the sequence norm. On any closed $K\subseteq J$ with $h=|K|>0$,
$$
 \begin{aligned}
 E+H_\gamma(J)+W_\gamma(J)&\lesssim e,\\
 c_j(K)^2=(\mu_j^\gamma D_j(K))^2
 &\lesssim C_j^2=\sum_l 2^{-|j-l|/4}(a_l^0)^2,\qquad
 \|C\|_{\ell^2}\lesssim e .
 \end{aligned}                                                    \tag{A}
$$
For the second line divide the row of $c_j$ on $\mu_l^\gamma b_l$
by the centered weight. The two exponents become
$1-\gamma-1/8,\gamma-1/8>0$ uniformly. Use Cauchy–Schwarz with
$b_l(K)\le b_l(J)$. This proves L36-01 (3) without any $Z$ input.

## 2. Optical interval and operator bounds

For $\lambda=\mu_j\ge2$, $1\le M=\mu_k\le\lambda$ dyadic, cut
$K$ by increments $c_*$ of $U+\mathcal V+\mathcal I$, with
$$
 U=M^2 d/\lambda,\qquad
 \mathcal V=(\lambda/M)\mathcal J,\qquad
 \mathcal J=\int_I\Lambda_k^2/M\,dt,\qquad d=|I|.
$$
The final piece can be shorter. On every piece $I$,
$D^2=Md\mathcal J=U\mathcal V\le c_*^2$,
$M P_M=M(1+Md)\le2\lambda$. The angular scale
$\min(1,(\lambda d)^{-1/2})$ gives radius
$\max(\lambda^{-1},\sqrt{d/\lambda})\lesssim M^{-1}$.
Take $A=\mathsf S_kF$, $v=dA$, $H_*=F-A$ and use the same interior
anchor $d\Lambda_k(t_*)^2\le2M\mathcal J$ on every restriction.
Write $K_*=\Lambda_k(t_*)+M\mathcal J$, $R=\Lambda_k+K_*$.
The L20 bounds give $dK_*^2+\int_I R^2\,dt\lesssim M\mathcal J$,
$\int_I R\,dt\lesssim D$ and $R/M\lesssim E M^{-\delta}$.
In particular the third time derivative costs
$CM(\Lambda_k+E^6)$ by L20 lines 163–202. In its high pair
split at $L=M(|\ell_0|e_{>k}M^{-\delta})^{-1/(1-\gamma)}$
with $e_{>k}^2=\sum_{l>k}\mu_l^{2r}\|q_l\|_2^2$,
the top cost $|\ell_0|M^3 e_{>k}^2L^{-2\gamma}$ has powers
$2/(1-\gamma)\ge6$ on $e_{>k}$ and
$(3-4\gamma)/(1-\gamma)\le1$ on $M$. Omit the split if the
tilt or tail vanishes.

Use $u(t_*)=x\cdot\omega$ on $\mathbf g_v$,
$V=L'_v=H_vdu$, $b_v^{-1}=-T_vu$, $b_vV=T_v+N_v$ and
$V/V^0=n_v(T_v+N_v)$. L20 lines 357–449 keep
$\mathbf{Ric}_v(V,V)$, including the coarse mean curvature.
The full Hessian $S=(\mathbf D^v)^2u$ costs $CK_*$ and
$\|\partial_{x_*}X-I_3\|\le\exp(C\int_I R)-1<1/4$ gives the
global inverse. With $c_v=(\ell+v)(V)$ set $\widetilde u=u+H_*c_v$.
Only $du+c_v\,dH_*$ is the exact tangent projection of the
coarse ambient null covector. Its signed square is
$-a_q^2(VH_*)^2$. The cross term with $H_*dc_v$ uses
$dc_v(V)=a_v^2\partial^2 A(V,V)$, avoiding a loss of $K_*$.
The wave row discards $c_v H_q^{\alpha\beta}\partial_{\alpha\beta}F$
on the exact graph. These verify L36-01 lines 355–374.
Both errors vanish on the affine graph. For parallel profiles
on a horizontal plane the null covector $(-1,\omega)$ has
$c_v=S=VH_*=0$ in that direction. This last test is local.

For $\epsilon=\pm1$, $\rho=|\xi|$, use
$\Phi_\epsilon=\epsilon\rho\widetilde u(t,x,\epsilon\xi/\rho)$
with $d\xi=\rho^2d\rho\,d\omega$, including the correction at
$t_*$. I checked the following three operator inputs.

* L21 lines 280–422 use the frequency divergence
  $\partial_s(E_s\det A_s)=\operatorname{div}_\xi(E_s\operatorname{adj}(A_s)p_c)$
  with $E_s=e^{i(x-y)\cdot\Xi_s}$
  for $A_s=\partial_\xi\Xi_s$, $\Xi_s=\xi+s p_c$. Affinity in
  the chord average of $\partial_x H_*$ reduces its cost to
  $\int(M+|\zeta|)|\widehat H_*(\zeta)|\,d\zeta\lesssim E M^{-\delta}$.
  The squared cube norm satisfies $H\le1+C(D+EM^{-\delta})H$
  after preliminary finiteness by Hilbert–Schmidt. Four integrations
  by parts and five box derivatives give summable separation
  $(1+|i-l|)^{-4}$ in three dimensions. The mode weights
  $\langle a\rangle^{-5}$ sum in four dimensions per end.
  This gives the full $L^2$ comparison for smooth profiles through
  ten derivatives and the column bound through nine. It permits
  arbitrary $\lambda/M$ and returns to the ball.
* For a smooth radial plateau through $a\le|\xi|/\lambda\le b'$,
  use L22 lines 109–172, 228–248. The columns of
  $(\lambda\psi,i\partial_t\psi,\partial_x\psi)$ have leading
  rows $(1,\epsilon\rho/\lambda,i\xi/\lambda)$. Pairing equal
  signs and summing cancels the odd entries. Compress the first
  two rows to the sharp spatial band only after this comparison.
  On that band the Gram matrix is $2D_0^2+R_s$ with
  $D_0=\operatorname{diag}(1,|D_x|/\lambda)$,
  $\|R_s\|\le\eta_*=C_{\rm band}(E+D)\le a^2$, $0<a<1/4$.
  The lift of $d_s=(\lambda w_0,iw_1)$ costs $a^{-1}\|d_s\|_2$.
  The complement of all five rows costs
  $\eta_*\|D_0^{-2}d_s\|_2$ by multiplication of the Gram
  equation by $D_0^{-2}$. For the forcing use only the integrated
  estimate of L22 lines 409–441. Apply the column bound to coarse
  factors before multiplication by rough coefficients. The costs
  $\lambda\Lambda_k^2/M^2$ and
  $K_*+\Lambda_k R/M+E^6\Lambda_k/M$ integrate to
  $O(\mathcal V+D)$, including the normalization $\lambda^{-1}$.
* In L23 lines 164–236 the shifted pole uses the transported
  label. Near the cone the additional strip area costs
  $C(E M^{-\delta})^2\mathcal J/(M S_0)$,
  $S_0=|t-s|+|x-y|>0$. For widths $\nu\ge\lambda^{-1}$ this is
  $O(\nu/S_0)$ on these pieces. After row differentiation two
  radial integrations give the sum
  $\lambda^3\sum_{l\ge0}2^{-2l}\min(1,2^l/(\lambda S_0))$.
  Sum the angular squares inside this kernel. L23 lines 318–381
  on the whole sphere yield L36-01 (5), with a single logarithm
  in the **squared** time-two observation. No pointwise phase
  estimate has been used to infer a column bound.

## 3. Recovery of the projected fields

Use smooth output $\Pi=\pi(D_x/\lambda)$ on $1/2\le|\xi|/\lambda\le2$.
Write $\mathcal L G=(\mathbf D^\alpha G_\alpha,dG)$ and
$\mathcal E_P(G)=\sup_P\|G\|_2+\|\mathcal L G\|_{L^1_P L^2_x}$.
For $a\lambda|P|\ge1$ the chord scale is $\varpi=\lambda^{-1}$
even if $M\ll\lambda$. Freeze the frame and slope at resolution
$j$ and a minimizing time in each enlarged cell $W_b$.
The conserved relative density in L24 lines 169–185 has leading
time component $|q-v|^2/(2Q_p)$, so local root mean square
errors cost $\omega_{jb}=\varpi\min_{W_b}\Lambda_j$ on the slope
and $C(|p|+E)\omega_{jb}$ on the frame. Their squared scale factors
sum in $b$ to at most $C\mathcal I(P)$ by overlap.
The conservative row in L24 lines 299–340 evolves the projected
time density, avoiding $\partial_t$ on the coefficient error.
Invert the frozen average on the enlarged annulus. At zero slope
the stationary eigenvalues have time multiplier one, and the
spatial factor is at least $|\xi/\lambda|^2\cos(3/4)$ there.
Inversion persists at small slope.

Let $G_*=\mathsf e^{-T}\mathcal T(\mathsf e^T G)$ on each half
$P^\iota$. The commutator in L18 lines 495–530 gives
$$
 \|\mathcal L G_*\|_{L^1_{P^\iota}L^2_x}
 \lesssim\|\mathcal LG\|_{L^1_P L^2_x}+\mathcal I(P)\sup_P\|G\|_2
$$
by integrating each fixed shift in time, now with absolute input
norms as in L24 lines 415–437. The spatial complement at the launch costs
$C(a^2+(b')^{-2}+\delta_p)\sup_P\|G\|_2$. Choose a slice there
with spatial curl norm at most $4\|\mathcal LG_*\|_{L^1 L^2}/|P|$.
Orthogonal projection onto the spatial gradient loses at most
$4\|\mathcal L G_*\|_{L^1 L^2}/(a\lambda|P|)$ by
$|\xi|^2|z^\perp|^2=\sum_{i<k}|\xi_i z_k-\xi_k z_i|^2$.
Absorb this into a band-independent source coefficient.
Use the full lift and the current from this slice in both
directions on the half. This gives L36-01 lines 487–495.

**Quantifier check at lines 498–503.** For fixed graph,
$I,\lambda,\Pi,p_t$ let $\mathfrak S$ be the supremum of
$$
 \frac{\|\Pi G\|_{\mathcal O(K')}}
 {W(|K'|)\mathcal E_{K'}(G)}
$$
over **all** positive length closed $K'\subseteq I$ and **all**
locally $C^1$ one-forms up to both faces with finite positive
denominator. Here $\mathcal O$ is the observation norm of L24
lines 91–105 for Lebesgue measure, $W$ the corresponding row of
L36-01 (5). Bernstein gives finiteness for fixed $\lambda$
also as $|K'|\downarrow0$. A supremum for fixed $G$ alone would
first fail when tested on $G_*-d\psi$ at line 502. L24 lines
387–393 already take the larger supremum. It includes the residual
by L22 and the current. Dividing $K'$ into $n_*$ equal integrals
of $\|\mathcal LG\|_2$, the source contribution in the squared
sum over halves gains $2/n_*$. The leakage term costs
$2n_*\beta_*^2$ there. Choose $n_*$ large, then $a$ small and
$b'$ large, then $\varepsilon_0,c_*$ small. This absorbs the
coefficient in L24 lines 532–550 independently of $\lambda$.
The shorter pieces use Bernstein. A stationary divergence-free
annular spatial form $\lambda^{3/2}g(\lambda x)$ with nonzero
projection on a flat unit slab would cost $\lambda^{3/2}$ in
$L^2_tL^\infty_x$ against $\lambda\sqrt{\log(1+\lambda)}$ if
the spatial curls were discarded. The actual curls cost order
$\lambda$ in $L^1_tL^2_x$.

For a scalar column freeze $w^0=\mathsf S_{j-4}w(t)$ in time
or zero for $j<4$. For $|s-t|\le\varpi$, L15 gives
$\|w(s)-w^0\|_2+\varpi\|\partial_xw^0\|_2\lesssim D_j(K')$.
Subtract before divergence as in L24 lines 659–715. Use
$\omega=\varrho_q$ before differencing on the projected source.
Only the coefficient variation survives on $\partial_l w^0$.
On exterior products the two low factors reach at most
$\lambda/4$. The coefficient tail costs
$C(|p|+E)\varpi D_j(K')$ in $L^2$ by L17 lines 191–206
and two derivatives. Pair it with
$\|w^0\|_\infty\lesssim\omega_{jb}/\varpi$ from the spatial
integration by parts of L24 lines 739–752. This proves the
required cell error even for $p_t>3$. Invert the projected
spatial gradient for $\lambda\Pi q$. On the ball the direct
cost is $C|K'|^{1/p_t}D_0(K')$. The full column energy alone
would lose localization at separated frequencies.

## 4. The count and the two thresholds

Write $X=\mathcal I(K)$ and $X_j=\mu_j\|P_jq\|_{L^2_KL^\infty_x}^2$.
The number of pieces is bounded by
$1+c_*^{-1}(X+M^2 h/\lambda+\lambda\mathcal J_k(K)/M)$
regardless of the number of concentrated bursts.
At $k=\lfloor2j/3\rfloor$ this is
$O(1+\lambda^{1/3}(h+\mathcal J_k(K)))$. For the optimized count use
$\sum_k\mathcal J_k(K)\lesssim X$ by the convolution in §1.
At positive $X$ the ratio $F_{jk}=2^{3k-2j}h/\mathcal J_k(K)$
increases by a factor in $[4,16]$ with $k$. At $F_{j0}>1$
both costs are at most $h/\lambda$ for $k=0$, while at $F_{jj}\le1$
they are at most $\mathcal J_j(K)$ for $k=j$. Otherwise the last
$k$ with $F_{jk}\le1$ has $1/16<F_{jk}\le1$. Each such $k$ serves
at most two $j$ by the strict lower edge and the factor four
between successive $j$. Thus
$$
 N_j\lesssim1+\lambda^{1/3}R_j,\qquad
 \|R\|_{\ell^{3/2}}\lesssim h^{1/3}X^{2/3},
$$
using $R_j=h^{1/3}\mathcal J_k(K)^{2/3}$ at crossings and zero
otherwise, with $k=0$ for $X=0$. Square and add observations of
the original slope after dividing the projected last row by
$\lambda$. Concavity and $D_j(I)\le D_j(K)$ give
$$
 X_j\lesssim\lambda^{-\vartheta}c_j(K)^2
 N_j\log(1+\lambda h/N_j),\qquad X_0\lesssim h b_0(K)^2 .          \tag{B}
$$
The first inequality works for either count. All budgets use
the full mass, even when summing only finitely many outputs.

The constant count contributes $O(h^\vartheta e^2)$ by (A) and
boundedness of $g_\vartheta(y)=y^{-\vartheta}\log(1+y)$.
For $\Delta>0$ use
$\lambda^{-2\Delta}\log(1+\lambda h)\lesssim\Delta^{-1}h^{2\Delta}$.
Hölder with exponents $3/2,3$
and $\|C\|_{\ell^6}\le\|C\|_{\ell^2}$ bound the excess by
$C\Delta^{-1}h^{1/3+2\Delta}X^{2/3}e^2$. At equality use
$\log(1+\lambda h)\lesssim1+j$ and
$z_j=\sqrt{1+j}\,\mu_j^{-\Delta} C_j$. Multiplying (A)'s squared
kernel by the weight ratio leaves
$(1+|j-l|)2^{-|j-l|/12}$ since $2\Delta\le1/6$.
Thus $\|z\|_{\ell^6}\lesssim Z$ by Young on $\ell^3$,
and the excess at equality costs $Ch^{1/3}X^{2/3}Z^2$.
Absorbing $X/2$ yields
$$
 X\lesssim h^\vartheta e^2+
 \begin{cases}
 \Delta^{-3}h^{1+6\Delta}e^6,&\Delta>0,\\
 hZ^6,&\Delta=0 .
 \end{cases}                                                     \tag{C}
$$
For $e\le c\sqrt\Delta$ or $e+Z\le c$ respectively the remainder
is at most $Cc^6$. For sufficiently small fixed $c$, (A),(C)
give $E\le\varepsilon_0/2$ and $\mathcal I(J)\le1/2$ on each
existing segment from $t_0$ within the temporary bounds. Starting
at $(e,0)$ the moving quantities are continuous by the smooth
Sobolev tails, so neither threshold can be reached from either
face. The strict remainder divided by the positive quadratic
factor is $\Delta^{-3}h^{2/3+4\Delta}e^4$. This is uniformly bounded
for $e\le c\Delta^{3/4}$. Zero data give zero by (A).
This proves (L36.1).

## 5. Concentration and the scope of failure

**Tilt and low output.** In a family containing
$p=(\alpha,\alpha,0,0)$, $\alpha>0$, one has
$Q_p=1$, $\ell_0=\alpha/\sqrt{1+\alpha^2}$. Take $F_0=0$ and
$F_1=A\psi(\mu x)$ with $\mu=2^j$ large,
$A=\eta_j\mu^{3/2-r}$, $\eta_j$ small. Choose a real Schwartz
$\psi$ with even nonnegative Fourier bump near opposite unit
vectors so $P_j(\psi(\mu\,\cdot))(0)$ is bounded below. The
symbol equals one at unit radius. L13 lines 398–433 realize
these global compatible traces on $|t|\le c_1/\mu$ by a convergent
series. Indeed the degree $n$ support has radius $O(\mu n)$ and
the majorant there is $C\eta_j 2^{-n/2}/n^2$ in $H^r$.
The solved mixed rows preserve $q=dF$, the first row gives the
equation, and the uniform $O(\eta_j)$ slope ensures the margin.

Although $P_0q(0)=0$, with $K_0$ the convolution kernel of $P_0$
the actual low row at the face is
$$
 (P_0\partial_t^2q_{\rm t})(0,x)
 =4\ell_0 A^2\mu^{-1}K_0(x)\int_{\mathbb R^3}|\partial_x\psi|^2\,dx
       +O(A^2\mu^{-2}+A^3\mu^{-1}) .
$$
In L14 lines 198–227 the spatial slope vanishes, leaving
$4\ell_0|\partial_x F_1|^2$ to quadratic order in the residual.
Rescale in the kernel and use its bounded first derivative.
The linear divergence projects to zero. The rest of that
divergence costs
$C\|\partial_x K_0\|_\infty\|F_1\partial_x F_1\|_1=O(A^2\mu^{-2})$.
Choose any $x$ with $K_0(x)\ne0$.
This tests the retained time row without assuming a sign of $\chi$.

The same series gives $\|q\|_{H^2}\lesssim\eta_j\mu^{2-r}$
and $\|\partial_t q\|_{H^r}\lesssim\mu\eta_j$ by the solved
rows and the $H^r$ algebra. Thus on $h=c_2/\mu$ with $c_2$
small the projected velocity retains half its initial value at
the origin by Bernstein. Since $B^2\lesssim\|q\|_{H^2}^2$,
$$
 h^\vartheta\eta_j^2\lesssim X_j\le X
 \lesssim h^\vartheta\eta_j^2 .
$$
At equality $\eta_j=\eta/\sqrt{1+j}$ keeps $Z\lesssim\eta$ and
gives the interval power with its single inverse logarithm.

**Shrinking gap.** In L36-01 lines 667–684 put $a=3/2$,
$\delta_*=L^{-1}a^{-L}$ for integer $L\to\infty$,
$S_i=\delta_*64^{i-L}$, $n_1=0$,
$n_{i+1}=\lceil a n_i+\tfrac12\log_2(1/S_i)\rceil$.
For $i\ge2$, $1+n_i\simeq La^{i-2}$, hence
$R=1+n_L\simeq La^L\simeq\delta_*^{-1}$.
At $\Delta=1/R$ assign $X_{n_i}(I)=|I|S_i$,
$(a_{n_i}^0)^2=(\mu_{n_i}^\gamma b_{n_i})^2=S_i^{1/3}/(1+n_i)$,
zero elsewhere. For $\lambda=2^{n_i}$, $i>1$, with
$P=2^{n_{i-1}}$, the two cases $M\ge P$ and $M<P$ give
$d\lesssim\lambda/P^2$ and $d\lesssim P/(\lambda S_{i-1})$,
respectively. Both bounds are $O(\lambda^{-1/3} S_{i-1}^{-2/3})$.
At that upper length the logarithm is at least $c'(1+n_i)$.
Monotonicity of $d/\log(1+\lambda d)$, the ratio $64$ and
$2^{2n_i\Delta}\le4$ give (B) piecewise. The trace square sum
is comparable to $\delta_*^{1/3}/R\simeq\Delta^{4/3}$ by summing
backward with ratio $a/4$ apart from the negligible first term.
The unit mass sum is comparable to $\Delta$. Thus the larger
threshold can hold with $X/\sum_l(a_l^0)^2$ unbounded in this
positive model. It prescribes no exact evolution. At unweighted
equality the first unresolved bound remains
$\sum_j X_j\lesssim h^{1/3} e^2$ without $Z$ or additional
structure.

## 6. Downstream uses

**L26–28.** Put $Y(a)=L^{1/a}_K L^{1/(1/2-a)}_x$,
$0<a<1/2$. Summing ordinary $1/a$ powers above two costs
$\sum_I\min(1,\lambda |I|)\le\min(N_j,\lambda h)$.
The optimized count gives
$$
 \|\Pi V\|_{Y(a)}
 \lesssim h^{a/3}\min(1,(\lambda h)^{2a/3})
              \lambda^{7a/3} L_K(V) ,
$$
where $L_K(V)=D_j(K)$ on L25's fields, and
$L_K(G)=\mathcal E_K(G)$ on arbitrary one-forms. This is
L36-01 (8) under just the temporary bounds.
Fix $28a\in\{7,8,9,11,12,13\}$, $a=1/3$ and separately $p_t=2$
when taking thresholds. L26 Lemma 3 itself only uses the current,
the slice product bound and integrated mass. L26 lines 420–451,
561–623 use the projected inequalities for the mixed estimates.
L27 applies (C) to exact smooth branches after its local limit.
Thus the larger strict threshold already suffices for the common
interval and all integer orders.

For L28 apply the unrestricted estimate to $dZ'$ and invert
the annular spatial gradient at cost $\mu_j^{-1}$. On the ball
use $Z'\in L^6$ and spatial convolution. Assign time reciprocals
$(8,8,12)/28$ to the graph, graph and scalar slots, then move
$1/28$ from the largest frequency to the smallest. The scalar
reciprocal stays above $1/3$. Extract $h^\Delta$ from each
graph minimum, since $2a/3\ge\Delta$. Spatial reciprocals sum
to $1/2$ and the remaining kernel at indices $i,l,j$ is
$$
 h^\vartheta c_i c_l\,2^{-(\max(i,l,j)-\min(i,l,j))/12}.
$$
Summing $j$ costs $O((1+|i-l|)2^{-|i-l|/12})$ on the other
two inputs. Thus the source multiplier is
$C h^\vartheta H_\gamma(K)^2\lesssim E^2$ by (A) applied on
$K$ itself with either face. This uses no weighted trace.
Finiteness before absorption is established in L28 lines 355–388.
L36-02 §§1,3 use exactly these hypotheses. Its exponent list
without $1/3$ suffices for its route through L26 Lemmas 1–3.

**L31 and L35.** Preserve both pieces of the count. For any
set of outputs $U'$ the calculation leading to (C) gives
$$
 h^{-\vartheta}\sum_{j\in U'}X_j\lesssim
 \sum_{j\in U'}g_\vartheta(\mu_j h) C_j^2+
 h^{(1-\vartheta)/3}(h^{-\vartheta}X)^{2/3}
                   \|z\|_{\ell^6(U')}^2 .                          \tag{D}
$$
The last $X$ is the full mass. The ball uses $\log(1+h)\simeq h$.
This verifies L36-01 (9). At equality set $n_h=\log_2(1/h)$.
Then $(1+n_h)g_{1/3}(\mu_j h)/(1+j)$ is bounded by
$C(1+|j-n_h|)^2 2^{-|j-n_h|/3}$, summable uniformly in $h$.
Also $(1+n_h)h^{2/9}(h^{-1/3}X)^{2/3}\lesssim1$ by (C).
Therefore
$$
 \sum_{j\in U'}X_j
 \lesssim \frac{h^{1/3}}{1+n_h}\|z\|_{\ell^6(U')}^2 .
$$
Using only (C) would leave the first term multiplied by $1+n_h$.
For fixed positive gap $\|z\|_{\ell^6}\lesssim\Delta^{-1/2}e$.
For convergent data the tails in (D) vanish uniformly by
splitting the input to the summable kernels at half the output
tail index. At equality this uses convergence in $Z$.
The diagonal of $c_j(J)$ also controls the propagated weighted
slope. Contractive common smoothing of the trace preserves the
threshold. On each fixed interval finite sums pass by block
convergence, then exhaustion. Uniform tails plus the $O(h)$
Bernstein estimate on finitely many output differences against
their squared $C_tL^2_x$ norm give continuity after normalization.
Intervals crossing the initial face split additively, with each
time factor increasing. These are the mass inputs to completion,
which uses the separate comparison estimate for block convergence.

If higher control is available at slope order $5/3<b<2$, one
can use $C'_j=\mu_j^{b-1}D_j([-1,1])$ with the full interval
only in this sequence. In (B),
$\lambda^{-\vartheta}c_j(K)^2\le\lambda^{3-2b}(C'_j)^2$.
The count is $O(1+(\lambda h)^{1/3})$. Since $1/3<2b-3<1$,
$y^{3-2b}(1+y^{1/3})\log(1+y)$ is bounded for fixed $b$.
This gives uniform normalized tails when the higher slope
and derivative blocks have uniform square tails at orders
$b,b-1$, using decay rates $2-b,b-1$ in $C'$. At $b\ge2$
the $h$ bound follows by Bernstein at order two. This argument
in L31 lines 506–539 and L35 lines 403–439 keeps the original
lower threshold fixed.

**L32.** For a cutoff index $j$, $h\le(1+j)^{-1}$, use (A)
at equality for smooth launches under the two temporary bounds.
Apply $\omega_{jl}$ of L32 lines 465–475 afterwards. Its ratio
on $l,n$ costs at most $\sqrt{1+|l-n|}\,2^{|l-n|/32}$, absorbed
by the squared kernel in (A). The fixed count in (B) gives
$$
 X_l\lesssim c_l^2(1+l)
 (2^{-l/3}+h+\mathcal J_{\lfloor2l/3\rfloor}(K)),\qquad
 \mathcal J_k(K)\lesssim\sum_n2^{-|n-k|/2}X_n .
$$
For $2/3<a<1$ and $1<b<3a/2$, let
$Y=\max_{l\le aj}(1+l)X_l$. At $l\le bj$ the convolution costs
$C(Y/(1+l)+2^{-(a-2b/3)j/2}X)$.
Thus $Y\lesssim R_j(v)^2(1+Y)$ with the short trace norm
$R_j(v)$ in L32. At $l>bj$, $\sum(1+l)2^{-(l-j)/16}$ is
uniformly bounded. Both temporary quantities strictly improve for
small $R_j(v)$. This confirms the short-launch interface of
L36-02 §5 without invoking (C) on the unweighted competitor.
The comparison and the full physical theorem have separate audits.

## Sources checked

The locators are source lines at the indicated SHA-256 prefixes.
L36-02 is used only to compare the interfaces.

| Source | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L36.md) | (L36.1) | C6002FF74329 |
| [Notation](../notes/notation.md) | Chart, frames and spatial blocks | F19C3033D2F3 |
| [L36-01](L36-01-mass.md) | 5–30, 61–299, 301–541, 543–684 | 9B240F6BB957 |
| [L36-02](L36-02-flow.md) | §§1,3, 460–493, 524–551 | DC1C12A0563F |
| [L13](../tex/frame.tex) | 51–138, 174–209, 301–389, 398–433 | B24472725A08 |
| [L14](../tex/source.tex) | 124–278, 341–350, 373–457 | 002E316EA05A |
| [L15](../tex/translations.tex) | 88–151, 231–265 | 1738BD775796 |
| [L16](../tex/current.tex) | 104–169, 171–286, 299–309 | 726E074326D3 |
| [L17](../tex/reconstruction.tex) | 100–167, 191–271 | A3C6ECB7473C |
| [L18](../tex/chords.tex) | 131–267, 361–611 | B8FFB05CA7B9 |
| [L19](../tex/propagation.tex) | 98–166, 184–271, 274–475, 542–551 | 38C7D1A39BB5 |
| [L20](../tex/rays.tex) | 83–203, 236–312, 357–497, 501–596 | 652A7846F055 |
| [L21](../tex/fixedtime.tex) | 64–153, 155–278, 280–518 | D1B68587F49D |
| [L22](../tex/error.tex) | 54–172, 175–248, 364–441 | 8433DCA10741 |
| [L23](../tex/dispersion.tex) | 98–237, 255–386 | DB6E57711D97 |
| [L24](../tex/transfer.tex) | 76–125, 129–377, 381–552, 567–765, 777–809 | CD946C94DD26 |
| [L25](../tex/counting.tex) | 67–120, 124–345, 382–477, 623–698 | 4B6C648D4DDB |
| [L26](../tex/higher.tex) | 364–451, 553–648, 764–789 | A0BFF4CCCF0C |
| [L27](../tex/construction.tex) | 418–464, 569–647 | CF0679C22C1B |
| [L28](../tex/jacobi.tex) | 66–113, 126–218, 314–392 | 6EC8BB96984C |
| [L31](../tex/completion.tex) | 73–128, 206–320, 475–580 | 7E3A111AEA50 |
| [L32](../tex/uniqueness.tex) | 455–598, 757–857 | 6963A4D21C4D |
| [L35](../tex/flow.tex) | 52–82, 315–439 | 7D2DE3FFE08C |
