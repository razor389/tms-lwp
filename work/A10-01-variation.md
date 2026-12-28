# A10-01 · Higher difference estimates for data in one frequency ball

21 December 2026 · [Background](A10-01-background.md) · [Data path](A10-01-path.md) · [Tail](A10-01-tail.md) · [Result](A10-01.md)

The issue in replacing $a_i$ by $c_i$ in [A10](A10.md) is the
high output from a very small increment. We first work on a
single exact smooth graph satisfying [B1–B7](A10-01-background.md)
with initial perturbation slope supported at $|\xi|\le 2\Lambda$,
$\Lambda\ge1$, on $I=[-1,1]$.
Put $q=d\phi$, $a=Q^{-1/2}$ and
$\mathcal L^\phi v=\partial_\alpha(a\mathbf g^{\alpha\beta}
\partial_\beta v)$. For smooth real $v$ with its mixed derivatives
through every finite order, including order zero, continuous
in spatial $L^2$, let
$\mathcal L^\phi v=G$. Write $\partial^j$ for all ordinary spacetime
derivatives of order $j$, $d$ for the differential and define
$$
 A_M(v,t)=\sum_{j=0}^M\Lambda^{-j}\|\partial^j dv(t)\|_{L^2_x},
 \qquad M=0,1,\ldots .
$$
We claim
$$
 \boxed{\displaystyle
 \sup_I A_M(v,t)\lesssim_M A_M(v,0)+
     \sum_{j=0}^M\Lambda^{-j}\|\mathbf D^j G\|_{L^1_I L^2_x}.}
 \tag{V1}
$$
The initial expression includes time derivatives to be estimated
from the exact data. No norm of the undifferentiated height enters.
All constants are uniform in $\Lambda$ and higher background
norms, at the single smallness threshold of (B1)–(B7).

## Normal variation and commutation

Set $w=av$. For the upward normal $\nu$ and constant ambient
vertical unit vector $Z$, write $Z=X_*U+a\nu$ with
$U=\mathbf g^{-1}q$. Differentiating with
$\bar{\mathbf D}_\mu X_\lambda=
\mathbf\Gamma^\rho_{\mu\lambda}X_\rho+\Theta_{\mu\lambda}\nu$
and $\bar{\mathbf D}_\mu\nu=-\Theta_\mu{}^\lambda X_\lambda$
gives $\mathbf D_\mu U^\lambda=a\Theta_\mu{}^\lambda$ and
$\partial_\mu a=-\Theta_{\mu\lambda}U^\lambda$.
The normal and tangent parts of commuting two ambient derivatives
on $X_\lambda$ give Codazzi and Gauss in
[the graph convention](../notes/notation.md). Thus
$\mathbf D^\mu\Theta_{\mu\lambda}=0$ by minimality and
$\mathbf R_{\alpha\beta\gamma\delta}
 =\Theta_{\alpha\gamma}\Theta_{\beta\delta}
 -\Theta_{\alpha\delta}\Theta_{\beta\gamma}$. Hence
$$
 \begin{aligned}
 \square_{\mathbf g}a&=-a\mathcal V,\qquad
 \mathcal V=\Theta_{\alpha\beta}\Theta^{\alpha\beta},\\
 \mathcal L^\phi v
   &=\sqrt Q\,\mathbf D_\alpha(a^2\mathbf D^\alpha v)
     =\square_{\mathbf g} w-v\square_{\mathbf g}a
     =\square_{\mathbf g}w+\mathcal V w .
 \end{aligned} \tag{V2}
$$
This calculation uses original coordinates with $\sqrt Q a=1$.
$\mathcal V$ is signed. The translation $v=1$ checks the pointwise
identity without satisfying the global $L^2$ hypothesis.

