# O1-01 · The time regularity of the spatial Fourier cutoff

21 December 2026 · [Main result](O1-01.md) · [Original question](O1.md)

A smooth function on spacetime can have poorly controlled higher time
derivatives at spatial infinity. Here is an example on **exact** smooth
minimal graphs. With $\lambda=M=1$, $a=S_0\phi$, the nominal smooth
eikonal family for $\mathbf g_a$ can fail even locally in time at an
interior slice. All estimates of [O1-01](O1-01.md) at the proved finite
time orders survive. Smooth data with globally controlled derivatives of
all orders lie outside this counterexample.

## Compact profiles and lifespan

Write $s$ for time in the unscaled profile. First choose a free wave $f$
with smooth compact data for which
$$
 J(s)=\int f_s(|\partial_x f|^2-f_s^2)\,dx,\qquad J^{(8)}(0)\ne0 .
$$
Start with radial data $(0,g)$ for a nonzero nonnegative smooth compact
radial $g$. Then $J(0)=-\int g^3<0$ and $J(s)\to0$ as $s\to+\infty$.
Indeed the odd radial extension of $r f$ solves the one-dimensional wave
equation with compact initial velocity $r g$. Its integral on a full
symmetric support is zero. For large positive $s$ the wave is supported
in $|r-s|\le C$, with $|\partial f|\lesssim1/s$ by the explicit line
solution and the energy is bounded. Thus $J$ cannot be a polynomial
of degree at most seven on the positive half-line. Translate in time
to a point with nonvanishing eighth derivative. The new data remain
compact and fixed.

Let $\Phi_e$ be the exact graph with data $e f[0]$. For $D\gg1$ and
$e=D^{-3/2}$ it exists on $|s|\le D$, with
$\|d\Phi_e\|_{L^\infty H^{12}}\lesssim e$ and support in
$|x|\le R_0+|s|$. We give the local construction used here so no
global decay theorem is required. For $q=d\Phi_e$ the symmetric
first-order system $A^0(q)q_s+A^i(q)\partial_i q=0$ has matrices
$$
 A^0=\begin{pmatrix}-\mathbf g^{00}&0\\0&(\mathbf g^{kl})\end{pmatrix},
 \qquad
 A^i=\begin{pmatrix}-2\mathbf g^{0i}&-\mathbf g^{il}\\
                    -\mathbf g^{ki}&0\end{pmatrix}.
$$
Here $\mathbf g=m+q\otimes q$ and the displayed spatial blocks use
the spacetime inverse. The lower rows give $\partial_s q_k=\partial_k q_0$.
The time matrix is uniformly positive for small slopes, and all coefficient
variations from zero slope start quadratically. For any Euclidean unit
$\nu$, $A^0\pm\nu_i A^i$ are nonnegative, by the Schur complement
$-\mathbf g^{-1}(ds\pm\nu_i dx^i,ds\pm\nu_i dx^i)\ge0$.
The exterior energy outside the expanding ball therefore has no incoming
boundary contribution. Gronwall gives finite propagation in either direction.

For more detail on construction, freeze the coefficients at the preceding
iterate, starting with the data independent of time. Write
$B^i=-(A^0)^{-1}A^i$. When the preceding $H^{12}$ norm and time derivative
in $H^{11}$ are at most $R\ll1$, the coefficient derivatives in $L^\infty$
and $\|B^i-B^i(0)\|_{H^{12}}$ are $O(R^2)$. Differentiating the solved
linear equation and pairing against $A^0$ gives the root energy inequality
$|\mathcal E'|\lesssim R^2\mathcal E$ at order 12. In a commutator
$[\partial^\alpha,B^i]\partial_i q_{\rm new}$, $1\le|\alpha|\le12$,
place the lower differentiated factor in $L^\infty$ by Sobolev and the
other in $L^2$. The derivative orders sum to at most 13 and each is at
most 12. The solved equation controls the new time derivative in $H^{11}$.
One can construct the frozen solutions by smoothing the right side as
$J_b(B^i\partial_i J_b q_{\rm new})$ with an even compact mollifier of
radius $b$. This is a bounded linear evolution on $H^{12}$ for fixed $b$.
In the energy pairing the extra term from moving $J_b$ across $A^0$
costs $C b\|\partial_x A^0\|_\infty$ times $C b^{-1}$ by the first kernel
moment. The bound is uniform. Local compactness in lower orders and the
linear $L^2$ uniqueness estimate pass to the limit.

