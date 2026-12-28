# A13-01 · A common interval and agreement of the graphs

21 December 2026 · [Comparison constants](A13-01-balls.md) · [Global bounds](A13-01-energy.md) · [Result](A13-01.md)

## Uniform parameters

Let $s=7/4$, $D=(\phi_0,\phi_1)\in\mathcal H^s$ and
$q[D]=(\phi_1,\partial_x\phi_0)$. Write
$m=\operatorname{diag}(-1,1,1,1)$, $Q(p)=1+m^{-1}(p,p)$.
All slopes are continuous and vanish at spatial infinity by
Fourier $L^1$ embedding, so a nonempty class has $0<q_*\le1$.
We can separate the bounds
$$
 \|q[D]\|_\infty\le P,\qquad \|q[D]\|_{\dot H^s}\le M,\qquad
 Q(q[D])\ge q_*>0 . \tag{C1}
$$
For the card take $P=C_{\rm emb} A$ and $M=A$, since
$\|q[D]\|_{H^s}\le\|D\|_{\mathcal H^s}$. Use one enlarged class
with bounds $P+1,M+1,3q_*/4$, respectively. Every strongly convergent
sequence in $\mathcal H^s$ with limit in (C1) eventually belongs
to this class. Indeed convergence implies uniform convergence
of slopes and hence of $Q$.

Choose $A_1=P+1$, $q_1=3q_*/4$ in [A10](A10-01.md), and then
choose $b_*=\min(1,q_*/(4(2A_1+1)))$ in [B1–B2](A13-01-balls.md).
With their $\epsilon$ fixed and $C_\chi$ as in [A12 (1)](A12-01.md),
take the largest dyadic $R\le1$ satisfying the first inequality below.
$$
 C_\chi R^{1/4}(M+1)\le\epsilon,\qquad
 R\ge c(P,q_*)(1+M)^{-4}. \tag{C2}
$$
The second inequality follows by maximality in the first, with
$c=\tfrac12\min(1,(\epsilon/C_\chi)^4)$. All fixed profiles are
understood in the constants. These choices are independent of
$\|\phi_0\|_2$, higher norms, and the real order of persistence.
The estimates later that involve $\|q[D]\|_{H^s}$ retain that
inhomogeneous norm on the right.

For $i\in\mathbb Z^3$ set $x_i=Ri$, $p_i=q[D]\big(x_i\big)$,
$h_i=\phi_0(x_i)$ and take
$$
 F_i(z)=\chi(z)\left(\frac{\phi_0(x_i+Rz)-h_i}{R}
          -p_{i,\rm sp}\cdot z,\quad \phi_1(x_i+Rz)-p_{i,0}\right)
$$
with $\chi$ as in A12. Then $\sup_i\|F_i\|_{\mathcal H^s}\le\epsilon$
even on the enlarged class, by the $\ell^4$ bound in A12 (1).
For each $i$ use the A10 solution on **one signed interval**
$-1\le\tau\le1$,
$$
 \Phi_i(\tau,z)=h_i/R+p_{i,0}\tau+p_{i,\rm sp}\cdot z+f_i(\tau,z),
 \qquad \phi_i(t,x)=R\Phi_i(t/R,x/R-i). \tag{C3}
$$
The perturbation $f_i$ has data $F_i$. The spatial differential
of the cutoff height includes $(\partial_z\chi)$ times the entire
Taylor remainder, already bounded in A12 (D4)–(D6). On $B_4$
this term is zero. Thus on $B(x_i,4R)$ both physical traces are
exactly $D$. With $r_i=d_{\tau,z}f_i$ use (B1)–(B2) to get
$$
 |r_i|\le b_*,\qquad
 |Q(p_i+r_i)-Q(p_i)|\le(2A_1+b_*)b_*\le q_*/4,\qquad
 Q(p_i+r_i)\ge q_*/2 . \tag{C4}
$$
The last inequality uses the perturbation estimate also for
the enlarged class, where the factor $Q(p_i)/2$ alone would
give only $3q_*/8$.

## Graph geometry in these variables

Write $\mathcal D_i(\tau,z)=(R\tau,x_i+Rz)$.
The full covector components of $d\phi_i$ at $\mathcal D_i$
are $p_i+r_i$. Write $q=(v,W)$ for those components,
$q^\sharp=m^{-1}q$, $D_W=1+|W|^2$. In the original coordinates,
$$
 \begin{gathered}
 \mathbf g=m+q\otimes q,\quad
 \mathbf g^{-1}=m^{-1}-Q^{-1}q^\sharp\otimes q^\sharp,\quad
 \nu=Q^{-1/2}(-q^\sharp,1),\quad
 \Theta=Q^{-1/2}\partial q,\\
 \mathbf\Gamma^\gamma_{\alpha\beta}
   =Q^{-1}q^{\sharp\gamma}\partial_\alpha q_\beta,\qquad
 k_{ab}=-n\mathbf\Gamma^0_{ab},\\
 g=I+W W^t,\quad n^2=Q/D_W,\quad
 \beta_{\rm sh}=vW/D_W,\quad T=n^{-1}(\partial_t-\beta_{\rm sh}),\\
 d\mu_g=\sqrt{D_W}\,dx,\qquad
 dV_{\mathbf g}=n\,dt\,d\mu_g=\sqrt Q\,dt\,dx .
 \end{gathered} \tag{C5}
