# D19e · Strong limits of the second form and the acceleration

23 December 2026 · [Slope bounds](D19-summation.md) · [Frame construction](D08-frame.md)

## 1. Spatial estimates for the coefficients

Set $\gamma=s-2\ge1/3$, $r=1+\gamma$ and
$$
   \|U\|_{X_r}=\|(\mu_j^r\sup_I\|P_jU(t)\|_2)_j\|_{\ell^2}.
$$
By D19d (4), $q$ is small in $X_{4/3}$ and bounded in
$X_r$. We will use a smooth matrix function $A(q,e)$
on the coefficient range of the D08a frame. Write
$A^0=A(0,I_3)$. We claim
$$
        \|A-A^0\|_{X_r}\lesssim_r \|q\|_{X_r}, \tag{1}
$$
with constants also depending on the fixed coefficient
function. The map in (1) is continuous. Only spatial
control of the frame is needed.

For clarity, use D08a (4), §4 on each slice with
$q_j=P_j q$, $s_j=S_jq$, $s_{-1}=0$, $Y_{-1}=I_3$.
The column matrices and frame approximations are
$$
\begin{aligned}
 Y_j&=(I_3-U_{s_j}\otimes q_j)Y_{j-1},\\
 e^{(j)}&=Y_j(m^{-1}Y_j^T\mathbf g_{s_j}Y_j)^{-1/2}.
\end{aligned}
$$
The power uses the series near the identity. Indeed
$\sum_j\sup_I\|q_j\|_\infty\lesssim\|q\|_{X_{4/3}}$
by Bernstein. The subproducts are uniformly bounded
by the exponential of a constant times this sum, and
$Y_j-I_3$ stays small. Thus the same algebraic construction
converges uniformly for the limiting slope. The identity
$(e^{(j)})^T\mathbf g_{s_j}e^{(j)}=m$ passes to the
limit with future time column.

Write $A_j=A(s_j,e^{(j)})$, $A_{-1}=A^0$. The transition
is smooth in $(s_{j-1},Y_{j-1},q_j)$ and gives no change
when $q_j=0$. In particular
$$
 A_j-A_{j-1}=B_j q_j,\qquad
         \|\partial_x^a B_j\|_\infty\lesssim_a\mu_j^a
                         \quad(a\ge0). \tag{2}
$$
Here $a$ denotes a nonnegative integer derivative order.
We verify the uniformity in $j$ next.

## 2. The coefficient tails

For each fixed order $a$, derivatives of the transition
minus identity at level $l$ are bounded in $L^\infty$
by $C_a\mu_l^a\|q_l\|_\infty$. This follows from Bernstein
on $q_l$, $\|\partial_x^b s_l\|_\infty\lesssim_b\mu_l^b$
and the product rule. When differentiating $Y_{j-1}$,
sum over the at most $a$ differentiated factors in its
product. Each contribution has scale at most $\mu_j^a$,
with the remaining sum bounded by a polynomial in
$\sum_l\|q_l\|_\infty$ times the undifferentiated subproduct
bounds. The chain rule for the averaged derivative of
the transition in $q_j$ proves (2).

For an integer $L>r$, (2), the $L^2$ derivative bounds
on $q_j$ and spatial projection give
$$
 \sup_I\|P_i(A_j-A_{j-1})\|_2
    \lesssim_L\min(1,2^{-L(i-j)})\sup_I\|q_j\|_2 .
$$
After weighting, the kernel decays with exponent $r$
for $i\le j$ and $L-r$ for $i>j$. Young proves (1).
For a sequence of slopes converging in $X_r$ the tails
of these sums are uniformly small. For each fixed $j$
all factors defining $B_j$ and their spatial derivatives
through $L$ converge uniformly by Bernstein and smooth
composition at finitely many levels. The product $B_jq_j$
therefore converges in $C(I,H^L)$ for slopes continuous
in $H^r$. This proves continuity in (1) for such slopes.
The same argument with time suprema suffices on $X_r$.

In particular, writing $a_r=\|A-A^0\|_{X_r}$, we have
$$
 \sup_I\|(1-S_{n-4})A\|_2\lesssim_r\mu_n^{-r} a_r
                      \quad(n\ge5). \tag{3}
$$
This also holds with $4/3$ in place of $r$. It is
important here that only the full coefficient is cut
off in (3). The frame at level $n$ need not have Fourier
support below $\mu_n$.

## 3. Multiplication in both norms

For $Z$ in $\mathcal Z^\gamma$ we claim
$$
 \|AZ\|_{\mathcal Z^\gamma}
 \lesssim_\gamma
    (\|A\|_\infty+a_{4/3})\|Z\|_{\mathcal Z^\gamma}
                      +a_r\|Z\|_{\mathcal Z^{1/3}} . \tag{4}
