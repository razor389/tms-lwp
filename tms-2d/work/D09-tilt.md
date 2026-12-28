# D09c · The time row and the dependence on the tilt

22 December 2026 · [Recovery formula](D09-recovery.md) · [Projected chord](D08-chord.md)

## 1. A refined bound

Use the hypotheses of D09b. Let $P=(t,x)$, $R=(t',x')$,
$|R-P|\le C_0r$. Set
$$
\begin{aligned}
 d&=\varepsilon r^{1/3},\qquad D=\mathcal A_r B(t),\qquad
 U_j(t)=\|U_{S_j q(t)}\|_\infty,\\
 Z_R&=\min\big(d,\sqrt r\,(D+\sqrt{D B(t')})\big),\\
 Z_P&=\min\big(d,\sqrt r\,(D+\sqrt{D B(t)})\big).
\end{aligned}
$$
The averaging window stays centered at $t$ in both definitions.
By the graph formula $U_j(t)\lesssim |p|+\varepsilon$.

In the estimates D09b (1) and (4), the first factor
$\varepsilon r^{1/3}$ on the right can be replaced by
$$
 U_j(t) Z_P + Z_P^2 . \tag{1}
$$
All terms involving $\mathcal A_r$ in those estimates remain
as stated. In particular on a horizontal base the linear term
carries another factor $\varepsilon$. At a center with $U_v=0$
the geometric comparison there is quadratic, apart from the
separately estimated divergence term.

## 2. Projection and trace

As before $v=S_jq(P)$ and $A=e^{(j)}(P)$. Put
$\zeta=q(R)-v$ and $M=I_3+U_v\otimes\zeta$.
D08b (4)–(5) give $|\zeta|\lesssim Z_R$.
D08b (1) at the second endpoint and D08b (7)–(9) give
$$
\begin{aligned}
 \Xi_R&=A^{-1}M e(R)-I_3,\qquad
 \mathcal J=\frac{\varrho(R)}{\varrho_v(1+\zeta(U_v))},\\
 |\Xi_R|+|\mathcal J-1|&\lesssim Z_R^2 .
\end{aligned} \tag{2}
$$
Indeed the $b$th column of $A^{-1}M e(R)$ is exactly
$e_b^R(r\theta)$. This is where the **separate** derivative
of the second endpoint is needed. From (2),
$$
\begin{aligned}
 A-e(R)&=(U_v\otimes\zeta)e(R)-A\Xi_R,\\
 |A-e(R)|+|\varrho_v-\varrho(R)|
     &\lesssim |U_v| Z_R+Z_R^2 .
\end{aligned} \tag{3}
$$

The trace matrix D09b (6) contains $\varrho(R)e(R)$ only
through its time row. Write $A^\mu$ for a row, the transpose
of $\eta_A^\mu$. Use
$(1+\zeta(U_v))M^{-1}=(1+\zeta(U_v))I_3-U_v\otimes\zeta$.
The time row is exactly
$$
 \varrho(R)e^0_{\rm row}(R)
  =\varrho_v\mathcal J
   \left(A^0+\sum_{i=1}^2\zeta_i(U_v^i A^0-U_v^0 A^i)\right)
    (I_3+\Xi_R). \tag{4}
$$
Here $e^0_{\rm row}=(e_c^0)_c$ belongs to the vector frame.
The coframe is denoted by $e^a$. The terms linear in the
time entry $\zeta_0$ cancel in (4). The spatial entries can
still enter linearly. Also, the center density $\varrho(P)$
on the left of D09b (4) can differ from $\varrho_v$.

## 3. Estimating the terms

For the spatial trace and coframe errors use (3) at $R_z$ and
$P$, where both weights equal $Z_P$. In the last integral of
D09b (7) use (3) at $R$. With $Z_R$ regarded as a function of
$t'$ inside the fixed window, Cauchy–Schwarz gives
$$
 \mathcal A_r(Z_R^2)(t)\lesssim\min(d^2,rD^2),\qquad
 \mathcal A_r Z_R(t)\lesssim\min(d,\sqrt r D).
$$
Indeed $\mathcal A_r 1\le2C_0$ and $\mathcal A_r B=D$.
D08b (5) bounds the displacement of the argument of $\Psi_A$
by $C|U_v|\min(d,\sqrt r D)$. The mass quotient costs
$C_\psi\min(d^2,rD^2)$ by D08c (4). These are all bounded by
the corresponding terms in (1) after the fixed-displacement
integration of D09b §4. We still use $B(t')^2$ for the
divergence and for the connection in $\mathcal P_e w$.
This proves the refinement.

## 4. Time integration

Let $F_G=\|\mathcal LG\|_{L^1_JL^2_x}$. The improved
coordinate estimate implies
$$
 \|\mathcal R_G\|_{L^4_{J'}L^2_x}
 \lesssim_\psi r^{1/4}
 \left(F_G+
   \big((|p|+\varepsilon)\mathcal I(J)^{1/2}
                   +\mathcal I(J)\big)E_G\right).
 \tag{5}
$$
Extend $B$ by zero outside $J$ only for the convolution.
Young and Cauchy–Schwarz give
$$
 \|D\|_{L^2_t}\lesssim\|B\|_2,\qquad
 \|D\|_{L^\infty_t}\lesssim r^{-1/2}\|B\|_2 .
$$
Thus $\|D\|_4+\|\sqrt{D B}\|_4\lesssim r^{-1/4}\|B\|_2$,
and $\|Z_P\|_4\lesssim r^{1/4}\|B\|_2$. Since $Z_P\le d$,
$Z_P^2\le\varepsilon Z_P$. For the remaining terms use
$\|r\mathcal A_r f\|_4\lesssim r^{1/4}\|f\|_{L^1_J}$,
by the $L^4$ norm of the time indicator. This proves (5)
for each half without an $L^4_t$ assumption on $B$.

For any fixed smooth compactly supported output multiplier
$Q_\lambda=Q_{\rm out}(D_x/\lambda)$ the $L^2$ norm of its
kernel is $O_Q(\lambda)$ in two space dimensions. Hence
$\|Q_\lambda\mathcal R_G\|_{L^4_{J'}L^\infty_x}$ is bounded
by the right side of (5) with $r^{1/4}$ replaced by
$C_Q\lambda^{3/4}$. This is an estimate for the remainder only.
The parameter-dependent principal term is still to be treated.
