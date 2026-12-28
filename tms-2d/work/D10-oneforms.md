# D10a · One-forms on a short interval

22 December 2026 · [Question](D10.md) · [Original estimate](D01-forms.md) · [Scalar bound](D07-spacetime.md)

## 1. Statement

Use the normalized harmonic graph coordinates in the conventions
at the end. Fix a plane with $|p|\le A_1$, $Q_p\ge q_1>0$ and
a smooth exact graph perturbation $q=dF\in C_I H^\infty$
on a closed interval of positive length. Write
$\mathbf g=\mathbf g_q$. As in D06a (1), take
$\lambda=2^j\ge2$, $r=\lambda^{-1}$ and assume
$$
\begin{aligned}
 \sup_I\|q\|_{H^{4/3}(\mathbb R^2)}&\le\varepsilon,\qquad
 \max(|I|,\mathcal I(I))\le\delta\lambda^{-1/3},\\
 B(t)^2&=\sum_{l\ge0}2^l\|P_l q(t)\|_\infty^2,\qquad
 \mathcal I(J)=\int_J B(t)^2\,dt .
\end{aligned} \tag{1}
$$
Let $Q_{\rm out}$ be any fixed smooth symbol compactly supported
in a spatial annulus and $Q_\lambda=Q_{\rm out}(D_x/\lambda)$,
$D_x=-i\partial_x$. It acts on coordinate components. Only
the output is projected. Use positive component norms, $dt,dx$
and time outermost unless a different measure is specified.

For any closed subinterval $K\subset I$ take a real or complex one-form $G$
locally $C^1$ up to the faces with
$$
 \mathcal LG=(\mathbf D^\alpha G_\alpha,dG),\qquad
 \mathcal E_K(G)=\sup_K\|G(t)\|_2+\|\mathcal LG\|_{L^1_KL^2_x}<\infty .
$$
Both coefficients and differential operators refer to the
given smooth graph. There is no assumption on the full
derivative of $G$ in a global norm.

**Theorem on a given graph.** For $\varepsilon,\delta$
sufficiently small and every measurable $D\subset K$ we have
$$
 \|Q_\lambda G\|_{L^4_D L^\infty_x}
       \lesssim_Q W_\lambda(|D|)\mathcal E_K(G),\qquad
 W_\lambda(d)=\lambda^{3/4}\min(1,(\lambda d)^{1/4}). \tag{2}
$$
This is D01b (1) at height order $7/3$. The thresholds and
constants may depend on the fixed plane bounds, cutoffs and
output symbol. They are uniform in the graph, higher smooth
norms, frequency, intervals, measurable set and trace time.

There is a stronger assertion. For any origin $t_{\rm o}$
let $C_k=[t_{\rm o}+kr,t_{\rm o}+(k+1)r]$, $k\in\mathbb Z$.
Empty intersections contribute zero. Then
$$
 \left(\sum_k\sup_{t\in K\cap C_k}
                 \|Q_\lambda G(t)\|_\infty^4\right)^{1/4}
       \lesssim_Q\lambda\mathcal E_K(G). \tag{3}
$$
The supremum includes both faces of each interval. D08c §1
gives $G\in C_K L^2_x$ and bounds $\mathcal E_K(G)$ by
$C(\|G(s_1)\|_2+\|\mathcal LG\|_{L^1_KL^2_x})$ for any
$s_1\in K$. The smooth output multiplier therefore gives a
continuous map of time into bounded continuous functions
of space, so the ordinary suprema in (3) are well defined.
The interval assumption on $K$ is essential. D10e gives
the correction for an arbitrary closed set of energy times.

For any finite positive Borel measure $\mu$ supported on
$K$ define
$$
 m_r(\mu)=\sup_{s\in\mathbb R}\mu([s,s+r]).
$$
By (3), integrating on the intervals $C_k$ yields
$$
 \|Q_\lambda G\|_{L^4(d\mu)L^\infty_x}
             \lesssim_Q\lambda\,m_r(\mu)^{1/4}\mathcal E_K(G).
 \tag{4}
$$
In particular $m_r(\mathbf1_D\,dt)\le\min(r,|D|)$ recovers
(2). The source norm on the right still uses $dt$.
D10d will show that the dependence on $m_r$ is optimal even
for gradients of homogeneous waves on the given graph.

## 2. Two finite suprema

