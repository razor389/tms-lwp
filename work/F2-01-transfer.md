# F2-01 · From a graph average to a spatial multiplier

21 December 2026 · [Main argument](F2-01.md) · [Frame equations and averages](F2-01-frame.md)

Use (F1)–(F12) of the frame calculation on $I$, $X=X_I\le1$,
$s=3/4$, $h=2^{-j}$, $D=1+X+\lambda\|np_+\|_{L^1_I L^\infty_x}$.
For an array $F$ write
$$
 \mathcal N(F)=\sup_I\|F(t)\|_2+
 D^{-1/2}\sup_\tau\left(\int w_\lambda(v-\tau)
 \mathcal G_v(\mathcal U(F))\,dV_{\mathbf g}\right)^{1/2}.
$$
Here $\mathcal U$ reconstructs with the full orthonormal coframe on both
indices. The integral is over the spacetime slab. All estimates for the
first term hold independently of the phase. We will prove for any fixed
smooth $\psi$ supported in $|z|\le 2$ with $\int_{\mathbb R^3}\psi\,dz=0$,
$$
 \begin{aligned}
 P_h^\psi f(t,x)&=\int\psi(z) f(t,x+hz)\,dz,\\
 h^{-s}\mathcal N(P_h^\psi f)&\le l_j+C\sqrt X\,\Omega_j
 \quad (h\le c_* |I|),\qquad \|l\|_{\ell^2}\le C\epsilon .
 \end{aligned} \tag{T1}
$$
The sequence $l$ may change from line to line. Constants are uniform
for a bounded set of profiles in $C^\infty$ on this fixed ball. Only
finitely many seminorms are needed. The envelope $\Omega$ from (F5)
still contains the unknown time suprema of the ordinary Fourier blocks.

## Time traces of the errors

In graph coordinates
$$
 -\partial_t v\ge (n-|\beta_{\rm sh}|_g)\sigma
      -|\beta_{\rm sh}|_g\,p_+/(r+\sigma)\ge c-C n p_+ .
