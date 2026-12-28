# D14c · Covariant energies of every integer order

22 December 2026 · [Frame](D08-frame.md) · [Current](D08-current.md) · [First columns](D11-energy.md)

## 1. Commuting before taking frame components

Let $q$ be the slope of an existing smooth solution in
D14a on a compact interval $J$. In this part assume only
$E=\sup_J\|q\|_{H^{4/3}}\le e_*$ for a fixed small $e_*$.
Set $B^2=\sum_{j\ge0}\mu_j\|P_j q\|_\infty^2$.
We use D08a (1) on each slice. The orthonormal frame $e$,
with $e_0$ future, satisfies
$$
 |e-I_3|\lesssim E,\qquad \|\mathbf D e\|_\infty\lesssim B^2.
$$
These estimates in D08a are independent of the time budget.
Equivalently apply them on sufficiently short subintervals
with the same frame built on each slice.

**Proposition.** For every integer $m\ge1$ there is an energy
on the exact graph with
$$
 \mathcal E_m(t)\simeq_m\|q(t)\|_{H^m}^2,\qquad
 |\mathcal E_m'(t)|\lesssim_m B(t)^2\mathcal E_m(t).
 \tag{1}
$$
The choice of $e_*$ is independent of $m$. The constants
may depend on the plane bounds, cutoffs and $m$.

Put $r=m-1$, $W=\mathbf D^r\Theta$ with all ordered derivative
slots. Retain the first slot of $\Theta$ as a one-form and
contract all the others with frame vectors. In components,
$$
 (G_{I,b})_\nu=W_{\alpha_1\ldots\alpha_r\nu\beta}
       e_{i_1}^{\alpha_1}\cdots e_{i_r}^{\alpha_r}e_b^\beta,
 \qquad I\in\{0,1,2\}^r,\quad b=0,1,2.
$$
All array sizes below are positive. In particular
$\sum_{I,b}|G_{I,b}|^2\simeq_m|W|^2$ by invertibility of
the frame. With $\mathcal L G=(\mathbf D^\nu G_\nu,dG)$,
we claim
$$
 \sum_{I,b}|\mathcal L G_{I,b}|
 \lesssim_m B^2|W|+
    \sum_{i+j+k=r-1}|\mathbf D^i\Theta|\,
                   |\mathbf D^j\Theta|\,|\mathbf D^k\Theta| .
 \tag{2}
$$
The sum is empty at $r=0$.

Indeed $\mathbf D_\mu\Theta_{\nu\beta}$ is symmetric in all
three slots by Codazzi in the flat ambient metric. Its trace
vanishes by minimality. In the trace in $\mu,\nu$ and the
difference in $\mu,\nu$ of $\mathbf D_\mu W_{\alpha_1\ldots\alpha_r\nu\beta}$,
move $\mathbf D_\mu$ past all $r$ derivatives. The term with
no commutation error is zero since $\mathbf D H_q=0$.
At a point in a parallel frame the commutator acts on every
covariant slot, including the derivative slots. Successive
uses of the product rule therefore give contractions of
$\mathbf D^a\mathbf R$ and $\mathbf D^b\Theta$ with
$a+b=r-1$. Gauss gives the sum in (2). Differentiating
the contracting frame vectors gives the first term,
including the skew connection. No second derivative of
the frame occurs.

For example at $r=1$, with the curvature convention at
the end, the divergence before frame contraction is
$$
\begin{aligned}
 \mathbf D^\nu\mathbf D_\alpha\Theta_{\nu\beta}
 &=-H_q^{\mu\nu}\big(\mathbf R^\sigma{}_{\nu\mu\alpha}\Theta_{\sigma\beta}
          +\mathbf R^\sigma{}_{\beta\mu\alpha}\Theta_{\nu\sigma}\big)\\
 &=-(\Theta_{\rho\sigma}\Theta^{\rho\sigma})\Theta_{\alpha\beta}.
\end{aligned} \tag{3}
$$
Indeed the two matrix cubes cancel after inserting
$\mathbf R_{\gamma\nu\mu\alpha}
=\Theta_{\gamma\mu}\Theta_{\nu\alpha}
-\Theta_{\gamma\alpha}\Theta_{\nu\mu}$ and using zero trace.
The scalar in parentheses is signed.

## 2. A slice estimate for the cubic terms

After solving time derivatives, every entry of
$\mathbf D^i\Theta$ is a finite sum of expressions
$$
 A(q)\prod_{\nu=1}^s\partial_x^{a_\nu}q,\qquad
 a_\nu\ge1,\qquad \sum_\nu a_\nu=i+1 . \tag{4}
$$
Here and below an array denotes any required component and
$A$ is smooth and bounded on the ball. Indeed
$\Theta=a_q\partial q$ and the coordinate connection is
$\mathbf\Gamma^\alpha_{\mu\nu}=U_q^\alpha\partial_\mu q_\nu$.
A coordinate derivative raises the total order by one.
For time use $\partial_t q=\mathsf A^j(q)\partial_j q$,
commuting through all spatial derivatives and applying the
product rule. A connection term inserts another first
derivative. This proves (4) by induction.

The cubic terms of (2) now have $s\ge3$ factors with
$\sum a_\nu=m+1$. For any such product,
$$
 \left\|\prod_{\nu=1}^s\partial_x^{a_\nu}q\right\|_2
 \lesssim_m B^2\|q\|_{H^m}. \tag{5}
$$
To see the summation, write
$$
 d_j=\|q_j\|_\infty,\quad c_j=\mu_j^{1/2}d_j,\quad
 h_j=\mu_j^m\|q_j\|_2,\qquad
 (K_\eta f)_l=\sum_{j\le l}2^{-\eta(l-j)}f_j .