We prove (2) also by the original argument with Lebesgue
measure. This distinguishes which scalar input is needed
for each result. For functions on $K$ use the following
two normalized quantities,
$$
\begin{aligned}
 \mathcal N_K^{(1)}(U)&=
 \sup_{\substack{D\subset K\ {\rm measurable}\\ |D|>0}}
       W_\lambda(|D|)^{-1}\|U\|_{L^4_D L^\infty_x},\\
 \mathcal N_K^{(2)}(U)&=
       \lambda^{-1}\left(\sum_k\sup_{K\cap C_k}
                                 \|U(t)\|_\infty^4\right)^{1/4}.
\end{aligned}
$$
In the first line use zero when $|K|=0$. Fix the grid for
the second line. Each quantity is subadditive and contracts
under restriction. If $K$ is covered by finitely many closed
pieces $J_i$, then for either choice $\mathcal N$,
$$
 \mathcal N_K(U)^4\le\sum_i\mathcal N_{J_i}(U)^4 . \tag{5}
$$
For the first use $W_\lambda(|D\cap J_i|)\le W_\lambda(|D|)$
at fixed $D$ before taking the supremum. For the second use
the maximum on the pieces meeting each $C_k$. Repeated
endpoints cause no problem even for point evaluations.

For each choice separately let $\mathfrak S$ be the supremum
of $\mathcal N_K(Q_\lambda G)/\mathcal E_K(G)$ over the stated
$K,G$ with positive energy, at fixed graph, $I,\lambda,Q_{\rm out}$.
The first choice gives exactly the quotient of D01b §5.
If the energy vanishes then $G=0$. The convolution kernel
of $Q_\lambda$ has $L^1$ norm $O_Q(1)$ and $L^2$ norm
$O_Q(\lambda)$ in two dimensions. Thus
$$
 \mathfrak S\le C_Q(2+\lambda|I|)^{1/4}<\infty . \tag{6}
$$
Indeed use $\lambda|D|^{1/4}/W_\lambda(|D|)$ in the first
case and count intervals meeting $I$ in the second.
This initial bound may grow with $\lambda$. We will reduce
the coefficient of the same finite supremum below one.

## 3. Observation times for the scalar comparison

For a fixed real smooth radial annular cutoff $\chi$, use the
scalar operator $\psi_f$ of D01a (1) on the original $I$.
It has two inputs $f=(f_+,f_-)$ in the Hilbert direct sum
of two copies of $L^2_\xi$. D07c (1) gives
$$
 \mathcal N_I^{(1)}((\lambda\psi_f,d\psi_f))\lesssim_\chi\|f\|_2 .
$$
This is all the spacetime input needed for (2). For (3)
we use in addition the paired kernel estimate D07c (2).
For any one row $\mathcal W$ of $(\lambda\psi_f,d\psi_f)$
the kernel of its product with its adjoint satisfies
$$
 |\mathcal K((t,x),(s,y))|
       \lesssim_\chi\lambda^2(1+\lambda|t-s|)^{-1/2}. \tag{7}
$$
This includes the diagonal. The estimate was obtained with
$d\xi=\rho\,d\rho\,d\omega$ and the sum of two equal-sign
pairings, since the two input spaces are orthogonal.
It is uniform in both positions.

Choose any $t_k\in C_k\cap I$ and $x_k\in\mathbb R^2$ for
the finitely many nonempty intersections. For $|k-l|\ge2$,
$\lambda|t_k-t_l|\ge|k-l|-1$. For equal or adjacent indices
use the diagonal size in (7). Thus for scalars $z_k$,
$$
 \left\|\sum_k z_k\,\mathcal W(t_k,x_k)^*\right\|_2^2
   \lesssim_\chi\lambda^2
      \sum_{k,l}\frac{|z_k z_l|}{(1+|k-l|)^{1/2}}
   \lesssim_\chi\lambda^2\|z\|_{\ell^{4/3}}^2 . \tag{8}
$$
Here the star denotes the representing vector of a bounded
point evaluation on the input space. The annular integral
makes this evaluation well defined. To prove the last step
put $H(s)=|z_k|$ on $[k,k+1)$, extending the sequence by
zero. On each pair of unit intervals $|s-t|\le1+|k-l|$.
The sum is bounded by the integral of
$H(s)H(t)|s-t|^{-1/2}$, which is at most
$C\|H\|_{4/3}^2$ by D07c (3). This proof includes coincident
observation times.

Duality in the finite sequence space gives a bound
$C_\chi\lambda\|f\|_2$ in $\ell^4$. Take the supremum over
independent choices of the points, approximating each spatial
supremum as needed, and add the finitely many rows. We obtain
$$
 \mathcal N_I^{(2)}((\lambda\psi_f,d\psi_f))\lesssim_\chi\|f\|_2 .
 \tag{9}
$$
No time derivative of the rows is estimated. Both scalar
bounds use the phase with its one common anchor on $I$.
