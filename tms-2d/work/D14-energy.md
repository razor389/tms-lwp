# D14a · A common interval for smooth graphs

22 December 2026 · [Question](D14.md) · [Dispersion](D13-dispersion.md) · [First construction](D02-01.md)

## 1. Statement

Use the normalized harmonic chart of the conventions at the end.
Fix $|p|\le A_1$, $Q_p\ge q_1>0$ and smooth $F_0$ with
$$
 q^{\rm in}=(F_1,\partial_x F_0)\in H^\infty(\mathbb R^2),
 \qquad E_{\sigma,0}=\|q^{\rm in}\|_{H^{1+\sigma}} .
$$
Fix the constant of $F_0$. Use $dx$ for spatial norms.

**Proposition.** Assume D13a (1) and D13c (4) on existing
smooth solutions. If $E_{1/3,0}\le c$, there is a smooth
solution of $H_q^{\alpha\beta}\partial_{\alpha\beta}F=0$
with $(F,\partial_t F)|_0=(F_0,F_1)$ on $[-1,1]$ and
$$
 q=dF\in C([-1,1],H^\infty),\qquad
 Q(p+C^Tq)\ge Q_p/2 .
 \tag{1}
$$
It is unique in the smooth Sobolev class in the coefficient
ball of §2. Here $c$ depends only on the plane bounds and
fixed cutoffs.

Write $w_{ab}=\Theta(e_a,e_b)$ in the D08a frame and
$V=(w,\Theta,\partial q)$. For either closed half $J$ and
every closed $K\subset J$ of length $h>0$, use the norms
$$
\begin{aligned}
 \|f\|_{X_a(J)}^2&=\sum_{j\ge0}\mu_j^{2a}
                      \sup_{t\in J}\|P_j f(t)\|_2^2,\\
 \|f\|_{Y_a(K)}^2&=\sum_{j\ge0}\mu_j^{2a}
                         \|P_j f\|_{L^4_K L^\infty_x}^2 .
\end{aligned}
$$
Then uniformly for $1/3\le\sigma\le7/8$,
$$
\begin{aligned}
 \|q\|_{X_{1+\sigma}(J)}+\|V\|_{X_\sigma(J)}
     &\lesssim E_{\sigma,0},\\
 \|q\|_{Y_{\sigma+1/6}(K)}+\|V\|_{Y_{\sigma-5/6}(K)}
     &\lesssim h^{1/12} E_{\sigma,0}.
\end{aligned} \tag{2}
$$
If $F_0\in L^2$, also
$$
 \|F\|_{X_{2+\sigma}(J)}+
 h^{-1/12}\|F\|_{Y_{\sigma+7/6}(K)}
 \lesssim \|F_0\|_2+E_{\sigma,0}. \tag{3}
$$

## 2. The solved system

For a column $v=(v_{\rm t},v_1,v_2)$ set
$$
\begin{aligned}
 H_v&=(m+\ell\otimes v+v\otimes\ell+v\otimes v)^{-1},\\
 \mathsf A^i(v)&=
 \begin{pmatrix}
  -2H_v^{0i}/H_v^{00}&-H_v^{ij}/H_v^{00}\\
  \delta_k^i&0
 \end{pmatrix},\qquad
 \mathsf S(v)=\operatorname{diag}(-H_v^{00},(H_v^{kj})_{k,j=1,2}),\\
 \mathsf B^i(v)&=\mathsf S(v)\mathsf A^i(v)=
   \begin{pmatrix}2H_v^{0i}&H_v^{ij}\\H_v^{ki}&0\end{pmatrix}.
\end{aligned} \tag{4}
$$
The spatial block belongs to the spacetime inverse.
For $v=dF$ the equation $\partial_t v=\mathsf A^i(v)\partial_i v$
has the minimal graph equation as its first row. The other
rows read $\partial_t v_i=\partial_i v_{\rm t}$ and preserve
exactness from compatible initial data.

At zero, $H_0=m^{-1}$. By compactness take $d_*>0$ so
that $|v|\le d_*$ implies
$\tfrac12 I_3\le\mathsf S\le2I_3$ and
$Q(p+C^Tv)\ge Q_p/2$ with smooth coefficients on a neighborhood.
Differentiating the inverse gives
$$
 D_v H_v[z]=-H_v\big((\ell+v)\otimes z+
                           z\otimes(\ell+v)\big)H_v .
$$
Thus the first derivatives in $v$ of all three matrices in
(4) are $O(|\ell+v|)$. Higher derivatives are bounded at
each fixed order.

## 3. Energy with two smoothing operators

