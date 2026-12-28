# D10f · A second proof of the sampling estimate

22 December 2026 · [The estimates](D10-oneforms.md) · [Graph bounds](D08-frame.md)

## 1. Evolution of a projected one-form

Assume D10a (1) and only its Lebesgue conclusion (2).
We derive (3) again without the paired scalar kernel
estimate D10a (7). This also checks the passage from
continuous to discrete observation for arbitrary sources
in $L^1_KL^2_x$.

Write $H=H_q$, $D_G=\mathbf D^\alpha G_\alpha$,
$C_{\alpha\beta}=(dG)_{\alpha\beta}$. Harmonicity gives
$D_G=H^{\alpha\beta}\partial_\alpha G_\beta$.
Substituting $\partial_tG_i=\partial_iG_0+C_{0i}$ gives
$$
\begin{aligned}
 \partial_t G &= A^i(q)\partial_i G+F_G,\\
 A^i&=\begin{pmatrix}
       -2H^{0i}/H^{00}&-H^{ij}/H^{00}\\
        \delta_k^i&0
       \end{pmatrix},\qquad
 F_G=\begin{pmatrix}
 (D_G-H^{0i}C_{0i})/H^{00}\\ C_{0k}
 \end{pmatrix}.
\end{aligned} \tag{1}
$$
Here $H^{00}$ is bounded away from zero. Put
$U=Q_\lambda G$, $h(t)=\|U(t)\|_\infty$,
$f(t)=\|\mathcal LG(t)\|_2$ and $E_*=\mathcal E_K(G)$.
We claim, for almost every time,
$$
 \|\partial_t U(t)\|_\infty
      \lesssim_Q \lambda h(t)+\lambda f(t)
                         +\varepsilon\lambda^{5/3} E_* . \tag{2}
$$
The first term bounds $A^i\partial_i U$ by a smooth
multiplier equal to one on the output support, with
differentiated kernel of $L^1$ norm $O_Q(\lambda)$.
The second bounds $Q_\lambda F_G$ by the $L^2$ kernel norm.

For $A=A^i$ and kernel $k_\lambda(y)=\lambda^2 k(\lambda y)$
of $Q_\lambda$, integrate by parts in space to obtain
$$
\begin{aligned}
 [Q_\lambda,A]\partial_iG(x)
   &=\int \partial_i k_\lambda(y)
           (A(x-y)-A(x))G(x-y)\,dy\\
   &\quad-Q_\lambda((\partial_i A)G)(x).
\end{aligned}
$$
The first term is bounded by the last term in (2), using
$[A]_{C^{1/3}_x}\lesssim\varepsilon$ by D08a and
$\||y|^{1/3}\nabla k_\lambda\|_2\lesssim_Q\lambda^{5/3}$.
In $\partial_i A=dA(q)\partial_i q$ split the derivative of
$q$ before multiplying by the bounded matrix $dA(q)$.
The slice $H^{4/3}$ bound, the two-dimensional spatial
Bernstein inequality and the geometric sums give
$$
 \|S_j\partial_i q\|_\infty\lesssim\varepsilon\lambda^{2/3},
 \qquad
 \|(1-S_j)\partial_i q\|_2\lesssim\varepsilon\lambda^{-1/3}.
$$
The first sum includes the unit ball. The respective
products with $G$ are in $L^2$ and $L^1$. Use
$\|k_\lambda\|_2\lesssim_Q\lambda$ for the first and
$\|k_\lambda\|_\infty\lesssim_Q\lambda^2$ for the second.
Both contributions are $O_Q(\varepsilon\lambda^{5/3}E_*)$,
even for two high inputs with much lower output.

These identities hold in distributions by writing
$A\partial_iG=\partial_i(AG)-(\partial_i A)G$.
Spatial truncations can be removed against the rapidly
decreasing kernels by the stated bounds. No global
$L^2$ bound for $\partial_iG$ is required. By D08c §1,
$G\in C_KL^2_x$. After convolution the right hand side of
(1) belongs to $L^1_K C_0(\mathbb R^2)$ by the same product
estimates and $U\in C_K C_0$. Integrating the distributional
identity in that space justifies the use of (2) between
any two times, including the faces.

## 2. Intervals of one wavelength

If $|K|<r$, at most two closed grid intervals meet $K$.
Use $h\lesssim_Q\lambda E_*$. Otherwise divide $K$ into
$N=\lfloor\lambda|K|\rfloor$ equal closed subintervals
$J_i$ with disjoint interiors. Then $r\le|J_i|<2r$.
Integrate (2) between two times of $J_i$ and average in
the starting time. Hölder on the term $\lambda\int_{J_i}h$
and on the starting value gives
$$
 \sup_{J_i}h\lesssim_Q
  \left(\lambda\int_{J_i} h^4\,dt\right)^{1/4}
       +\lambda\int_{J_i} f\,dt+\varepsilon\lambda^{2/3}E_* .
$$
Use D10a (2) with $D=K$, positivity of $f$ and
$N\le\lambda|I|\le\delta\lambda^{2/3}$. Then
$$
 \sum_i\sup_{J_i}h^4\lesssim_Q
    \lambda\|h\|_{L^4_K}^4+\lambda^4\|f\|_{L^1_K}^4
             +N\varepsilon^4\lambda^{8/3}E_*^4
    \lesssim_Q \lambda^4 E_*^4 . \tag{3}
$$
Each $J_i$ meets at most four closed grid intervals $C_k$.
For each $k$ bound the fourth power of the supremum on
$K\cap C_k$ by the sum over the $J_i$ meeting it.
Thus (3) proves D10a (3) with any grid origin.

The proof uses the equations only for a single time
derivative of the projected form. In particular a sharp
source pulse of time width much smaller than $r$ still
costs only its $L^1$ mass.