$$
This uses $n-|\beta_{\rm sh}|_g\gtrsim1$ and the two-sided normalization.
Integrate $cw_\lambda(v-\tau)\le-\partial_t W_\lambda(v-\tau)+C\lambda n p_+$
at fixed $x$. Hence $\sup_{\tau,x}\int_I w_\lambda(v-\tau)\,dt\lesssim D$.
All contractions in $\mathcal G_v$ are bounded and $\sqrt Q\simeq1$.
For either half $I'$ of $I$, $h\le |I'|$ and any array $E$,
$$
 \mathcal N_{I'}(E)\lesssim
 \left\|\sup_{t\in I'} |E(t,\cdot)|\right\|_2
 \lesssim h^{-1/2}\left(\|E\|_{L^2_{t,x}}+h\|\partial_t E\|_{L^2_{t,x}}\right).
 \tag{T2}
$$
Use $D$ for the whole slab on the left, and $I'$ for the norms on the right.
For the second inequality average the squared scalar value over an interval
of length $h$ containing the point, then integrate the derivative of the
square and apply Cauchy–Schwarz. This is a vertical trace, with no spatial
regularity condition on the level sets. Set
$$
 \mathcal D_j(E)=h^{-s-1/2}(\|E\|_{L^2_{t,x}}+h\|\partial_t E\|_{L^2_{t,x}}).
$$

## A scalar reproducing formula

Fix $P=(t,x)$ in the first half and freeze $M=Z^{(j)}(P)$.
Write $\widehat Z_a=M^\alpha_a\partial_\alpha$ for the **constant**
differential operators on $R=(t',y)$,
$\widehat g^{-1}=M m^{-1}M^T$ and
$\widehat\Box=m^{cd}\widehat Z_c\widehat Z_d$.
Denote the divergence and curl lists of $\mathcal P_{\widehat Z} f$
by $\widehat H_b,\widehat C_{dab}$. Then
$$
 \widehat\Box f_{ab}=\widehat Z_a\widehat H_b+
 m^{cd}\widehat Z_c\widehat C_{dab},\qquad
 (\widehat H,\widehat C)=\mathcal S+\mathcal L(M-Z(R),\partial f(R)).
 \tag{T3}
$$
Here $\mathcal L$ is just the bilinear contraction in $\mathcal P$.
Constancy of the frozen derivatives gives the first equality directly.
In particular both temporal roots enter the same scalar convolution.

For dimensionless variables $(u_0,z)\in\mathbb R\times\mathbb R^3$ put
$a=\widehat g^{00}<0$, $b^i_*=\widehat g^{0i}/a$ and
$C_*=(b_*b_*^T-(\widehat g^{ij}/a)_{ij})^{1/2}$, positive definite.
A future fundamental solution smoothed in space is
$$
 E_M(u_0,z)=\mathbf1_{u_0>0}\frac{u_0}{4\pi a}
 \int_{\mathbb S^2}\psi(z-u_0 b_*+u_0 C_*\omega)\,d\omega .
$$
Indeed the operator divided by $a$ is
$(\partial_{u_0}+b_*\cdot\partial_z)^2-(C_*^T\partial_z)^2$.
The spatial Fourier transform of the spherical mean gives
$e^{-iu_0 b_*\cdot\xi}\sin(u_0|C_*^T\xi|)/(u_0|C_*^T\xi|)$,
with the continuous value at zero. The derivative jump gives
$\widehat\Box E_M=\delta_0\psi$. On the second half use the past
formula replacing $\mathbf1_{u_0>0}u_0$ by $-\mathbf1_{u_0<0}u_0$.
With $\chi$ smooth, equal to one on $[-1,1]$ and zero outside $(-2,2)$, write
$$
 \widehat\Box(\chi E_M)=\delta_0\psi-\Psi_M .
$$
The profile $\Psi_M$ is smooth, supported where $1\le |u_0|\le2$ with
the chosen sign. The first derivatives of $\chi E_M$ are bounded piecewise
smooth functions with a possible jump at zero and no delta mass. All profiles
are spatially supported in a fixed ball, vary smoothly in $M$ near $I_4$,
and have **zero spatial integral at every time**, including the one-sided
limits. This last fact follows from $\int\psi=0$ and also holds for
parameter derivatives.

Testing (T3) against the scaled $\chi E_M$ twice by parts gives
$$
 \begin{aligned}
 P_h^\psi f(P)&=\int h^{-4}\Psi_M((R-P)/h) f(R)\,dR+\mathcal E_j(P),\\
 \mathcal E_j(P)&=h\int h^{-4} H_M((R-P)/h)
      \big(\mathcal S(R)+\mathcal L(M-Z(R),\partial f(R))\big)\,dR .
 \end{aligned} \tag{T4}
$$
Here $dR=dt'\,dy$, and $H_M$ acts by
$-(\widehat Z_a(\chi E_M))\widehat H_b-
m^{cd}(\widehat Z_c(\chi E_M))\widehat C_{dab}$
on the displayed pair of lists, with dimensionless derivatives.
Equivalently test with $h^{-2}(\chi E_M)((R-P)/h)$, which gives
$h^{-3}\delta(t'-t)\psi((y-x)/h)$ in the second derivative.
The kernels stay in $I$ on each chosen half, with one-sided formulas
at the outer endpoints. The identities can first be used on the open halves
and extended by continuity. No equation on a truncated graph was used.

## Estimating the derivative of the error

We claim
$$
 \mathcal D_j(\mathcal E_j)\lesssim l_j+\sqrt X\,\Omega_j,\qquad
 \|l\|_{\ell^2}\lesssim\epsilon^2\sqrt X . \tag{T5}
$$
Differentiate (T4) in $t$ **at fixed $R$**. The scaled derivative
$h\partial_t$ acts on the kernel argument, on its parameters or on the
explicit $M$ in $\mathcal L$. The jump of $H_M$ gives a spatial kernel
of size $Ch^{-3}$ at $t'=t$ in place of the normalized spacetime average.
All ordinary kernel derivatives on each side obey the same scaled support,
size and spatial smoothness estimates. From (F1)
$$
 h|\partial_t M|\lesssim\min(\sqrt h B(t),\epsilon h^{1/4}).
$$
Use the uniform bound for a parameter derivative of $H_M$ and retain
$\sqrt h B(t)$ for a derivative of $M-Z(R)$.
After the outside $h$ in (T4) the required spatial weight is $h^{-1/4}$.

For $\mathcal S$ the zero spatial integral is preserved by all these
kernel operations. At each fixed $t,t'$ a spatial average at scale $h$
on $P_k\mathcal S(t')$ costs at most
$C\min(1,2^{k-j})\|P_k\mathcal S(t')\|_2$ by subtracting the value
at $x$ for low inputs. This uses a uniform compact majorant before
taking $L^2_x$, also with $x$-dependent parameters. The factor
$2^{(j-k)/4}\min(1,2^{k-j})$ is summable. Each time average
$h^{-1}\mathbf1_{|t-t'|\le Ch}$ is bounded on $L^2_t$ uniformly in $j$,
and the jump is evaluation at $t'=t$. Thus (F3) gives the $l_j$ term.

For the frame difference write
$$
 B_j^\circ(t,t')=B(t)+B(t')+
    h^{-1}\int_{I\cap\{|u-t|\le Ch\}} B(u)\,du .
$$
On the support, $|M-Z(R)|\lesssim\sqrt h B_j^\circ$ by (F1)
along a coordinate path. This also bounds the scaled derivative
of the explicit difference. At fixed $t'$ put $g_k=P_k\partial f(t')$.
By (F5) and its derivative estimate $\|g_k\|_2\lesssim2^{k/4} a_k^*$.
For $k\le j$ the $h^{-1/4}$ weighted spatial bound is therefore
$C B_j^\circ 2^{(k-j)/4}a_k^*$. For $k>j$ split off
$Z(R)-Z^{(k)}(R)$ at cost $C 2^{-k/2}B(t')$.
Write $g_k=\operatorname{div}_y G_k$ with
$\|G_k\|_2\lesssim 2^{-k}\|g_k\|_2$ by the spatial annulus.
Integrate by parts on the term with $M-Z^{(k)}(R)$.
A derivative on the kernel costs $Ch^{-1}$ times the same difference
bound, and a derivative on $Z^{(k)}$ costs $C2^{k/2}B(t')$.
The tail, kernel and frame contributions are thus bounded in total by
$$
 C B_j^\circ\big(2^{(j-k)/4}+2^{3(j-k)/4}\big) a_k^* .
$$
The scaled derivative of the explicit $M$ satisfies the same estimate,
with only the kernel derivative needed for $k>j$. Average in $t'$ or
take $t'=t$. The resulting majorant for $B_j^\circ$ has $L^2_t$ norm
$O(\sqrt X)$ for each $j$. This proves (T5). All integrations by parts
can be done on finite input sums before the absolutely convergent bounds.
In particular the formula estimates the error without differentiating
a high input in time twice.

## Comparison with the graph kernel

Still at $M=Z^{(j)}(P)$, use
$$
 K_M(\theta)=|\det M|\Psi_M(M\theta),\qquad
 |\det M|=Q_j(P)^{-1/2}.
$$
The profiles have the sign and support required in (F7) for fixed $c_1$
large enough and small $\epsilon$. In evaluating
$\mathcal T_j[K_M] f(P)$ the parameter is frozen at the output point.
Let $k_{\rm flat}$ be the first kernel in (T4) and $k_{\rm raw}$ the
kernel of $B_j[K_M]$ in (F7), both written against $dR$, so the latter
includes $\sqrt{Q(R)}$. Then
$$
 |k_{\rm flat}-k_{\rm raw}|+
 h|\partial_t(k_{\rm flat}-k_{\rm raw})|
 \lesssim h^{-4}\mathbf1_{|R-P|\le Ch}\sqrt h\,B_j^\circ(t,t'). \tag{T6}
$$
For the argument comparison, set $D_j=(M\mathfrak e_j)(P)$ as a map
on ambient vectors. It satisfies $D_j(w,s_j(P)w)=w$, since $V_j^*$
is orthonormal. Thus $D_j\Delta X-(R-P)$ is the vertical column of
$D_j$ times
$$
 \phi(R)-\phi(P)-s_j(P)(R-P).
$$
The vertical column is exactly $(m^{-1}s_j(P))/Q_j(P)$, by
$M m^{-1}M^T s_j(P)=(m^{-1}s_j(P))/Q_j(P)$.
The scalar remainder is bounded by $Ch^{3/2} B_j^\circ$ by the path argument
of (F8). Its $t$ derivative at fixed $R$ is bounded by
$C\sqrt h B(t)$, using the tail at $P$ and $h|\partial_t s_j(P)|$.
For the density, $|q(R)-s_j(P)|\lesssim\sqrt h B_j^\circ$ and
$h|\partial_t Q_j(P)|\lesssim\sqrt h B(t)$.
All scaled derivatives of the frozen matrices in this first derivative
are uniformly bounded by (F1). Applying the mean value formula also to
the derivatives of the smooth profiles proves (T6).

The flat kernel has zero total mass. Subtracting the raw mass times
the normalized $\kappa$ kernel as in (F7) changes the right side of
(T6) only by adding the time average of $B_j^\circ$ in $t'$ to
$B_j^\circ$. Indeed the normalized kernel and its scaled derivative
are bounded by $Ch^{-4}\mathbf1_{|R-P|\le Ch}$ by (F1) and (F7).
The resulting difference kernel and its $t$ derivative both have zero
mass. Subtract $f(P)$ **after** each differentiation and apply (F5).
It follows that
$$
 \mathcal D_j\left(\int k_{\rm flat}(P,R)f(R)\,dR-
                   \mathcal T_j[K_M]f(P)\right)
 \lesssim\sqrt X\,\Omega_j . \tag{T7}
$$

Finally (F12) used a profile fixed independently of $P$. To apply it here,
smoothly cut off the matrix parameter to a small box about $I_4$, equal
to one on all occurring $M$. Extend periodically on a larger box.
Fourier expansion in the 16 real matrix entries gives profiles $K_\ell$
supported in the same fixed region with
$\|K_\ell\|_{C^1}\lesssim (1+|\ell|)^{-20}$ by integration by parts.
The corresponding scalar Fourier factors are bounded by one and multiply
$\mathcal T_j[K_\ell]f(P)$ **after** its formation, since (F7) is linear
in its profile. They commute with pointwise reconstruction and contractions.
Use real and imaginary parts, the triangle inequality and (F12).
No derivative of these outside factors enters the currents.
Equations (T2), (T4), (T5), (T7) now prove (T1).

## Changing components after a spatial projection

Let $A=A(q,Y)$ be one of the coefficients that turns $f$ into
$\Theta$ or $F^a=\Theta(\cdot,Y_a)$. For the ordinary spatial multipliers
of (B1), set $R_j=[P_j,A]f$. On each slice, including the bottom block,
$$
 \left\|\left(2^{5j/4}\|R_j\|_2+2^{j/4}\|\partial_t R_j\|_2\right)_j
            \right\|_{\ell^2}\lesssim\epsilon B(t). \tag{T8}
$$
Here are the individual frequency tests, using (F3).

* For $k\le j-5$ the sum of the low $f$ inputs gives only
  $P_j((P_{j+O(1)} A)S_{j-5}f)$ by support, with a bounded number of
  coefficient blocks. Use $\|S_{j-5}f\|_\infty\lesssim 2^{j/2}B$
  and the $H^{7/4}$ coefficient norm. This range is empty at the bottom.
* For $|k-j|\le4$ the half moment of the kernel gains $C2^{-j/2}B$.
  For $k>j+4$ only the coefficient above $k-3$ contributes, gaining
  $C2^{-k/2}B$. At weight $5/4$ the latter gives $2^{5(j-k)/4}$
  on the $H^s$ input sequence.
* For $[P_j,A]\partial_t f$ use the half moment on all $k\le j+4$
  and the same tail above. At weight $1/4$ this gives
  $C B\,2^{-|j-k|/4}$ on the $H^{-1/4}$ input sequence.
* For $[P_j,\partial_t A]f$ use (F3) on both factors.
  Writing $d_k^u=2^{sk}\|P_k u\|_2$, the product inside the projection
  costs $CB\sum_{k\ge\max(0,j-3)}2^{(j-k)/4}(d_k^{\partial_t A}+d_k^f)$
  after the $1/4$ weight. In $(\partial_t A)P_j f$ split at $S_j\partial_t A$.
  The bound is $CB(d_j^f+\sum_{k>j}2^{3(j-k)/4}d_k^{\partial_t A})$.
  This keeps the high coefficient time derivative.

These are summable convolutions, proving (T8). For all lengths of $I$,
at fixed $x$ use
$\sup_I |R_j|^2\le |R_j(t_0)|^2+2\int_I|R_j||\partial_t R_j|\,dt$.
The initial $H^s$ block sum is bounded by direct products at $t_0$.
Integrate, sum with $2^{3j/2}=2^{5j/4}2^{j/4}$ and apply (T8) to get
$$
 \sum_j 2^{3j/2}\left\|\sup_{t\in I}|R_j(t,\cdot)|\right\|_2^2
 \lesssim\epsilon^2(1+X). \tag{T9}
$$
This also bounds the sum of weighted squares with separate label suprema
up to the factor $CD$, by the first part of (T2). Bounded coframes
and all normalized conormal contractions can be applied pointwise here.
This completes the return to the two choices of slots in (B1).