$$
Take output $i$ and input $Z_j=P_jZ$. If $|i-j|\le4$
use $\|A\|_\infty$, the $L^1$ kernel and D19a (2).
For larger gaps put $n=\max(i,j)$. By the supports,
$P_i((S_{n-4}A)Z_j)=0$. The low coefficient has radius
at most $\mu_n/8$ and the smaller block has radius at
most $\mu_n/16$, while the larger annulus starts at
$\mu_n/2$.

For $i>j$ use (3) at $r$. On the trace put the coefficient
in $L^2$ and $Z_j$ in $L^\infty$ by Bernstein. In the
fourth norm put the coefficient in $L^\infty_I L^2_x$
and use $L^2$ to $L^\infty$ Bernstein at the output.
The two costs relative to $C_\gamma a_r Z_{j,1/3}(Z;K)$
are bounded respectively by
$$
\begin{aligned}
 \mu_i^{-1}\mu_j^{2/3}
      &=\mu_j^{-1/3}2^{-(i-j)},\\
 \mu_i^{-5/6}\mu_j^{1/2}M_j/M_i
      &\le\mu_j^{-1/3}2^{-3(i-j)/4}.
\end{aligned}
$$
Here both weights use the same $h$. For $j>i$ use (3)
at $4/3$. On the trace put both factors in $L^2$ with
$L^1$ to $L^2$ Bernstein at output. Use the same fourth
norm argument as above. The costs relative to
$C_\gamma a_{4/3} Z_{j,\gamma}(Z;K)$ are
$$
\begin{aligned}
 \mu_i^{\gamma+1}\mu_j^{-\gamma-4/3}
     &=\mu_i^{-1/3}2^{-(\gamma+4/3)(j-i)},\\
 \mu_i^{\gamma+1/6}\mu_j^{-\gamma-1/2}M_j/M_i
     &\le\mu_i^{-1/3}2^{-(\gamma+1/3)(j-i)} .
\end{aligned}
$$
These summable kernels include the ball and the negative
fourth norm exponent $\gamma-5/6=-1/2$ at the lowest
order. Take the interval supremum and use Young.
Boundedness of $A$ gives $A S_J Z\to AZ$ in
$L^\infty_I L^2_x$, identifying each fixed output.
The summable kernels on $j>J$ control convergence
in the norm of (4).

## 4. Return to graph quantities

Apply (4) to $Z=\partial_x q$. By spatial Bernstein
and D19d (4),
$$
 \|\partial_x q\|_{\mathcal Z^\gamma}\lesssim_s E_\gamma(D),
 \qquad
 \|\partial_x q\|_{\mathcal Z^{1/3}}\lesssim E_{1/3}(D).
$$
By (1), $a_r\lesssim_s E_\gamma(D)$ and
$a_{4/3}\lesssim E_{1/3}(D)$. Thus (4) uses the higher
norm only linearly. It applies to coefficient differences
too, with the corresponding differences in (1), (3)
and the uniform norm. In particular products converge
strongly when the slopes converge in $\mathcal Z^{s-1}$.

On smooth graphs the solved system is D14a (4),
$$
 \partial_t q=\mathsf A^i(q)\partial_i q,\qquad
 \mathsf A^i(q)=
 \begin{pmatrix}
 -2H_q^{0i}/H_q^{00}&-H_q^{ij}/H_q^{00}\\
 \delta_l^i&0
 \end{pmatrix}.
$$
Apply the preceding continuity to the smooth approximations.
Integration in $H^\gamma$ identifies the limiting right
side with $\partial_t q$ up to the faces. It belongs to
$C(I,H^\gamma)$ since convergence in $\mathcal Z^\gamma$
controls uniform convergence of the smooth traces there.
This proves the $C^2$ assertion of D19a for $F$ and its
continuous dependence. The lower rows preserve the
gradient constraint.

The same argument applies to
$$
 \Theta=a_q\partial q,\qquad
 w=e^T\Theta e,\qquad
 \mathbf\Gamma^\alpha_{\mu\nu}=U_q^\alpha\partial_\mu q_\nu .
$$
In particular each is a smooth coefficient of $(q,e)$
times a spatial derivative of $q$. We can include the
second form of the slices $k_{ij}=-n\mathbf\Gamma^0_{ij}$
with $n=(-H_q^{00})^{-1/2}$. These are coordinate or
positive component estimates with no change of foliation.
This proves D19a (3) and all stated strong convergences.
No bound on a time derivative of a limiting frame is used.
