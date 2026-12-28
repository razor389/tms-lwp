# D21a · Physical cones and the energy flux

23 December 2026 · [Question](D21.md) · [Charts](D21-chart.md) · [Rough cones](D21-domain.md)

## 1. The domain of dependence

Use physical graph coordinates $(t,x)\in\mathbb R^{1+2}$.
Write $P=d\phi=(v,z)$, $A=1+|z|^2$, $Q=A-v^2$,
$\phi[t]=(\phi,\partial_t\phi)(t)$ and
$\mathcal H^s=H^s_x\times H^{s-1}_x$. The graph equation is
$$
 \partial_\alpha\mathcal J^\alpha(P)=0,\qquad
 \mathcal J(P)=Q^{-1/2}(-v,z). \tag{1}
$$

**Proposition.** Assume the smooth construction of D14 and
the continuous flow and stability of D19 with their dependencies.
Let $\phi,\widetilde\phi$ solve (1) in distributions with ordinary
pairs locally bounded in $L^\infty_t\mathcal H^{7/3}_x$,
including up to the time faces. Suppose $Q>0$ almost everywhere
and the currents are locally integrable in the interior.
There are canonical continuous slopes. Assume that the
**first** graph is strictly timelike everywhere on the
region of comparison, including the faces.

For $B_r=B(x_*,r)$, $\iota=\pm1$ and $0\le d<b_0$,
$$
 \phi[a]=\widetilde\phi[a]\ \text{on }B_{b_0}
 \ \Longrightarrow\
 \phi[a+\iota d]=\widetilde\phi[a+\iota d]\ \text{on }B_{b_0-d}.
 \tag{2}
$$
The graphs need only be defined on common relative neighborhoods
of the closed cones $0\le l\le d$, $t=a+\iota l$,
$|x-x_*|\le r-l$, for every $d<r<b_0$. All local Sobolev
assumptions use smooth interior spatial cutoffs on cylinders.

D21b–e prove (2). D21e gives a smaller domain using the
causal curves of the first graph alone. In particular (2)
holds for two pointwise timelike solutions with continuous
local $\mathcal H^{7/3}$ traces. The common speed one is optimal.
D21f exhibits a loss of strict timelikeness at bounded Sobolev
norm. Comparison across simultaneous degeneracy remains open.

## 2. The difference on a smooth reference graph

For now take two smooth strictly timelike solutions. Put
$\mathbf g=m+P\otimes P$, $H(P)=\mathbf g^{-1}$ and
$w=\phi-\widetilde\phi$. Direct differentiation gives
$$
 H(P)=m^{-1}-Q^{-1}P^\sharp\otimes P^\sharp,\qquad
 D\mathcal J(P)=Q^{-1/2}H(P),\qquad P^\sharp=m^{-1}P .
$$
Thus $H(P)^{\alpha\beta}\partial_{\alpha\beta}\phi=0$.
Since $\mathbf\Gamma^\alpha_{\mu\nu}
=Q^{-1}(P^\sharp)^\alpha\partial_{\mu\nu}\phi$,
the coordinates are harmonic. With tildes for the other graph,
$$
\begin{aligned}
 \square_{\mathbf g}w
  &=\big(H(\widetilde P)-H(P)\big)^{\alpha\beta}
                      \partial_{\alpha\beta}\widetilde\phi,\\
 H(\widetilde P)-H(P)&=H(P)(\mathbf g-\widetilde{\mathbf g})H(\widetilde P).
\end{aligned} \tag{3}
$$
On compact subsets the source is bounded by
$C|dw|\,|\partial^2\widetilde\phi|$, with the two slope
bounds and positive margins in $C$. This argument allows
$P=(2,2,0)$ and $\widetilde P=(2,-2,0)$, both with $Q=1$,
although their midpoint has $Q=-3$.

The slice metric, lapse and shift are
$$
 g=I_2+z\otimes z,\quad g^{-1}=I_2-z\otimes z/A,\quad
 n=\sqrt{Q/A},\quad\beta=vz/A,\quad
 T=n^{-1}(\partial_t-\beta^i\partial_i).
$$
Use $S=dw\otimes dw-\mathbf g\,H(P)(dw,dw)/2$ and
$J^\alpha=-S^\alpha{}_\beta T^\beta$. Then
$$
\begin{aligned}
 e&=S(T,T)=\tfrac12((Tw)^2+|\nabla w|_g^2),\\
 J&=eT-(Tw)\nabla w,\\
 \mathbf D_\alpha J^\alpha
     &=-(\square_{\mathbf g}w)Tw-S^{\alpha\beta}\mathbf D_\alpha T_\beta .
\end{aligned} \tag{4}
$$
In coordinates $\mathbf D_\alpha T_\beta
=-\partial_\alpha n\,\delta_\beta^0+n\mathbf\Gamma^0_{\alpha\beta}$.
Thus $e\simeq|dw|^2$ and the absolute divergence is bounded
by $C(|\partial^2\phi|+|\partial^2\widetilde\phi|)e$.