Put $\mathcal U^0_\alpha=\partial_\alpha w$ and
$\mathcal U^{j+1}_{\alpha,\mu A}=\mathbf D_\mu\mathcal U^j_{\alpha,A}$
with $A$ the ordered list of previous derivative indices.
Define $P^j_A=\mathbf D^\alpha\mathcal U^j_{\alpha,A}$
and $C^j_{\beta\alpha,A}=\mathbf D_\beta\mathcal U^j_{\alpha,A}
-\mathbf D_\alpha\mathcal U^j_{\beta,A}$.
Then $P^0=G-\mathcal Vw$, $C^0=0$. In a normal frame
at the point of commutation,
$$
 \begin{aligned}
 P^{j+1}_{\mu A}-\mathbf D_\mu P^j_A
  &=\mathbf g^{\alpha\rho}[\mathbf D_\rho,\mathbf D_\mu]
               \mathcal U^j_{\alpha,A},\\
 C^{j+1}_{\beta\alpha,\mu A}-\mathbf D_\mu C^j_{\beta\alpha,A}
  &=[\mathbf D_\beta,\mathbf D_\mu]\mathcal U^j_{\alpha,A}
    -[\mathbf D_\alpha,\mathbf D_\mu]\mathcal U^j_{\beta,A}.
 \end{aligned}
