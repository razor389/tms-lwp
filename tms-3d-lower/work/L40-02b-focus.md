# L40-02b · A focusing obstruction in the lower variation norm

26 December 2026 · [Higher comparison](L40.md) · [Fixed direction](L40-02-sharp.md)

**Additional test for review.** Take $A>r=7/4$. The factor
$M_A\|D_*\|_{H^{3/4}}$ of (L40.1) cannot uniformly be replaced by
$M_A\|D_*\|_{H^{1/2}}$. Even the stronger variant with
$$
 \|g\|_{\mathcal B}=
 \|\langle\xi\rangle^{1/2}(1+\log\langle\xi\rangle)^{1/2}
                                  \widehat g(\xi)\|_2                 \tag{1}
$$
in place of $H^{1/2}$ fails. The same test applies to the lower
factor of a homogeneous vertical estimate and to zero-data
forcing. All assertions concern the *lower* input multiplied by
the high norm. Keep the other input order $A-1$ unchanged.
The examples use unbounded higher sizes, with arbitrarily small
uniform $H^{7/4}$ slope bounds. The example leaves the proposed
estimate itself open.

## 1. A scalar on a tilted plane

Fix $M>0$, $0<q_0\le1$ and $0<|\tau_*|\le R/2$ as in L40 with
$R\le1$. Choose small $c>0$ for the physical cutoffs below.
For $X=(\tau,z)$, $p=(0,c,0,0)$ set $D_p=\operatorname{diag}(d_p,1,1)$,
$d_p=\sqrt{1+c^2}$ and
$$
 (t,x)=C_p X=(\tau/d_p,D_p z),\qquad t_*=\tau_*/d_p,\qquad
 \ell=C_p^{-T}p=(0,c/d_p,0,0).
$$
There is no plane shift for this choice. For the full slope
$P=p+C_p^Tq$, $q=dF$, write $Q=1+m^{-1}(P,P)$,
$\mathbf g=m+\ell\otimes q+q\otimes\ell+q\otimes q$,
$H=\mathbf g^{-1}$, $a_q=Q^{-1/2}$.
Keep $T=-nHdt$, $n=(-H^{00})^{-1/2}$,
$\partial_t=nT+n^2H^{0i}\partial_i$ and
$n\,dt\,d\mu_g=(a_0/a_q)\,dt\,dx$. Each coefficient, $1/n$
and the volume ratio are bounded for small $q$ by matrix
inversion and $Q\ge3Q_p/4$. Use positive $dx,dt$ norms in the
chart, $dz,d\tau$ in physical coordinates.

The product to test on one slice will be
$V_0\partial_1 q_1$. Hölder with $\partial_1 q_1$ measured in
$L^2$ asks for $\|V_0\|_\infty$. Use the free wave
$V_0(t)=\sin(t|D_x|)g/|D_x|$ with zero initial height. The two
roots have phases $\rho(x\cdot\omega\mp t)$ and the sine
coefficients have opposite signs, each of modulus $1/(2\rho)$.
On the future branch $u=x\cdot\omega-t$, $L'=L=T+N$ and $b=n=1$
on the normalized plane. Reverse direction and oscillatory sign
for the other branch. With unitary Fourier normalization
$d\xi=\rho^2d\rho\,d\omega$, the cap estimate at $\rho\sim2^k$
on aperture $\theta$ is
$$
 |V_{0,k,\theta}|\lesssim
 \left(\int_{\rm cap}\rho^{-3}d\xi\right)^{1/2}
 \||D_x|^{1/2}g_{k,\theta}\|_2
 \lesssim\theta\||D_x|^{1/2}g_{k,\theta}\|_2 .
$$
Cauchy–Schwarz over $O(\theta^{-2})$ disjoint caps consumes
the gain. For this pointwise test there is no characteristic
flux hypothesis. The logarithmic divergence of the subsequent
shell sum for (1) can be attained at the same event.

Take a fixed nonzero nonnegative smooth bump $\chi_0$ compactly
supported in $(1,3/2)$, $k_0$ sufficiently large depending on
$t_*$, $K>k_0$ and $S_K=\sum_{k=k_0}^K 1/k$. Prescribe a real
velocity by the radial transform
$$
 \widehat g_K(\xi)=S_K^{-1/2}\sum_{k=k_0}^K
 k^{-1}\chi_0(2^{-k}|\xi|)|\xi|^{-2}\sin(t_*|\xi|).
