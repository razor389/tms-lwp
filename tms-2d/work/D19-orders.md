# D19c · Dispersion of the commuted one-forms

23 December 2026 · [Norms](D19-construction.md) · [Covariant energies](D14-covariant.md) · [One-form estimate](D10-oneforms.md)

## 1. One output at an arbitrary integer order

Take a smooth solution of D14a with $E_{1/3}(D)<c$ and
write $q=dF$. Fix an integer $m\ge2$. We prove
$$
 \sup_{k\ge0} Z_{k,m}(q)\lesssim_m L_m,\qquad
             L_m=\|q[D]\|_{H^m}. \tag{1}
$$
This has a supremum over $k$. A square sum of the right
side would diverge. We will sum using estimates on
differences at a lower order. In particular for height
order $m+1$,
$$
 \sup_k\mathcal W_{k,m+1}(F)
             \lesssim_m\|P_0 D_0\|_2+L_m . \tag{2}
$$
For $k\ge1$ recover $P_k F$ from its spatial gradient
with an annular inverse derivative. At zero integrate
$P_0F_t$ in time, then use the spatial ball Bernstein
bound and $M_0(h)=h^{1/4}$. This proves (2) from (1).

Let $W=\mathbf D^{m-1}\Theta$. Use the D08a frame
$e_a$ to form the columns
$$
 (G_{J,b})_\nu=
 W_{\alpha_1\ldots\alpha_{m-1}\nu\beta}
                e_{j_1}^{\alpha_1}\cdots e_{j_{m-1}}^{\alpha_{m-1}}
                e_b^\beta,\qquad J=(j_1,\ldots,j_{m-1}).
$$
They are coordinate one-forms. With
$\mathcal L G=(\mathbf D^\nu G_\nu,dG)$, D14c (1)–(2),
(5), (8)–(10) give
$$
 \sup_I(\|q\|_{H^m}+\|G\|_2)\lesssim_m L_m,\qquad
 \|\mathcal L G(t)\|_2\lesssim_m B(t)^2 L_m. \tag{3}
$$
Here $G$ denotes the whole list. The commutations precede
the frame contractions. The curvature terms have three
differentiated factors and the frame derivative is bounded
by $CB^2$. This uses the exact graph and the full connection
estimate of D08a (1). In particular the columns meet the
local $C^1$ condition in D10a.

## 2. From the short intervals to the observation interval

Write $E=E_{1/3}(D)$, $\lambda=\mu_k\ge2$.
D13a (2) on the two halves of $I$ gives
$\mathcal I(K)=\int_K B^2\,dt\lesssim E^2 h^{2/3}$
also for $K$ crossing zero. D14a (2) gives
$\sup_I\|q\|_{H^{4/3}}\lesssim E$. Choose the smallness
threshold of D10a for the single fixed annular symbol
of $P_k$. It is independent of $m$.

As in D13c §1 divide $K$ at successive masses
$\delta\lambda^{-1/3}$ of $(1+B^2)\,dt$. Each resulting
positive interval $J'$ is a permissible slab in D10a (1).
There are at most
$$
          1+\delta^{-1}\lambda^{1/3}(h+\mathcal I(K))
