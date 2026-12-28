# D12e · A smaller loss in the source estimate

22 December 2026 · [Kernel](D12-averages.md) · [Spatial testing](D12-transfer.md)

## 1. The estimate and its frequency sum

Use D12a–b, in particular $d=\eta r$, $r=2^{-j}$ and
$8d\le|J|$. Let $L$ be the last index with $d\mu_L\le1$.
Set
$$
 \mathfrak s_j=\mathfrak d_j+
       \sum_{j<l\le L}2^{(l-j)/2}\mathfrak d_l
                 +\eta^{-1/2}\mathfrak d_j(\eta) .
$$
We will show
$$
 Z_j^\iota\lesssim\mathcal I(J)\mathfrak s_j . \tag{1}
$$
The right side retains a contribution from each scale between
the spatial radius and the time thickness. The weighted sum
obeys
$$
\begin{aligned}
 \|(\mu_j^\sigma\mathfrak s_j)_{j\ge1}\|_{\ell^2}
     &\lesssim \mathcal B_\sigma(\eta) H_\sigma,\\
 \mathcal B_\sigma(\eta)
    &=1+\sum_{1\le n\le\log_2(1/\eta)}
                   2^{(1/2-\sigma)n}+\eta^{\sigma-1/2}
      \lesssim\eta^{-1/6}.
\end{aligned} \tag{2}
$$
Indeed the middle sum is a sum of translated sequences
$\Omega_{j+n}$ multiplied by the indicated powers. For the
last term use D11c (1). The uniform bound follows by putting
$\sigma=1/3$ in the positive sum. For fixed $\sigma>1/2$
it is bounded independently of $\eta$, with a constant
depending on $\sigma$. At $\sigma=1/2$ the displayed
majorant grows logarithmically.

The only term requiring a new estimate in D12b (8) is
the time profile derivative in the commutator. The
unweighted time integral of its absolute kernel can cost
a factor $\eta^{-1}$. We keep the cancellation of $k'$.

## 2. Dependence on the second endpoint

Fix a direction $e_c$. Write $\xi(P,R)=\Xi_c^0(P,R)$ for
a scalar component of D12a (7). Here $\xi$ denotes a
function of the two points. Decompose it by keeping the
partial frame at $R$ through level $j$, then its increments,
$$
\begin{aligned}
 r\xi_j&=\left((\partial_{e_c(P)}\pi)\Delta X+
              \pi(\bar e_c^{(j)}(R)-\bar e_c(P))\right)^0,\\
 r\xi_l&=\left(\pi(\bar e_c^{(l)}(R)-\bar e_c^{(l-1)}(R))\right)^0
                    \qquad(l>j),\qquad
 \xi=\sum_{l\ge j}\xi_l .
\end{aligned} \tag{3}
$$
Use $\mathcal W=\mathcal W(t,\tau)$ from D12b and put
$a_l=(r\mu_l)^{-1/2}$ for $l\ge j$. On $|\tau|\le3d$,
$|z|\le r$, $t,t+\tau\in J$, the bounds are
$$
\begin{aligned}
 |\xi_l|+\mu_l^{-1}|\partial_R\xi_l|
      &\lesssim a_l\mathcal W \qquad(l\ge j),\\
 \|\xi_l(P,R)\|_{L^2_x}
       +\mu_l^{-1}\|\partial_R\xi_l(P,R)\|_{L^2_x}
      &\lesssim r^{-1/2}\mathcal W^{1/2}\mu_l^{-1} b_l
                       \qquad(l>j).
\end{aligned} \tag{4}
$$
Differentiate at fixed $P$, then evaluate at fixed
$\tau,z$ with $y=x+z$. The $L^2$ estimate concerns
this last function of $x$.

For $l=j$ the value bound follows from the proof of
D12a (6). For its derivative apply (7) there to
$\partial_R X$. Its normal component relative to $v$
costs $C|q(R)-v|\lesssim\sqrt{r\mathcal W}$, and the
derivative of the partial frame at $R$ after projection
costs $C\mathcal W$ before division by $r$.
For $l>j$ use the two terms of D08a (8) after projection.
By D12a (5), (7) and the tail bound at $R$ they can be
written together as
$$
 r\xi_l=C_l(P,R)q_l(R),\qquad
 |C_l|\lesssim\sqrt{r\mathcal W},\qquad
 |\partial_R C_l|\lesssim \mu_l^{1/2} B_R .
