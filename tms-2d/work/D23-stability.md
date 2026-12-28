# D23a · Uniform stability for two sets of data

23 December 2026 · [Question](D23.md) · [Construction](D22-data.md) · [Physical chart](D21-chart.md)

## 1. The estimate in graph coordinates

Assume D19, D21 and D22a–b with their dependencies.
Use physical harmonic graph coordinates, $dt,dx$ and
ordinary pairs $\phi[t]=(\phi,\partial_t\phi)(t)$.
Let $D,\widetilde D\in\mathcal H^s=H^s\times H^{s-1}$
on $\mathbb R^2$, $s\ge7/3$. For each datum suppose the
initial slope $P=(\phi_1,\partial_x\phi_0)$ satisfies
$$
       |P|\le A,\qquad Q(P)\ge q_*>0,\qquad
             \|P\|_{\dot H^{4/3}}\le M .
$$
Write $\Delta$ for first minus second. Set
$I_R=[-R,R]$, $R=c(A,q_*)(1+M)^{-3}$ and
$$
 W_R^b(f,v)=\|\langle R D_x\rangle^b f\|_2+
                   R\|\langle R D_x\rangle^{b-1}v\|_2 .
$$
**Conditional theorem.** For a common $c>0$ small enough
and every closed interval $J\subset I_R$ of length
$0<hR\le R$ the solutions of D22a satisfy
$$
\begin{aligned}
 &\sup_{I_R} W_R^{1/2}(\Delta\phi[t])\\
 &\quad+R^{9/20}h^{-1/20}\|\Delta\phi\|_{L^{20/3}_J L^5_x}\\
 &\quad+R^{25/56}h^{-3/56}\|\Delta\phi\|_{L^8_J L^{14/3}_x}
       \lesssim_{A,q_*} W_R^{1/2}(\Delta D) .
\end{aligned} \tag{1}
$$
Taking the two time halves gives the estimate on $I_R$
without the $h$ factors. The trace estimate holds with
$1/2$ replaced on both sides by any $1/6<b<5/6$,
with constant also depending on $b$.

There is no closeness condition on the data. We require
no timelike interpolation between the two physical slopes.
Neither higher norms nor $M$ enter the constant. The proof
also works at any $R>0$ with both local quantities
$\mathcal A_R$ of D22a §2 sufficiently small depending on
$A,q_*$. In particular one can take $R=cM^{-3}$ for $M>0$.
D23g gives uniform estimates in the original norms.

## 2. Measuring the difference of the planes

Set $\tau=t/R$, $y=x/R$, $U(\tau,y)=R^{-1}\phi(R\tau,Ry)$,
$(f,v)=U[0]$, $W=(v,\partial_y f)$. Use the same notation
with tildes. For $i\in\mathbb Z^2$ take the cutoffs,
planes and constants of D22a (2),
$$
\begin{aligned}
 p_i&=W(i),\qquad h_i=\int\psi(z) f(i+z)\,dz,\\
 X_i&=\big(\chi(z)(f(i+z)-h_i-p_{i,{\rm sp}}\cdot z),
                          \chi(z)(v(i+z)-p_{i,0})\big).
\end{aligned}
$$
Here $\chi$ is supported in $B_5$, one on $B_4$, and
$\psi$ is even, nonnegative, smooth of unit mass in $B_1$.
For any prescribed small $\epsilon>0$ take the local
threshold small enough that on every cell
$$
 \|X_i\|_{\mathcal H^{7/3}}+
             \|W(i+\cdot)-p_i\|_{L^\infty(B_5)}\le\epsilon
$$
and likewise for the second datum. D22a (3) suffices.

Take $\eta$ smooth supported in $B_6$ and equal to one
on $B_5$. For $0<b<1$ put
$d_i=\|\eta(\Delta f,\Delta v)(i+\cdot)\|_{\mathcal H^b}$,
where $\eta$ multiplies both translated entries. Then
$$
\begin{aligned}
 \sum_i d_i^2&\lesssim_b\|\Delta(f,v)\|_{\mathcal H^b}^2,\\
 |\Delta h_i|&\lesssim_b d_i,\qquad
 |\Delta p_i|\le C_b d_i+2\epsilon .
\end{aligned} \tag{2}
$$
The sum follows from D22a (5) at $b,b-1$. Pair the
height with $\psi$ and $-\partial_j\psi$ in $H^{-b}$,
the velocity with $\psi$ in $H^{1-b}$. These tests give
the mean height and the averaged slope difference.
Replacing each average by its central value costs at
most $\epsilon$. A point evaluation bound without this
allowance fails, as tested in D23c.