$$
The supports are disjoint and $\|g_K\|_{\mathcal B}\lesssim1$
by integrating $Ck\,d\rho/\rho$ with the squared coefficient.
For $g=g_K$ the value $V_0(t_*,0)$ is at least $c_1\sqrt{S_K}$
with fixed $c_1>0$, since each integral
$\int\chi_0(2^{-k}\rho)\sin^2(t_*\rho)d\rho/\rho$ has a uniform
positive lower bound by integrating the double frequency once.
Choose a real smooth $\psi_K$ of unit $L^2$ norm supported in
$B_{1/4}$ where this value remains at least
$c_1\sqrt{S_K}/2$. The support may shrink with $K$.

## 2. Prescribing the exact graph on the observation face

After fixing $K$, let $\lambda=2^j/d_p$ tend to infinity,
$d=\epsilon\lambda^{-r}$ with $\epsilon>0$ fixed small.
Use the following compatible data at $t=t_*$,
$$
 F(t_*,x)=d\lambda^{-1}\psi_K(x)\sin(\lambda x_1),
 \qquad \partial_t F(t_*,x)=0.                                     \tag{2}
$$
Thus $d$ without an argument denotes amplitude here.
At each fixed integer order $k\ge0$ the spatial $H^k$ norm
of $q(t_*)$ is at most $C_k d\lambda^k$ for $\lambda$ sufficiently
large depending on $K,k$. Derivatives falling on the profile
gain a factor $\lambda^{-1}$ at fixed $K$, leaving the
leading bound independent of $K$. Interpolate to order $r$.
By L27 Lemma 4 from this face the exact graph exists back to
zero. Its trace there is still small in $H^r$. Choose $\epsilon$
with a fixed reserve and restart at zero over $I=[-1,1]$.
Smooth uniqueness identifies the two solutions on the overlap.
The integer estimates from both applications give, at any fixed
finite list of needed orders $b\ge0$ by interpolation,
$$
 \sup_I\|q\|_{H^b}\lesssim_b d\lambda^b,\qquad
 \sup_I\|\partial q\|_2\lesssim d\lambda,\qquad
 \|q\|_{L^\infty_{t,x}}\lesssim d\lambda^{3/2}=o(1).                \tag{3}
$$
For the full derivative use the solved equation, and for the
last estimate split the Fourier integral at $\lambda$ using
orders zero and two. L27 also gives the hypotheses of L28 on
each half at $\gamma=3/4$, including $\mathcal I\le1$.
The smallness thresholds and the constants in (3) are independent
of $K$. Only the starting carrier depends on $K$.

## 3. A signed cancellation in the vertical solution

Write $\mathscr A(q)=a_q H$, $L_q v=\partial_\alpha
(\mathscr A^{\alpha\beta}(q)\partial_\beta v)$. Take the smooth
homogeneous solution $V$ with initial height zero and velocity
$g_K$. It is the derivative at $h=0$ of the exact solution
with initial velocity changed by $h g_K$. Indeed the fixed
smooth difference quotient argument of L40-02 §2 applies
using L29 eq:cmp-solved and eq:cmp-source in the present chart.
All orders needed for the quotient may depend on $K,\lambda$.
At fixed $K,\lambda$ let $h$ tend to zero first.

Set $\ell^\sharp=m^{-1}\ell$, $B=\ell^\sharp\cdot q$.
Translation of the exact equation gives $L_q B=0$.
Since $(a_0/a_q)^2=\det\mathbf g/\det m=1+2B+O(|q|^2)$,
$$
 \mathscr A^{\alpha\beta}(q)=a_0
 \big((1-B)m^{\alpha\beta}-
       (\ell^\sharp)^\alpha(q^\sharp)^\beta-
       (q^\sharp)^\alpha(\ell^\sharp)^\beta\big)+O(|q|^2)
$$
with $q^\sharp=m^{-1}q$. The remainder is smooth with differential
$O(|q|)$. Closure gives $\ell^\sharp\cdot\partial(q^\sharp)^\beta
=\partial^\beta B$ with flat raising. Harmonicity gives
$\partial_\alpha(q^\sharp)^\alpha=(m^{-1}-H):\partial q$.
Hence
$$
 \partial_\alpha\mathscr A^{\alpha\beta}
     =-2a_0\partial^\beta B+O(|q||\partial q|).
