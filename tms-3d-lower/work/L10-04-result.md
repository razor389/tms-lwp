# L10-04 · Strong flow near a plane and agreement on cones

24 December 2026 · [Card](L10.md) · [Flow and residual](L10-01-flow.md)
· [Local comparison](L10-02-local.md) · [Independent audit](L10-03-audit.md)

## Verdict

(L10.1)–(L10.3) hold for every $s>8/3$. This gives direct
well-posedness for small perturbations of a plane and a local
uniqueness argument that needs no smallness of the competitor.
At equality the proof uses a separate weighted topology.

Use the [slice-preserving chart](../notes/notation.md)
$y=C_p X=(n_p\tau,D_p(z+\beta_p\tau))$, $|p|\le A_1$,
$Q_p\ge q_1>0$. Rename $y=(t,x)$. Write
$\phi=c_0+p\cdot X+f$, $F=f\circ C_p^{-1}$, $q=dF$ and
$P=p+C_p^Tq$. Set
$$
 \begin{aligned}
 I&=[-1,1],\quad a=s-1,\quad r=1+\gamma=\min(a,7/4),\\
 Z(v)&=\|(\sqrt{1+j}\,2^{5j/3}\|P_jv\|_2)_j\|_{\ell^6},\\
 A_r(v)&=\|v\|_{H^r}+\mathbf1_{\{r=5/3\}}Z(v),\qquad
 \vartheta=2\gamma-1.
 \end{aligned}
$$
Take real $v=(F_1,\partial_x F_0)\in H^a$, $a\ge5/3$,
with $A_r(v)$ sufficiently small. In the strict range omit
all $Z$ terms. Then there is a unique timelike distributional
solution with the given traces in the class below. It satisfies
$$
 \begin{aligned}
 Q(P)&\ge3Q_p/4,\qquad
 q\in C(I,H^a)\cap C^1(I,L^2),\\
 \|q\|_{X_a(I)}&\lesssim_a\|v\|_{H^a},\qquad
 \|\partial_{t,x}q\|_{X_\gamma(I)}\lesssim\|v\|_{H^r},\\
 \sup_I\|q^1-q^0\|_2&\lesssim\|v^1-v^0\|_2
                                  \quad\text{at the same plane},\\
 \mathcal I(q,K)&=\sum_{j\ge0}2^j\|P_jq\|_{L^2_K L^\infty_x}^2
 \lesssim h^\vartheta\|v\|_{H^r}^2+
            \mathbf1_{\{r=5/3\}}h Z(v)^6 .                       \tag{1}
 \end{aligned}
$$
Use all four components and $dx,dt$ on the normalized slices,
$K\subset I$ closed of length $h>0$. Split at zero when needed.
Constants allow the plane bounds, fixed profiles and exponents,
and a lower bound for the positive gap in the strict range.
Smallness is independent of higher orders, cutoff and direction.

Continuity holds from slope data in $H^a$ (also $Z$ at equality)
to the displayed slope and derivative norms and to
$\sup_K h^{-\vartheta/2}\mathcal I(\cdot,K)^{1/2}$. At equality
the analogue of $Z(q)$ with the time supremum **inside** each
block is bounded by $C Z(v)$ and continuous in these data.
The height is recovered modulo one constant. Including the
initial height ball gives
$$
 \|F\|_{X_s(I)}\lesssim_s\|P_0F_0\|_2+\|v\|_{H^a},\qquad
 F\in C(I,H^s)\cap C^1(I,H^{s-1})
$$
and continuity including that ball in the input.

In physical coordinates the common half length is $1/n_p\ge1$.
The initial perturbation velocity in the chart is
$n_p^{-1}(f_1-\beta_p\cdot\partial_z f_0)\circ D_p^{-1}$.
For sufficiently small physical perturbation data, there is
joint continuity in plane and perturbation on $|\tau|\le1$.
With $V=d_X f$, [L10-01 (F14)](L10-01-flow.md) gives
$$
 \sup_{|\tau|\le1}\|V^1-V^0\|_2
 \lesssim\|V^1(0)-V^0(0)\|_2+|p^1-p^0|\|V^0(0)\|_{H^1}.           \tag{2}