Use $J_R=\chi(D_x/R)$, $R\ge1$, with $\chi$ real, smooth,
even, one on the unit ball and zero outside the ball of
radius two. Take $J=J_R$ or $I$ in this section. For a smooth
Sobolev solution in the coefficient ball put
$$
\begin{aligned}
 \partial_t v&=J\big(\mathsf A^i(v)\partial_i Jv\big),\\
 \mathcal H_m(v)&=\sum_{|\alpha|\le m}
  \langle\partial_x^\alpha v,\mathsf S(v)\partial_x^\alpha v\rangle,
 \qquad \langle f,g\rangle=\int f^Tg\,dx .
\end{aligned}
$$
Here $m$ as a subscript is a nonnegative integer. Write
$\Delta=|p|+\|v\|_\infty$ and $U=\|\partial_x v\|_\infty$.
We claim uniformly in $R$,
$$
 |\mathcal H_m'(v)|\lesssim_m \Delta U\,\mathcal H_m(v).
 \tag{5}
$$
Indeed $\|\partial_t v\|_\infty\lesssim U$ by the kernel
bounds, hence $\|\partial_t\mathsf S\|_\infty+
\|\partial_i\mathsf B^i\|_\infty\lesssim\Delta U$.
Let $f=\partial_x^\alpha v$ and
$r_\alpha=[\partial_x^\alpha,\mathsf A^i(v)]\partial_i Jv$.
By self-adjointness of $J$ and symmetry of $\mathsf B^i$,
$$
\begin{aligned}
 \frac d{dt}\langle f,\mathsf S f\rangle
 &=\langle f,\mathsf S_t f\rangle-
   \langle Jf,(\partial_i\mathsf B^i)Jf\rangle\\
 &\quad+2\langle[J,\mathsf S]f,\mathsf A^i\partial_i Jf\rangle
       +2\langle J(\mathsf S f),r_\alpha\rangle .
\end{aligned} \tag{6}
$$
For $J_R$ the kernel of the commutator has the factor
$\mathsf S(x-z)-\mathsf S(x)$ of size $O(|z|\Delta U)$.
The first absolute moment of the convolution kernel is
$O(R^{-1})$. This cancels the $O(R)$ cost of
$\partial_i J_R$ on $L^2$, including the entire low output
of the product. For $J=I$ this commutator is zero.

## 4. Products at the top order

For an array $f$, an integer $k\ge1$ and $0\le j\le k$
set $Z_j=\|\partial_x^j f\|_{2k/j}$, with $Z_0=\|f\|_\infty$.
Then
$$
 Z_j\lesssim_k Z_0^{1-j/k}Z_k^{j/k}. \tag{7}
$$
For $0<j<k$ integrate one derivative by parts in
$\int|W|^r$ with $W=\partial_x^j f$, $r=2k/j$. The derivative
of $|W|^{r-2}W$ costs at most $(r-1)|W|^{r-2}|\partial_x W|$.
Hölder gives $Z_j^2\le C_k Z_{j-1}Z_{j+1}$.
Apply discrete convexity to
$\log Z_j-\tfrac12 j(k-j)\log C_k$. The zero case is
immediate. The proof for compact support extends by spatial
cutoffs to smooth Sobolev arrays, subtracting the constant
part of a coefficient first.

Write $l=|\alpha|\ge1$. In $\partial_x^l \mathsf A^i$
a product of $b$ differentiated slopes of orders $l_i\ge1$,
$\sum l_i=l$, is bounded in $L^2$ by
$C_l\|v\|_\infty^{b-1}\|\partial_x^l v\|_2$ by (7)
with exponents $2l/l_i$. At $b=1$ the first coefficient
derivative supplies $\Delta$, and at $b\ge2$ the product
does. Hence $\|\partial_x^l\mathsf A^i\|_2\lesssim_l
\Delta\|\partial_x^l v\|_2$.

For $l>1$ and $1\le a\le l$ derivatives on the matrix,
let $\theta=(a-1)/(l-1)$ and $M_l=\|\partial_x^l v\|_2$.
Use (7) on the first derivatives of the matrix and of $Jv$.
This gives
$$
\begin{aligned}
 \|\partial_x^a\mathsf A^i\|_{2/\theta}
 \|\partial_x^{l+1-a}Jv\|_{2/(1-\theta)}
 &\lesssim_l (\Delta U)^{1-\theta}(\Delta M_l)^\theta
                   U^\theta M_l^{1-\theta}\\
 &=\Delta U M_l .
\end{aligned}
$$
The extreme exponents are $2,\infty$. At $l=1$ use
$\|\partial_x\mathsf A^i\|_\infty\|\partial_x Jv\|_2$,
and $r_0=0$. Thus (6) proves (5) even for the sum over
each single derivative order. This includes all terms
with several large input frequencies.
