# A18-01 · Vector fields for the two variations

22 December 2026 · [Signed residual](A18-01-identity.md) · [Waves](A18-01-waves.md) · [Estimate](A18-01-estimate.md) · [Result](A18-01.md)

Use [W1](A18-01-waves.md) with unit gradient data of order $r$.
Put $M(t)=B(t)+Z(\partial q,dz,dw)$, $\|M\|_{L^2_I}\lesssim1$.
We construct the field $V=V_z$ of (I3) so that with $E=E_z$
$$
 \boxed{\begin{aligned}
 &\|V\|_{X_s}+\|dV\|_{X_r}+\|E\|_{X_r}\lesssim1,\\
 &\|E\|_{L^1_I L^\infty}+\|E\|_{L^2_I H^{4/3}}
                      +\|\partial E\|_{L^2_I H^{1/3}}\lesssim1 .
 \end{aligned}} \tag{V1}
$$
All time slots of the derivative of the error are included.
The construction is linear in $z$ and the same one applies to $w$.

## Recursion in physical frequencies

Extend $U(q)$ smoothly with bounded derivatives off the
compact timelike range. Only its exact value at $q$ will
enter (I5)–(I6). Put $s_j=S_j q$, $t_j=S_j z$, $U_j=U(s_j)$,
$q_j=P_j q$, $z_j=P_j z$. Start with $V_0=0$ and for $j\ge1$
put
$$
 b_j=z_j-q_j(V_{j-1}),\qquad V_j=V_{j-1}+U_j b_j,\qquad
 E_j=dV_j-U_j(dt_j-(ds_j)V_j). \tag{V2}
$$
Here $b_j$ is a scalar increment, unrelated to the optical
lapse. In $(ds_j)V_j$ the pairing is in the slope slot.
Omitting the height ball from $V$ keeps all costs in the
gradient. The seed error is $E_0=-U_0 dt_0$, with $dt_0$
here the derivative of the smoothed height $S_0 z$.
The sign in (V2) is the one from the full graph connection
$\mathbf\Gamma_a=U\otimes\partial_a q$.
As in [A14 (B4)](A14-01-background.md), derivatives on the
new frequency cancel. In each spacetime slot we get
$$
 \begin{aligned}
 E_j-E_{j-1}={}&(U_{j-1}-U_j)(dt_{j-1}-(ds_{j-1}) V_{j-1})\\
    &+(dU_j+U_j((ds_j)U_j))b_j-U_j q_j(dV_{j-1}).
 \end{aligned} \tag{V3}
$$
Indeed $db_j=dz_j-(dq_j)V_{j-1}-q_j(dV_{j-1})$.
Neither the smoothed coefficients nor the summands in (V2)
are assumed to be Fourier supported.

## Bounds for the recursion

In this section let $\lambda=2^j$ and
$|h|_{p,j}=\sum_{d=0}^2\lambda^{-d}\|\partial_x^d h(t)\|_p$.
A fixed finite number of component sums is understood. These
scaled norms obey the Leibniz inequalities by the product rule
and decrease with $j$ for a fixed function. Use
$$
 e_j=\lambda^s\|(q_j,z_j)\|_{C_I L^2}
                +\lambda^r\|P_j(\partial q,dz)\|_{C_I L^2},
       \qquad j\ge1,\qquad \|(e_j)\|_{\ell^2}\lesssim1 .
$$
The height term follows by spatial inversion. In the following
table $h$ is $q_j,z_j,b_j$ or $U_j-U_{j-1}$ and $L$ is
$s_j,t_j,U_j$ or $V_j$ (also with index $j-1$). Only $t_j$
is exempt from the undifferentiated bound in the last row.
$$
 \begin{array}{ll}
 |h|_{\infty,j}\lesssim\min(\lambda^{-1/4},\lambda^{-\sigma}M),
  &|h|_{2,j}\lesssim\lambda^{-s}e_j,\quad
   |dh|_{2,j}\lesssim\lambda^{-r}e_j,\\
 |dL|_{\infty,j}\lesssim\min(\lambda^{3/4},\lambda^\omega M),
  &|\partial^2 L|_{2,j}\lesssim\lambda^{1-r},\\
 |L|_{\infty,j}\lesssim1\quad(L\ne t_j),
  &|dL|_{2,j}\lesssim1 .
 \end{array} \tag{V4}
$$

