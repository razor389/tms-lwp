# D04a · Physical cones and the affine chart

22 December 2026 · [Question](D04.md) · [Conventions](../notes/notation.md) · [Small flow](D03-flow.md)

## 1. The comparison to be proved

Write $\xi=(t,x)$ for physical graph coordinates in $1+2$ dimensions.
For a physical covector $P$ put
$$
\begin{aligned}
 Q(P)&=1+m^{-1}(P,P),\qquad P^\sharp=m^{-1}P,\\
 H(P)&=m^{-1}-Q(P)^{-1}P^\sharp\otimes P^\sharp,\qquad
 \mathcal J(P)=Q(P)^{-1/2}P^\sharp .
\end{aligned}
$$
Thus on a graph $P=d\phi$, $\mathbf g=m+P\otimes P$,
$\mathbf g^{-1}=H(P)$ and $dV_{\mathbf g}=\sqrt Q\,dt\,dx$.
We use ordinary traces $\phi[t]=(\phi(t),\partial_t\phi(t))$,
$\mathcal H^s=H^s(\mathbb R^2)\times H^{s-1}(\mathbb R^2)$.
A solution here is a pointwise timelike distributional solution of
$$
 \partial_\alpha \mathcal J^\alpha(d\phi)=0 . \tag{1}
$$
At the orders in question $d\phi$ is continuous. Timelike means $Q>0$.

**Local comparison.** Assume the small graph results D01–D03. Let
$\phi,\widetilde\phi$ have traces in $C_t\mathcal H^{7/3}_{\rm loc}$.
For $a$ an initial time, $\iota\in\{1,-1\}$, $0\le d<b_0$,
and $B_{b_0}=B(x_*,b_0)$, the claim is
$$
 \phi[a]=\widetilde\phi[a]\ \text{on } B_{b_0}
 \quad\Longrightarrow\quad
 \phi[a+\iota d]=\widetilde\phi[a+\iota d]\ \text{on } B_{b_0-d}.
 \tag{2}
$$
It suffices that closed smaller cones through elapsed time $d$ have a common
neighborhood in the solution domains, relative to the time interval.
This means in particular that on small closed cylinders there the traces
localized by any interior spatial cutoff are continuous in the indicated
spaces. The result applies at $7/3\le s\le19/8$ by inclusion. We prove
the smooth case here and the full comparison in D04b.

## 2. The side flux on a smooth graph

For smooth solutions take $w=\phi-\widetilde\phi$ and the metric of the
first graph. Since $d\mathcal J(P)=Q(P)^{-1/2}H(P)$ and the graph coordinates
are harmonic, writing $\widetilde P=d\widetilde\phi$ gives
$$
 \square_{\mathbf g}w
  =(H(\widetilde P)-H(P))^{\alpha\beta}\partial_{\alpha\beta}\widetilde\phi .
$$
On each compact smaller cone its absolute value is bounded by $C|dw|$
by subtracting the two rational expressions for $H$ with positive
denominators. For example $(2,2,0)$ and $(2,-2,0)$ both have $Q=1$,
while $Q=-3$ at their midpoint. A timelike segment of slopes cannot
be assumed. This constant may use the smooth norms on the cone.

Put $T=-n\mathbf g^{-1}dt$ and let $\nabla$ be the slice gradient. Explicitly
$$
 n^2=\frac{Q}{1+|P_{\rm sp}|^2},\qquad
 \beta=\frac{P_0 P_{\rm sp}}{1+|P_{\rm sp}|^2},\qquad
 T=n^{-1}(\partial_t-\beta^i\partial_i).
$$
For $S=dw\otimes dw-\mathbf g\,\mathbf g^{-1}(dw,dw)/2$ use the current
$J^\alpha=-S^\alpha{}_\beta T^\beta$. Then
$$
\begin{aligned}
 e&=S(T,T)=\tfrac12((Tw)^2+|\nabla w|_g^2),\qquad
 J=eT-(Tw)\nabla w,\\
 \mathbf D_\alpha J^\alpha
 &=-(\square_{\mathbf g}w)Tw-S^\alpha{}_\beta\mathbf D_\alpha T^\beta .
