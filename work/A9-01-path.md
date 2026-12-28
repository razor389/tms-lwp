# A9-01 · Differentiating the smooth data path

21 December 2026 · [Card](A9.md) · [Result](A9-01.md) · [Balls](A9-01-balls.md)

## A single chart

Fix $A_1<\infty$, $q_1>0$, $m_{\rm flat}=\operatorname{diag}(-1,1,1,1)$,
$Q(P)=1+m_{\rm flat}^{-1}(P,P)$ and $\mathcal P=\{p:|p|\le A_1,\
Q(p)\ge q_1\}$. The integer $m$ below is a spatial derivative order.
For two real smooth Sobolev perturbation data pairs
$D^a=(f_0^a,f_1^a)$, $a=0,1$, put $r[D]=(f_1,\partial_x f_0)$,
$e=\max_a\|r[D^a]\|_{H^{7/4}}$. Assume $p^a\in\mathcal P$.
First take $p^0=p^1=p$ and $e$ within the [A7 threshold](A7-01.md).
For $0\le\theta\le1$ let
$$
 D^\theta=(1-\theta)D^0+\theta D^1,\qquad
 p^\theta=(1-\theta)p^0+\theta p^1,\qquad
 \phi^\theta=p^\theta\cdot(t,x)+f^\theta,\qquad r^\theta=df^\theta .
$$
The perturbation data of $f^\theta$ are $D^\theta$. Use
$\Delta$ for final minus initial parameter values, e.g.
$\Delta p=p^1-p^0$, $\Delta D=D^1-D^0$. The initial slope norm
is at most $e$ by convexity. A7 constructs each exact solution on
$[-1,1]$ with uniform bounds on $r^\theta$ in $C H^j_x$ at each
integer $j\ge0$ in terms of the two endpoint $H^j$ slope norms.
This step assumes no continuity in $\theta$.

We also give the same argument for varying planes whenever
$|p^\theta|\le A_1$, $Q(p^\theta)\ge q_1/2$ and $e$ is within
the enlarged family's threshold. Require that one *fixed* reference
plane $p_*$ in that family satisfy the ball condition below.
Use [A5 (C1)–(C3)](A5-01-coordinates.md) at $p_*$,
$$
 \begin{gathered}
 D_*=(I+p_{*,\rm sp}p_{*,\rm sp}^T)^{1/2},\quad
 n_*=\sqrt{Q(p_*)}/\det D_*,\quad
 \beta_*=p_{*,0}D_*^{-2}p_{*,\rm sp},\\
 y=(\tau,z)=C_*(t,x)=(n_*t,D_*(x+\beta_* t)),\\
 P^\theta=C_*^{-T}(p^\theta-p_*),\qquad
 q^\theta=d_y(f^\theta\circ C_*^{-1}),\qquad
 V^\theta=P^\theta+q^\theta .
 \end{gathered} \tag{D1}
$$
Here $P^\theta$ is the constant slope offset in the fixed
chart. For the fixed plane use $p_*=p$, so $V^\theta=q^\theta$.
We require $\sup_{\theta,\tau}\|V^\theta\|_\infty\le d_*$,
the coefficient ball of [A6 (E1)](A6-01-energy.md) for the
respective family. This follows from A7 at the fixed plane.
For varying planes it suffices to take $\sup_\theta|p^\theta-p_*|$
and $e$ uniformly small by (D1), A7 and $H^{7/4}\hookrightarrow
L^\infty$. Constants below may depend on $A_1,q_1$ and profiles.

Since $C_*^T m_{\rm flat} C_*=m_{\rm flat}+p_*\otimes p_*$,
in this chart $\mathbf g=m_{\rm flat}+\ell_*\otimes V^\theta+
V^\theta\otimes\ell_*+V^\theta\otimes V^\theta$ with
$\ell_*=C_*^{-T}p_*$. The affine part contributes no Hessian.
By A6 (E1),
$$
 \partial_\tau q^\theta=H^i(V^\theta)\partial_i q^\theta,\qquad
 H^i=\begin{pmatrix}
 -2\mathbf g^{0i}/\mathbf g^{00}&-\mathbf g^{ij}/\mathbf g^{00}\\
 \delta_k^i&0
 \end{pmatrix},\qquad
 \mathsf S=\operatorname{diag}(-\mathbf g^{00},(\mathbf g^{kj})).
 \tag{D2}
