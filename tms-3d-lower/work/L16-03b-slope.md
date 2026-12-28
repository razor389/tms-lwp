# L16-03b · Sharp growth of the full slope

25 December 2026 · [Card](L16.md) · [Manuscript](../tex/current.tex)

**Verdict.** The second bound in (3.2) is sharp up to constants
in its excess above one. Both [L16-02b](L16-02b-slope.md)
(S1)–(S5) and the corrected [L16-03](L16-03-audit.md) (R3)–(R6)
are supported. The independent calculation below uses one family
for all relative sizes of the tilt components and the data.

There are $c_*,h_*,\alpha_*>0$ such that for every $|p|\le A_1$,
$Q_p\ge q_1>0$, $2/3\le\gamma\le3/4$, $\sigma=\pm1$ and
$0<\alpha\le\alpha_*$ there is a smooth exact graph on the closed
interval between $0$ and $\sigma(\log 2)/2$ with
$Q(d_X\phi)\ge Q_p/2$, $q=dF\in C(J,H^\infty)$ and
$$
 \begin{aligned}
 E&=\sup_J\|q\|_{H^{1+\gamma}}\simeq\|q(0)\|_2\simeq\alpha,\\
 \frac{\|q(\sigma h_*)\|_2}{\|q(0)\|_2}
   &\ge 1+c_*E(|p|+E).
 \end{aligned}                                                     \tag{1}
$$
The profiles can depend on the traversal. The constants use only
the plane bounds and fixed profiles. All norms are Euclidean in
$dx$ in the slice-preserving graph chart $(t,x)=C_pX$.

## Independent test

Put $\ell=(\kappa,r)$, $q=(z,v)=(\partial_t F,\partial_x F)$,
$D=\operatorname{div}_x v$, $A_{ij}=\partial_i v_j$,
$\eta=(|p|+|q|)|q|$. Here $A$ is symmetric. Expanding the
inverse of $\mathbf g=m+K$ once, with
$K=\ell\otimes q+q\otimes\ell+q\otimes q$, gives
$H=m^{-1}-m^{-1}Km^{-1}+O(\eta^2)$ uniformly since
$|\ell|\simeq |p|$. From $H^{\mu\nu}\partial_\mu q_\nu=0$
we first get $\partial_t z-D=O(\eta|\partial_x q|)$.
Substitute $D$ for $\partial_t z$ in the contraction against
$m^{-1}Km^{-1}$. The resulting error is again quadratic in
$\eta$. Keeping the mixed terms gives
$$
 \partial_t z-D=-(2\kappa z+z^2)D
 +2(\kappa v+zr+zv)\cdot\partial_x z
 -(2r+v)\cdot Av+O(\eta^2|\partial_x q|).
$$
Write $\mathcal P=\tfrac12\partial_t\|q\|_2^2
=\int z(\partial_t z-D)\,dx$ by the mixed rows.
For $\|q\|_{H^4}\lesssim\alpha$, put
$\delta=\alpha(|p|+\alpha)$. Integration by parts gives
$$
 \begin{aligned}
 \mathcal P={}&-3\kappa\int z^2D\,dx
   +\int |v|^2r\cdot\partial_x z\,dx\\
 &-\tfrac53\int z^3D\,dx-\int z\,v\cdot Av\,dx
   +O(\alpha^2\delta^2).
 \end{aligned}                                                     \tag{2}
$$
Indeed $2Av=\partial_x |v|^2$, $\int r\cdot\partial_x(z^3)=0$,
and the error is bounded by $C\|\eta\|_\infty^2
\|z\|_2\|\partial_x q\|_2$. This error is $o(\alpha^2\delta)$
uniformly even for $p=0$.

Choose $\tau=\pm1$ with $\tau\kappa=|\kappa|$ and a unit
$\omega$ with $r=|r|\omega$, allowing arbitrary choices for
zero components. Initially evaluate the four integrals at
$$
 f=e^{-|x|^2/2},\qquad Y=x\cdot\omega,\qquad
 F(0)=\alpha\sigma\tau f,\qquad z(0)=\alpha(\tau+\sigma Y) f.
$$
Set $Z_j=\int f^j\,dx$. Multiplying by $\sigma$, the first
line of (2) and the two quartic integrals respectively give
$$
 \alpha^3 Z_3\left(\tfrac{22}3|\kappa|+\tfrac49 |r|\right),
 \qquad
 \alpha^4 Z_4\,\tfrac{23}4 .                                     \tag{3}
$$
For example with $s=|x|^2$ and expectation for $f^j/Z_j$,
$\mathbb E_j s=3/j$, $\mathbb E_j Y^2=1/j$,
$\mathbb E_j(sY^2)=5/j^2$ and $\mathbb E_j s^2=15/j^2$.
Use $\partial_x f=-xf$, $\Delta_x f=(s-3)f$ and
$\partial_x f\cdot(\partial_x^2 f)\partial_x f=(s^2-s)f^3$.
The three coefficients in order are
$3\mathbb E_3[(1+Y^2)(3-s)]$,
$\mathbb E_3[s(1-Y^2)]$ and
$\mathbb E_4[\tfrac53(1+3Y^2)(3-s)-(s^2-s)]$.