\end{aligned} \tag{3}
$$
Here $\sqrt Q\,J^0dx=e\,d\mu_g$ and $e\simeq|dw|^2$ on the compact cone.
In (3), $|\mathbf D T|\lesssim|\partial^2\phi|$ with constant depending on
slope and margin, by the formulas for $T$ and $\mathbf\Gamma$.
Thus $|\mathbf D_\alpha J^\alpha|\le C e$.

We have $\mathbf g(J,J)=-((Tw)^2-|\nabla w|_g^2)^2/4\le0$ and
$J^0=e/n\ge0$. Consequently
$m(J,J)=\mathbf g(J,J)-(P(J))^2\le0$. In particular
$J^0+\iota\omega_iJ^i\ge0$ for every physical Euclidean unit vector $\omega$.
For $d<r<b_0$, $0\le l\le d$, let $\mathcal E(l)$ be the integral of
$\sqrt Q\,J^0$ over $B_{r-l}$ at $a+\iota l$. Differentiating with the
moving boundary gives
$$
 \mathcal E'(l)
 =\iota\int_{B_{r-l}}\sqrt Q\,\mathbf D_\alpha J^\alpha\,dx
 -\int_{\partial B_{r-l}}\sqrt Q\,(J^0+\iota\omega_iJ^i)\,dS_x
 \le C\mathcal E(l). \tag{4}
$$
Here $dS_x$ and $\omega$ are Euclidean surface measure and the outward
spatial unit normal. No additional lapse appears in this parametrization.
The initial energy is zero, so $dw=0$ throughout. Integrate $w_t$ on
vertical segments to recover $w=0$, and let $r\uparrow b_0$.

One can also see the sign in a null frame. On the side let
$f=\iota(t-a)+|x-x_*|-r$, $A=\iota T(f)$ and $B=|\nabla f|_g$.
Then $A=(1-\iota\beta\cdot\omega)/n>0$ since $|\beta|<1$, and
$$
 B^2-A^2=H(P)(df,df)
     =-\frac{(P_{\rm sp}\cdot\omega-\iota P_0)^2}{Q}.
$$
Take $N=-\iota\nabla f/B$, $L=T+N$, $\underline L=T-N$, and $e_2$
unit tangent to the section. With this choice $L$ is tangent to the
side where it is null. Completing squares gives
$$
 J^0+\iota\omega_iJ^i=\iota J(f)
 =\tfrac14(A+B)(Lw)^2+\tfrac14(A-B)(\underline Lw)^2
       +\tfrac12 A(e_2w)^2 .
$$
In slice notation $\sqrt Q\,dS_x=(n/B)\,d\mu_\gamma$ by coarea,
where $d\mu_\gamma$ is length in the section metric. Thus at $A=B$
the transversal derivative drops out. This computation uses no optical
foliation.

For example, $P=(2,2,0)$ gives $Q=1$ and $\mathbf g_{00}=3$.
The two null velocities parallel to the first spatial axis satisfy
$-1+c^2+(2+2c)^2=0$ and are $-1,-3/5$. This checks both the shift and
the possibility of a characteristic side at physical speed one.

## 3. Small perturbations in physical coordinates

Fix $|p|\le A_1$, $Q_p\ge q_1>0$ and write
$\phi=h+p\cdot\xi+f(\xi)$. Let $r=df$ and use the matrix of the conventions,
$$
 y=C\xi=(n_p t,D_p(x+\beta_p t)),\qquad
 F=f\circ C^{-1},\qquad q=d_y F=C^{-T}r .