Take $R=C e$ with $C$ fixed sufficiently large. Since $D e^2\ll1$,
the estimates improve the ball bound. Differences contract in
$L^\infty_s L^2$ with constant $O(D e^2)$ by
$|B(q)-B(\widetilde q)|\lesssim e|q-\widetilde q|$ and the uniform
first derivative bound. Higher integer orders persist successively:
at order $m>12$ terms with all derivatives on a coefficient are linear
in the previous iterate's $H^m$ norm with coefficient $O(e^2)$ times
an order-dependent constant. The term with one derivative on the
coefficient and $m$ on the new iterate costs
$C_m e^2\|q_{\rm new}\|_{H^m}$. Terms with at most $m-1$ derivatives on
each factor are bounded by the already controlled lower norms. The
time integral inequality for the sum of the current and previous iterates'
top norms is bounded by Gronwall on finite maxima over iterates, with
constants allowed to depend on $D,m$. This yields local smoothness of
the limit. Integrate $q_0$ in time from the prescribed height to recover
the gradient by the lower rows. This establishes the stated profile
bounds and the same fixed-time existence for a small compact background.

## The cubic spatial mean

With $\mathcal F_e=(\partial_s^2-\Delta_x)\Phi_e$, the solved equation
writes $\mathcal F_e$ as a smooth coefficient times two slopes and a
spatial derivative of a slope. Time differentiation of the solved system
bounds $\partial_s^j q$ in $H^{12-j}$ for $0\le j\le 9$ by $C_j e$.
For $0\le j\le7$ this gives
$$
 \|\partial_s^j\mathcal F_e\|_{L^\infty_s L^1_x}\lesssim e^3
$$
by two $L^2$ factors and the others in $L^\infty$. On $0\le s\le1$ the
difference $\Psi_e=\Phi_e-e f$ has $C^1$ and spatial $L^1$ size
$O(e^3)$ by the forced flat wave energy with zero data, commuting through
three spatial derivatives, and the fixed compact support there.
The minimal equation in divergence form conserves
$\int \Phi_{e,s}/\sqrt{1+|\partial_x\Phi_e|^2-\Phi_{e,s}^2}\,dx$.
Expanding the denominator and using the free equation,
$$
 \partial_s\int\Psi_e\,dx=\mathrm{const}_e+\tfrac12 e^3 J(s)+O(e^5).
$$
For the forward difference $\Delta_\theta G(s)=G(s+\theta)-G(s)$
choose fixed $0<9\theta<1$ so
$$
 c_*=\frac1{2\theta^9}\Delta_\theta^9
       \left(\int_0^s J(r)\,dr\right)\Big|_{s=0}\ne0 .
$$
This is possible by the choice of $J^{(8)}(0)$.

## Separation, smoothing and finite differences

Let $t_c=1/2$ and let $\mathcal K$ be the spatial kernel of $S_0$,
a nonzero real Schwartz function. Its extension to complex arguments
is entire by the compact Fourier support, so it cannot vanish on an
exterior region. Choose centers $z_n$ with separations larger than ten,
far from the background below, such that $\mathcal K(-z_n)\ne0$.
For increasing scales $D_n$ to be specified, set
$$
 e_n=D_n^{-3/2},\qquad
 \phi_n(t,x)=D_n^{-1}\Phi_{e_n}(D_n(t-t_c),D_n(x-z_n)).