To realize the test, replace $f$ by $f_R$ obtained with a
smooth real radial Fourier cutoff, one for $|\xi|\le R$ and
zero for $|\xi|\ge 2R$. The cutoffs are dilations of one function.
Convergence in Schwartz space preserves at least half of each
positive coefficient in (3) for a fixed large $R$. Indeed the
integrands are bounded by $C(1+|x|)^{-6}$ uniformly in $R\ge1$,
signs and direction, and radial symmetry removes direction
dependence. Use $a=2R$ and replace the resulting data by
$aF(0,x/a),z(0,x/a)$. The slope is now supported in the unit
Fourier ball, since multiplication by $Y$ preserves Fourier
support. Each displayed integral in (2) gains the same $a^2$.
All fixed slope Sobolev norms are $O(\alpha)$ with
$\|q(0)\|_2\simeq\alpha$.

The [frame construction](../tex/frame.tex), §3.1 with radius
one, gives the exact graph on $J$. Its degree $k$ term has Fourier
radius at most $k$ and $H^{1+\gamma}$ bound $C\alpha k^{-2}2^{-k/2}$.
Hence $\sup_J\|q\|_{H^4}\lesssim\alpha$, and the solved rows
give $\sup_J\|\partial_t q\|_{H^3}\lesssim\alpha$. These bounds
give the timelike margin for small $\alpha$. All coefficient
bounds use the common ball at $q=0$ and the algebra bound is
uniform since $1+\gamma\ge5/3$.

In the exact solved expression $\partial_t z-D=C^i(q)\partial_i q$,
$C^i$ vanishes at zero and $|\partial_q C^i|\lesssim |p|+|q|$
by differentiating $H$. Thus $\|C^i\|_\infty+
\|\partial_t C^i\|_\infty\lesssim\delta$. Differentiate
$\int zC^i\partial_i q\,dx$ using two $L^2$ factors. This yields
$|\mathcal P'|\lesssim\alpha^2\delta$ on $J$. By (2)–(3),
$\sigma\mathcal P(0)\gtrsim \alpha^2\delta$. Half this lower
bound persists on $0\le\sigma t\le h_*$ for a common $h_*>0$.
Integrating and dividing the squared norm difference by
$\|q(0)\|_2(\|q(\sigma h_*)\|_2+\|q(0)\|_2)\simeq\alpha^2$
gives (1).

## Audit of the two calculations

* L16-02b, lines 22–69 and 108–131. Equation (2) checks
  (S2)–(S4) with coefficient remainder $O(\eta^2)$, which
  suffices since $|p|+|q|$ is bounded. The differentiated
  solved equation gives (S5). In lines 80–104 set
  $W=|\partial_x\psi|^2$, $I_j=\int\psi^j W\,dx$.
  The first profiles give $6\epsilon|\kappa|I_1$ and
  $5\epsilon I_2+O(\epsilon^3)$ after multiplication by $\sigma$
  and removal of the amplitude powers. The spatial profiles
  give $|r|\int|\partial_\omega W|^2dx$ from the second cubic
  term and both quartic integrands are odd. The split compares
  the positive weights to $|p|+\alpha$ even at equality.
  Each Fourier support lies in the unit ball. To keep $N$
  for the section normal, one can write $\partial_t z-D$
  for the residual in (S2).
* L16-03, lines 274–365. The exact integrand at $p=0$ follows
  from $H^{00}=-(1+|v|^2)/(1+|v|^2-z^2)$ and the rank-one
  inverse. Equations (R4)–(R6) agree with (2). The first
  incorrect equality in the earlier draft (SHA-256
  0970C224BE3AE75CF335E2E55BAAEBB1CFB7B55C9CE5C4AA9A04DCDD4908FBE9)
  was line 341, using $I_2$ for the cubic term. Doubling
  $\psi$ scales that term by eight and $I_2$ by sixteen.
  I checked the corrected lines 337–342. They give
  $6|\kappa|K^2I_1$ and $5K^3 I_2-KJ_*$ respectively.
  Choose $K$ first, then $M$ large in the spatial case, then
  $\alpha_*$ small. At $|\ell|\le M\alpha$ the quartic term
  dominates the $O_M(\alpha^5)$ error and controls
  $\alpha^3(|p|+\alpha)$ with a fixed constant depending on $M$.
  The other cases have a positive cubic contribution comparable
  to $\alpha^3|p|$ when $|\ell|>M\alpha$.

No gap remains in these slope tests. They exclude replacing
$C\delta_p$ by a uniform $o(\delta_p)$ in (3.2). They do
not address the separate projected block suprema of $w$.

## Local versions checked

| File | Locator | SHA-256 |
|---|---|---|
| [Card](L16.md) | (L16.3) | 13AADEB1C4D1A010CF039AC459F248D4B4645691079070C58E2C3025A8E151BA |
| [Conventions](../notes/notation.md) | Physical and normalized slopes | F19C3033D2F362B9DD81B9489F5E5B77D0E8E64FA827549015217BC0791E2A04 |
| [Frame](../tex/frame.tex) | Lines 129–137 and §3.1, lines 396–434 | B24472725A0881AA1C5BD0E25167A0400D5E9CDD2A6EB4E1A7C5E852E38261B2 |
| [Manuscript](../tex/current.tex) | §1 and (3.2), lines 299–309 | 726E074326D3DE0A0C6DD45397F9BEEBA62A84E4DAAFA07C2B45CA763841F7AC |
| [Supplement](L16-02b-slope.md) | (S1)–(S5) | 6ADD73D387C53E8DF6703498897BD35F1E444E7EDF06D9DFE9573B69B3ADFC4A |
| [Corrected test](L16-03-audit.md) | (R3)–(R6) and lines 329–365 | 270ADCCBE03B0B377686A13F05B0374DF49934789EA5F3EAF5652D09CFC44BDD |
