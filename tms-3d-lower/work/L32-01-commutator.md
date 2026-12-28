# L32-01 · A spatial commutator on one graph slice

26 December 2026 · [Card](L32.md) · [Conventions](../notes/notation.md)

## 1. Statement assuming the solved equation

Use the slice-preserving chart $y=C_pX=(t,x)$ of L31 §1 with
$|p|\le A_1$, $Q_p\ge q_1>0$, $\ell=C_p^{-T}p$. Set
$$
 \begin{aligned}
 P_v&=p+C_p^T v,\qquad Q(P_v)=1+m^{-1}(P_v,P_v),\\
 \mathbf g_v&=m+\ell\otimes v+v\otimes\ell+v\otimes v,
 \qquad H_v=\mathbf g_v^{-1},\\
 \mathsf A^i(v)&=
 \begin{pmatrix}
 -2H_v^{0i}/H_v^{00}&-H_v^{il}/H_v^{00}\\
 \delta_k^i&0
 \end{pmatrix},
 \qquad \mathcal F(v)=\mathsf A^i(v)\partial_i v .
 \end{aligned}
$$
Here $m=\operatorname{diag}(-1,1,1,1)$. Keep the shift
$n^2 H_v^{0i}$, $n=(-H_v^{00})^{-1/2}$. On a nondegenerate
closed $J$ of length at most one assume
$$
 \begin{gathered}
 2/3\le\gamma\le3/4,\quad r=1+\gamma,\quad
 \alpha=\gamma-1/2,\quad \sigma=2\gamma-1/2,\quad
 \Delta=\gamma-2/3,\\
 w\in C^1(J,L^2)\cap C(J,H^{r'}),\quad 3/2<r'<r,\qquad
 \partial_t w=\mathcal F(w),\qquad
 E=\sup_{t\in J}\|w(t)\|_{H^r}\ \text{small}.
 \end{gathered}                                                   \tag{1}
$$
Use this representative if starting with an essential bound.
The derivation of (1) from the flux is separate. The estimate
uses positive component norms with $dx$ and no spacetime input.

Use the spatial blocks of the conventions with any fixed allowed
profile $\chi$. Write $\lambda=\mu_j=2^j$, $j\ge0$, $z_j=\mathsf S_jw$,
and at each time put
$$
 d_k=\mu_k^r\|P_k w\|_2,\qquad
 D_j=\sum_{k\ge0}2^{-|j-k|/8}d_k .
$$
The two terms in the residual obey
$$
 \begin{aligned}
 f_j &=\partial_t z_j-\mathcal F(z_j)=C_j+R_j,\\
 C_j&=[\mathsf S_j,\mathsf A^i(w)]\partial_i w,\qquad
 R_j=(\mathsf A^i(w)-\mathsf A^i(z_j))\partial_i z_j,\\
 \|C_j(t)\|_2+\|R_j(t)\|_2
 &\lesssim (|p|+E)\lambda^{-\sigma}D_j(t)^2 .
 \end{aligned}                                                    \tag{2}
$$
All three fields are continuous into $L^2$, including at both
faces. Indeed (1) gives continuity of the slopes in $L^\infty$
and their spatial derivatives in $L^2$. The Fourier operators
commute with $\partial_t$ and every derivative and act on all
four components. Each fixed $z_j$ belongs to $C^1(J,H^\infty)$.
The three spatial rows in (2) vanish identically since the lower
rows of $\mathsf A^i$ are constant.

Finite overlap and Plancherel give $\|d\|_{\ell^2}\lesssim E$.
At equality let $\mathcal Z=\sup_J Z(w(t))$, with
$Z(w(t))=\|(\sqrt{1+k}\,d_k)_k\|_{\ell^6}$. Then
$$
 \|f_j\|_{C(J,L^2)}
 \lesssim (|p|+E)\lambda^{-\sigma}
 \begin{cases}
 E^2 &\text{always},\\
 \min(E^2,\mathcal Z^2/(1+j)) &\Delta=0,\quad\mathcal Z<\infty .
 \end{cases}                                                     \tag{3}
$$
The same applies to the sum of the two separate norms. Indeed
$\|D\|_{\ell^2}\lesssim E$ and at equality
$\|(\sqrt{1+j}\,D_j)_j\|_{\ell^6}\lesssim Z(w(t))$, by
$\sqrt{(1+j)/(1+k)}\le\sqrt{1+|j-k|}$ and summability of both
kernels. These sums precede the time supremum. Constants are
uniform in $\gamma,j,J,p$ given the plane bounds and fixed profiles.
No mass, frequency sum of time suprema or time subdivision enters.

## 2. Mixed Hölder and the cutoff

By Fourier inversion $\|w\|_\infty+\|z_j\|_\infty\lesssim E$
since $\langle\xi\rangle^{-5/3}\in L^2(\mathbb R^3)$. Take $E$
small enough that on the entire resulting ball $Q(P_v)\ge3Q_p/4$,
$-H_v^{00}\ge1/2$ and
$$
 |d_v\mathsf A^i|\lesssim |p|+E,\qquad |d_v^2\mathsf A^i|\lesssim1 .
$$
These follow from $H_0=m^{-1}$ and $dH=-H(d\mathbf g)H$.
No sign, radiality or contractivity of $\chi$ is used.

For $\delta_y w(x)=w(x-y)-w(x)$, the kernel of $\mathsf S_j$
is $K_j(y)=\lambda^3K(\lambda y)$ with
$K(x)=(2\pi)^{-3}\int e^{ix\cdot\xi}\chi(\xi)\,d\xi$.
The direct $L^\infty,L^2$ estimate on
$$
 C_j=\int K_j(y)
  \big(\mathsf A^i(w(x-y))-\mathsf A^i(w(x))\big)
                 \partial_i w(x-y)\,dy                           \tag{4}
$$
only gives $O((|p|+E)E^2\lambda^{-\alpha})$ using the difference
bound below. We use mixed Hölder after separating the part linear
in the difference.

For clarity, the unitary spatial transform on a block $\mu_k$
in a cap of aperture $0<\theta\le1$ gives
$\|V\|_\infty\lesssim \mu_k^{3/2}\theta\|V\|_2$ by
Cauchy–Schwarz with $d\xi=\rho^2d\rho\,d\omega$. Summing
$O(\theta^{-2})$ caps of bounded overlap costs $\theta^{-1}$
against their square sum. This gives the full block bound,
also on the ball, and interpolation gives
$\|P_k w\|_6\lesssim\mu_k\|P_k w\|_2$. The same bounds for a
derivative cost $\mu_k$ by the Fourier support. Both signs
are included. This is a spatial product, with no half-wave
representation or characteristic flux needed.

Split $w=w_{\rm lo}+w_{\rm hi}$ with $w_{\rm lo}=\mathsf S_{j-3}w$
for $j\ge3$, and $w_{\rm lo}=0$ otherwise.
The following estimates use $D=D_j(t)$
and $M=1+\lambda|y|$.
$$
 \begin{aligned}
 \|w_{\rm hi}\|_2+\|w-z_j\|_2&\lesssim\lambda^{-r}D,\qquad
 \|\partial_x w_{\rm hi}\|_2\lesssim\lambda^{-\gamma}D,\\
 \|\partial_x w_{\rm lo}\|_\infty+\|\partial_x z_j\|_\infty
        &\lesssim\lambda^{3/2-\gamma}D,\qquad
 \|\partial_x w_{\rm lo}\|_6\lesssim\lambda^{1-\gamma}D,\\
 \|\delta_y w\|_\infty&\lesssim M\lambda^{-\alpha}D,\qquad
 \|\delta_y w\|_6\lesssim M\lambda^{-\gamma}D.
 \end{aligned}                                                    \tag{5}
$$
Indeed the low derivative sums have positive powers at least
$1/4$, and the high sums have $k\ge j-2$. For the differences,
each block costs $\mu_k^{-\tau}\min(1,\mu_k|y|)d_k$,
$\tau=\alpha,\gamma$ respectively. Factoring out
$M\lambda^{-\tau}$ leaves decay with exponent $1-\tau$
below $j$ and $\tau$ above $j$, both at least $1/6$.
These absolute sums require no output localization of a product.

The coefficient difference $R_j$ follows directly from the
$L^2$ tail and the $L^\infty$ derivative in (5), since
$-r+3/2-\gamma=-\sigma$. In (4) Taylor expand at $w(x)$.
For the linear term, with $d\mathsf A^i(w(x))$ outside the
integral, the product of $\delta_y w_{\rm lo}$ and
$\partial_i w_{\rm lo}(x-y)$ integrates to zero. Both $w_{\rm lo}$ and
$w_{\rm lo}\otimes\partial_i w_{\rm lo}$ have Fourier support in
$|\xi|\le\lambda/2$, where $\mathsf S_j$ is the identity.
Keep the sign of the kernel until this cancellation. For the
remaining terms use
$$
 \begin{aligned}
 \|\delta_y w_{\rm hi}\|_2\|\partial_x w_{\rm lo}\|_\infty
    &\lesssim\lambda^{-\sigma}D^2,\\
 \|\delta_y w\|_\infty\|\partial_x w_{\rm hi}\|_2
    &\lesssim M\lambda^{-\sigma}D^2 .
 \end{aligned}
$$
The Taylor remainder is bounded in $L^2_x$ by
$$
 \begin{aligned}
 &C\|\delta_y w\|_6^2\|\partial_x w_{\rm lo}\|_6
   +C\|\delta_y w\|_\infty^2\|\partial_x w_{\rm hi}\|_2\\
 &\qquad\lesssim M^2
      (\lambda^{1-3\gamma}+\lambda^{-2\alpha-\gamma})D^3
   =2M^2\lambda^{-\sigma-\alpha}D^3 .
 \end{aligned}
$$
Use $\int |K_j|M^2\lesssim1$ and $D\lesssim E$ to obtain
(2). The integrals are absolutely controlled in $L^2$.
This covers high inputs returning to any lower output, including
zero frequency, and all outputs of $\mathcal F(z_j)$ beyond
the cutoff. At $\gamma=3/4$ there is still localization to $j$
in both factors of $D^2$ even though $\sigma=1$.

## 3. Exact data attaining both orders

Fix $0<e\le c\sqrt\Delta$ for $\Delta>0$. At equality take
$0<e\le z\le c$. For each $j\ge0$ put
$$
 m_j=
 \begin{cases}
 e&\Delta>0,\\
 \min(e,z/\sqrt{1+j})&\Delta=0 .
 \end{cases}
$$
On smooth exact graphs with $E\le e$ and also
$\mathcal Z\le z$ at equality, on $J=[0,1]$ or $[-1,0]$,
$$
 \sup_{\rm graphs}\|f_j(0)\|_2
       \simeq (|p|+e)\lambda^{-\sigma}m_j^2 .                     \tag{6}
$$
The same powers hold for each summand separately, allowing
different traces. In particular a ball of radius $e$ in the
weighted topology gives the factor $e^2/(1+j)$ in place of
$e^2$. The small constants can be fixed uniformly. We use only
L27 Lemma 4 and L31 Lemma 1 for existence, the margin
$Q(P_w)\ge3Q_p/4$, and propagation of the two small norms.

**First differential at the plane.** Write
$v=(a_1,W)$, $W=\partial_x F_0$, and use Euclidean spatial
derivatives in this test. For the top row,
$$
 \begin{aligned}
 dH_0^{00}[v]&=-2\ell_0a_1,\qquad
 dH_0^{0i}[v]=\ell_0 W_i+a_1\ell_i,\qquad
 dH_0^{il}[v]=-\ell_i W_l-W_i\ell_l,\\
 \big(d\mathsf A^i(0)[v]\partial_i v\big)_{\rm t}
 &=2\ell_0(W\cdot\partial_x a_1-a_1\operatorname{div}_x W)
       +\ell_{\rm sp}\cdot\partial_x(a_1^2-|W|^2)
       =:\mathcal B_\ell(v).
 \end{aligned}                                                    \tag{7}
$$
The symmetry $\partial_i W_l=\partial_l W_i$ is used in the
last term. For a small number $a_0$ freeze instead at
$v_*=(a_0,0)$. At $\ell=0$ the exact top row is
$$
 \left(
 \frac{2a_1 W_i}{1+|W|^2},\quad
 \frac{(1+|W|^2-a_1^2)\delta^{il}-W_iW_l}{1+|W|^2}
 \right).
$$
Its differential at $v_*$ gives exactly
$\mathcal B_{(a_0,0)}(v)$ on contraction. Thus
$$
 \big(d\mathsf A^i(v_*)[v]\partial_i v\big)_{\rm t}
  =\mathcal B_{\ell+(a_0,0)}(v)
          +O(|a_0||\ell|\,|v|\,|\partial_x v|).                  \tag{8}
$$
Indeed the coefficients as functions of $(\ell,v)$ are smooth
for bounded $\ell$ and sufficiently small $v$, so the mixed
difference on the rectangle from $(0,0)$ costs $O(|a_0||\ell|)$.
The same estimate for the coefficient tensor holds before
contracting with $\partial_i v$.

**A return below the cutoff.** Choose a radial real Schwartz
$G$ with smooth nonnegative nonzero transform supported in
$3<|\xi|<4$, and put $V=(G,\partial_x G)$. For every covector
$d=(d_0,d')$,
$$
 \|\mathsf S_0\mathcal B_d(V)\|_2\gtrsim |d|.                    \tag{9}
$$
In fact the integral of the profile is
$4d_0\|\partial_x G\|_2^2$. If $d_0=0$, the transform is
$i(d'\cdot\xi)\widehat{(G^2-|\partial_xG|^2)}(\xi)$, with
the second factor nonzero near zero by the annular support.
The multiplier is one there. Injectivity and compactness of
the unit sphere prove (9). The estimate detects a purely
temporal tilt too. A velocity alone in (7) would miss it.

Take a real Schwartz $\eta$ with $\eta(0)=1$, Fourier support
in the unit ball. Choose small positive constants
$\rho,c_0,c_1$ in that order and set
$$
 \begin{aligned}
 a_0&=\pm c_0 e,\qquad a_0\ell_0\ge0,\qquad
 v^0(x)=(a_0\eta(\rho x),0),\\
 \tau_j&=c_1 m_j\lambda^{-\alpha},\qquad
 h(x)=\tau_j V(\lambda x),\qquad v^\pm=v^0\pm h .
 \end{aligned}                                                     \tag{10}
$$
We have $\mathsf S_j v^\pm=v^0=\mathsf S_jv^0$. These traces
are compatible, with height perturbations
$\pm\tau_j\lambda^{-1}G(\lambda x)$ and zero for the middle
trace. The low component costs $O_\rho(c_0e)$ in both norms.
By scaling and finite block overlap $\|h\|_{H^r}\simeq c_1m_j$,
and at equality $Z(h)\simeq c_1\sqrt{1+j}\,m_j$. The lower
comparability uses sum one and finite overlap. Thus for the
choices above the three smooth solutions satisfy the required
bounds on both halves, allowing for the constants of L27 and L31.

Write $f_j[v]=\mathsf S_j\mathcal F(v)-\mathcal F(\mathsf S_j v)$
for the actual residual at the initial face, and
$\delta^2 f_j=(f_j[v^+]+f_j[v^-])/2-f_j[v^0]$. The evaluated
term cancels entirely. Expanding the projected term at $v^0$
cancels all terms linear in $h$ and leaves
$$
 \delta^2 f_j=\mathsf S_j\big(d\mathsf A^i(v_*)[h]\partial_i h\big)
       +O_{L^2}\!\left(
       \tau_j^2\lambda^{-1/2}(|a_0|\rho/\lambda+\tau_j)\right).
                                                                    \tag{11}
$$
Indeed the pointwise remainder before projection is bounded by
$$
 C|h|^2(|\partial_x v^0|+|\partial_x h|)
 +C|v^0-v_*||h||\partial_x h|.
$$
Use
$|\partial_x v^0|\lesssim |a_0|\rho$,
$|v^0-v_*|\lesssim |a_0|\rho |x|$, the finite Schwartz moments
of $V$, $dx=\lambda^{-3}d(\lambda x)$ and the uniform $L^2$
operator bound. For the main term use (8), (9) and dilation.
Its norm divided by $\tau_j^2\lambda^{-1/2}$ is at least
$$
 c_2|\ell+(a_0,0)|-C|a_0||\ell|
   \gtrsim |p|+|a_0|,
$$
since $|\ell|\simeq |p|$ and the time components have the same
weak sign. First choose $\rho$ small enough for the freezing
error, then $c_0$ small enough for the low trace and (8), then
$c_1$ sufficiently small relative to $c_0$. This absorbs both
errors in (11), even for $j=0$. At least one of the three
residuals has at least half the norm of their second difference.
Since $2\alpha+1/2=\sigma$, this proves (6) for $f_j$.
For $R_j$ the same second difference costs only
$O_{L^2}(\tau_j^2\lambda^{-1/2}|a_0|\rho/\lambda)$, since the
differentiated cutoff is $\partial_x v^0$. Thus the test also
proves the lower bound for $C_j$.

**The coefficient difference separately.** Choose another radial
real Schwartz function $g_0$ as for $G$, now supported in
Fourier space in $1/8<|\xi|<1/4$. Let
$l(x)=\tau_j(g_0(\lambda x),0)$ so $\mathsf S_j l=l$.
Use the four compatible traces $v^0+s h+t l$, $s,t=\pm1$,
reducing $c_1$ once for their norms. The signed average with
weights $st/4$ of $R_j$ at these traces equals
$d\mathsf A^i(v_*)[h]\partial_i l$ up to the same error as
(11). Indeed the coefficient difference is
$s\,d\mathsf A^i(v^0)[h]+O((|h|+|l|)^2)$ and the derivative
is $\partial_i(v^0+t l)$. Freeze as in (11).
After dilation the leading profile from (7)–(8) is
$$
 2\big((\ell_0+a_0)\partial_xG+G\ell_{\rm sp}\big)
                          \cdot\partial_x g_0 .
$$
It gives the same injectivity as in (9). Its even and odd
parts separate, $G(0)>0$, and both Hessians at zero are
negative multiples of the identity by the Fourier choices.
Thus (6) also holds for $R_j$ alone. Large opposite terms
in this second test need not give a lower bound for their sum.

**Horizontal plane.** At $p=0$ the low velocity in (10)
supplies the third factor $e$. A single trace supported in
$3\lambda<|\xi|<4\lambda$ with $H^r$ size $e$ instead
has $\|v\|_\infty\lesssim e\lambda^{-\alpha}$. The exact
top row then gives
$\|f_j[v]\|_2\lesssim e^3\lambda^{-\sigma-\alpha}$.
This extra power also occurs on exact solutions. For the
profile $(a_1,W)=(b_*G,\partial_xG)$ the cubic term is
$$
 2a_1 W\cdot\partial_x a_1-a_1^2\operatorname{div}_x W
                 -W_iW_l\partial_i W_l .
$$
Its integral has coefficient $4\int G|\partial_x G|^2>0$
on $b_*^2$, by integration by parts and the positive Fourier
integral for $-\int G^2\Delta_x G$. Here $\Delta_x$ is the
flat spatial Laplacian. The integral is strictly positive in
the latter test because there are triples of frequencies
summing to zero inside a radial open shell of positivity.
Choose $b_*$ fixed so the cubic integral is nonzero. Projection
retains a nonzero profile and terms of order five and higher
cost $O(\tau_j^5\lambda^{-1/2})$ for this profile scaled as
in (10) without $v^0$. Thus the single annulus gives order
$m_j^3\lambda^{-\sigma-\alpha}$ under the same smallness
conditions. The full-ball estimate cannot use that extra power.

At $\Delta=0$ one can also test an $H^{5/3}$ bound alone.
Use $m_j=e$ in (10) and L27 Lemma 3 on a possibly shrinking
interval, shortened by continuity so $E\le e$. This proves
sharpness with no logarithmic factor in (3) for an estimate
uniform over such intervals. It asserts no unweighted common
existence time. Alternatively take $e=z/\sqrt{1+j}$ in (6)
to attain the bound relative to this shrinking $E$ budget on
the whole half even under a fixed small weighted budget.

## 4. Compactness and the remaining comparison

For a compact set of slope values in $H^r$, the high frequency
tails of $d$ vanish uniformly in $\ell^2$ by a finite cover.
Splitting $D_j$ at $k=j/2$ gives $\sup D_j=o(1)$ on this set.
For compactness also in $Z$ at equality, use the weighted
kernel of §1 to get $\sup\sqrt{1+j}\,D_j=o(1)$. Thus
$$
 \lambda^\sigma\|f_j\|_{C(J,L^2)}=o(1),\qquad
 (1+j)\lambda^\sigma\|f_j\|_{C(J,L^2)}=o(1)
 \quad\text{with weighted compactness at equality}.             \tag{12}
$$
Here compactness concerns all traces under consideration.
For a continuous path in the indicated topology this holds on
$J$. For compact sets of admissible initial traces of constructed
solutions it follows from L31 Lemma 1 and compactness of the time
interval. Both conclusions apply separately to $C_j,R_j$.
At equality $H^{5/3}$ compactness and a uniform $Z$ bound alone
do not imply the second conclusion. In (10) with $e=z$ fixed,
$v^\pm\to v^0$ in $H^{5/3}$ while the three traces in (11)
still give the lower bound of (6) for every $j$. Even the
corresponding graphs converge in $C(J,H^{5/3})$, by L31
eq:lim-envelope at $r$ on the uniform input tails and $L^2$
comparison on the finite blocks. To test arbitrarily slow
decay on compact families in the appropriate topology, multiply
$\tau_j$ by any numbers $0<\varepsilon_j\downarrow0$. The traces
converge in that topology and (11) still forces the lower bound
in (6) times $\varepsilon_j^2$.

The first implication beyond this calculation, assuming (1),
is the fixed-target estimate for small admissible smooth paths
$z$ with spatially compatible rows,
$$
 \|z(t)-\mathcal U(t-t_0)z(t_0)\|_2
 \stackrel{?}{\lesssim}
 \int_{[t_0,t]_*}\|\partial_s z-\mathcal F(z)\|_2\,ds .
$$
The estimate of $f_j$ alone supplies neither this comparison
nor small $Z$ at nearby times from one weighted trace and
continuity in $H^{5/3}$. The tests above check the slice
calculation internally. Independent review is separate.

## Local versions

| File | Locator and use | SHA-256 prefix |
|---|---|---|
| [L32](L32.md) | (L32.1)–(L32.2), question | 053DA8156A17 |
| [Conventions](../notes/notation.md) | Physical and normalized slopes, spatial blocks | F19C3033D2F3 |
| [L27](../tex/construction.tex) | §1.1, eq:sm-solved, eq:sm-size, Lemmas 3–4, smooth existence | CF0679C22C1B |
| [L31](../tex/completion.tex) | §1, Lemma 1, eq:lim-envelope, eq:lim-solved, sec:lim-next | 7E3A111AEA50 |
| [Earlier flow](L10-01-flow.md) | (F5)–(F7), Tilt and escape to high frequency, lead | 03AA9362976A |
| [Earlier review](L10-03-audit.md) | (R9), endpoint summation lead | 19CF8F691D66 |
| [Earlier verdict](L10-04-result.md) | (5), cutoff lead | C771BAF60631 |
| [Time rows](L31-02-flow.md) | §7 (14), commutator lead | 70DA3EB7CA7C |
