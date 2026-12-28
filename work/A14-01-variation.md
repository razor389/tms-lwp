# A14-01 · Variation on a smooth segment without exact Fourier support

21 December 2026 · [Background](A14-01-background.md) · [Physical data](A14-01-data.md) · [Cells](A14-01-cells.md) · [Result](A14-01.md)

Use (B1)–(B7) and their conventions for both the physical and
the unit-chart calculation. For a smooth scalar $z$ with all
derivatives, including order zero, continuous in spatial $L^2$,
and for a spatial covector array $w$ (allowing all four slots), put
$$
 A_m(z,t)=\sum_{a=0}^m\Lambda^{-a}\|\partial^a dz(t)\|_2,\qquad
 J_m(w)=\sum_{a=0}^m\Lambda^{-a}\|\partial_x^a w\|_2 .
$$
The first expression includes time derivatives. We first verify
the energy estimate for **one** background, then apply it to
increments of exact solutions.

## The scaled vertical estimate

Set $a_*=Q^{-1/2}$. For
$\mathcal L^\phi z=\partial_\alpha(a_*\mathbf g^{\alpha\beta}
\partial_\beta z)=G$ we have
$$
 \boxed{\displaystyle
 \sup_I A_m(z,t)\lesssim_m A_m(z,0)+
       \sum_{j=0}^m\Lambda^{-j}\|\mathbf D^j G\|_{L^1_I L^2_x}.}
 \tag{V1}
$$
We use the identities of [A10 (V2)–(V6)](A10-01-variation.md),
whose derivations are local, and check the bounds for (B2).
There is no cutoff on $z$, the products or the initial background
in the following argument.

For the upward graph normal $\nu=Q^{-1/2}(-q^\sharp,1)$,
$\partial_\mu a_*=-\Theta_{\mu\lambda}U^\lambda$,
$\mathbf D_\mu U^\lambda=a_*\Theta_\mu{}^\lambda$.
Codazzi and minimality give $\mathbf D^\mu\Theta_{\mu\lambda}=0$,
so $\square_{\mathbf g}a_*=-\mathcal V a_*$ for the **signed**
$\mathcal V=\Theta_{\alpha\beta}\Theta^{\alpha\beta}$.
With $w=a_* z$ one has
$$
 \mathcal L^\phi z
   =\sqrt Q\,\mathbf D_\alpha(a_*^2\mathbf D^\alpha z)
   =\square_{\mathbf g}w+\mathcal V w.
 \tag{V2}
$$
The density uses $\sqrt Q\,a_*=1$ and includes the shift.
For $\mathcal U^j=\mathbf D^j dw$ take divergence and curl in
the original $dw$ slot. Write $P^j,C^j$ for these arrays.
At $j=0$ they are $G-\mathcal Vw,0$. Each new commutator acts
on every existing slot by $-\mathbf R^\sigma{}_{\iota\mu\nu}$
on a covariant index $\iota$ for $[\mathbf D_\mu,\mathbf D_\nu]$.
In particular the first divergence contains
$+\mathbf{Ric}^\sigma{}_\mu\partial_\sigma w$, with
$\mathbf{Ric}_{\mu\nu}=-\Theta_\mu{}^\lambda\Theta_{\lambda\nu}$.
By Gauss the new curvature costs two $\Theta$ factors. Differentiating
prior terms and including those new terms gives
$$
 |P^j|+|C^j|\lesssim_j|\mathbf D^jG|+
   \sum_{b+c+d=j}|\mathbf D^b\Theta|\,|\mathbf D^c\Theta|\,
                                    |\mathbf D^d w| .
$$

Contract the derivative slots of $\mathcal U^j$ against all ordered
tuples of columns from (B5), leaving the original one-form slot
free. For each resulting one-form $F$ put
$S[F]=F\otimes F-\tfrac12\mathbf g\,\mathbf g^{-1}(F,F)$ and
$J^\alpha=-\sum_F S[F]^\alpha{}_\beta Y_0^\beta$.
The stress identity is
$$
 \mathbf D_\alpha J^\alpha=-\sum_F\left[
  (\mathbf D^\alpha F_\alpha)F(Y_0)+
   F^\alpha(dF)_{\alpha\beta}Y_0^\beta+
    \tfrac12 S[F]^{\alpha\beta}{}^{(Y_0)}\pi_{\alpha\beta}\right].