$$
Here $\partial_i=\partial_{z^i}$, $\mathsf S H^i$ is symmetric and
$\frac12 I_4\le\mathsf S\le2I_4$. No global $L^2$ norm is taken of
a nonzero constant slope.

## Joint estimates for divided differences

For $a,b\in[0,1]$, $a\ne b$ write
$X_{ab}=(q^b-q^a)/(b-a)$, $P=C_*^{-T}\Delta p$ and
$$
 B_{ab}w=\int_0^1 D H^i\big((1-\xi)V^a+\xi V^b\big)[w]\,
                                       \partial_i q^b\,d\xi .
$$
Convexity keeps the arguments in the coefficient ball. Subtract (D2)
with the principal part at $a$ to obtain the exact system
$$
 \begin{aligned}
 \partial_\tau X_{ab}&=H^i(V^a)\partial_i X_{ab}+B_{ab}(X_{ab}+P),\\
 X_{ab}(0,z)&=C_*^{-T}r[\Delta D]\big(D_*^{-1}z\big).
 \end{aligned} \tag{D3}
$$
In particular the data do not depend on $a,b$. Put
$D_j'=\|r[\Delta D]\|_{H^j}+|\Delta p|$. Write $C_{j,\rm pair}$
for bounds allowed to use finitely many higher slope norms of
the two data sets, always uniform in the parameter and increments.

In $C_{[-n_*,n_*]} W^{j,\infty}_z$ all matrix coefficients
$H^i(V^a),\mathsf S(V^a),B_{ab}$ have pair-dependent bounds.
Also $\partial_\tau\mathsf S$ is bounded by the chain rule and
(D2), and $\|B_{ab}\|_{C H^j}\le C_{j,\rm pair}$ since every
term contains a spatial derivative of $q^b$. Here $H^{j+3}$
control on the slopes suffices by spatial Sobolev and the product
rule. To see the energy estimate, let
$\partial_\tau X=H^i(V^a)\partial_i X+B_{ab}X+F$ and
$W=\partial_z^\alpha X$, $|\alpha|\le j$. With coefficients
at the stated arguments and $L^2(dz)$ pairings,
$$
 \begin{aligned}
 \partial_\tau\langle W,\mathsf S W\rangle
   ={}&\langle W,(\partial_\tau\mathsf S-\partial_i(\mathsf S H^i))W\rangle\\
    &+2\langle \mathsf S W,
     [\partial_z^\alpha,H^i]\partial_i X+
       \partial_z^\alpha(B_{ab}X+F)\rangle .
 \end{aligned}
$$
Every term in the commutator differentiates the coefficient and
leaves at most $j$ derivatives of $X$. The spatial boundary error
vanishes by $L^2$ exhaustion. Summing and applying the regularized
square root and Gronwall in either time direction yields
$$
 \|X(\tau)\|_{H^j}\le C_{j,\rm pair}
   \left(\|X(0)\|_{H^j}+\int_{\min(0,\tau)}^{\max(0,\tau)}
                                  \|F(r)\|_{H^j}\,dr\right).
$$
In (D3) the inhomogeneous term $B_{ab}P$ costs at most
$C_{j,\rm pair}|\Delta p|$. Thus
$\|X_{ab}\|_{C H^j}\le C_{j,\rm pair}D'_j$ and $q^\theta$ is
Lipschitz in every $C H^j$.

