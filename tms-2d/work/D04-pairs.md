# D04d · Stability for arbitrary pairs

22 December 2026 · [Statement](D04-data.md) · [Physical estimates](D04-chart.md)

## 1. Measuring plane separation in the data

We prove D04c (3). Use the same unit scale, translated cells, cutoffs and
notation as in D04c. Write $(f,v),(\widetilde f,\widetilde v)$ for the two
rescaled ordinary data and $U,\widetilde U$ for their evolutions.
Choose $\lambda_*\in C_c^\infty(B_6)$ equal to one on $B_5$ and put
$$
 d_i=\|\lambda_*(z)(\Delta f,\Delta v)(i+z)\|_{\mathcal H^{1/2}_z},
 \qquad
 \sum_i d_i^2\lesssim\|(\Delta f,\Delta v)\|_{\mathcal H^{1/2}}^2 .
 \tag{1}
$$
The square sum uses D04c §4, including duality for the negative order.

Point evaluation of the slope is unavailable in this difference norm.
Instead compare each sampled slope with its average against $\psi$.
By (5) of D04c the error for either datum is at most $\epsilon$.
Consequently
$$
 |\Delta h_i|\lesssim d_i,\qquad
 |\Delta p_i|\le C d_i+2\epsilon . \tag{2}
$$
For the first inequality test the height against $\psi$. For the second
test the velocity against $\psi$ and the height against $-\partial_j\psi$
in each spatial component. All tests are supported where $\lambda_*=1$.
In particular no spatial derivative of the difference data is needed in
a positive norm.

For example, take zero height and velocity $a\lambda^{-1/3}F(\lambda x)$
against zero data at the unit scale, with $F$ smooth, compactly supported
and $F(0)=1$. For fixed small $a$ the homogeneous $4/3$ slope norm stays
bounded. The sample at zero has size $a\lambda^{-1/3}$, whereas
$d_0\lesssim a\lambda^{-11/6}$ by scaling the $\dot H^{-1/2}$ norm
for large $\lambda$. The latter is finite since $|\xi|^{-1}$ is locally
integrable in two dimensions. Dropping the additive term in (2) would
therefore fail.

## 2. Comparison on one cell

Let $\lambda_i$ be the partition of D04c §4, supported in $B(i,2)$.
We show for each $i$ that
$$
\begin{aligned}
 &\sup_{|\tau|\le1}\|\lambda_i\Delta U[\tau]\|_{\mathcal H^{1/2}}+
 \|\lambda_i\Delta U\|_{L^{20/3} L^5}+
 \|\lambda_i\Delta U\|_{L^8 L^{14/3}}\lesssim d_i .
\end{aligned} \tag{3}
$$
The mixed norms use the unit interval on each side of zero. Choose a small
fixed $\delta>0$ depending on the D04a threshold and cutoffs, and choose
$\epsilon$ smaller still. It suffices to use D04a at $s=7/3$ throughout.

**If $|\Delta p_i|\le\delta$.** Keep $p_i$ for both graphs in this cell.
For the second graph take (4) of D04c with its own mean $\widetilde h_i$
and with $p_i$ replacing $\widetilde p_i$. The cost of this change in
$\mathcal H^{7/3}$ is at most $C_\chi\delta$ since it is the cutoff of
affine data. Thus $\epsilon+C_\chi\delta$ can be taken strictly within
the D04a threshold, including the constant from differentiating height.
The two perturbation data now differ by
$$
 \left(\chi(z)\big(\Delta f(i+z)-\Delta h_i\big),
              \chi(z)\Delta v(i+z)\right),
$$
of $\mathcal H^{1/2}$ norm at most $C d_i$ by (1)–(2). Apply (7) of D04a
and its two mixed norm estimates in this single plane. After restoring the
affine graphs only $\Delta h_i$ remains from the affine terms.
The new second solution represents $\widetilde U$ in $B(i,2)$ for
$|\tau|\le1$, since its initial data agree on $B(i,4)$ and D04a (2)
holds by D04b. Multiplying by $\lambda_i$ proves (3).

**If $|\Delta p_i|>\delta$.** Take $2\epsilon\le\delta/2$ in (2) to get
$|\Delta p_i|+\epsilon\lesssim d_i$. Use the two original graphs in their
respective planes. Their perturbations are each bounded by $K\epsilon$
in $C\mathcal H^{7/3}$ by D04a (7). This controls all three norms after
multiplication by $\lambda_i$, by Sobolev embedding and finite time.
The difference of the affine terms on this support costs at most
$C(|\Delta h_i|+|\Delta p_i|)$, including the time derivative. This proves
(3) also in this case. Thus no estimate assumes a timelike interpolation
through distant planes.

## 3. Assembly and scaling

For the trace norms use synthesis from D04c §4 with a larger smooth cutoff
identically one on the support of each $\lambda_i$. The sum of the squares
of the suprema in (3) controls the squared supremum norm of the sum.
For each mixed norm first use bounded overlap to bound the pointwise
absolute value of the sum by a constant times the square function of the
entries. Both exponents exceed two, so Minkowski puts the square sum
outside both norms. By (1) the resulting right side is at most
$C\|(\Delta f,\Delta v)\|_{\mathcal H^{1/2}}$.

Return to physical variables. Since $\phi(t,x)=R U(t/R,x/R)$ in two
space dimensions, using the sum norm on the pair gives
$$
\begin{aligned}
 \|\Delta U[\tau]\|_{\mathcal H^{1/2}}
     &= R^{-2} W_R(\Delta\phi[R\tau]),\\
 \|\Delta\phi\|_{L^a_{I_R} L^b_x}
     &=R^{1+1/a+2/b}\|\Delta U\|_{L^a_{[-1,1]} L^b_y}.
\end{aligned} \tag{4}
$$
The first identity also holds at the initial slice. The two powers
$1-1/a-2/b$ are $9/20$ and $25/56$. This proves D04c (3).
The radius in D04c (2) meets all requirements by taking $\delta$ fixed,
then $\epsilon$ small enough in §§1–2 and D04c, then fixing $c(A,q_*)$.
The resulting half-order estimate is uniform in the upper Sobolev norms.