## 3. Comparing the solutions on one cell

Let $\delta>0$ be small enough for the D21b threshold,
then choose $4\epsilon\le\delta$ with room in D22b §1.
Take $1/6<b<5/6$ in (2). We construct a height $G_i$
on $I\times\mathbb R^2$, $I=[-1,1]$, equal to
$\Delta U(\tau,i+z)$ on $I\times B_2$, with
$$
 \sup_I\|G_i[\tau]\|_{\mathcal H^b}\lesssim_b d_i,\qquad
 \|G_i\|_{L^p_K L^q}\lesssim h^\kappa d_i\quad(b=1/2).
 \tag{3}
$$
Here $K=J/R$, and $(p,q,\kappa)$ equals
$(20/3,5,1/20)$ or $(8,14/3,3/56)$. Constants may
depend on the compact plane family and fixed cutoffs.

**Close planes.** If $|\Delta p_i|\le\delta$, retain $X_i$
and use the second mean $\widetilde h_i$ and the first
plane $p_i$ for the second graph. Its new perturbation is
$$
 Y_i=\widetilde X_i-
                \chi(\Delta p_{i,{\rm sp}}\cdot z,\Delta p_{i,0}) .
$$
The cost in $\mathcal H^{7/3}$ is at most $C_\chi\delta$,
including the cutoff derivative. Hence both perturbations
are strictly admissible. Write $(a_i,b_i)=X_i-Y_i$.
They equal $\chi(\Delta f(i+z)-\Delta h_i,\Delta v(i+z))$,
with norm $\lesssim_b d_i$ in $\mathcal H^b$. In D21b (2)
the normalized velocity is
$n_{p_i}^{-1}(b_i-\beta_{p_i}\cdot\partial_z a_i)$ at
the corresponding point. The derivative acts on all of
$a_i$, including $\chi$. The shift reappears on return.

Take the difference of the two perturbation solutions on
$p_i$ and add $\Delta h_i$ times a smooth cutoff equal to
one on $B_2$. Initial agreement of the full graphs with
their respective data on $B(i,4)$ and D21a (2) give
the required identity through both faces. D21b (3) gives
the trace bound. In D19f (1) the normalized interval has
length $n_{p_i}h$, so the mixed estimate costs the bounded
factor $n_{p_i}^{\kappa-1/p}(\det D_{p_i})^{-1/q}$.
The offset costs $C h^{1/p}|\Delta h_i|$. This proves (3).

## 4. Distant planes and the global sum

If $|\Delta p_i|>\delta$, write $m_i$ for the difference
of the $\psi$ averages of the slopes. Then
$$
          \epsilon+|\Delta p_i|\lesssim |m_i|\lesssim_b d_i .
$$
Keep both original perturbation solutions of D22b (1).
For $G_i$ subtract them and add the affine difference
$$
      \Delta h_i+\tau\Delta p_{i,0}+\Delta p_{i,{\rm sp}}\cdot z
$$
multiplied by the same fixed cutoff. Its time derivative
contributes $\Delta p_{i,0}$ times that cutoff. Each
perturbation costs $C\epsilon$ in $C(I,\mathcal H^{7/3})$
by D21b (3). Spatial embedding and $h^{1/p}\le h^\kappa$
give (3). All these bounds apply on intervals crossing zero.

Take the partition $\lambda_i$ of D22b §2, supported in
$B(i,2)$. Then
$$
          \Delta U(\tau,y)=\sum_i\lambda_i(y)G_i(\tau,y-i).
$$
By D22a (5) at $b$ and $b-1$ the trace cost is bounded
by $C_b(\sum_i\sup_I\|G_i[\tau]\|_{\mathcal H^b}^2)^{1/2}$.
For the mixed norms bound the squared absolute value by
the sum of squares times the overlap count. The triangle
inequality in $L^{p/2}_K L^{q/2}$ puts the square sum
outside both norms. All tails converge by (2)–(3).

In two space dimensions we have exactly
$$
\begin{aligned}
 W_R^b(\Delta\phi[R\tau])&=R^2\|\Delta U[\tau]\|_{\mathcal H^b},\\
 \|\Delta\phi\|_{L^p_J L^q_x}
           &=R^{1+1/p+2/q}\|\Delta U\|_{L^p_K L^q_y}.
\end{aligned} \tag{4}
$$
Use sum norms for the pairs. The exponents $1-1/p-2/q$
are $9/20$ and $25/56$. This proves (1) and the asserted
trace extension. The constants require only the lowest
smallness, the cutoff bounds and the stated orders.