$$
These are the upward graph normal and future slice normal.
In particular $q_*/(2(1+(A_1+1)^2))\le n^2\le1$ and
$|\beta_{\rm sh}|\le(A_1+1)/\sqrt{1+(A_1+1)^2}<1$ since
$|v|<\sqrt{D_W}$. The positive metric $\mathbf g+2T^\flat
\otimes T^\flat$ is uniformly equivalent to the component norm
by these bounds. Coordinate derivatives of the smooth functions
of $q$ in (C5) cost $C_{P,q_*}|\partial q|$ on this range.

For the local graph of $\Phi_i$ write $\mathbf g_i^{\rm loc}$,
$\Theta_i^{\rm loc}$. Then
$$
 \mathcal D_i^*\mathbf g=R^2\mathbf g_i^{\rm loc},\qquad
 \mathcal D_i^*\Theta=R\Theta_i^{\rm loc},\qquad
 (\partial q,\Theta)\circ\mathcal D_i
     =R^{-1}(\partial_{\tau,z} r_i,\Theta_i^{\rm loc})
 \quad\text{in components}. \tag{C6}
$$
Both pullbacks have two covariant slots. The derivative of
the slope has only one physical derivative after the height
rescaling. The array rule $R^{-1}$ also holds for
$\mathbf\Gamma,k$ by (C5). The lapse and shift components agree
at corresponding points. There is no change of time foliation.

The coordinate current is
$\mathcal J(q)=\sqrt Q\,\mathbf g^{-1}q=(-v,W)/\sqrt Q$.
For a compactly supported interior test $\zeta$, the physical
pairing $\int\mathcal J^\alpha(q)\partial_\alpha\zeta\,dt\,dx$
is $R^3$ times the chart pairing against $\zeta\circ\mathcal D_i$
by $dt\,dx=R^4d\tau\,dz$. The latter vanishes by A10.
The use of signed $\tau=t/R$ keeps the increasing-time
derivative on both halves, including the common velocity and
time flux at zero. The chart equation already holds across
zero. Equivalently its solved form is [A11 (4)](A11-01.md),
$$
 D_W\partial_t v=Q\partial_aW_a-W_aW_b\partial_aW_b
                     +2vW_a\partial_a v,\qquad
 \partial_t W_a=\partial_a v. \tag{C7}
$$
Here and below spatial indices are summed. This gives
$\operatorname{tr}_{\mathbf g}\Theta=0$ by contraction and hence
$\mathbf g^{\alpha\beta}\mathbf\Gamma^\gamma_{\alpha\beta}=0$
by (C5). These are identities of locally integrable functions,
using the chart regularity in A10. The graph coordinates remain
harmonic.

## Equality on overlaps

In the $i$ variables the other height is
$\Phi_j(\tau,z+i-j)$ with exterior constant
$h_j/R+p_{j,\rm sp}\cdot(i-j)$. It is itself a local timelike
solution of the divergence equation. We can compare it directly
as a competitor by [A11 (3)](A11-01.md). Thus there is no need
to assume a translation property of an unknown global map.

For $|t|\le R$ let $O_i(t)=B(x_i,4R-|t|)$. At any
$x\in O_i(t)\cap O_j(t)$ choose
$$
 |t|<a<4R-\max(|x-x_i|,|x-x_j|).
$$
The full initial data agree on $B(x,a)$, including the constant
terms. A11 with radius $a/R$ in the chart gives agreement on
$B(x,a-|t|)$ in physical variables at time $t$ and on the
intervening shrinking balls. This works at the terminal slices.
The $O_i(t)$ contain $B(x_i,3R)$ and cover space with room
since every point is at distance at most $\sqrt3 R/2$ from
a center. Thus
$$
 \phi(t,x)=\phi_i(t,x)\quad(x\in O_i(t)),\qquad I=[-R,R]
 \tag{C8}
$$
defines one graph with $Q(d\phi)\ge q_*/2$, local endpoint
regularity and the prescribed initial data. The relative open
sets in spacetime give the local identities on all overlaps,
including equality of weak derivatives. Distributional locality
gives the global equation on $I^\circ\times\mathbb R^3$.
In particular no partition derivative acts on the nonlinear
current. The global norms are proved separately.