$$
such intervals, allowing the last one to have smaller
mass. By D10a (2) and (3) above,
$$
 \|P_k G\|_{L^4_{J'}L^\infty_x}
   \lesssim_m\lambda^{3/4}\min(1,\lambda|J'|)^{1/4} L_m .
$$
Only the output is projected. The source bound follows
by integrating (3) over $J'$. Sum fourth powers using
the interval count or the total length, whichever gives
the smaller bound. We obtain
$$
\begin{aligned}
 \lambda^{-10/3}\|P_k G\|_{L^4_K L^\infty}^4
 &\lesssim_m L_m^4
    \min\big(h\lambda^{2/3},\lambda^{-1/3}+h+\mathcal I(K)\big)\\
 &\lesssim_m M_k(h)^4 L_m^4 .
\end{aligned} \tag{4}
$$
There is no derivative of an output projection in this
step. In particular the source on a slab involves the
full energy in (3) only once before the fourth power.

To apply (4) to $q$ we must convert the frame components
back to coordinates inside the output. We also have to
estimate products of lower derivatives at the same
frequency. The spatial $H^m$ bound alone would give
$\lambda$ in place of $\lambda^{5/6}$ for a top derivative
in the fourth norm on a unit interval.

## 3. Spatial derivatives at the output

For all spatial derivative indices and either kind of
slope component, D14c (4), (7) and inversion of the frame
give, with finite component sums understood,
$$
 \partial_x^m q=A(q,e)G+\sum_\alpha A_\alpha(q,e)R_\alpha,
 \qquad
 R_\alpha=\prod_{i=1}^n\partial_x^{a_i}q,\quad
       n\ge2,\quad a_i\ge1,\quad \sum_i a_i=m . \tag{5}
$$
Indeed the term with no differentiated coefficient is
$a_q\partial_x^m q$. All connection terms and derivatives
of $a_q$ have at least two factors after solving for time
derivatives. The frame is inverted algebraically. For each
coefficient $A$ here,
$$
 \|A\|_\infty\lesssim_m1,\qquad
 \sup_I[A]_{C^{1/3}_x}\lesssim_m E
$$
by D08a §5. For $U=G$ or $R_\alpha$ we thus have on a slice
$$
 \|[P_k,A]U\|_\infty\lesssim_m E\lambda^{2/3}\|U\|_2 . \tag{6}
$$
The $L^2$ norm of the projection kernel times $|x|^{1/3}$
is $O(\lambda^{2/3})$ in dimension two.

To bound $P_kR_\alpha$ first remove its coefficient as
in (6). Decompose the differentiated factors and let $j$
be the largest input index. Place that factor in $L^2$,
and sum the others in $L^\infty$. For each $a\ge1$,
$$
 \sum_{l\le j}\|\partial_x^a P_l q\|_\infty
       \lesssim_a E\mu_j^{a-1/3}.
$$
This uses the $H^{4/3}$ bound. As in D14c (6), the cost
at largest index $j$ is at most
$C_m E\mu_j^{m-1/3}\|P_j q\|_2$. Summing gives
$\|R_\alpha\|_2\lesssim_m E L_m$ by Cauchy–Schwarz.
For the output $k$ only $j\ge k-C_m$ occur since the
product has spatial Fourier radius at most $2n\mu_j$.
This leaves all possible cancellations to lower output.

## 4. Recovery and the size of the error

Summing only the permitted indices in §3 gives
$$
\begin{aligned}
 \|P_k R_\alpha\|_\infty
 &\lesssim_m E\lambda
      \sum_{j\ge\max(0,k-C_m)}\mu_j^{m-1/3}\|P_j q\|_2\\
 &\lesssim_m E\lambda^{2/3} L_m .
\end{aligned} \tag{7}
$$
The last step is again Cauchy–Schwarz on the slice,
using $\sum_{j\ge k-C_m}\mu_j^{-2/3}\lesssim_m\lambda^{-2/3}$
with indices restricted to $j\ge0$. The support argument
is applied to the pure product. The variable coefficient
in (5) may contain much higher frequencies, already
accounted for by (6).

Combine (4)–(7). For every observation interval,
$$
 \|P_k\partial_x^m q\|_{L^4_KL^\infty}
       \lesssim_m\big(\lambda^{5/6}M_k(h)
                     + E h^{1/4}\lambda^{2/3}\big)L_m .
$$
The second term is controlled by the first, since
$h^{1/4}\le M_k(h)$. Apply an inverse spatial derivative
of order $m$ on the projected array. For example, on
the rescaled annulus take the multipliers
$$
        \binom m\alpha
        \frac{(-i\xi)^\alpha}{|\xi|^{2m}}\chi_1(\xi),
                   \qquad |\alpha|=m,
$$
where $\chi_1$ is smooth, annular and one on the rescaled
support. Summing against $(i\xi)^\alpha$ gives one there.
The kernels have bounded $L^1$ norms depending on $m$,
with the factor $\lambda^{-m}$ on restoring the scale.
This yields the desired fourth norm of $P_k q$.

The trace part uses (3). At $k=0$ spatial Bernstein gives
a fourth norm of size $C h^{1/4} L_m$. This completes
(1)–(2) at every integer $m\ge2$. The argument requires
no smallness depending on the order of commutation.