$$
Indeed the normal term contains $s_l(R)-v$ and the Gram
difference is quadratic in $q_l(R)$ with smooth coefficients.
Here $C_l$ denotes the resulting row. Its derivatives involve
only first derivatives of $s_l,s_{l-1},Y_{l-1}$ and $q_l$
at $R$, bounded by D11a (4). Now use
$$
 \|q_l(t')\|_\infty+\mu_l^{-1}\|\partial q_l(t')\|_\infty
       \lesssim\mu_l^{-1/2}B_R,\qquad
 \|q_l(t')\|_2+\mu_l^{-1}\|\partial q_l(t')\|_2
       \lesssim\mu_l^{-1} b_l .
$$
This proves (4). In particular no second derivative of
the frame has occurred.

For $R_0=(t,y)$ write $\delta\xi_l=\xi_l(P,R)-\xi_l(P,R_0)$.
Integrate (4) along the vertical segment or take the two
values. For $\tau\ne0$ the integral of $\mathcal W(t,s)$
between $0$ and $\tau$ is at most $Cd\mathcal W(t,\tau)$
by the definition of $\mathcal A_d$. Cauchy–Schwarz gives
the analogous bound for the square root. Thus the value
bounds in (4) hold for $\delta\xi_l$ with the additional
factor $\min(1,d\mu_l)$, including $\tau=0$.

## 3. Cancellation with the normalized mass

Write $dV=dV_{\mathbf g}(R)$ and set
$$
 \overline w(P)=m_{\psi_0}^{-1} B_{\psi_0}w(P),\qquad
 \mathcal C=\mathcal C_{c,\psi}-\alpha\mathcal C_{c,\psi_0}.
$$
By D12b (6)–(7) the full commutator is exactly
$$
 [e_c,\mathcal T] w(P)=
           \int\mathcal C(P,R)\big(w(R)-\overline w(P)\big)\,dV .
 \tag{5}
$$
Indeed $\int\mathcal C\,dV=m_{\psi_0} e_c\alpha$.
This accounts for both mass derivatives before estimation.
In the difference in (5) insert $w(P)$ and split each
difference into a spatial part and a time part,
$$
 w(R)-w(P)=S_z+T_{\tau,z},\quad
 S_z=w(t,x+z)-w(t,x),\quad
 T_{\tau,z}=w(t+\tau,x+z)-w(t,x+z).
$$
For $\overline w-w(P)$ use the same splitting under its
own positive normalized kernel, with independent
$\tau',z'$. By D11c, $\|S_z\|_2\lesssim\mathfrak d_j$ and
$\|T_{\tau,z}\|_2\lesssim\mathfrak d_j(\eta)$.
Terms of $\mathcal C$ with no $k'$ cost at most
$C\mathcal I(J)\mathfrak d_j$ after integration, as in
D12b §4.

It remains to bound the term
$(\iota/\eta)(K_\psi'-\alpha K_{\psi_0}')\xi$.
First consider the spatial part $S_z$ or its independent
average. Freeze $\xi$ at $R_0$. Its magnitude there is
$O(B_P^2)$ by D12a (6). Since $S_z$ and the independent
average do not depend on $\tau$, D12b (5) yields the cost
$C(\delta_p/\eta)\mathcal I(J)\mathfrak d_j$.
The smallness condition D12a (9) makes this acceptable.