## 3. Both orientations of the side

Let $\Omega_l$ be a smoothly moving spatial region. Write
$\omega$ for its outward Euclidean unit normal, $c$ for
the signed inward normal speed per unit $l$ and
$\zeta=c\,dt+\iota\omega_i dx^i$. Use
$dV_{\mathbf g}=\sqrt Q\,dt\,dx$ and $d\mu_g=\sqrt A\,dx$.
Since $\sqrt Q J^0=\sqrt A e$, the energy
$\mathcal E(l)=\int_{\Omega_l}e\,d\mu_g$ at $t=a+\iota l$ satisfies
$$
 \mathcal E'(l)+\int_{\partial\Omega_l}\sqrt Q\,\zeta(J)\,dS_x
     =\iota\int_{\Omega_l}\sqrt Q\,\mathbf D_\alpha J^\alpha\,dx .
 \tag{5}
$$
Here $dS_x$ is Euclidean length. For $c=1$ positivity follows
already from $J^0=e/n\ge0$ and
$$
 m(J,J)=\mathbf g(J,J)-P(J)^2
    =-\tfrac14((Tw)^2-|\nabla w|_g^2)^2-P(J)^2\le0.
$$

For the precise components let
$B=\sqrt{g^{-1}(\omega,\omega)}$, $N=-\iota g^{-1}\omega/B$,
$L=T+N$, $\underline L=T-N$, and let $e_2$ be a unit
section tangent. Set $A_c=(c-\iota\beta\cdot\omega)/n$.
Since $-\mathbf g^{-1}\zeta=A_c T+B N$, completing squares gives
$$
 \zeta(J)=\tfrac14(A_c+B)(Lw)^2+
      \tfrac14(A_c-B)(\underline Lw)^2+\tfrac12 A_c(e_2w)^2 . \tag{6}
$$
Coarea gives $d\mu_\gamma=\sqrt A B\,dS_x$, hence
$\sqrt Q\,\zeta(J)dS_x=n(S(L,T)+(A_c/B-1)e)d\mu_\gamma$.
At $c=1$, $A_1>0$ since $|\beta|<1$, and
$$
 A_1^2-B^2=(v-\iota z\cdot\omega)^2/Q .
$$
On equality the transversal square drops out. At a null point
of the round side the signed conormal $-\zeta$ raises
to $B L$. This gives $b=1/B$ for an optical differential
agreeing there. The whole side need not be null. In flat space
$u=x^1-t$ gives $L'=L=\partial_t+\partial_1$.

## 4. The exact directional speed

A velocity in elapsed time is causal on the graph precisely when
$$
\begin{aligned}
 V&\in\mathcal V_\iota(P)
 =\{V:|V|^2+(\iota v+z\cdot V)^2\le1\}\\
 &=-\iota\beta+n g^{-1/2}\overline B(0,1).
\end{aligned} \tag{7}
$$
Complete the square using $g$. Thus (6) is nonnegative
for all first derivatives exactly for
$$
 c\ge c_\iota(P,\omega)=\iota\beta\cdot\omega+nB
                      =\max_{V\in\mathcal V_\iota(P)}(-\omega\cdot V).
 \tag{8}
$$
Under (8), (4)–(5) and Gronwall propagate zero difference
energy on a compact smooth region of comparison. The height
difference is constant on each connected region touching
the initial slice, hence zero there. For round cones use
strictly smaller initial radii and pass to the union.
The constants in this smooth argument may grow under smoothing.
A direct rough use of (4) would ask for integrable spatial
suprema of the Hessians.

For a constant slope $p=(v,z)$ the maximum of (8) over
$\omega$ is one if $|v|\le|z|$, and otherwise
$(|v||z|+\sqrt Q)/A$. Indeed maximize
$(|v|y+\sqrt{Q(A-y^2)})/A$ on $0\le y\le|z|$.
The unconstrained maximizer is $|v|$. A directional speed
can be negative. At $p=(2,2,0)$, $\iota=1$ and
$\omega=(-1,0)$, (8) gives $-3/5$.

For sharpness write $c_*=c_\iota(p,\omega)$ and
$\sigma=\omega\cdot(x-x_*)+\iota c_*(t-a)-r$.
Perturb the affine height by $f(\sigma)$ with $f$ smooth,
zero on $(-\infty,0]$, positive just to the right and
$\|f'\|_\infty$ small. For $\kappa=d\sigma$,
$$
 Q(p+s\kappa)H(p+s\kappa)(\kappa,\kappa)
                  =Q(p)H(p)(\kappa,\kappa)=0 .
$$
The first equality follows by expansion, the second by (8).
Thus both graphs are exact and agree initially on $B_r$.
For any $c<c_*$ and small $l>0$ their heights differ at
$x_*+(r-(c+c_*)l/2)\omega$ inside $B_{r-cl}$.
In particular $p=0$ rules out any common speed below one.