$$
For $V_{\rm app}=(1+B)V_0$ the two leading terms cancel in
$$
 L_q V_{\rm app}=(1+B)L_q V_0+
                  2\mathscr A(q)(dB,dV_0)+V_0 L_qB .
$$
In particular there is no need to bound a second derivative
of $q$. Using the flat equation of $V_0$ we obtain
$$
 \begin{aligned}
 |L_q V_{\rm app}|&\lesssim |q||\partial^2 V_0|
                  +|q||\partial q||dV_0|,\\
 \|L_q V_{\rm app}\|_{L^1_I L^2_x}
    &\lesssim_K d+(d\lambda^{3/2})(d\lambda)=o_K(d\lambda).
 \end{aligned}                                                       \tag{4}
$$
Here $o_K$ indicates the limit for each fixed $K$.
The initial derivative mismatch has $L^2$ size $O_K(d)$
from $B(0)g_K$. Both compared fields have the $L^6$ height
representative since they start at zero with smooth Sobolev
derivatives. Apply L28 eq:jac-increment to get
$$
 \sup_I\|d(V-V_{\rm app})\|_2=o_K(d\lambda).
$$
This uses only the uniform order zero forced estimate.
At $t_*$, (2) therefore yields
$$
 \partial_1 V=\partial_1 V_0-
 (c/d_p)d\lambda\,V_0(t_*)\psi_K\sin(\lambda x_1)
                       +o_{K,L^2_x}(d\lambda) .                      \tag{5}
$$
Terms with derivatives on $V_0,\psi_K$ in the product cost
$O_K(d)$. This identity retains a high slope derivative times
the focused low height. A bound taking absolute values of
the two leading terms before (4) would not justify (5).

## 4. Projections and compact physical data

At frequency $2^j$ the chart projection has symbol value
$\chi(\mathbf e_1/d_p)-\chi(2\mathbf e_1/d_p)$ at the carrier,
arbitrarily close to one for small fixed $c$. The physical
projection after pullback by $D_p$ has symbol value one there
since $d_p\lambda=2^j$. For either projection the sine times
the fixed smooth compact amplitude in (5) is reproduced up to
this factor and an $o_{K,L^2}(1)$ error by Fourier translation
and dominated convergence. Its $L^2$ norm on $B_1$ is bounded
below by $c_2\sqrt{S_K}$ for large $j$, by integrating the
double frequency. The change of variables costs the fixed
Jacobian and $\partial_{z_1}=d_p\partial_1$. The free low term
has bounded Fourier support for each $K$ and vanishes after
projection for sufficiently large $j$. Thus the chart estimate
already requires, at this one time,
$$
 \|dV(t_*)\|_{H^{A-1}}\gtrsim d\lambda^A\sqrt{S_K}.                 \tag{6}
$$
The implicit constant is uniform in $K$ for all sufficiently
large $j$ depending on $K$. In the proposed comparison with
lower input (1) the right side is only
$O_K(1)+O(d\lambda^A)$ by (3). Let $j$ grow first and then $K$.

To obtain compact physical traces, use the profiles $\eta,\zeta$
of L40-02 (1) and take
$$
 \phi_0^h=cz_1\zeta+\eta F(0,D_pz),\qquad
 \phi_1^h=d_p^{-1}\eta
    \big(q_{\rm t}(0,D_pz)+h g_K(D_p z)\big) .                      \tag{7}
$$
These are the physical traces of the affine chart solution
on $B_3$. The initial height perturbation $F(0)$ costs $O(d)$
in $L^2$ by time integration from (2), and its spatial gradient
is part of $q(0)$. Thus with $G^h=(\phi_1^h,\partial_z\phi_0^h)$,
$$
 \|G^h\|_{H^r}\lesssim c+\epsilon+O_K(|h|),\qquad
 M_A\lesssim_A c+d\lambda^A+O_K(|h|).
