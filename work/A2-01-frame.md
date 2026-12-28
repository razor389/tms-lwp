# A2-01 · Full frame derivatives at nonzero affine slope

21 December 2026 · [Question](A2.md) · [Source estimate](A2-01.md) · [Conventions](../notes/notation.md)

We give a coordinate calculation of the projected derivative.
The finite difference of two vertical projections in (R5) below
will retain an undifferentiated input block even in a time slot.
This verifies [L1-01-frame (F1)–(F3)](L1-01-frame.md) and supplies
the estimates on differentiated increments needed in (F6).

## Graph and norms

Fix $|p|\le A_1$, $Q_p=1+m^{-1}(p,p)\ge q_1>0$. Use
$y=C(t_{\rm orig},x_{\rm orig})=(n_p t_{\rm orig},
D_p(x_{\rm orig}+\beta_p t_{\rm orig}))$ from
[L1-01 (2)–(4)](L1-01.md), so $C^TmC=m+p\otimes p$ and
$\det C=\sqrt{Q_p}$. Write $y=(t,x)$, $\ell=C^{-T}p$,
$\gamma_p=Q_p^{-1/2}$ and $q=dF$ for the perturbation in
$\phi=p\cdot(t_{\rm orig},x_{\rm orig})+F(y)$. The embedding is
$X=Ey+ZF$, $Ey=(C^{-1}y,p(C^{-1}y))$ and $Z$ the unit vertical.
For any small covector $v$ let
$$
 \begin{gathered}
 H_v=E+Z\otimes v,\qquad
 \mathbf g_v=H_v^T\bar m H_v=m+\ell\otimes v+v\otimes\ell+v\otimes v,\\
 U_v=\mathbf g_v^{-1}(\ell+v),\qquad
 Z=H_v U_v+a_v\nu_v,\quad
 a_v=Q(p+C^Tv)^{-1/2},\quad d_v=\gamma_p/a_v .
 \end{gathered} \tag{R1}
$$
Indeed pairing $Z$ with $H_v$ gives $\ell+v$ and pairing it with
the upward normal gives $a_v$. Thus $1-(\ell+v)(U_v)=a_v^2$.
The determinant gives $\sqrt{|\det\mathbf g_v|}=d_v$.
On the full graph $\mathbf g=\mathbf g_q$,
$\Theta_{\alpha\beta}=a_q\partial_\alpha q_\beta$ and
$\mathbf\Gamma^\mu_{\alpha\beta}=U_q^\mu\partial_\alpha q_\beta$
by differentiating $X$. The volume is
$\varrho\,dt\,dx=n\,dt\,d\mu_g$, $\varrho=d_q$.
Here $n=(-\mathbf g^{00})^{-1/2}=1+O(e)$ and the shift
$\beta_{\rm sh}^i=n^2\mathbf g^{0i}=O(e)$. All estimates use $dx$
and positive component norms, uniformly equivalent to the positive
$T$-frame norms, $T=-n\mathbf g^{-1}dt$. This preserves the slices.

Assume $q\in C_I H^\infty_x$ on a closed interval,
$e=\sup_I\|q\|_{H^{7/4}}$ sufficiently small, and
$\mathbf g^{\alpha\beta}\partial_\alpha q_\beta=0$.
Use $\partial$ for all coordinate derivatives. The dyadic cutoffs
are $S_j=\rho(2^{-j}D_x)$, $j\ge0$, for a smooth real even profile
one on the unit ball and zero outside radius two. Set $S_{-1}=0$,
$P_j=S_j-S_{j-1}$, $\mu_j=2^j$, $s_j=S_j q$, $q_j=P_j q$.
Here $q_0$ in a block sum denotes the full unit block, including
zero. Use $q_t^{\rm comp}=\partial_t F$ when a time component is
needed. At each slice put
$$
 u_j=\mu_j^{7/4}\|q_j\|_2,\quad c_j=\mu_j^{1/2}\|q_j\|_\infty,\quad
 B=\|c\|_{\ell^2},\qquad L_j=\min(\mu_j^{1/2}B,e\mu_j^{3/4}).