$$
Here $d_j\lesssim E\mu_j^{-1/3}$ by spatial Bernstein,
$\|c\|_{\ell^2}=B$, and $\|h\|_{\ell^2}\simeq_m\|q\|_{H^m}$
by bounded overlap and the partition of unity.

Expand only the differentiated factors. Order the inputs
so the first has largest frequency $\lambda=\mu_l$,
breaking ties in a fixed order. Estimate that factor in
$L^2$, all others in $L^\infty$, and take out $c_j$ on
the second and third. Since $\sum a_\nu-1=m$, the
absolute sum is bounded, up to finitely many permutations,
by
$$
 C_m\sum_l h_l
 (K_{a_2-1/2}c)_l(K_{a_3-1/2}c)_l
 \prod_{\nu=4}^s(K_{a_\nu}d)_l .
$$
The last factors are bounded by $C E$ and the two kernels
acting on $c$ are summable. Taking $h$ in $\ell^\infty$
and both convolutions in $\ell^2$ proves (5). The estimate
includes comparable large inputs, the unit ball and arbitrary
low returns. There is no output orthogonality assumption.

## 3. Recovering the spatial derivatives

Equation (4) at order $r$ controls $W$ from above in $L^2$
by $C_m\|q\|_{H^m}$. In fact the terms with at least two
factors have the better bound
$$
 \left\|\prod_{\nu=1}^s\partial_x^{a_\nu}q\right\|_2
 \lesssim_m E\,\|q\|_{H^{m-1/6}},
 \qquad s\ge2,\quad \sum_\nu a_\nu=m. \tag{6}
$$
With the largest input as above, each remaining factor
contributes $(K_{a_\nu}d)_l\lesssim_m E\mu_l^{-1/3}$
since $a_\nu\ge1$. Sum
$C_m E\sum_l\mu_l^{m-1/3}\|q_l\|_2$ by Cauchy–Schwarz.

For the converse take all derivative slots and the first
$\Theta$ slot spatial, leaving $\beta$ arbitrary. Then
$$
 W_{i_1\ldots i_r j\beta}
 =a_q\partial_{i_1}\cdots\partial_{i_r}\partial_j q_\beta
         +\mathcal R_{i_1\ldots i_r j\beta}. \tag{7}
$$
Every derivative of $a_q$ and every connection insertion
gives at least two factors as in (6), even when a time
index is generated by the connection. Since $a_q$ is
bounded away from zero, (7) controls all top spatial
derivatives up to this remainder. For $m\ge2$ interpolate
$\|q\|_{H^{m-1/6}}$ between $L^2$ and $H^m$, absorbing
half the top norm and paying $C_m\|q\|_2$. At $m=1$
there is no remainder. Consequently
$$
 \|q\|_2+\|W\|_2\simeq_m\|q\|_{H^m}. \tag{8}
$$
No reduction of the smallness threshold with $m$ is needed.

## 4. The current and the higher norms

Take the family of one-forms $\mathcal G_m$ consisting of
$q$ and all $G_{I,b}$ in §1. As in D11a §4,
$\mathcal Lq=0$ by exactness and $\square_{\mathbf g}F=0$.
Use the stress tensor and future current
$$
 S[G]=G\otimes G-\tfrac12\mathbf g\,H_q(G,G),\qquad
 \mathfrak j^\alpha[G]=-S[G]^\alpha{}_\beta e_0^\beta,\qquad
 \mathcal E_m=\sum_{G\in\mathcal G_m}
             \int_{\Sigma_t} S[G] (T,e_0)\,d\mu_g .
$$
Here $T^\flat=-n\,dt$ and
$dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g$.
By D08c (2)–(3),
$$
\begin{aligned}
 \varrho\mathfrak j^0[G]&=\sqrt{\det g}\,S[G] (T,e_0)
                                   \simeq |G|^2,\\
 |\partial_\alpha(\varrho\mathfrak j^\alpha[G])|
 &\lesssim\varrho\big(|\mathcal L G|\,|G|+B^2|G|^2\big).
\end{aligned}
$$
Integrate from the earlier face to the later one with
spatial exhaustion. The boundary error at radius $R$
is at most $C_m R^{-1}|J|\sup_J\|q\|_{H^m}^2$ by (8).
Equations (2), (5) and (8) give
$\sum_{\mathcal G_m}\|\mathcal LG\|_2\lesssim_m
 B^2\|q\|_{H^m}$. Substituting in the current proves (1).
Indeed (4) and the solved system give $W\in C^1_JL^2$.
Smooth Sobolev regularity makes the frame products and
their first derivatives converge uniformly by the summable
tails of $q_j,\partial q_j$ in D08a §§3–4. Thus
$e\in C^1_JL^\infty$ and $B^2$ is continuous. The derivative
bound holds at every time, one-sided at the faces.

In particular for any $t_0\in J$,
$$
 \sup_J\|q\|_{H^m}\le C_m
 \exp\left(C_m\int_J B^2\,dt\right)\|q(t_0)\|_{H^m}.
 \tag{9}
$$
Apply D13a (1)–(2) on each existing interval of length
at most one from the initial slice. Decrease $c$ in
D14a once to ensure $E\le e_*$. Since
$\mathcal I(J)\lesssim |J|^{2/3}E_{1/3,0}^2$, at $m=3$
we may take $M_*=C_3\|q^{\rm in}\|_{H^3}$ in the restart
of D14b §4. This proof dispenses with D13c (4).
At every integer $m\ge1$ we obtain on the common interval
$$
 \sup_{[-1,1]}\|q(t)\|_{H^m}\lesssim_m\|q^{\rm in}\|_{H^m}.
 \tag{10}
$$
This is a supremum of Sobolev norms. The stronger order
of summation in $X_m$ would require another argument.
The entire proof of (1) uses an exact graph.