$$
Derivatives hitting a column in either divergence or curl cost
$C_m\mathcal B|\mathcal U^j|$ by the **full** (B5). The symmetric
deformation tensor alone controls the last term. By uniform
timelikeness of $Y_0$ and invertibility of the frame,
$$
 \mathcal E_j^2=\int\sqrt Q\,J^0dx
     =\sum_F\int_{\Sigma_t} S[F]\big(T,Y_0\big)\,d\mu_g
     \simeq_j\|\mathcal U^j\|_2^2,\qquad
 d\mu_g=\sqrt{1+|W|^2}\,dx .
$$
Indeed $T^\flat=-n(q)\,dt$, $\sqrt Q\,dx=n(q)d\mu_g$,
and for $Y_0=cT+X$, $X$ spatial, $c-|X|_g$ is uniformly positive.
Integration with $\sqrt Q\,dt\,dx$, followed by the regularized
square root as in A10 (V6), gives for either sign of elapsed time
$$
 |\mathcal E_j'|\lesssim_j \mathcal B\mathcal E_j+
                    \|P^j\|_2+\|C^j\|_2
 \quad\text{a.e.}
$$
The boundary error at spatial cutoff radius $D_0$ is bounded
by $C_j D_0^{-1}\int_I\|\mathcal U^j\|_2^2dt$ before taking the
limit. All these norms are finite on each fixed smooth graph.

Set $\mathcal E=\sum_{j=0}^m\Lambda^{-j}\mathcal E_j$,
$Z=\sum_{b=0}^m\Lambda^{-b}\|\mathbf D^b\Theta\|_6$.
For $0\le d\le m$, spatial homogeneous Sobolev gives
$\|\mathbf D^d w\|_6\lesssim_m\Lambda^d\mathcal E$. At $d=0$
use $dw$ in $L^2$. For $d\ge1$ the ordinary spatial derivative
of the components costs $\|\mathbf D^{d+1} w\|_2+
C_m\|\mathbf\Gamma\|_\infty\|\mathbf D^d w\|_2$, with
$\|\mathbf\Gamma\|_\infty\lesssim_m\Lambda$ by (B6).
Thus Hölder with spatial exponents $6,6,6$ gives
$$
 |\mathcal E'|\lesssim_m(\mathcal B+Z^2)\mathcal E+
       \sum_{j=0}^m\Lambda^{-j}\|\mathbf D^jG\|_2,\qquad
 \int_I(\mathcal B+Z^2)\,dt\lesssim_m1 . \tag{V3}
$$
For the last estimate use (B5) and $|I|^{1/3}\|Z\|_{L^3_I}^2$
from (B7). No absorption depending on $m$ or $K_H$ is needed.

To identify the energy, expand $\mathbf D^j d(a_*z)$ by the
product rule. A term with $d$ ordinary derivatives on $z$ has
coefficient order $j+1-d$ counting $\mathbf\Gamma$ as order one.
For $d\ge1$ this costs $C_m\Lambda^{j+1-d}$ in $L^\infty$.
For $d=0$ put one positive-order factor of order $b$ in $L^3$
at cost $C_m\Lambda^{b-1}$ by (B6) and use
$\|z\|_6\lesssim\|dz\|_2$. This saves exactly one power.
The reverse expansion of $\partial^j d(a_*^{-1}w)$ uses covariant
derivatives of $w$ and the same connection count, with
$\|w\|_6\lesssim\mathcal E_0$. Thus $\mathcal E\simeq_m A_m$
on each slice. Integrating (V3) proves (V1).

## Passing to differences