$$
Each bracket $[\mathbf D_\rho,\mathbf D_\mu]$ replaces each
covariant index $i$ in turn by $\sigma$ with coefficient
$-\mathbf R^\sigma{}_{i\rho\mu}$, including every index in $A$.
For instance $P^1_\mu=\partial_\mu(G-\mathcal Vw)+
\mathbf{Ric}^\sigma{}_\mu\partial_\sigma w$, with
$\mathbf{Ric}_{\mu\nu}=-\Theta_\mu{}^\gamma\Theta_{\gamma\nu}$.
Expanding by induction before taking positive component norms gives
$$
 |P^j|+|C^j|\lesssim_j|\mathbf D^j G|+
 \sum_{b+c+d'=j}
 |\mathbf D^b\Theta|\,|\mathbf D^c\Theta|\,|\mathbf D^{d'}w| .
 \tag{V3}
$$
The $d'=0$ terms include the potential derivatives. A curvature
term introduced at order $j+1$ multiplies $\mathcal U^j$ and
has $d'=j+1$. No derivative is taken on a frame in this step.

## Full frame current

For each ordered $j$-tuple of columns from (B7) let $F$ be the
one-form obtained by contracting only the $A$ slots of $\mathcal U^j$.
Let $K_{\rho\alpha}$ be the sum replacing one column at a time
by its $\mathbf D_\rho$ derivative. Then
$$
 \mathbf D^\alpha F_\alpha=P^j[Y]+\mathbf g^{\alpha\rho}K_{\rho\alpha},
 \quad (dF)_{\beta\alpha}=C^j_{\beta\alpha}[Y]+K_{\beta\alpha}-K_{\alpha\beta},
 \quad |K|\lesssim_j B^2|\mathcal U^j| .
$$
Thus the skew part is retained. For $j=0$ use $F=dw$.
With $S[F]=F\otimes F-\tfrac12\mathbf g\,\mathbf g^{-1}(F,F)$
take $J^\alpha=-\sum_F S[F]^\alpha{}_\beta Y_0^\beta$.
Differentiating the two terms of the stress gives
$$
 \mathbf D_\alpha J^\alpha
 =-\sum_F\left((\mathbf D^\alpha F_\alpha)F(Y_0)
 +F^\alpha(dF)_{\alpha\beta}Y_0^\beta+
 \tfrac12 S[F]^{\alpha\beta}{}^{(Y_0)}\pi_{\alpha\beta}\right).
 \tag{V4}
$$
Indeed the scalar trace derivative subtracts
$F^\alpha\mathbf D_\beta F_\alpha$. Here
$\,{}^{(Y_0)}\pi_{\alpha\beta}=\mathbf D_\alpha(Y_0)_\beta+
\mathbf D_\beta(Y_0)_\alpha$. With (G1) and $T^\flat=-n\,dt$,
$$
 \mathcal E_j^2=\int\sqrt Q\, J^0dx
   =\sum_F\int_{\Sigma_t}S[F]\big(T,Y_0\big)\,d\mu_g
   \simeq_j\|\mathcal U^j\|_2^2 . \tag{V5}
$$
Write $Y_0=cT+W$ with $W$ spatial.
Each integrand lies between $(c\pm|W|_g)S[F]\big(T,T\big)$, where
$2S[F]\big(T,T\big)=F(T)^2+|F|_{\Sigma_t}^2$ and $c-|W|_g$ is uniformly
positive. The bounded inverse frame recovers all slots.

Integrate (V4) over a time interval with volume $\sqrt Q\,dt\,dx$.
A cutoff at spatial radius $R$ costs at most
$C_jR^{-1}\int_I\|\mathcal U^j\|_2^2dt$ and disappears at infinity.
There are only the two time faces. The absolute integral of the
divergence on each slice with density $\sqrt Q$ is at most
$C_j\mathcal E_j(B^2\mathcal E_j+\|P^j\|_2+\|C^j\|_2)$ by
(B7) and Cauchy–Schwarz. Thus regularizing the square root by
adding a positive constant to its square and then taking the
constant to zero gives in either time direction
$$
 |\mathcal E_j'|\lesssim_j B^2\mathcal E_j+
                      \|P^j\|_2+\|C^j\|_2
 \quad\text{a.e.} \tag{V6}
$$
The integrated bound through zeros also gives absolute continuity.

## Derivative count

Let $\mathcal E=\sum_{j=0}^M\Lambda^{-j}\mathcal E_j$,
$Z_M=\sum_{b=0}^M\Lambda^{-b}\|\mathbf D^b\Theta\|_6$.
For $0\le d'\le M$ one has
$$
 \|\mathbf D^{d'}w\|_6\lesssim_M\Lambda^{d'}\mathcal E .
$$
At $d'=0$ use $\|w\|_6\lesssim\|\partial_xw\|_2$.
For $d'\ge1$ apply the same spatial inequality to components.
The right side costs
$C_M(\|\mathbf D^{d'+1}w\|_2+
\|\mathbf\Gamma\|_\infty\|\mathbf D^{d'}w\|_2)$ with
$\|\mathbf\Gamma\|_\infty\lesssim E\Lambda$ by (B3).
At the highest $d'$ the first term uses precisely $\mathcal E_M$.
Apply spatial Hölder $6,6,6$ in (V3), multiply (V6) by
$\Lambda^{-j}$ and sum. This gives
$$
 |\mathcal E'|\lesssim_M(B^2+Z_M^2)\mathcal E+
                      \sum_{j=0}^M\Lambda^{-j}\|\mathbf D^jG\|_2,
 \quad \int_I(B^2+Z_M^2)\,dt\lesssim_M E^2 . \tag{V7}
$$
The time integral uses (B4), $|I|=2$ and A7. Gronwall needs
no smallness depending on $M$.

Finally $\mathcal E(t)\simeq_M A_M(v,t)$ on each slice. Expand
$\mathbf D^j d(av)$ by the product rule. Each term is a product
of a derivative of $v$ of order $d'\le j+1$ and coefficient
factors of total order $j+1-d'$, counting $\partial^b\mathbf\Gamma$
as order $b+1$. This follows at each step from the connection
formula on all slots. For $d'\ge1$ place the coefficients
in $L^\infty$ at cost $C_M\Lambda^{j+1-d'}$ by (B3).
For $d'=0$ put one positive-order coefficient of order $b$ in
$L^3$ at cost $C_M E\Lambda^{b-1}$ and use
$\|v\|_6\lesssim\|dv\|_2$. This saves the required power of
$\Lambda$. Conversely expand $\partial^j d(a^{-1}w)$, replacing
ordinary derivatives of $w$ by covariant ones and connection
terms in the same induction. The undifferentiated $w$ uses
$\|w\|_6\lesssim\mathcal E_0$. This proves both comparisons
and hence (V1).
