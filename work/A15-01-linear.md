# A15-01 · Terminal waves on the physical graph

21 December 2026 · [Card](A15.md) · [Duality](A15-01-dual.md) · [Result](A15-01.md)

## Geometry and two first-order equations

Work on a smooth physical solution $\phi$ of the minimal graph
equation from [A13](A13-01.md). Use data in all Sobolev orders
within the enlarged bounds of [C1–C4](A13-01-charts.md) with
$\|q[D]\|_{H^{7/4}}\le A+1$. This last bound holds automatically
on the cutoff segments in A14. The homogeneous and pointwise
bounds alone would not imply it, as seen from initial heights
$L f(x/L)$ at zero velocity with fixed nonconstant compact smooth
$f$ and $L\to\infty$. Their slope $L^2$ norm grows like $L^{3/2}$
while the homogeneous norm scales by $L^{-1/4}$. Write
$I=[-R,R]$, $q=d\phi=(v,W)$, $Q=1+|W|^2-v^2$,
$a_*=Q^{-1/2}$. Uniform constants allow $A,q_*$ and fixed profiles.
Use $dt,dx$ and positive component sums. The exact graph has
$$
 \begin{gathered}
 \mathbf g=m+q\otimes q,\qquad m=\operatorname{diag}(-1,1,1,1),
 \quad g_{ij}=\delta_{ij}+W_iW_j,\quad
 n^2=Q/(1+|W|^2),\\
 \beta^i=\beta_{\rm sh}^i=vW_i/(1+|W|^2),\qquad
 T=n^{-1}(\partial_t-\beta^i\partial_i),\qquad
 \Theta=a_*\partial q .
 \end{gathered}
$$
The normal defining $\Theta$ is upward. By A13 (1)–(2) and
[A14 (B3)–(B5)](A14-01-background.md),
$$
 \begin{aligned}
 &Q\ge q_*/2,\qquad
 \|q\|_{C_I H^{7/4}}+\|\partial q\|_{C_I H^{3/4}}+
 \|\Theta\|_{L^3_I L^6_x}\lesssim1,\\
 &\|\mathbf D Y_0(t)\|_\infty\le\mathcal B(t),\qquad
 \|\mathcal B\|_{L^1_I}\lesssim1 .
 \end{aligned} \tag{L1}
$$
Here $Y_0$ is uniformly bounded and future timelike. Its
construction uses only the low line of A14 (B2), supplied by
A13 at $\sigma=11/18,\gamma=1/696$. The high line can also
be met on each fixed smooth graph by taking $\Lambda$ large.
No high norm enters (L1). The graph coefficients are bounded
smooth functions on a compact timelike range, with $n,n^{-1}$
bounded, and their first spacetime derivatives are uniformly
bounded in $C_I L^3$ by Sobolev. Higher derivatives are bounded
on each fixed graph by smooth Sobolev persistence.

For a vertical scalar $z$ set
$$
 \begin{gathered}
 A^{\alpha\beta}=a_*\mathbf g^{\alpha\beta},\qquad
 B=a_* n^{-2},\qquad C^{ij}=a_* g^{ij},\\
 A^{00}=-B,\quad A^{0i}=B\beta^i,\quad
 A^{ij}=C^{ij}-B\beta^i\beta^j,\\
 \pi_z=-A^{0\beta}\partial_\beta z
       =B(\partial_t z-\beta^j\partial_j z),\qquad
 F_z^i=A^{i\beta}\partial_\beta z
       =C^{ij}\partial_j z+\beta^i\pi_z .
 \end{gathered} \tag{L2}
$$
Here $g^{ij}$ is the inverse **slice** metric. For
$\mathcal L^\phi z=\partial_\alpha(A^{\alpha\beta}\partial_\beta z)=G$
the equations are
$$
 \partial_t z=B^{-1}\pi_z+\beta^j\partial_j z,\qquad
 \partial_t\pi_z=\partial_i F_z^i-G. \tag{L3}