$$
These are exact graphs. Each support stays within one of its center
on $[0,1]$ for large $D_n$. Add a fixed small smooth compact-data graph
$\phi_b$ with height zero at $t_c$ and $S_0\partial_t\phi_b(t_c,0)>0$,
by choosing a velocity bump paired positively with $\mathcal K$.
The sum $\phi=\phi_b+\sum_n\phi_n$ is locally finite with disjoint
spacetime supports. It solves the graph equation smoothly everywhere.
Scaling gives
$$
 \|d\phi_n\|_{L^\infty H^{7/4}}\lesssim e_n D_n^{1/4},\qquad
 \|d\phi_n\|_{L^\infty B^{1/2}_{\infty,2}}\lesssim e_n D_n^{1/2}.
$$
For the latter use $H^2\hookrightarrow B^{1/2}_{\infty,2}$ by Bernstein.
Both sums can be arbitrarily small. Take $I$ centered at $t_c$ with the
two required budgets for $\lambda=M=1$.

Let $a_n=S_0\phi_n$. The rescaled flat forcing has $j$th time derivative
of spatial $L^1$ size $O(D_n^{j-2}e_n^3)$. Iterate the flat wave identity
in each pair of time derivatives of $\phi_n$, moving all Laplacians to
$\mathcal K$. Since
$\|\phi_n\|_2+\|\partial_t\phi_n\|_2\lesssim e_n D_n^{-3/2}$
by scaling and integration in physical time, for $0\le k\le8$ and every
fixed spatial order $r$,
$$
 \|\partial_x^r\partial_t^k a_n\|_\infty
 \lesssim_r e_n D_n^{-3/2}+\sum_{0\le j\le k-2} D_n^{j-2}e_n^3
 \lesssim_r D_n^{-1/2}. \tag{R1}
$$
Uniform convergence gives $a\in C_t^8 C_x^\infty$ for rapidly increasing
scales. In particular the tails of $da$ can be made so small that $da$
is timelike for $m$ at $(t_c,0)$.

For the ninth difference use the compact time calculation on the profile.
The free part has a bounded ninth derivative after smoothing, of order
$O(e_n D_n^{-3/2})$ by transferring $\Delta_x^4$ to $\mathcal K$.
On the nonlinear remainder change variables to $y=D_n(x-z_n)$ in the
convolution at $0$. The kernel there is
$\mathcal K(-z_n-y/D_n)=\mathcal K(-z_n)+O(D_n^{-1})$ on the scaled
support for $0\le s\le1$. Thus
$$
 (D_n/\theta)^9\Delta_{\theta/D_n}^{9} a_n(t_c,0)
 = c_*\mathcal K(-z_n)D_n^{1/2}+O(D_n^{-1/2}). \tag{R2}
$$
Indeed the change of variables and the height give $D_n^{-4}$, so the
main power is $D_n^5 e_n^3$. The two errors cost
$C D_n^5(e_n^3/D_n+e_n^5)$. These constants are uniform in the centers.
After fixing $z_n$ choose $D_n$ large enough that the leading magnitude
in (R2) exceeds $n$ plus twice the sum of the preceding bounded ninth
derivatives, including the background. Also require
$D_{n+1}\ge C_\theta D_n^4$. By (R1) at $k=0$ the later terms in this
difference cost at most $C_\theta D_n^9\sum_{m>n}D_m^{-3}=o(1)$.
The normalized ninth differences of $a(t,0)$ are unbounded.

Finally, if a smooth optical function with nonzero differential existed
near $(t_c,0)$, differentiate the algebraic equation
$p_{\mathbf g_a}(du)=0$ in the variable $a_t$ at fixed $du,\partial_xa$.
The derivative is $-2V^0 V(a)$ with $V=\mathbf g_a^{-1}du$.
It cannot vanish because $da$ is timelike also for $\mathbf g_a$ there,
and $V$ is nonzero null. By the implicit function theorem $a_t(t,0)$
would be $C^8$ in time, as $du(t,0)$ is smooth and $\partial_x a(t,0)$
is $C^8$ by (R1). This contradicts (R2), for any choice of anchor.
The obstruction concerns only unlimited time smoothness of the nonlocal
cutoff. It leaves the finite-order estimates and local spatial smoothing
of [O1-01](O1-01.md) intact.