$$
Then $\|u\|_{\ell^2}\lesssim e$ and
$\sum_j\|q_j\|_\infty\lesssim\min(B,e)$ by Cauchy–Schwarz with
$\mu_j^{-1/2}c_j$ or $\mu_j^{-1/4}u_j$ by Bernstein. All constants
allow $A_1,q_1$ and fixed profiles. They are uniform in upper
cutoffs, times, $p$ and higher norms.

### Products used below

A constant plus $H^{7/4}$ multiplies $H^b$ for $|b|\le7/4$.
For $0<b\le7/4$, put the higher input at $k$ in $L^2$ and
the sum through $k$ of the lower input in $L^\infty$.
If the $H^b$ input is higher, the lower factor costs its $H^{7/4}$
norm. In the other ordering the lower factor costs at most
$C_b\mu_k^{7/4-b}$ times its $H^b$ norm, by Cauchy–Schwarz on
the Bernstein weights $\mu_l^{3/2-b}$, $l\le k$. This includes
$b=3/2$ since $\sqrt{k+1}\lesssim\mu_k^{1/4}$.
The output $j\le k+3$ has weight $2^{b(j-k)}$, summable down
to zero frequency. Use embedding for $b=0$ and duality for $b<0$.
Uniformly analytic functions of such small $H^{7/4}$ arguments
therefore have the same bounds after subtraction of the constant
by their power series. We will also use
$\|f\|_4^2\lesssim\|f\|_{H^{3/4}}^2$, by summing the products for
$|f|^2$ in $L^2$ with kernel $2^{-3(k-l)/4}$ on the weighted
inputs for $l\le k$.

## First and second derivatives of the low slopes

The spatial gradient equations
$\partial_t\partial_i F=\partial_i q_t^{\rm comp}$ and
$$
 \partial_t^2F=-
 (2\mathbf g^{0i}\partial_i q_t^{\rm comp}
    +\mathbf g^{il}\partial_i\partial_l F)/\mathbf g^{00}
$$
give $\partial_\alpha q=H_\alpha^i(q)\partial_i q$ with analytic
matrices, distinct from the embedding $H_v$. In particular
$\|\partial q\|_{H^{3/4}}+\|\Theta\|_{H^{3/4}}\lesssim e$.
For $R=J^i\partial_i q$, where $J^i$ is a bounded constant plus
an $O(e)$ term in $H^{7/4}$, we have
$$
 \mu_j^{-1/2}\|S_jR\|_\infty
 \lesssim \sum_{l\le j+4}2^{(l-j)/2}c_l+
       e\sum_{l>j+4}2^{j-5l/4}c_l . \tag{R2}