$$
The positive quantities $B,C$ have uniform upper and lower
bounds. The spacetime block $(A^{ij})$ can be indefinite.

## Construction from any slice

Prescribe smooth Sobolev data $(z,\pi_z)=(f,p)$ of all orders,
including order zero, at any $t_0\in I$. First take $G$ smooth
in time with values in all spatial Sobolev orders. To construct
the solution solve for $U=(\pi,e_j)$ with data $(p,\partial_j f)$,
$$
 \begin{aligned}
 \partial_t\pi&=\partial_i(C^{ij}e_j+\beta^i\pi)-G,\\
 \partial_t e_j&=\partial_j(B^{-1}\pi+\beta^i e_i)
                    +\beta^i(\partial_i e_j-\partial_j e_i).
 \end{aligned} \tag{L4}
$$
The added curl gives the principal matrices and symmetrizer
$$
 M^i=\begin{pmatrix}\beta^i&C^{ib}\\ B^{-1}\delta_j^i&\beta^i\delta_j^b
       \end{pmatrix},\qquad
 \mathsf S=\operatorname{diag}(B^{-1},C).
$$
Thus $\mathsf S M^i$ is symmetric for every $i$ and
$\mathsf S\simeq\operatorname{Id}$ even where $\partial_t$
is spacelike. Write the remaining terms as $L_0U-(G,0)$.
The coefficients of $L_0$ are first spatial derivatives of
$B^{-1},\beta,C$.

Here are the details of the fixed-graph construction, adapting
[A8 (E3)–(E5)](A8-01-energy.md) with this symmetrizer.
Use a smooth real even spatial low cutoff $J_M=\rho(D_x/M)$,
$M\to\infty$. Replace only $M^i\partial_i U$ by
$J_M(M^i\partial_i J_M U_M)$ in the system for $U_M$.
At fixed $M$ the linear operators are norm-continuous and bounded
on each $H^d$, $d$ a nonnegative integer, by $C_{d,\phi}(1+M)$.
Iteration of the time integral on sufficiently short intervals
gives the solution forwards and backwards, and uniqueness makes
the orders agree.

For $V=\partial_x^\alpha U_M$, $|\alpha|\le d$, the principal
and symmetrizer terms of $d\langle V,\mathsf S V\rangle/dt$ are
$$
 \langle V,(\partial_t\mathsf S)V\rangle
 -\langle J_M V,\partial_i(\mathsf S M^i)J_M V\rangle
 +2\langle[J_M,\mathsf S]V,M^i\partial_i J_M V\rangle .
$$
The kernel first moment gives
$\|[J_M,\mathsf S]V\|_2\lesssim M^{-1}\|\partial_x\mathsf S\|_\infty
\|V\|_2$, which cancels the cost $O(M)$ of the derivative.
All remaining terms in the equation for $V$ cost
$C_{d,\phi}(\|U_M\|_{H^d}+\|G\|_{H^d})$ in $L^2$ by Leibniz,
since differentiating a principal coefficient leaves at most
$d$ derivatives on $U_M$. Integrations by parts follow by
spatial cutoff and $L^2$ convergence. Summation, a regularized
square root and Gronwall give
$$
 \|U_M\|_{C_I H^d}\le C_{d,\phi}
       \left(\|U_M(t_0)\|_{H^d}+\|G\|_{L^1_I H^d}\right).
$$
The residual for the unsmoothed system is
$(J_M-1)(M^i\partial_i J_M U_M)+M^i\partial_i(J_M-1)U_M$,
bounded in $C_IH^d$ by $C_{d,\phi} M^{-1}\|U_M\|_{C_I H^{d+2}}$.
Use the same energy identity with identity cutoff on differences
and the two residuals as sources. The sequence is Cauchy in every
$C_I H^d$. The equation gives all time derivatives of the limit
by induction.