$$
Choose $c,\epsilon$ small and then $|h|$ sufficiently small for
the stated $M$ and both applications of the small graph theory.
For large $j$, (3) and $\|F(0)\|_{H^2}\lesssim d\lambda$ ensure
the gradient perturbation and the velocity are below $c/4$
on $B_4$. Outside $B_4$ the velocity vanishes, hence $Q(G^h)\ge1$.
By L30 Lemma 1 with base $B_3$, the physical solution of L35
has the same slope as the affine solution on $B_2$ through
$\tau_*$ in either direction. L29 on plane zero guarantees
a uniform global $L^2$ slope bound on the difference quotient.
The affine quotient also has such a bound by L29 on its own
plane. Thus projecting on $B_1$ after replacing one quotient
by the other costs $O_N(2^{-Nj})$ by Schwartz tails.
Pass to the limit $h\to0$ at fixed $K,j$. By (5),
$$
 \liminf_{h\to0}
 \frac{\|d_X(\phi^h-\phi^0)\|_{X_{A-1}(J)}}{|h|}
        \gtrsim d\lambda^A\sqrt{S_K}.                               \tag{8}
$$

In contrast $\|(G^h-G^0)/h\|_{\mathcal B}\lesssim1$.
The fixed linear change preserves (1) up to constants.
Multiplication by $\eta$ costs a fixed constant by Fourier
convolution since the ratio of weights at $\xi,\xi'$ is
bounded by $C\langle\xi-\xi'\rangle^2$. The quotient at
order $A-1$ costs $O_K(1)$. Thus the asserted variant of
(L40.1) contradicts (8) in the same order of limits as (6).
For each $K$ choose a sufficiently large carrier and then a
sufficiently small nonzero increment. Each pair consists of
smooth compact traces giving exact solutions.

## 5. Zero-data forcing and limits

On the chart graph let $v_\delta$ be the time cutoff of $V$
in L40-02 §2 switching to one before $t_*$. For fixed $K,j$
and $\delta\downarrow0$, its two source norms are bounded
by a fixed constant times the corresponding spatial norms of
$\mathscr A^{00}(q(0))g_K$, plus $o_{K,j}(1)$ by the same
product rule. The $\mathcal B$ cost is $O(1)+O_K(d\lambda)$
by (3) since $H^1$ controls (1) and the nonconstant part
times $g_K$ is $O_K(d\lambda)$ in $H^1$. At order $A-1$
the cost is $O_K(1+d\lambda^{A-1})$. Indeed interpolation of
the nonconstant part uses $O_K(d)$ in $L^2$ and
$O_{k,K}(d\lambda^k)$ at integer $k>A-1$. For the latter,
in each differentiated product place one slope factor in
$L^2$ and the remaining ones in $L^\infty$. A slope with $l$
spatial derivatives costs at most $C_l d\lambda^{l+3/2}$ in
supremum by the same split as in (3), with $d\lambda^{3/2}<1$.
Thus (6) still contradicts the source variant with lower order
(1). The limit $\delta\to0$ is taken first.

The weight in (1) is the largest logarithmic power tested
here. The sum $\sum k^{-2\alpha}$ converges for $\alpha>1/2$
in this particular focusing calculation with weight exponent
$\alpha$. These tests do not settle the first open upper
bound, even with the original lower order $3/4$,
$$
 \|dv\|_{X_{A-1}(I)}\stackrel{?}{\lesssim}_A
 E_{A-1}+\|q(0)\|_{H^A}E_{3/4},\qquad
 E_b=\|dv(0)\|_{H^b}+\|L_q v\|_{L^1_IH^b}.
$$
They do not decide whether that lower order can be reduced
within $(1/2,3/4)$. Independent review pending.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Question](L40.md) | (L40.1), steps 1 and 4 | 106394EE7625 |
| [Conventions](../notes/notation.md) | Time slices and spatial blocks | F19C3033D2F3 |
| [Fixed direction](L40-02-sharp.md) | §§1–2, smooth quotient and time cutoff | D6C1C29C8254 |
| [Smooth graph](../tex/construction.tex) | Lemma 4, eq:sm-common | CF0679C22C1B |
| [Forced bound](../tex/jacobi.tex) | eq:jac-sizes, eq:jac-increment | 6EC8BB96984C |
| [Smooth comparison](../tex/comparison.tex) | eq:cmp-flux, eq:cmp-energy, eq:cmp-solved, eq:cmp-source | 55FF8359763C |
| [Physical cone](../tex/balls.tex) | Lemma 1 | 349BA2C1F077 |
| [Physical flow](../tex/flow.tex) | Lemma 1 | 7D2DE3FFE08C |