Suppose smooth solutions
$\phi^\theta=c+p\cdot(t,x)+f^\theta$ for $0\le\theta\le1$
on this one interval satisfy (B1)–(B2) uniformly with $p,c$
fixed. Suppose the perturbation data $F^\theta=F^0+\theta E$
are affine in $\theta$ and for $0<h\le1-\theta$
$$
 \|r^{\theta+h}-r^\theta\|_{C_I L^2}
          \le C h\|r[E]\|_2,\qquad r[E]=(E_1,\partial_x E_0),
          \qquad r^\theta=df^\theta. \tag{V4}
$$
This is the low comparison from A13 or A10, taken before using
any high difference estimate. We claim
$$
 \boxed{\displaystyle
 \sum_{j=0}^m\Lambda^{-j}
   \|\partial^j(r^1-r^0)\|_{C_I L^2}\lesssim_m J_m(r[E]) .}
 \tag{V5}
$$

Set $z=f^{\theta+h}-f^\theta$, $\delta r=dz$, $q=p+r^\theta$.
On the initial face, for every spatial order $b\le m$,
$\|\partial_x^b\delta r(0)\|_2\le h\Lambda^b J_m(r[E])$.
For a mixed jet of order $j\ge1$ use the expression derived
from (B1),
$$
 \sum A(q)\prod_{\ell=1}^d\partial_x^{\alpha_\ell}r,\qquad
 |\alpha_\ell|\ge1,\quad\sum_\ell|\alpha_\ell|=j . \tag{V6}
$$
Subtract the two expansions. Put one differenced jet in $L^2$,
or the order-zero difference in $L^2$ when the coefficient
changes. Coefficients from the solved equation have denominators
given by powers of $1+|W|^2$. The other factors cost
$C_m\Lambda^{j-b}$ by (B6), with $b$ the order of the difference.
Therefore $A_m(z,0)\lesssim_m hJ_m(r[E])$, including all time
slots. This replaces the use of the Fourier support of the
increment in [A10 (D4)](A10-01-path.md).

At **fixed** $\Lambda$, interpolate (V4) with the individual
$C_IH^H$ bounds in (B2) to obtain
$\|\delta r\|_{C_I H^{m+4}}\lesssim_{m,\Lambda}h^{3/4}$
since $H\ge4(m+4)$ and $\|r[E]\|_2\le 2K$.
Subtract (V6) and use Sobolev embedding to get the same small
factor in $C_I(L^2\cap L^\infty)$ for every mixed derivative
through $m+1$. In particular for small $h$ the entire segment
$q+b\delta r$, $0\le b\le1$, is timelike with uniform margin.
This uses no convexity of the timelike region.

Write $\mathcal F(q)=Q^{-1/2}q^\sharp$, so
$D\mathcal F(q)=Q^{-1/2}\mathbf g^{-1}$. Subtract the two divergence
equations exactly,
$$
 \mathcal L^{\phi^\theta} z=-\partial_\alpha\mathcal R^\alpha,
 \qquad
 \mathcal R=\int_0^1(1-b)D^2\mathcal F(q+b\delta r)
                                   [\delta r,\delta r]\,db .
$$
The plane source of A10 (D2), (D5) vanishes. Differentiation
through order $m+1$ preserves two differences, differentiated
or undifferentiated. Put one in $L^2$, the other in $L^\infty$.
The coefficient and connection jets are bounded at this fixed
$\Lambda$, uniformly in $\theta,h$ by (B6). Consequently
$$
 \sum_{j=0}^m\Lambda^{-j}
   \|\mathbf D^j(\partial_\alpha\mathcal R^\alpha)\|_{L^1_I L^2}
       \lesssim_{m,\Lambda}h^{3/2}. \tag{V7}
$$
This is the step of A10 (D6) that only requires high bounds on
the individual solutions. Apply (V1), sum over $1/h$ equal
steps with $1/h$ integral and let $h\downarrow0$ first. The
error $C_{m,\Lambda}h^{1/2}$ disappears. The surviving constant
is the uniform constant of (V1) and the initial jet count. Taking
separate suprema over the finitely many orders costs at most
$m+1$. This proves (V5) without parameter differentiability or
an exchange of the subdivision limit with a frequency or cell sum.
