# D09g · An interaction inside the output annulus

22 December 2026 · [Column test](D09-column.md) · [Projected estimate](D02-01.md)

## 1. Keeping the output projection

The frequency $2K$ in D09f §4 lies outside the annulus used
in D02 §6. To test the projected remainder use two distinct
spatial frequencies. We retain the fixed test $\psi$ of D09f.
With $\chi$ the spatial low cutoff in the conventions, put
$$
 p_{\rm out}(\xi)=\chi(\xi)-\chi(2\xi),\qquad
 M(\xi)=\int\psi(y)\cos(y\cdot\xi)\,dy .
$$
Then $M(\xi)=|\xi|^2\int\beta(y)\cos(y\cdot\xi)\,dy>0$
near $1/2\le|\xi|\le2$. Let $Q_{\rm out}=p_{\rm out}/M$ there,
extended by zero off a neighborhood on which division is safe.
Thus $Q_\lambda=Q_{\rm out}(D_x/\lambda)$ is smooth and
$Q_\lambda P_r^\psi=P_j$. In particular
$p_{\rm out}(\pm(1,0))=1$.

For a choice of the data of D09f we obtain
$$
 \|Q_\lambda\mathcal R_j\|_{L^4_{J'}L^\infty_x}
            \simeq \lambda^{3/4}\alpha^2,\qquad J=[0,L_0r],
 \tag{1}
$$
where $J'$ is its first half, $\alpha=c_1\varepsilon r^{1/3}$
and $L_0,c_1$ are fixed. Constants may depend on the fixed
tilt and all test data. The upper bound follows from
D09d (2), D09e (2), D09f (1), the $L^2$ kernel cost
$O(\lambda)$ and the time length $O(r)$. We prove the
lower bound on a subinterval of length comparable to $r$.

## 2. Two incoming frequencies

In D09f (5) take the trial function
$$
 f_*(z)=\cos(k_+\cdot z)+\cos(k_-\cdot z),\qquad
 k_\pm=(1/2,\pm3).
$$
Both lengths lie strictly between three and four.
Their sum is $(1,0)$. Their difference and doubles are
outside the output annulus. Write $P=P_1^\psi$ just in
the next formula. The coefficient in D09f (5) is
$$
 \mathcal C_f=P(f\partial_1^3 f)-fP(\partial_1^3 f)
                                     +(\partial_1 f)P(\partial_1^2 f).
$$
Both first coordinates are $1/2$. In the sum mode the
second and third terms contribute opposite multiples of
$(M(k_+)+M(k_-))/16$. The first term gives
$M((1,0))\sin(z^1)/8$. No radial symmetry of the bump
is required. Hence
$$
 Q_{\rm out}(D_z)\mathcal C_{f_*}=\tfrac18\sin(z^1). \tag{2}
$$

As in D09f §4 replace $f_*$ by $f=\eta(\rho z)f_*(z)$
with $\rho$ small. All derivatives through order three
are uniformly bounded in $\rho$ and converge on compact
sets. The same bounds at order zero and local convergence
hold for $\mathcal C_f$. The unit-scale kernel of
$Q_{\rm out}(D_z)$ is Schwartz, so dominated convergence
applies at $z_*=(\pi/2,0)$. Fix $\rho$ so the Fourier
support of $f$ is still in $3<|\xi|<4$ and the absolute
value of (2) there is at least $1/16$ for $f$.
Also $P_1^\psi f(0)\ne0$ for small $\rho$, since its limit
is $M(k_+)+M(k_-)>0$ by the support of $\beta$.
All later constants may depend on this envelope.

By smooth bounds on the entire spatial plane the remainder
$O(\alpha^3/r)$ in D09f (5) is uniform in $z$. Indeed the
inverse of $z\mapsto z+\alpha(u_*f(z),0)$ has displacement
$O(\alpha)$ with bounded derivatives of each required order,
and all tests have fixed compact supports in the differences.
Rescaling the projection to $Q_{\rm out}(D_z)$ and using
its integrable kernel gives
$$
 |r(Q_\lambda\mathcal R_j)_1(0,rz_*)|\gtrsim\alpha^2 . \tag{3}
$$

## 3. Persistence in time on this family

A bound on an individual time derivative of the two terms
of the remainder separately could lose one power of $\alpha$.
For $0\le s\le1$ we verify
$$
 \sup_{s,z}\left|\partial_s\big(r\mathcal R_j(rs,rz)\big)\right|
                  \lesssim\alpha^2 . \tag{4}
$$
All estimates here are on the specific smooth unit-scale
solutions. Write $S=(s,z)$, $\widetilde w(S)=r w(rs,rz)$.
The unit solution has all required positive derivatives
bounded by $C\alpha$ by D09e §2. Both $e(rS)-I_3$ and
$e^{(j)}(rS)-I_3$ are $O(\alpha)$ with one $S$ derivative.
For the partial frame use D08a (9). For the full frame use
$r|\mathbf D e|\lesssim r B^2\lesssim\alpha^2$ and
$r|\mathbf\Gamma|\lesssim\alpha$ in the fixed chart.
The density differs from one by $O(\alpha)$ in the same norm.
Consequently, for $b=1$,
$$
 \widetilde w=a_0 d_S\partial_1 F^\alpha+O_{C^1}(\alpha^2),\qquad
 \square_m F^\alpha
   =(m^{\mu\nu}-H_{q^\alpha}^{\mu\nu})\partial_{\mu\nu}F^\alpha
   =O_{C^2}(\alpha^2).
$$
The last bound follows by differentiating the product, with
each factor $O(\alpha)$ through order two.

For the leading gradient apply D09a (6) at identity and
scale one, now in the original $S$ variables. Its curl
vanishes and its divergence is $a_0\partial_1\square_m F^\alpha$.
Both this divergence and its first time derivative are
$O(\alpha^2)$. Translating the test at fixed displacement
$H=h/r$ therefore gives
$$
 P_1^\psi\widetilde w(S)
       =\int K_{I_3}(H)\widetilde w(S+H)\,dH+O_{C^1_s}(\alpha^2).
 \tag{5}
$$
The time support lies inside the unit slab for $0\le s\le1$
on the forward side, taking $L_0$ sufficiently large.

For these same fixed displacements, $v=O_{C^1_s}(\alpha)$,
$\epsilon_F/r=O_{C^1_s}(\alpha)$ and
$\theta=H+O_{C^1_s}(\alpha)$ on the bounded support by
D08b (7). Smoothness of the profile family and the estimates
on $A,\varrho$ show that
$K_A(\theta)\varrho(r(S+H))-K_{I_3}(H)=O_{C^1_s}(\alpha)$.
The supports stay in a common bounded set strictly inside
the input time slab. The mass quotient is $O_{C^1_s}(\alpha)$
by the same comparison, since $\int K_{I_3}=0$ and the
unit bump has integral one. This suffices because
$\widetilde w=O_{C^1_s}(\alpha)$. The center factor
$\varrho(rS)^{-1}$ costs the same error. Thus the integral
in (5) differs from $r\varrho^{-1}\mathcal T[K_A]w$ at
$rS$ by $O_{C^1_s}(\alpha^2)$, proving (4).
This use of a differentiated family is confined to the smooth
example with uniform bounds in unit variables.

The $L^1$ kernel of $Q_{\rm out}(D_z)$ preserves (4).
By (3), for $0\le s\le c$ with $c>0$ fixed sufficiently small,
$|(Q_\lambda\mathcal R_j)_1(rs,rz_*)|\gtrsim\alpha^2/r$.
The $L^4$ norm over this interval proves (1).
This tests the projected error on intervals of length $L_0r$.
It gives no sharpness conclusion for longer intervals, the
principal one-form operator or the complete propagation argument.