$$
The constants $n_p,\beta_p$ are those in §2 at $P=p$,
$D_p=(I+p_{\rm sp}p_{\rm sp}^T)^{1/2}$ and $\det C=\sqrt{Q_p}$.
The normalized inverse metric $H_q$ equals $C H(p+r) C^T$.
Since $\ell+q=C^{-T}(p+r)$ and $H(P)P=Q(P)^{-1}P^\sharp$,
$$
 \varrho U_q=(\det C)^{-1} C\mathcal J(p+r).
 \tag{5}
$$
This is the change of divergence density, with the right side evaluated
at $C^{-1}y$. Testing gives equivalence of (1) and D03c (1), including
for distributional solutions. On each time slice,
$$
 F[n_p t](y_{\rm sp})=
 \big(f,n_p^{-1}(f_t-\beta_p\cdot\partial_x f)\big)
      (t,D_p^{-1}y_{\rm sp}-\beta_p t). \tag{6}
$$
The inverse second component is $n_p F_{y^0}+(D_p\beta_p)\cdot\partial_{y_{\rm sp}}F$
at $C\xi$. These trace maps are uniformly bounded in both directions on
$\mathcal H^\alpha$ for $\alpha=1/2$ and $7/3\le\alpha\le19/8$.
Indeed the spatial linear change has singular values and determinant bounded
above and below. Translation is isometric, and the first derivative maps
$H^\alpha$ into $H^{\alpha-1}$. Translations also act strongly continuously
by the Fourier formula. The full slopes are related by a constant invertible
matrix on the corresponding slices.

Denote the physical perturbation flow by $\mathcal P^p_t D=f[t]$, with
$D=(f_0,f_1)$ at zero. Set $\mathfrak b_\alpha(D)=\|(f_1,\partial_x f_0)\|_{H^\alpha}$.
There are $\delta_0>0$ and $K\ge1$ uniform over the plane family such that
for $\mathfrak b_{4/3}(D)<\delta_0$, $D\in\mathcal H^s$,
$7/3\le s\le19/8$, the flow exists on $[-1,1]$, continuously in these data,
and
$$
\begin{aligned}
 \sup_{|t|\le1}\mathfrak b_{s-1}(\mathcal P^p_t D)
     &\le K\mathfrak b_{s-1}(D),\\
 \sup_{|t|\le1}\|\mathcal P^p_t D\|_{\mathcal H^s}
     &\le K\|D\|_{\mathcal H^s},\\
 \sup_{|t|\le1}\|\mathcal P^p_t D-\mathcal P^p_t D'\|_{\mathcal H^{1/2}}
     &\le K\|D-D'\|_{\mathcal H^{1/2}} .
\end{aligned} \tag{7}
$$
Here $D'$ obeys the same hypotheses and the plane is identical. Higher
data norms do not occur in $K$. Apply D03c §§1–3 and (6), using
$0<n_p\le1$. The first inequality follows from D02 (1) at
$\sigma=s-2$ on smooth solutions and the strong convergence in D03c §3.
Use also $\sigma=1/3$ independently of any larger norm. Integrating the
velocity controls the low height. Smooth data give smooth solutions and the
smooth flow restarts by uniqueness whenever the inputs are admissible.
Adding any fixed constant to $f_0$ on a region affects the height alone
there until a signal can enter, for smooth solutions by (4).

The same statements hold with any reference time by translation. In §2
no smooth energy constant is uniform in a smoothing parameter. Only its
conclusion of exact equality on a smaller cone will enter D04b.

For the difference of the two perturbation heights $f,\widetilde f$,
the same right hand side as in the last line of (7) also bounds
$$
 \|f-\widetilde f\|_{L^{20/3}_{[-1,1]}L^5}
     +\|f-\widetilde f\|_{L^8_{[-1,1]}L^{14/3}} .
$$
Indeed in $L^u_t L^v_x$ the change back from the normalized coordinates
costs $n_p^{-1/u}(\det D_p)^{-1/v}$. Apply D03c (2) on each half.