$$
The first sum uses the $L^1$ kernel and
$\|\partial_i q_l\|_\infty\lesssim\mu_l^{1/2}c_l$.
For $l>j+4$ the coefficient $S_{l-3}J^i$ gives zero by support.
The complement costs $Ce\mu_l^{-7/4}$ in $L^2$. Apply the final
$L^2\to L^\infty$ cutoff at cost $C\mu_j^{3/2}$ **after** the
product. This includes arbitrary cancellation to low output.
Both sums are bounded on $\ell^2$, since $j-5l/4\le j-l$.
For $D_j'=\|\partial s_j\|_\infty$, $D_{-1}'=0$, we obtain
$$
 \begin{aligned}
 \|(\mu_j^{-1/2}D'_j)_j\|_{\ell^2}&\lesssim B,\qquad
 \sum_j\|q_j\|_\infty(D'_j+D'_{j-1})\lesssim B^2,\\
 \|\partial s_j\|_\infty+\|S_j\Theta\|_\infty&\lesssim L_j,\qquad
 \|\partial^2 s_j\|_\infty+\|S_j\partial\Theta\|_\infty
                 \lesssim \mu_j L_j .
 \end{aligned} \tag{R3}
$$
The alternative first derivative bound uses $H^{3/4}$ and Bernstein.

To see the last line for all second derivatives take
$R=J^i(q)\partial_i q$ equal to a component of $\partial q$ or
$\Theta$. Then
$$
 \partial_\alpha R
 =\partial_i(J^i(q)\partial_\alpha q)
   +(\partial_\alpha J^i)\partial_i q
   -(\partial_i J^i)\partial_\alpha q . \tag{R4}
$$
In the differentiated product, replace $\partial_\alpha q$ by
the solved expression before applying (R2). The last two products
have $L^2$ norm at most $C\min(e^2,e B)$. The first cost follows by
$L^4$ on both derivatives. For the second, solve the time slots,
leave bounded coefficients outside and sum ordered spatial inputs
$l\le k$ at cost
$\sum_k \mu_k^{-3/4}u_k\sum_{l\le k}\mu_l^{1/2}c_l
\lesssim B\sum_k\mu_k^{-1/4}u_k\lesssim eB$.
Consequently $\|\partial R\|_{H^{-1/4}}\lesssim e$ and
$\|S_j\partial R\|_\infty\lesssim\mu_j^{3/2}B$.
Bernstein from $H^{-1/4}$ gives $Ce\mu_j^{7/4}$ as well.
The full solution supplies (R4) even for two time derivatives.
We assume no equation for a truncated height.

## An exact difference of connections

Throughout this section the subscript $-$ on a partial quantity
means step $j-1$. Write $s=s_j$, $s_-=s_{j-1}$, $r=q_j=s-s_-$
locally. Treat covectors as rows, so $U\otimes r$ maps $v$ to $U r(v)$.
Set
$$
 \begin{aligned}
 P&=I_4-U_s\otimes r,\qquad
 Y_j=Y^{(j)}=P Y_-,\quad V_j=H_sY_j,\quad G_j=Y_j^T\mathbf g_s Y_j,\\
 D_{\alpha,j}&=\partial_\alpha Y_j+
                  (U_s\otimes\partial_\alpha s)Y_j .
 \end{aligned}
$$
Here $P$ is a matrix, distinct from $P_j$. Start with $s_{-1}=0$,
$Y_{-1}=I_4$, $V_{-1}=E$, $G_{-1}=m$, $D_{\alpha,-1}=0$.
For $\Pi_s W=W-\bar m(W,\nu_s)\nu_s$ we have
$V_j=\Pi_s V_-$, since $H_{s_-}=H_s-Z\otimes r$ and
$\Pi_s Z=H_s U_s$. Thus
$$
 G_j-G_-=-a_s^2 (rY_-)^T(rY_-),\qquad
 \Pi_s\partial_\alpha V_j=H_s D_{\alpha,j}.
$$
Each partial column uses the projection at its own slope.
The limiting coordinate derivative is
$D_\alpha=\mathbf D_\alpha Y$ by (R1). We will use two identities
$$
 \begin{aligned}
 dU_s[v]&=a_s^2\mathbf g_s^{-1}v-v(U_s)U_s,\\
 U_s-P U_{s_-}&=a_{s_-}^2\mathbf g_s^{-1}r .
 \end{aligned} \tag{R5}
$$
In these formulas $\mathbf g_s^{-1}v$ denotes the raised covector.
The first identity follows by differentiating
$\mathbf g_s U_s=\ell+s$. For the second use
$\mathbf g_s-\mathbf g_{s_-}=r\otimes(\ell+s_-)+(\ell+s)\otimes r$
and $1-(\ell+s_-)(U_{s_-})=a_{s_-}^2$.

Put $\Delta_j D_\alpha=D_{\alpha,j}-D_{\alpha,-}$. We obtain
$$
 \boxed{\begin{aligned}
 \Delta_j D_\alpha={}&-(U_s\otimes r)D_{\alpha,-}\\
 &+\left[a_{s_-}^2(\mathbf g_s^{-1}r)\otimes\partial_\alpha s_-
     -a_s^2(\mathbf g_s^{-1}\partial_\alpha s)\otimes r\right]Y_- .
 \end{aligned}} \tag{R6}
$$
Indeed $\partial_\alpha P$ contributes
$-U_s\otimes\partial_\alpha r$ which combines with
$U_s\otimes\partial_\alpha s$ to leave $U_s\otimes\partial_\alpha s_-$.
The other terms are $-(\partial_\alpha U_s+
(\partial_\alpha s)(U_s)U_s)\otimes r$ and the old connection
transported by $P$. Apply (R5). The formula is componentwise,
including $\alpha=0$ and any constant linear combination of the
starting columns. No derivative index has been symmetrized.

The product bound $\prod_j(1+C\|q_j\|_\infty)\le\exp(Ce)$ gives
$\sup_j\|Y_j-I_4\|_\infty\lesssim e$ and
$\sup_j\|G_j-m\|_\infty\lesssim e^2$. By (R6) the cost for
$D_j=(D_{\alpha,j})_\alpha$ is a factor $1+C\|q_j\|_\infty$ on
the preceding norm and an addition
$C\|q_j\|_\infty(D'_j+D'_{j-1})$. Summing with (R3) gives
$\sup_j\|D_j\|_\infty\lesssim B^2$.
Replacing $D'_j$ by $\mu_j^{1/2}B$ at this step would leave
$B\sum_j c_j$ without a uniform bound.

Let $C_j=\Psi(G_j)=(m^{-1}G_j)^{-1/2}$ by the convergent series
near identity. The argument is self-adjoint for $m$, so
$C_j^TG_j C_j=m$. For $\mathcal Z_j=Y_j C_j$ and $V_j^*=V_j C_j$,
$$
 \begin{aligned}
 \partial_\alpha G_j
   &=D_{\alpha,j}^T\mathbf g_sY_j+Y_j^T\mathbf g_s D_{\alpha,j},\\
 \Pi_s\partial_\alpha V_j^*&=H_s
  \big(D_{\alpha,j}C_j+Y_j\,d\Psi_{G_j}[\partial_\alpha G_j]\big).
 \end{aligned} \tag{R7}
$$
Differentiate the ambient Gram matrix using the projected derivative
on each slot. In particular the normalized connection also costs
$CB^2$, and in the limit $\mathbf D\mathcal Z$ is linear in
$\mathbf D Y$ with analytic coefficients of $q,Y$.

## Partial estimates and passage to the full frame

Use two norms at a fixed time,
$$
 \|f\|_{X_j^p}=\sum_{|\nu|\le2}
        \frac{\mu_j^{-|\nu|}}{\nu!}\|\partial_x^\nu f\|_p,
 \qquad
 [f]_{j,p}=\|f\|_p+\mu_j^{-1}\sum_{\alpha=0}^3\|\partial_\alpha f\|_p .
$$
The first uses only spatial derivatives. Both satisfy product bounds
by Leibniz with $L^\infty$ on one factor, using operator norms for
matrix multiplication. The factorials allow leading constant one
for repeated products. For $\mu=\mu_j$ one has
$$
 \begin{aligned}
 \|W_j\|_{X_j^\infty}&\lesssim1,\qquad
 \|\partial W_j\|_{X_j^\infty}+[\partial W_j]_{j,\infty}\lesssim L_j
 \quad (W_j=s_j,Y_j,V_j,G_j,C_j,\mathcal Z_j,V_j^*),\\
 \|\Delta_j Y\|_{X_j^2}
     +\|\Delta_j\mathcal Z\|_{X_j^2}&\lesssim\|q_j\|_2,\qquad
 \|\Delta_j G\|_{X_j^2}\lesssim e\|q_j\|_2,\\
 \|\Delta_j D\|_{X_j^2}&\lesssim L_j\|q_j\|_2 .
 \end{aligned} \tag{R8}
$$
For $s_j$ this is (R3) and spatial Bernstein. For the factors of
$Y_j$ at $k\le j$, the differences from identity cost
$C\|q_k\|_\infty$ in $X_j^\infty$ and their first derivatives cost
$CL_k$ in the same norm. Two coordinate derivatives cost
$C\mu_k L_k$ in $L^\infty$ by (R3) and $L_k^2\le e\mu_k L_k$.
Use the product rule, $\sum_{k\le j}L_k\lesssim L_j$ and the
bounded product above, including the terms with two distinct
differentiated factors. This gives the first line for $Y_j$ and
the others follow by smooth composition. For the increments use
$Y_j-Y_-=-(U_s\otimes r)Y_-$, the Gram difference and
$C_j-C_-=\int_0^1 d\Psi_{G_-+l\Delta_j G}[\Delta_j G]\,dl$.
The old derivative $D_-$ costs $CL_j$ in $X_j^\infty$ directly
from its definition. Thus (R6) proves the last line by placing
the undifferentiated $r$ in $X_j^2$ at cost $C\|q_j\|_2$.

For the source put
$h_j(t)=\mu_j^{7/4}[q_j]_{j,2}$, so
$\|(h_j(t))\|_{\ell^2}\lesssim e$ by the full solved system
and finite overlap. In the second norm the same calculation gives
$$
 \begin{aligned}
 [\Delta_j Y]_{j,2}&\lesssim \mu_j^{-7/4}h_j,\qquad
 [\Delta_j D]_{j,2}\lesssim L_j\mu_j^{-7/4}h_j,\qquad
 [D_j]_{j,\infty}\lesssim B^2 . \tag{R9}
 \end{aligned}
$$
Indeed $[D_-]_{j,\infty}\lesssim L_j$ by (R8) and $L_j/\mu_j\le e$.
The first two estimates follow by (R6) and the factor formula for
$Y_j$. For the last one, $[q_j]_{j,\infty}\lesssim\mu_j^{-1/2}B$
including its time derivative. Hence
$[\Delta_j D]_{j,\infty}\lesssim\mu_j^{-1/2}B L_j\lesssim B^2$.
Sum only the differentiated part at cost
$\sum_{k\le j} C\mu_k B^2\lesssim\mu_j B^2$. The undifferentiated
part was summed separately using (R3).

For a sequence of increments $T_j$ satisfying (R8), apply
$P_k$ after taking products. For $0<b<2$,
$$
 \mu_k^b\|P_k T_j\|_2
 \lesssim 2^{b(k-j)}\min(1,2^{-2(k-j)})\,\mu_j^b\|T_j\|_{X_j^2}.
$$
Use the unweighted kernel below $j$ and two spatial derivatives
on the upper output annulus. The kernel in $k-j$ is summable.
Use $b=7/4$ for the frame increments and $G_j-G_-$, then
$b=5/4,1$ for $\Delta_j D$ with the two choices in $L_j$.
The input sequences cost $Cu_j,Ce u_j,CBu_j,Ce u_j$, respectively.
The multiplier bounds and (R7) transfer the covariant estimates
to $\mathcal Z$. To recover coordinate derivatives subtract
$\mathbf\Gamma W$, with $\|\mathbf\Gamma\|_{H^{3/4}}\lesssim e$.
Finally sum the undifferentiated tails using
$\sum_{k>j}\|q_k\|_\infty\lesssim\mu_j^{-1/2}B$.

All these arguments apply uniformly to finite upper cutoffs.
On the given smooth Sobolev graph $q,\partial q$ have spatial
blocks decaying faster than any fixed power in uniform norms,
by the solved equation and Bernstein. For the passage to the
limit this gives convergence of the products and their first
derivatives by summing the factor differences. The high norms
used for this identification do not enter the estimates.
For $W=Y$ or $\mathcal Z$ we have proved
$$
 \boxed{\begin{aligned}
 \|W-I_4\|_{H^{7/4}}+\|\partial W\|_{H^{3/4}}&\lesssim e,
       &\|\mathbf D W\|_\infty&\lesssim B^2,\\
 \|\mathbf D W\|_{H^{5/4}}&\lesssim eB,
       &\|\mathbf D W\|_{H^1}&\lesssim e^2,\\
 \|\partial(s_j,\mathcal Z_j,V_j^*)\|_\infty&\lesssim L_j,
       &\|\Pi_{s_j}\partial V_j^*\|_\infty&\lesssim B^2,\\
 \|(q-s_j,\mathcal Z-\mathcal Z_j)\|_\infty
       &\lesssim\mu_j^{-1/2}B .
 \end{aligned}} \tag{R10}
$$
Both frames are invertible with uniformly future timelike zeroth
column. The dual coframe of $\mathcal Z$ has the corresponding
bounds by differentiating the inverse. In particular $G-m$ is
$O(e^2)$ in $H^{7/4}$, whereas the first variation of $Y-I_4$
is $-\ell^\sharp\otimes q$ by the factor formula. The
[zero-slope improvement](F0-01.md) for the ordinary frame need
not persist on an affine background.

For comparison, if $W=d_q Z'$ for a vector field $Z'$, differentiating
the determinant gives the weighted identity
$$
 d_q^{-1}\mathbf D_\beta W^\alpha
 =\partial_\beta Z'^\alpha+
 U_q^\alpha(\partial_\beta q)(Z')+
 Z'^\alpha(\partial_\beta q)(U_q).
$$
A quadratic contraction with the same vector in both lowered
slots loses the antisymmetric part. The symmetric deformation
bound follows immediately from (R10). The one-form curl uses
the full identity (R6).