First, for the original blocks and partial sums, these are
Bernstein, (W1), and inversion of one spatial derivative on
annuli. For the two time derivatives note that
$Pq_c=Pz=0$ by (I4). In the solved equation for $\partial_{tt}$
every other second derivative is spatially differentiated
first data $\partial q,dz$, multiplied by $G^{ab}/G^{00}$.
These coefficients act on $H^{r-1}$ by slice duality from
[A16 (P1)–(P2)](A16-01-products.md).
The drift is an $L^2$ product by $H^r\subset L^4$.
Thus $\partial^2(q,z)$ is uniformly bounded in $C_I H^{r-1}$
before smoothing. Applying $S_j$ gives the required
$\lambda^{1-r}$, including the two extra scaled spatial
derivatives. Smooth functions of $s_j,s_{j-1}$ satisfy
the same low estimates by the chain rule. For the second
derivative use $|ds_j|_{4,j}\lesssim1$ for the two first
derivatives. The difference $U_j-U_{j-1}$ equals $q_j$
times such a smooth coefficient by integration along the
line segment of the extended function. In its first derivative
the cost $\lambda^{-s}e_j\lambda^{3/4}$ fits $\lambda^{-r}e_j$.

Here are details for $V_j$. Put $D_j=U_j\otimes q_j$ so
$V_j=(1-D_j)V_{j-1}+U_j z_j$. The previous coefficient
in each undifferentiated scaled norm is at most
$1+C\lambda^{-1/4}$ by expanding the identity separately.
Iteration yields $|V_j|_{\infty,j}\lesssim1$ since
$\sum_{j\ge1}2^{-j/4}<\infty$. Also
$|dD_j|_{\infty,j}+|d(U_j z_j)|_{\infty,j}
\lesssim\min(\lambda^{3/4},\lambda^\omega M)$
by the first derivative block estimates. Iterating the
differentiated equality with the same summable amplification
gives the $dV_j$ supremum bounds by geometric sums.
Consequently $b_j$ has all the high bounds in (V4),
since $q_j(dV_{j-1})$ costs at most
$C\lambda^{-s+3/4}e_j$ in the scaled $L^2$ norm.
This proves also
$$
 |V_j-V_{j-1}|_{2,j}\lesssim\lambda^{-s}e_j,\qquad
 |d(V_j-V_{j-1})|_{2,j}\lesssim\lambda^{-r}e_j . \tag{V5}
$$
In particular $|dV_j|_{2,j}$ stays bounded.

For two derivatives, both $D_j$ and $U_j z_j$ cost
$C\lambda^{1-r}$ in the scaled $L^2$ norm after differentiation.
Use the second derivative bounds for $S_j,S_{j-1}$ above and
the $L^4$ bounds for first derivatives. In $\partial^2 V_j$
the cross terms cost
$C|dD_j|_{2,j}|dV_{j-1}|_{\infty,j}
\lesssim \lambda^{-r}e_j\lambda^{3/4}\lesssim1$.
The old second derivative still has factor $1+C\lambda^{-1/4}$,
so iteration gives $|\partial^2 V_j|_{2,j}\lesssim\lambda^{1-r}$.
This closes (V4) without a bound on an unsmoothed Hessian in
a positive Sobolev space.

## Summing, including outputs above the input

At output $k$, the scaled derivatives in (V5) give for
orders $a=s$ on $V$ and $a=r$ on $dV$ the respective kernels
$$
 2^{a(k-j)}\min(1,2^{-2(k-j)})e_j . \tag{V6}
$$
Both are summable kernels acting on $\ell^2$ after the
time supremum at each output. Thus $V=\lim_j V_j$ and
$dV$ have the first two path bounds in (V1). For fixed
smooth Sobolev data the construction also converges with
all fixed derivatives. In fact $D_j,U_j z_j$ and their
fixed derivatives are rapidly decreasing in $j$ in supremum
and $L^2$ norms on that graph by smooth persistence, so
iteration at each order converges. This justifies the
classical identities. The higher bounds enter no estimate.

Now (V3) and (V4) give
$$
 \begin{aligned}
 \|E_j-E_{j-1}\|_\infty &\lesssim\lambda^{\omega-\sigma} M^2,\\
 |\partial(E_j-E_{j-1})|_{2,j}
     &\lesssim\lambda^{\omega-r} M .
 \end{aligned} \tag{V7}
$$
For the first line pair the high supremum with a low derivative
supremum. For the second, a differentiated high factor times a
low derivative costs $\lambda^{-r}e_j\lambda^\omega M$.
A high factor times a low second derivative costs
$\lambda^{-\sigma} M\lambda^{1-r}$. If two low first
derivatives remain, put the high factor in the scaled
$L^2$ norm and the two derivatives in the scaled supremum
norms, one at $\lambda^\omega M$ and one at $\lambda^{3/4}$.
The cost $\lambda^{-s}e_j\lambda^{\omega+3/4} M$
also fits the second line.

The seed and its first derivative have the required bounds
by the estimates for $S_0$. The exponent $\omega-\sigma=-2/9$
is negative. Interpolating the second line of (V7) at
order $1/3$ costs $\lambda^{1/3+\omega-r}=\lambda^{-1/36}$.
Integration in $L^2_I$ and absolute summation therefore
give the full derivative assertion. By (I3), (V6) and
(P1), $E$ is bounded in $X_r$, which handles the ball
for $L^2_I H^{4/3}$. This proves (V1).