$$
In physical balls put $W=\phi^1-\phi^0$,
$d=|\tau-\tau_0|<R$. For two constructed solutions, even at
different planes, on $\tau,\tau_0\in[-1,1]$ we have
$$
 \begin{aligned}
 \|d_X W(\tau)\|_{L^2(B_{R-d})}
   &\lesssim\|d_X W(\tau_0)\|_{L^2(B_R)},\\
 \|W(\tau)-W(\tau_0)\|_{L^2(B_{R-d})}
   &\lesssim d\|d_X W(\tau_0)\|_{L^2(B_R)} .                     \tag{3}
 \end{aligned}
$$
This holds for every radius by the smooth comparison and passage
to the limit. The affine parts stay separate from global norms.

**Local uniqueness class.** For arbitrary distributional graph
solutions assume a locally uniform positive timelike margin
and $A_r(\zeta d_X\phi)$ essentially bounded in time on each
compact subcylinder with interior spatial cutoff $\zeta$, up
to included faces. Then (3) holds on sufficiently small balls
inside those cylinders, with uniformity as in
[L10-02 (1)](L10-02-local.md). Agreement of traces on any
ball propagates through its physical unit speed cone within
the common domain. Use the continuous representative below.
This includes all timelike competitors with continuous local
$H^{s-1}$ slope in the strict range. At equality keep the
local weighted bound. No spacetime mass hypothesis enters.

## Why completion is strong

For the smooth solutions the tail of the block sequence
$w_j2^{aj}\sup_I\|P_j q\|_2$ in indices $j\ge L$ obeys
$$
 \|(w_j2^{aj}\sup_I\|P_j q\|_2)_{j\ge L}\|_{\ell^p}
 \lesssim \|(\mathbf1_{j\ge L/2} w_j d_j)_j\|_{\ell^p}
             +2^{-cL}\|(w_jd_j)_j\|_{\ell^p},
 \qquad d_j=2^{aj}\|P_jv\|_2 .                                    \tag{4}
$$
Use $(w_j,p)=(1,2)$ and at equality also $(\sqrt{1+j},6)$.
In this formula $p$ in $\ell^p$ is an exponent. In
[L9-04 (5)](L9-04-result.md) take an integer $m>a$ and
$0<c<\min(a,m-a)/2$. The weight ratio is at most
$\sqrt{1+|j-l|}$. Thus both geometric kernels still sum.
For convergent initial data the tails vanish uniformly.
For finitely many blocks use the smooth $L^2$ comparison,
then pass by completion. Uniform convergence from $r>3/2$
passes the margin and flux, and the curl passes in distributions.
Integrate the time component from $F_0$ and invert the spatial
gradient only on the annuli.

[L10-01 (F5)–(F7)](L10-01-flow.md) give an independent
derivative estimate. The mixed curl and time flux
$\mathcal P(q)=C_p Q(P)^{-1/2}m^{-1}P$ yield
$\partial_t q=\mathsf A^i(q)\partial_i q\in C_tL^2$
on the small range. Indeed the time row derivative in the
time component is $Q(P)^{-1/2}H_q^{00}<0$ uniformly. Use the
averaged triangular derivative in time difference quotients
after subtracting $\mathcal P(0)$. For $E=\sup\|q\|_{H^r}$,
$z_j=\mathsf S_j q$, the residual satisfies
$$
 \|f_j\|_{C_t L^2}=
 \|\partial_t z_j-\mathsf A^i(z_j)\partial_i z_j\|_{C_t L^2}
 \lesssim (|p|+E) E^2\,2^{-(2\gamma-1/2)j}.                      \tag{5}
$$
For coefficient increment index $k$ and derivative index $l$
the multiplier cost after both Sobolev weights is bounded by
$\min(1,2^{k-j})2^{-(2\gamma-1/2)k}$ times
$2^{-\gamma(l-k)}$ for $k\le l$ or $2^{-(3/2-\gamma)(k-l)}$
otherwise. Sum against the two $\ell^2$ sequences on the same
slice before the time supremum. This still works at
$2\gamma-1/2=1$. The commutator alone has the same bound.
Taking cutoff differences gives the derivative tails with
the extra summable remainder $O(2^{-(\gamma-1/2)j})$ after
weighting by $2^{\gamma j}$. Tilted annular data in L10-01
attain the power in (5).

For mass use [L7-04 (7)–(8)](L7-04-result.md) at $\sigma=1/2$
on each smooth graph, restricting to $j\ge L$ before Young.
With its $c_j(K)$ and $z_j^*=\sqrt{1+j}\,2^{-j(\gamma-2/3)}c_j$,
$$
 \mathcal I_{\ge L}(q,K)
 \lesssim h^\vartheta\|c_{\ge L}\|_2^2+
       h^{1/3}\mathcal I(q,K)^{2/3}\|z_{\ge L}^*\|_6^2 .