For the variation of $\xi_j$ the extra factor in §2 is
$d\mu_j=\eta$, which cancels $\eta^{-1}$. For $l>j$ take
$S_{z'}$ at any fixed $|z'|\le r$, allowing also $z'=z$.
We have
$$
 \|\delta\xi_l\, S_{z'}\|_2
   \lesssim a_l\min(1,d\mu_l)\mathcal W(t,\tau)
                            \mathfrak d_l . \tag{6}
$$
To see this, split $w$ at the approximation $w^{[l]}$ of
D11b (3). It costs at most $C\mu_l^{1/2}B_P$ in $L^\infty$
and $\|w-w^{[l]}\|_2\lesssim\sum_{m>l} b_m$ by D11b (4)–(5).
Use the $L^2$ variation bound in §2 for the first product
and the pointwise one for the second. The factor from the
first product is $r^{-1/2}\mu_l^{-1/2}b_l=a_l b_l$.
The positive box majorant (4) of D12b allows all displacements
in the two kernels to be held fixed in this calculation.

Sum (6) against $\eta^{-1}$. For $j<l\le L$ its coefficient
is $2^{(l-j)/2}$. For $l>L$, $\mathfrak d_l\le\mathfrak d_j(\eta)$
and $\sum_{l>L}a_l\lesssim\sqrt\eta$. Thus after integrating
the boxes and $\mathcal W$, the spatial contribution costs
$C\mathfrak s_j\mathcal I(J)$.

## 4. The time differences

For the independent average of $T_{\tau',z'}$ in (5),
its spatial $L^2$ norm after averaging is at most
$C\eta\mathfrak d_j$. In fact at each $\tau'$ apply D12d
(2)–(3) with $l=j$ to the spatial kernel
$m_{\psi_0}^{-1}K_{\psi_0}\varrho$ with $M=C/d$.
Here $r|\partial_y\vartheta_{\rm sp}|\lesssim1$ and
$r|\partial_y\vartheta^0|\lesssim\delta_p\lesssim\eta$.
The spatial derivative of $\varrho$ costs $O(\delta_p)$
in $L^2$ and the normalizing mass is independent of $y$.
Integrate the time derivative of $w$ over length at most
$3d$ and then average in $\tau'$. Multiplication by the
integral of the absolute outer kernel costs at most
$C\eta^{-1}(B_P^2+\mathcal A_d(B^2)(t))$ by D12a (6)
and D12b (4) with $k'$ in place of $k$.
This contribution is bounded by $C\mathcal I(J)\mathfrak d_j$.

For $T_{\tau,z}$ in the outer integration and $j\le l\le L$
use the spatial kernel
$$
 \mathcal K_l(x,y)=
      (K_\psi'-\alpha K_{\psi_0}')\xi_l(P,R)\varrho(R)
$$
at fixed $t,\tau$. Put $\beta(y)=|\partial_y\varrho(t+\tau,y)|$.
By (4) and the same spatial bounds on the profiles,
$$
 |\partial_y\mathcal K_l|
 \lesssim \frac{a_l\mathcal W(t,\tau)}{dr^2}
   \big(\mu_l+(1+\delta_p/\eta)\mu_j+\beta(y)\big).
$$
Thus D12d (2) holds with $M=C d^{-1}a_l\mathcal W(t,\tau)$.
The kernel stays fixed
as the time argument of the input ranges from $t$ to $t+\tau$.
Thus D12d (3) gives
$$
 \left\|\int\mathcal K_l(x,y) T_{\tau,y-x}\,dy\right\|_2
 \lesssim d^{-1}a_l\mathcal W(t,\tau)\,
                      d\mu_l\mathfrak d_l .
$$
Restore $\eta^{-1}$ and integrate $\tau,t$, using
$\int_{J_h}\mathcal W\,dt\lesssim\mathcal I(J)$ at fixed
$\tau$. The coefficient on $\mathcal I(J)\mathfrak d_l$
is $C\eta^{-1} a_l d\mu_l=C2^{(l-j)/2}$.
For $l>L$ use instead (4) and
$\|T_{\tau,z}\|_2\lesssim\mathfrak d_j(\eta)$ before
integrating the box. The sum costs at most
$C\eta^{-1/2}\mathcal I(J)\mathfrak d_j(\eta)$.
These summable bounds justify passage from finite tails
in (3) to the full commutator.

This proves (1) by D12b (8). The undifferentiated source
and coframe terms there cost just $C\mathcal I(J)\mathfrak d_j$.
Together with D12d (8) and (2) here we conclude
$$
 W_\sigma\lesssim E_{\sigma,0}
       +\big(\delta_p+\mathcal B_\sigma(\eta)\mathcal I(J)\big)H_\sigma .
 \tag{7}
$$
This is an alternative to the absorption in D12c. The
coefficient is bounded using $\eta^{-1/6}$ uniformly in the
regularity range. The calculation gives an upper bound only.
It does not prove optimal dependence on $\eta$ for the source.
