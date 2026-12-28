# D17d · Solution, comparison and weak uniqueness

22 December 2026 · [Claim](D17-geometry.md) · [Potential](D17-potential.md) · [Scalar evolution](D16-energy.md)

## 1. Free propagation and integrable forcing

Keep D17a §1. Write $P=\varrho\square_{\mathbf g}$,
$B_{\mathcal V}=\varrho\mathcal V$ and denote by $U(t,s)$
the free scalar propagation on canonical states. In this
part $G$ is a density source. Denote by $\mathcal T G$
the scalar height solving $Pz=G$ with zero data at $s_0$.
Then
$$
 \mathcal X_K(\mathcal T G)\lesssim\|G\|_{\mathcal N_K} . \tag{1}
$$
For the $S'$ part this is D16a (2). For the other part
we can use $L^1_K H^{-1/2}$ by $L^{4/3}\subset H^{-1/2}$.
Indeed the state is
$$
 Z_{\mathcal T G}(t)=\int_{s_0}^t U(t,r)(0,-G(r))\,dr . \tag{2}
$$
For smooth sources this follows from D16a (4)–(5).
For each $r$ apply D16a (2) to the free state on all
of $K$. Restricting the state and its height to the
times that use this $r$ decreases each output norm.
Minkowski gives (1) for these sources. The backward
integral uses the opposite sign. This argument restricts
the output after propagation, with no differentiation
of a time indicator. Density gives (2) for integrable
$H^{-1/2}$ sources with continuous canonical traces.

Both constructions agree in $\mathcal H^0$ by D16d (4),
since $S'\subset L^1_KH^{-1}$ by $H^1\subset L^5$.
Taking the infimum over decompositions proves (1).
In all cases $Z_{\mathcal T G}\in C_K\mathcal H^{1/2}$.
An additional density source in $S_0'$ can be included
separately at cost $h^{3/56}\|G\|_{S_0'}$ by D16a (2).
None of these bounds commutes the source through the
metric.

## 2. Smooth solutions and absorption

Start with smooth Sobolev data. By D17a (5) it suffices
to solve $(P+B_{\mathcal V})w=0$ with the normal data
given by D17b (2). For existence at fixed smoothness
adjoin the height row $\partial_t w=(dw)_0$ to the
first order system D16a (6). The added source in the
top derivative row is $-\mathcal V w/H^{00}$. The
symmetrizer there augmented by the identity on the
height gives, for each integer $m\ge0$, a positive
energy comparable to $\|(dw,w)\|_{H^m}^2$ whose
absolute derivative is at most $C_{m,q}$ times the
energy. Indeed only bounded coefficients and their
derivatives through order $m$ occur in the added
products. The constants here can use higher norms.

For the construction smooth the data and regularize the
principal part as in D16a §3, keeping these bounded
zeroth order rows. The same uniform estimates hold
at every order, by the commutator there. The residuals
from the principal cutoffs at frequency $R$ tend to
zero in $C_KL^2$ at rate $O_q(R^{-1})$ times the
uniform $H^2$ bound. The order zero estimate on
differences, then interpolation, gives a solution at
every smooth order. The exact height and gradient
rows in the limit give the required compatibility.

Let $Z_y(t)=U(t,s_0)Z_w(s_0)$. The equation now reads
$$
 w=y-\mathcal T(B_{\mathcal V}w). \tag{3}
$$
Equations (1) and D17c (8) at $\sigma=1/3$ give
$$
 \mathcal X_K(w)\le C\|Z_w(s_0)\|_{\mathcal H^{1/2}}
        +C h^{2/3}\varepsilon^2 \mathcal X_K(w).
$$
Choose $c_*$ also so that $C c_*^2\le1/2$. Absorb the
last term. Reapply (1) and D17c (8) to (3) at the
desired $\sigma$ to estimate the difference. D17b (3)
now gives D17a (1). The smallness was imposed at the
lowest order only. By (4) of D17c one may also use the
single source space $S'$ throughout at $\sigma=1/3$.

## 3. Completion and the uniqueness class

Approximate $D$ in $\mathcal H^{1/2}$ by smooth Sobolev data
on the same graph. The estimates on differences give
convergence in all four continuous trace norms of D17b (3)
at $b=1/2$ and in $S,S_0$. The heights in these limits
agree in distributions. All equations and the trace
transformations pass to the limit, since the background
is fixed and smooth. This proves existence with D17a (1).
The same argument also estimates the vertical spacetime
norms by multiplication by $a^{-1}$.

In fact suppose only
$$
 P_V v=0\quad\hbox{in distributions},\qquad
 v\in L^1_{\rm loc}(K^\circ,L^2_x). \tag{4}
$$
Then $w=av$ satisfies $Pw=-B_{\mathcal V}w$, and the
right side belongs to $L^1_{\rm loc}(K^\circ,L^2_x)$ by
smooth Sobolev regularity of this graph. Apply D16f (2),
(7) on each compact interior interval. The recovered
states agree on overlaps by distributional equality and
continuity. From any fixed interior time $s$ we have
$$
 Z_w(t)=U(t,s)Z_w(s)+
         \int_s^t U(t,r)(0,B_{\mathcal V} w(r))\,dr . \tag{5}
$$
The momentum source is positive in this formula because
the right side of the scalar equation has a minus sign.

D16a (7) at order zero gives a uniform bound on compact
interior intervals containing $s$ by Gronwall in either
direction, with growth at most
$C\exp(C\int_K\|B_{\mathcal V}(r)\|_\infty\,dr)$.
This is finite on the fixed graph. Thus the integral
in (5) has an integrable state input on all of $K$.
Strong continuity of $U$ at order zero extends the state
to both faces. D17b (3) gives the continuous order-zero
vertical traces. Formula (5) now holds from every $s\in K$,
by continuity and the composition law.

Apply the same inequality to a difference with zero
recovered data at $s_0$. It vanishes. Consequently every
solution of (4) with the prescribed recovered data
of order one half agrees with the completion above.
Only this qualitative uniqueness step uses the possibly
large supremum norm of the potential. Neither a rough
metric limit nor uniqueness for the nonlinear graph is
deduced here.