For $\Omega_{ij}=\partial_i e_j-\partial_j e_i$, (L4) now gives
$$
 (\partial_t-\beta^k\partial_k)\Omega_{ij}
       =(\partial_i\beta^k)\Omega_{kj}
           -(\partial_j\beta^k)\Omega_{ki}
$$
by the cyclic identity for the curl. The $L^2$ transport
estimate on this fixed graph preserves $\Omega=0$ in both
directions. Integrating $B^{-1}\pi+\beta^j e_j$ from $f$ in
time therefore gives $z$ with $e=\partial_x z$, $\pi=\pi_z$.
This recovers (L3) after removing the regularization.

## Uniform energy on the exact graph

On every closed subinterval $K\subset I$ containing $t_0$,
$$
 \boxed{\displaystyle
 \sup_K\|dz(t)\|_2\lesssim
          \|dz(t_0)\|_2+\|G\|_{L^1_K L^2}.} \tag{L5}
$$
Indeed for $w=a_*z$, [A14 (V2)](A14-01-variation.md) gives
$\square_{\mathbf g}w+\mathcal V w=G$,
$\mathcal V=\Theta_{\alpha\beta}\Theta^{\alpha\beta}$ signed.
The divergence density is $\sqrt Q$ and $\sqrt Q a_*=1$.
For $F=dw$, $S=F\otimes F-\frac12\mathbf g\,\mathbf g^{-1}(F,F)$,
$J^\alpha=-S^\alpha{}_\beta Y_0^\beta$,
$$
 \begin{aligned}
 E^2&=\int\sqrt Q\,J^0 dx
   =\int_{\Sigma_t} S(T,Y_0)\,d\mu_g\simeq \|dw\|_2^2,\\
 (E^2)'&=-\int\sqrt Q\,\left((G-\mathcal V w)F(Y_0)+
            \tfrac12 S^{\alpha\beta}{}^{(Y_0)}\pi_{\alpha\beta}\right)dx .
 \end{aligned}
$$
Here $\sqrt Q\,dx=n\,d\mu_g$, $T^\flat=-n\,dt$ and the
coercivity is that of the time face in A14 (V3).
The spatial cutoff error is bounded by a constant times inverse
cutoff radius times $\int_I\|dw\|_2^2dt$. The estimate
$\|\mathcal Vw\|_2\lesssim\|\Theta\|_6^2\|\partial_x w\|_2$
gives, through zeros by regularization,
$$
 |E'|\lesssim\|G\|_2+(\mathcal B+\|\Theta\|_6^2)E .
$$
The coefficient has uniformly bounded integral by (L1) and
$|I|\le2$. In both directions the conversions satisfy
$$
 \|dw\|_2\simeq\|dz\|_2\simeq
   \|(\partial_x z,\pi_z)\|_2
$$
by (L2), $\|d(a_*^{\pm1})\|_3\lesssim1$ and
$\|z\|_6\lesssim\|\partial_x z\|_2$ (likewise for $w$).
This proves (L5) with no higher graph constant. The computation
also gives the same bound from either end of $K$.

For later tests smooth solutions suffice. By density, (L5)
also constructs continuous energy solutions for data in
$\dot H^1\times L^2$ and $G\in L^1_I L^2$, with heights in
$L^6$. Gradients converge in $C_I L^2$, heights in $C_I L^6$,
so (L3) and the traces pass in distributions. Uniqueness in
this continuous class follows already from (L4) at fixed graph.
In fact smooth a difference $U\in C_I L^2$ spatially with
$J_M$. Its errors are $[J_M,M^i]\partial_i U$ and
$[J_M,L_0]U$. The first is bounded by $C_\phi\|U\|_2$ by
integrating by parts in the kernel (use the first moment of
$|\partial_i K_M|$ and $\partial_i M^i$), and tends to zero
in $L^1_I L^2$ by smooth approximation. The second does too by
boundedness and strong convergence. Apply the unregularized
symmetric energy to $J_M U$ with zero initial data, then let
$M\to\infty$. The $L^6$ representative fixes the height.