Let $a'\ne b'$ be another pair, $\ell=|a-a'|+|b-b'|$. Using the
last bound through $j=m+3$ and differentiating the integral for
$B_{ab}$ gives
$$
 \|H^i(V^a)-H^i(V^{a'})\|_{C W^{m,\infty}}+
 \|B_{ab}-B_{a'b'}\|_{C W^{m,\infty}\cap C H^m}
 \le C_{m,\rm pair}D'_{m+3}\ell .
$$
Indeed increments on smooth coefficients cost the increment of
$V$ in $C W^{m,\infty}$, which includes the constant offset.
For $H^m$ on the second difference always keep $\partial_iq^b$
or its increment in $H^m$. The difference $X_{ab}-X_{a'b'}$ has
zero initial value, coefficients at $a,b$ and source
$$
 (H^i(V^a)-H^i(V^{a'}))\partial_i X_{a'b'}+
             (B_{ab}-B_{a'b'})(X_{a'b'}+P).
$$
Hence
$$
 \|X_{ab}(\tau)-X_{a'b'}(\tau)\|_{H^m}
 \le C_{m,\rm pair}|\tau| D'_{m+3}D'_{m+1}\ell . \tag{D4}
$$
One can use just endpoint slope norms through $H^{m+6}$ in
$C_{m,\rm pair}$. For $a=a'$ the first source vanishes, so
$D'_{m+1}$ can be replaced by $D'_m$. This proves [the card
test (A9)](A9.md) with $|h_1-h_2|$ in place of $|h_1|+|h_2|$
by taking $a=a'=\theta$, $b=\theta+h_1$, $b'=\theta+h_2$.
The [oscillatory test](A9-01-tests.md) examines the high norms.

## Height, momentum and the exact variation

The jointly Lipschitz map $X_{ab}$ extends to the diagonal of
the closed square in each $C H^m$. By the definition of a
derivative its diagonal value is $\partial_\theta q^\theta$,
including the two one-sided derivatives, and depends continuously
on $\theta$. Return by (D1), with $C_*$ independent of $\theta$,
and integrate the time row from the initial height. Thus
$$
 \begin{aligned}
 \dot f^\theta(t)&=\Delta f_0+
    \int_0^t(C_*^T X_{\theta\theta}\circ C_*)_0(s)\,ds,\\
 d\dot f^\theta&=C_*^T(X_{\theta\theta}\circ C_*),\qquad
 v^\theta=\partial_\theta\phi^\theta=\Delta p\cdot(t,x)+\dot f^\theta .
 \end{aligned} \tag{D5}
$$
Dots denote parameter derivatives. In the time component at zero,
$n_*^{-1}(\Delta f_1-\beta_*\cdot\partial_x\Delta f_0)$ in normalized
coordinates gives $\Delta f_1$ on return by the mixed row in
[A5 (C1)](A5-01-coordinates.md). The spatial derivatives in (D5)
follow by passing the spatial quotient identities in distributions.
The height quotients converge in $C H^{m+1}$ by their $L^2$ convergence
and the spatial rows. Time smoothness of the limit follows by
passing (D3) to the diagonal with one extra spatial order and
iterating the equation. Thus $v^\theta$ is smooth locally even
when its affine part grows at infinity.

For the flux $J(P)=m_{\rm flat}^{-1}P/\sqrt{Q(P)}$,
$D J(P)R=Q(P)^{-1/2}\mathbf g_P^{-1}R$ by the rank-one inverse.
Differentiate $\operatorname{div}J(d\phi^\theta)=0$ against compact
tests in the original graph coordinates using (D5). We obtain
$$
 \mathcal L_x^{\phi^\theta}v^\theta=0,\qquad
 \pi_{v^\theta}^x=-Q^{-1/2}\mathbf g_x^{0\beta}\partial_\beta v^\theta
    =\partial_\theta(\partial_t\phi^\theta/\sqrt Q). \tag{D6}
$$
Here $Q,\mathbf g_x$ are those of $\phi^\theta$. The sign of the
momentum uses $J^0=-\partial_t\phi^\theta/\sqrt Q$.

For $\Delta p=0$, $v^\theta=\dot f^\theta$ has data $\Delta D$
and is in the energy class on the whole space. Apply
[A8 (1)](A8-01.md) with zero forcing on each exact graph.
All pair-dependent constants disappear. Integrate the derivative
in $\theta$ and the time row at fixed $x$ to get
$$
 \begin{aligned}
 \|r^b(t)-r^a(t)\|_2&\le C|b-a|\,\|r[\Delta D]\|_2,\\
 \|(f^b-f^a)(t)-(b-a)\Delta f_0\|_2
    &\le C|t||b-a|\,\|r[\Delta D]\|_2,\qquad |t|\le1 .
 \end{aligned} \tag{D7}
$$
This proves [L2-01 (2)](L2-01.md). For $\Delta p\ne0$ the
full variation is used only on compact regions. The [ball proof](A9-01-balls.md)
also gives the local conclusion using (D7) alone.