$$
Both sequence tails vanish uniformly by (4), the derivative
estimate and the summable L7 kernel. Since
$1/3+2\vartheta/3\ge\vartheta$, (1) on smooth graphs gives
$o(1)h^\vartheta$. Finite blocks cost $C_L h$ times the squared
$C_tL^2$ difference. This proves the mass continuity assertion
by passing the difference bounds to the limit. Fatou applied to
one graph alone would only pass its bound.

## Comparison at one target time

For a compatible smooth-in-space path $z_j$ as above, at
a fixed target $t$ use $Y(\tau)=\mathcal U(t-\tau)z_j(\tau)$
between $0$ and $t$. Leave room for a single restart in L9.
By uniqueness and comparison on the remaining interval,
$$
 \|Y(\tau+h)-Y(\tau)\|_2
 \le C\|z_j(\tau+h)-\mathcal U(h)z_j(\tau)\|_2
 \le C|h|\,\|f_j(\tau)\|_2+o_{j,\tau}(|h|).
$$
Subtract the integral of the bound and a small positive
linear term from the distance to the starting value, moving
toward $t$. A positive final value forces an earlier minimum
despite the strictly negative upper right derivative. Let the
linear coefficient decrease to zero. This proves (L10.3),
including both time directions. By (5) this identifies a
competitor with the constructed solution on every such small
range. Continuity extends the agreement throughout the common
interval in the strict class. In (2) the same argument uses
one smooth physical perturbation as a path on the other plane.
Its defect costs $C|p^1-p^0|\|\partial_z V^0\|_2$.

For the local class use [L10-02 (2)–(8)](L10-02-local.md).
Writing $v=P_{\rm t}$, $w=P_{\rm sp}$, divergence and curl
give a Lipschitz time trace in local $L^2$ for
$(\pi,w)=(v/\sqrt Q,w)$. Recover $v$ by
$\pi\sqrt{1+|w|^2}/\sqrt{1+\pi^2}$. Interpolation gives
continuity in local $H^{r'}$ for $3/2<r'<r$, and the flux
argument now gives $C^1_t L^2_{\rm loc}$ for the slope.
Slice bounds pass to all times by finite sums and limits.

On a ball of radius $R$ rescale space, time and height together.
At each launch choose the plane with slope at the center and
cut off the height remainder and velocity compatibly. The
resulting perturbation has $A_r$ size at most
$C R^{r-3/2} A_r(\zeta P)$ by L10-02 (4)–(5). Mollify with a
compact spatial kernel of radius $\eta$ in scaled variables.
On the unit ball the defect costs $O(\eta^{r-3/2})$ in
$C_t L^2$ by (3) and (6) there. Use smooth comparison on
shrinking balls to the fixed target, allowing the launch plane
to vary. Only the restriction on the base ball is differentiated.
This gives (3) locally as $\eta\to0$. Subdivision and covering
give agreement on the cone, with no assertion of a uniform
quantitative constant on arbitrary large cones for this class.

## Limits and next test

At $s=8/3$ an escaping annulus with unweighted size
$(1+j)^{-1/4}$ can have unbounded $Z$. The [audit](L10-03-audit.md)
also constructs a compatible unweighted path with small initial
trace losing the weighted bound. It fails the equation. The
unweighted endpoint remains open.

For general strict data the first construction problem is to
sum the local bounds over the patch centers $i$ without losing
regularity. [L11](L11.md) tests
$$
 \sum_i\sup_{|\tau|\le T}\|\chi_i d_X\phi^{(i)}(\tau)\|_{H^{s-1}}^2
 \stackrel{?}{\lesssim} C(\text{lower norm, margin},s)
                  \|d_X\phi(0)\|_{H^{s-1}}^2 .
$$

## Reviewed versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L10.md) | (L10.1)–(L10.3) | 626F9E01A53E |
| [Flow](L10-01-flow.md) | (F1)–(F14), sharpness | 03AA9362976A |
| [Physical cones](L10-02-local.md) | (1)–(8), coverage | A57325F849BB |
| [Fresh audit](L10-03-audit.md) | (R1)–(R9), counterexamples | 19CF8F691D66 |
| [Mass](L7-04-result.md) | (1), (5), (7)–(8) | 8BC8E2A85622 |
| [Smooth comparison](L9-04-result.md) | (1)–(5) | D3BEFDE71535 |
