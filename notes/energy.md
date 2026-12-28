# From a balanced frame to geometric estimates

**Working derivations.** For conventions see [notation.md](notation.md). F0 and F2 are separate problems. The scalar flux calculation below assumes the frame in F0 and involves no fractional commutation. Use the [source map](../sources/reading.md) before importing a result.

## F0 · Which derivative is balanced?

Use $B(t)=\|\partial\phi(t)\|_{B^{1/2}_{\infty,2}}$ in graph coordinates. The conditional energy in [AIT, Thms 7.1 and 8.1](https://arxiv.org/pdf/2110.15296v2#page=52) involves $B^2$ after smallness assumptions on other norms. Their Lemma 7.4 controls a quadratic symbol. A quadratic symbol only sees its symmetric part. Our proposed further use needs the unsymmetrized estimate.

Write $\phi^\alpha=\mathbf g^{\alpha\gamma}\partial_\gamma\phi$, and let $Z$ denote the multiplier called $X$ in that lemma. Set $Y=\sqrt Q\,Z$. The exact identity
$$
Q^{-1/2}\mathbf D_\beta Y^\alpha
=\partial_\beta Z^\alpha+
Z^\delta \phi^\alpha\partial_{\beta\delta}\phi+
Z^\alpha\phi^\delta\partial_{\beta\delta}\phi
=: E^\alpha{}_\beta
$$
follows from $\partial_\beta\log\sqrt Q=\phi^\delta\partial_{\beta\delta}\phi$ and the graph Christoffel symbols. **Reviewed in [F0-01](../work/F0-01.md).** On the small smooth branch the componentwise bound holds for four seeds by ambient projection. A separate proof from AIT (7.30)–(7.31) retains the differentiated coefficients in (7.36). The attempt records the limit of the inference from (7.28) alone.

## F1 · Weighted flux identity

Assume a bounded frame $Y_a$ with bounded inverse, $Y_0$ uniformly future timelike and $\sum_a\|\mathbf D Y_a\|_\infty\le C B^2$. For the scalar one-form $F^a=\Theta(\cdot,Y_a)$, minimality and Codazzi give
$$
\begin{aligned}
\mathbf D^\alpha F^a_\alpha&=\Theta_{\alpha\beta}\mathbf D^\alpha Y_a^\beta,\\
(dF^a)_{\alpha\beta}
&=\Theta_{\beta\gamma}\mathbf D_\alpha Y_a^\gamma
-\Theta_{\alpha\gamma}\mathbf D_\beta Y_a^\gamma .
\end{aligned}
$$
With $S[F]=F\otimes F-\frac12\mathbf g\,\mathbf g^{-1}(F,F)$,
$\mathbf D^\alpha S[F]_{\alpha\beta}=(\mathbf D^\alpha F_\alpha)F_\beta+F^\alpha(dF)_{\alpha\beta}$.
Hence $J^\alpha=-\sum_a S[F^a]^\alpha{}_\beta Y_0^\beta$ has divergence bounded in absolute value by $CB^2|\Theta|^2$ in a positive frame norm.

Let $v$ be an approximate optical function on a slab $I$, $\sigma=-T(v)$, $r=|\nabla v|_g$, $\sigma,r\simeq1$, $K=\mathbf g^{-1}dv$ and $p=r^2-\sigma^2$. Define $N=\nabla v/r$, $L=T+N$. Then $K=\sigma T+rN$ and $L(v)=p/(r+\sigma)$. Use $L$ as a null proxy. For $w_\lambda(q)=\lambda(1+\lambda^2 q^2)^{-2}$ set
$$
\mathcal F_{\lambda,v;I}(U)^2
=\sup_{\tau\in\mathbb R}\int_{I\times\mathbb R^3}
w_\lambda(v-\tau)|U|^2\,dV_{\mathbf g}.
$$
The primitive of $w_\lambda$ is bounded independently of $\lambda$. Applying it to $J$ gives the following inequality on the small smooth branch with $B\in L^2(I)$, proved in [F1-01](../work/F1-01.md).
$$
\mathcal F_{\lambda,v;I}\big((\Theta_{L\cdot},\Theta_{A\cdot})\big)^2
\lesssim \left(1+\int_I B^2dt+\lambda\|n p_+\|_{L^1_I L^\infty_x}\right)
\|\Theta\|_{L^\infty_I L^2(\Sigma_t)}^2 .
$$
The favorable $p_-$ term also controls $\Theta(K,\cdot)$ at the same cost. The [TeX derivation](../tex/flux.tex) predates F0-01. For an approximate phase this is an estimate across levels. For a normalized exact optical function the audit gives the flux on every regular level by compact coarea first, then spatial exhaustion. No uniform conjugacy radius follows.

## F2 · Localizing the current

On the F1 smooth branch [F2-01 (1)](../work/F2-01.md) removes the cutoff cost from the [finite range calculation (B2)](../work/F1-01-blocks.md). For $U_j=P_j\Theta$ or $U_j=\sum_a P_j(\Theta(\cdot,Y_a))\otimes\vartheta^a$ with dual frame $\vartheta$, one has, for one fixed normalized phase,
$$
\sum_{j\ge0}2^{3j/2}\!\left(
\sup_I\|U_j\|_2^2+
\sup_\tau\int w_\lambda(v-\tau)\mathcal G_v(U_j)\,dV_{\mathbf g}\right)
\lesssim \epsilon^2 D_I,\qquad
D_I=1+X_I+\lambda\|np_+\|_{L^1_I L^\infty_x}.
$$
Here $\mathcal G_v$ sums the $L,e_A,K$ squares on the first slot and $|p||U_j|^2$. The time supremum estimate alone costs $1+X_I$. [Graph averages](../work/F2-01-frame.md) commute with the full frame at an integrated cost controlled by $X_I$. The [return to spatial projections](../work/F2-01-transfer.md) uses a frozen scalar wave kernel and a time trace, keeping the weight outside the projection. The signed integral (B8) is bounded even with $\eta=0$. Its isolated metric commutator still fails the full-index slice estimate by (B9).

For the symmetric spatial blocks the $L^\infty_{t,x}$ bound is $\mu^{3/4}b_\mu$ by Bernstein and the weighted $L^2$ bound on good slots is $\mu^{-3/4}c_\mu$. On small $X_I$ intervals both envelopes are square summable with costs $C\epsilon$ and $C\epsilon\sqrt{D_I}$. Summing $(\mu_{\rm low}/\mu_{\rm high})^{3/4}b_{\rm low}c_{\rm high}$ in each ordering and adding squared costs over intervals gives [F2-01 (7)](../work/F2-01.md),
$$
\mathcal F_{\lambda,v;I}\big(\mathbf R(X,Y,\cdot,\cdot)\big)
\lesssim \epsilon^2\sqrt{D_I},\qquad X,Y\in\{L,e_1,e_2,K\}.
$$

In particular $\mathbf R_{ALBL}$ is accessible this way. The full $\mathbf R\cdot L$ of KRS includes $\mathbf R_{L\underline L L\underline L}=\Theta_{LL}\Theta_{\underline L\underline L}-\Theta_{L\underline L}^2$. At $d\phi=0$ the trace-free Hessian $[(dt+dx^1)^2+C(dt-dx^1)^2]/4$ fixes all good components and lets this expression equal $C$. This is a pointwise obstruction to a purely algebraic implication.

## M1 · What the angular integral costs

The following cap argument is an open alternative. The [one-form proof](../work/O1-01-oneform.md) obtains the spatial output estimates needed for (E1) using an all-direction operator bound and a comparison at one time.

For a radial profile $G$ supported **in Fourier space** at $\rho\sim\lambda$, a smooth reproducing kernel and Cauchy–Schwarz give $|G|^2\lesssim w_\lambda*|G|^2$. Thus $\|U G(v)\|_{L^2(dV_{\mathbf g})}\lesssim\mathcal F_{\lambda,v;I}(U)\|G\|_2$. The profile phase may depend on $\omega$, but the proof at a fixed angle uses its independence of $\rho$.

For a cap $\kappa$ of aperture $\vartheta$ and
$$
\Psi f=\int_\kappa\!\!\int_{\rho\sim\lambda}e^{i\rho v_\omega}f(\rho\omega)\rho^2\,d\rho\,d\omega,
$$
differentiate the phase. The extra radial power, Plancherel and $|\kappa|^{1/2}\lesssim\vartheta$ give the prototype
$$
\|U(\mathbf D\Psi f,\cdot)\|_{L^2(dV_{\mathbf g})}
\lesssim \lambda\vartheta\ \||\xi|f\|_{L^2_\xi}
\sup_{\omega\in\kappa}\mathcal F_{\lambda,v_\omega;I}
\big(U(\mathbf D v_\omega,\cdot)\big).
$$
Here $\mathbf D v_\omega$ in a vector slot is raised with $\mathbf g$. For the approximate phase, $K-rL=(\sigma-r)T$. [F1-01](../work/F1-01.md) and [F2-01](../work/F2-01.md) treat $K$ directly for the graph form and its spatial blocks. Check the tensor slots and the phase hypotheses in [O1](../work/O1.md). For variable amplitudes, derivatives on the amplitude require separate bounds. The factor $\lambda\vartheta$ is paid *per cap*. A naive angular triangle inequality can consume the gain. Representing the other wave to obtain a minimum of frequencies requires a second flux bound. See [KRS §11](https://arxiv.org/pdf/1204.1767v3#page=73).

## S1 · Linearization and stability

Under the small smooth bootstrap and finite $X_J$, [O1-01 (E1)](../work/O1-01-energy.md) gives
$$
\sup_J\|\partial\phi\|_{H^{7/4}_x}+\sqrt{X_J}
\lesssim\|\partial\phi(\min J)\|_{H^{7/4}_x}.
$$
The [one-form estimates (W1), (W13)](../work/O1-01-oneform.md) apply on the original graph, including to gradients of forced scalar waves. The $L^2_tL^\infty_x$ estimate has a square root of a logarithm. The [improved slab calculation (A1)](../work/S1-01-scales.md) gives $\|\Theta\|_{L^3_J L^6_x}\lesssim e_0$ from $e_0=\|d\phi(\min J)\|_{H^{7/4}}$. Thus on any closed interval $J$ as above,
$$
 \|(\Theta:\Theta)w\|_{L^1_J L^2_x}
 \lesssim |J|^{1/3}e_0^2\,\|\partial_x w\|_{L^\infty_J L^2_x},
 \qquad w\in L^\infty_J\dot H^1_x
$$
with the $L^6$ representative. [S1-01 (1), (2), (14)](../work/S1-01.md) uses the one-form current for the Jacobi energy and the differentiated Codazzi equations, obtaining a common smooth lifespan, integer persistence and low-norm stability. [H1-01 (3)–(4)](../work/H1-01.md) uses these last two estimates on opposite sides of each input frequency to prove strong convergence in the endpoint norm.

### Alternative potential estimate

The following earlier fractional route remains separate from S1-01.

For a vertical variation $v$ the linearized operator is $\partial_\alpha(Q^{-1/2}\mathbf g^{\alpha\beta}\partial_\beta v)$. With $w=v/\sqrt Q$ the normal Jacobi equation is
$$
\square_{\mathbf g}w+(\Theta_{\alpha\beta}\Theta^{\alpha\beta})w=0 .
$$
Check via the vertical translation $v=1$. For two test waves $w,z$, bounded geometry and Hölder give
$$
\left|\int(\Theta:\Theta)wz\,dV_{\mathbf g}\right|
\lesssim \|\Theta\|_{L^{10/3}_tL^5_x}^2
\|w\|_{L^5_tL^{10/3}_x}\|z\|_{L^5_tL^{10/3}_x}.
$$
The graph equation controls $\partial_t^2\phi$ by spatial derivatives of $\partial\phi$ with bounded coefficients. Interpolate each block of $\partial\phi$ in $L^\infty H^{7/4}$ and $L^2 B^{1/2}_{\infty,2}$ with respective weights $2/5,3/5$ to get one derivative in $L^{10/3}L^5$. Justify the sum with a spatial square function and pointwise-in-time sequence interpolation.

At $1/p+1/q=1/2$, using $\lambda^\alpha$ intervals gives the derivative count $(2+\alpha)/p$ for (W13) at fixed finite $p>2$ with the one-form energy on the right. For $\alpha=1/2$ these two finite pairs would cost exactly $3/4$ and $1/2$. At $\alpha=1/3$ there is a margin, but the mapping of the scalar propagator on the required fractional spaces needs its own proof. Check canonical variables, duality, the retarded inhomogeneous estimate, and conversion back to graph variations. AIT Thm 9.1 assumes strict regularity. Do not apply it verbatim at equality.

## H1 · Restart in the energy norm

For the constructed small-data flow $\mathcal S$ and a timelike endpoint competitor with state $D_c=(\psi,\partial_t\psi)$, its nonlinear momentum $\pi=\partial_t\psi/\sqrt{Q_\psi}$ satisfies $\partial_t\pi=\partial_i(\partial_i\psi/\sqrt{Q_\psi})$. This determines the time derivative of the state in $H^1\times L^2$ by [H1-01 (9)](../work/H1-01.md). For each fixed final time $\tau$ before an exit from the small flow domain, restart gives
$$
 G(r)=\mathcal S_{\tau-r}D_c(r),\qquad
 \|G(r+h)-G(r)\|_{H^1\times L^2}
 \lesssim \|D_c(r+h)-\mathcal S_hD_c(r)\|_{H^1\times L^2}=o_r(h).
$$
This proves uniqueness using a right derivative and the strict smallness margin. The [ball estimate (C3)](../work/H1-01-cones.md) permits the same argument locally.

## L2 · Perturbations of a timelike plane

For $\phi=p_0t+p_{\rm sp}\cdot x+f$, $|p|\le A$, $Q_p\ge q_*>0$,
set $r=df$, $D=(f_0,f_1)$, $e_0=\|(f_1,\partial_x f_0)\|_{H^{7/4}}$.
[L2-01 (1), (2)](../work/L2-01.md) gives a common smooth interval
$[0,1]$, integer persistence and comparison at fixed $p$ for small $e_0$.
The connection is linear in the second derivatives at nonzero $p$.
The [exact null wave](../work/L2-01.md) forces an error of relative
order $e_0$ in the second slope jet at the initial slice. The
[forced estimate (V1)](../work/L2-01-stability.md) uses the signed
Jacobi potential and controls both time directions on closed intervals.

The [endpoint flow (R1)–(R8)](../work/L2-01-endpoint.md) uses
$\partial_t\phi/\sqrt Q-p_0/\sqrt{Q_p}$ for the global momentum.
The solved acceleration has denominator $1+|\partial_x\phi|^2$.
At a common perturbation its $L^2$ change under a change of plane
costs $C|p-\widetilde p|\|\partial_x r\|_2$. Smooth restart then gives
$$
 \|r(t)-\widetilde r(t)\|_2\lesssim
 \|r(0)-\widetilde r(0)\|_2+
 t|p-\widetilde p|\min(e_0,\widetilde e_0).
$$
For the **full** slopes use [the shrinking-ball estimate (V7)](../work/L2-01-stability.md).
It allows different planes and passes to the endpoint.

## L3 · Bounded timelike data

At lattice points $Ri$ subtract the affine Taylor height and the
initial velocity, then rescale space, time and height by $R$.
For $s=7/4$ the [extension estimates (E1)](../work/L3-01-extensions.md)
give $\sup_i\|F_i\|_{H^{s+1}\times H^s}\lesssim
R^{1/4}\|q[D]\|_{\dot H^s}$ and separate square sums for the
extensions, planes and height constants. [L3-01 (4)](../work/L3-01.md)
gives the low-norm comparison on every ball, uniformly in the radius.
For a cell meeting a ball $B$ in rescaled space, subtract the mean
height difference on $B\cap B_3$ before cutting off the difference.
Convexity gives a uniform gradient bound for this correction.

The [spacetime summation (11)–(12)](../work/L3-01.md) needs
$\ell^1_j\ell^2_i$ with $i$ the patch and $j$ the input frequency.
The factor $2^{-j/348}$ in [(R4)](../work/L2-01-endpoint.md)
allows a positive weight before the output projection sum for
$\Theta$. This is where the final optical scale enters the
bounded-data argument. [A0-01 (2)](../work/A0-01.md) verifies the
full energy error in the projected Cauchy traces. The factor
$1/\min(1,a_0^2)$ in the leakage multiplies the vanishing trace
error only. Fix the band and the smooth profile before taking
$e,\delta$ small. [A1-01 (1)–(2)](../work/A1-01.md) verifies
dispersion for the same comparison on every subinterval.

## A2 · Frame and source audit

For the normalized slope $q=dF$, $s_j=S_j q$, $q_j=P_jq$,
write $D_{\alpha,j}=\partial_\alpha Y^{(j)}+
(U_{s_j}\otimes\partial_\alpha s_j)Y^{(j)}$. The
[finite projection identity (R5)–(R6)](../work/A2-01-frame.md)
factors the change in $D_{\alpha,j}$ through $q_j$. It gives
the full connection bound $CB^2$ even though the first variation
of $Y-I_4$ is $-\ell^\sharp\otimes q$ on a tilted plane.

For the source $\mathcal S$ of the orthonormal frame components of
$\Theta$, [A2-01 (7)–(9)](../work/A2-01.md) telescopes all factors
at a common partial cutoff. The resulting time-integrated translation
bound has square sum norm at most $CeX_I$. The
[unit-output example (T4)](../work/A2-01-tests.md) explains why
the differentiated term needs the factor $2^{-j/4}$ at the partial
cutoff. Weighting $\partial_t\mathcal S$ by the spatial output
frequency can lose a quarter derivative.

## A3 · Graph averages and density transfer

The [joint chord derivative (C4)–(C5)](../work/A3-01-chord.md)
uses both full differentiating fields and a partial frame at $2^j$ in
the kernel. The signed Jacobian gives a quadratic mass error. Keeping
$\varrho(R)$ in the frozen input gives the [transfer (T8)](../work/A3-01-transfer.md)
with the outside factor $\varrho(P)^{-1}$, including the full
diagonal jump. The array error costs $Cr^{5/4}\sqrt{X_I}\,\Omega_j$
for $r=2^{-j}$.

For the [weighted square sums (S1)](../work/A3-01-sums.md),
the projected frame current compares differences at scale $r$
with the blocks at any time within $C_0r$. Place that slice at the
time of the $B^2$ weight before summing. This controls both the
differentiated averages and the transfer errors. Propagation of the
size with the time supremum inside the square sum remains separate.

## A4 · Fixed annular output and energy on intervals

For locally $C^1$ one-forms with finite interval energy, the
[current (W3)](../work/A4-01-oneform.md) gives strong $L^2$ traces
at every time. The full projection estimate (W2) uses the measure
of the observation set and the forcing integral on the containing
interval. On disconnected sets, omitting the forcing in gaps can
cost [one independent free wave per interval](../work/A4-01-tests.md).

An even spatial profile gives a quadratic zero in the flat average.
This controls the two inverse weights in (W14). The small forcing
fraction stays independent of the initialization band, and the
same output applies to the entire comparison remainder. After
absorption the [graph reconstruction (G3)–(G5)](../work/A4-01-graph.md)
interpolates the commutators and transfer errors only. The main
terms use the $(3,6)$ pair directly, giving $e\lambda^{-1/12}$ on
one slab.

## A5 · From the interval bounds to the initial energy

On an existing normalized smooth Sobolev graph with small
$e=\sup_J\|q\|_{H^{7/4}}$ and $|J|\le1$, partition at frequency
$\lambda=2^j$ by increments of $(1+B_\sigma^2)dt$ of size
$\delta\lambda^{-(1-\sigma)/(1+\sigma)}$. At $\sigma=1/2$
the [squared sum (S4)](../work/A5-01-slabs.md) has weight
$(1+j)2^{-j/6}$, so $X_J\lesssim e^2$ before any return to
the initial time. For $D_f$ the square sum of the $H^{3/4}$
frame blocks with suprema taken first, [the midpoint argument
(R7)](../work/A5-01-return.md) gives
$$
 D_f\le C e_0+C(\eta^{3/4}+e/\eta)(D_f+e^2)+C eX_J/\eta .
$$
Both one-sided averages are compared with one spatial average at
the midpoint. The constant multiplying $\eta^{3/4}$ is uniform.
Fix $\eta$ first. The slope current handles the unit block, and the
weighted reconstruction commutator costs $C2^{-j/4}eD_f$.
Thus $e\le C(e_0+e^2)$ absorbs for small $e$.

The [scale iteration (S6)](../work/A5-01-slabs.md) gives absolute
summation of the $L^3_JL^6$ blocks of $\Theta$ with decay
$2^{-j/348}$. [The affine return (C5)](../work/A5-01-coordinates.md)
therefore gives $\int_J(B^2+\|\Theta\|_6^2)\lesssim E_0^2$
for the original initial slope size $E_0$. The stronger
[weighted sums (E2)](../work/A5-01-weights.md) use a common sequence
over the different partitions.

## A6 · Local symmetric energy and its limitation

For the normalized regularization
$\partial_\tau q_R=J_R(H^i(q_R)\partial_iJ_Rq_R)$,
the [energy identity (E7)](../work/A6-01-energy.md) pairs
$[J_R,\mathsf S]w$ against $H^i\partial_iJ_R w$ in $dz$.
The first kernel moment pays $R^{-1}$ against $R$.
With the shift retained, $|E_{m,R}'|\lesssim_m
\|\partial_z q_R\|_\infty E_{m,R}$ for every integer $m\ge0$.
On an $H^3$ ball the [residual (L5)](../work/A6-01-limit.md)
is $O(R^{-2})$ in $C L^2$. Comparing the common frequencies
in (L7) costs $O(\min(R,R')^{-3})$ there. At the top order
use [the initial Fourier tail (H1)](../work/A6-01-tail.md).

The [tilted example (T2)–(T4)](../work/A6-01-tests.md) uses
the mean $(4^m-1)/4$ of $A^{(m)}(AA')^{(m)}$ for
$A(s)=\sin s+\sin 2s$. For each fixed $m\ge1$ on exact graphs
with initial slope amplitude $\gamma=\varepsilon\lambda^{-1/4}$,
$|E_m'(0)|/E_m(0)\simeq_m\gamma\lambda$ whereas
$B(0)^2+\|\Theta(0)\|_6^2\lesssim_m\gamma^2\lambda$.
This rules out direct pointwise substitution in this energy.

## A7 · Higher covariant energy and restart

On an exact smooth Sobolev graph in the same normalized ball, take
all covariant derivatives before contracting with the full frame.
The [commuted divergence (C2)–(C4)](../work/A7-01-current.md)
has $P^1=-(\Theta:\Theta)\Theta$ with signed contraction. Ricci
cancels the matrix cube. At the next order the curvature also acts
on the earlier derivative slot, as [T2](../work/A7-01-tests.md)
detects. For each integer $m\ge1$, with one slope threshold,
$$
 \mathcal E_{m-1}\simeq_m\|\mathbf D^{m-1}\Theta\|_2
  \simeq_m\|q\|_{\dot H^m_z},\qquad
 |\mathcal E_{m-1}'|\lesssim_m
   (B^2+\|\Theta\|_{L^6_z}^2)\mathcal E_{m-1}.
$$
The [lower bound (J5)–(J7)](../work/A7-01-jets.md) averages
the spatial connection along straight segments. Its scale-invariant
input $\sup_x\int|\partial_z q(z)|\,|x-z|^{-2}\,dz$ follows from
$H^{7/4}_z$ by using $L^4$ near $x$ and $L^2$ away from $x$.
The [normalized squared norm (V1)](../work/A7-01-variation.md)
has relative variation $O_m(|p|E_0+E_0^2)$, sharp at fixed tilt
and at the zero plane. The original Euclidean norm can vary by a
fixed fraction in the linear limit. Orders zero and three give the
[restart bound (5)](../work/A7-01.md) on every existing interval
through original time one. The common smooth interval supplies the
background for [A8](../work/A8.md).

## A8 · Forced Jacobi current

With $a=(Q^{-1/2})^c$, $\varrho a=\gamma_p$ and $w=a v^c$,
[the conjugation (G4)](../work/A8-01-geometry.md) gives
$$
 \mathcal L_y v^c=\gamma_p(\mathcal L_x v)^c
       =\gamma_p(\square_{\mathbf g}+\Theta:\Theta)w .
$$
Original forcing $h$ therefore gives scalar normal forcing $h^c$.
Both canonical momenta transform by $d_p^{-1}$ on each slice,
where $d_p=\det D_p$. The conversion uses the $L^6$ representative
of $\dot H^1$. The [shift and constant tests](../work/A8-01-tests.md)
detect omitted terms. The antisymmetric integral can diverge at
homogeneous energy regularity.

On a fixed smooth graph [the trace argument (W1)–(W6)](../work/A8-01-current.md)
gives $G\in C_I L^2_z$ whenever $G$, its metric divergence and its
exterior derivative lie in $L^1_I L^2_z$ distributionally. It uses
strong convergence of the smoothing commutator on each fixed input.
[The construction](../work/A8-01-energy.md) recovers the gradient
before the uniform forced estimate is used.

Counting the A5 slabs on each closed interval $I$ of length $d$
gives $X_{11/18,I}\lesssim E_0^2d^{5/18}$ and
$\sum_j\|P_j^z\Theta\|_{L^3_I L^6_z}\lesssim E_0 d^{1/12}$.
Consequently [the potential (P1)](../work/A8-01-intervals.md) costs
$E_0^2\sqrt d$ times the energy norm. The
[opposite velocities in (S6)](../work/A8-01-sharpness.md) attain
this power for the absolute change of the normal time flux.
[The forced estimate (1)](../work/A8-01.md) applies to each fixed
background in the [A9 data path](../work/A9.md) once differentiability
has been verified.

## Smooth comparison on balls · A9

[The exact data path (D3)–(D6)](../work/A9-01-path.md) can
use one fixed normalized chart for nearby planes. The constant
slope offset enters the coefficients and has no spatial derivative.
The quotient estimate is pair-dependent. [Exact oscillations
(T3)–(T4)](../work/A9-01-tests.md) show why the uniform vertical
estimate must be applied after differentiation.

On $U_s=B(x_*,R-s)$, $s=\epsilon t\ge0$, subtract the **initial**
mean of a homogeneous vertical solution $v$. With $c(s)$ the
mean at time $\epsilon s$,
$$
 |c'(s)|\lesssim(R-s)^{-3/2}\|dv(\epsilon s)\|_{2,U_s},\qquad
 \|v(\epsilon s)-c(0)\|_{6,U_s}
 \lesssim\sup_{0\le a\le s}\|dv(\epsilon a)\|_{2,U_a}.
$$
Thus [the potential and deformation bound (L6)](../work/A9-01-local.md)
localizes with no radius factor. The oriented side vector
$K=\epsilon\mathbf g^{-1}d(R-s-|x-x_*|)$ is future causal.
[The side measure (C2)–(C4)](../work/A9-01-cones.md) is
$(n/|\nabla(R-s-|x-x_*|)|_g)d\mu_\gamma\,ds$ for the stress
contracted with $K$. The time faces introduce the error
$O((|p|+E)E)$, $E=\|df(0)\|_{H^{7/4}}$.

[Comparison (P1)–(P6)](../work/A9-01-planes.md) uses
$M_p=C_p^{-1}C_p^{-T}$ with $dx$. For a nonzero difference
$h=p^1-p^0$ dominating the perturbations on a short segment,
scale each $M_{p^\theta}$ to agree with $M_{p^0}$ on $h$.
Integration by parts in $\theta$ controls the remaining mixed
term by the size of the perturbation slopes. This gives
[the uniform nonlinear estimate (1)](../work/A9-01.md) in the
same positive norm at both times. [The short-time test
(S1)](../work/A9-01-sharpness.md) attains both orders even
for equal reference planes. [The independent proof by extension
(B5)](../work/A9-01-balls.md) suffices for the ordinary component
norm with a uniform constant.

## Strong endpoint limit · A10

With data supported at $|\xi|\le2\Lambda$, the positive
$2^{-j/348}$ decay from A5 and the smooth A7 estimates at
$H=100(M+1)$ yield [B4](../work/A10-01-background.md),
$$
 \sum_{a\le M}\Lambda^{-a}
       \|\mathbf D^a\Theta\|_{L^3_I L^6_x}\lesssim_M e .
$$
Commute $w=Q^{-1/2}v$ before contracting with the full frame.
At order $j$ the terms in the Jacobi divergence and curl besides
the differentiated forcing have the form
$\mathbf D^b\Theta\,\mathbf D^c\Theta\,\mathbf D^{d'}w$
with $b+c+d'=j$. Spatial $6,6,6$ and the weights
$\Lambda^{-j}$ give [V1](../work/A10-01-variation.md).
For two consecutive input truncations at $2^i$, subdivide their
data segment at fixed $\Lambda=2^i$. The total Taylor remainder
vanishes by [D6](../work/A10-01-path.md), giving
$$
 \|r^{(i)}-r^{(i-1)}\|_{C_I H^M}
       \lesssim_M 2^{Mi}\|P_i r[D]\|_2 .
$$
Thus [the exact tail (T6)](../work/A10-01-tail.md) is comparable
to the discarded initial slope norm. [The abstract paths
(E1)](../work/A10-01-tests.md) show why separate high bounds
and a low comparison alone do not imply this improvement.

At the endpoint [G3–G7](../work/A10-01-graph.md) retain the time
supremum inside the spatial square sum on the derivatives, second
form and connection. The full slopes satisfy [the two-time local
comparison (4)](../work/A10-01.md) for constructed solutions.

## Local uniqueness at the endpoint · A11

For $I=[-1,1]$ the [restart identity (R1)](../work/A11-01-restart.md)
holds for $h,a,h+a\in I$ when both input states are admissible.
Translation removes the exterior height $p_0h$. For
$q=(v,W)=d\psi$, inversion of the momentum $v/\sqrt Q$ gives
[the energy tangent (M4)](../work/A11-01-momentum.md),
$$
 \mathcal A(q)=\partial_t v=
 \frac{Q\partial_iW_i-W_iW_j\partial_i W_j+2vW_i\partial_i v}
      {1+|W|^2}.
$$
Each mixed contribution has positive sign. The state Taylor
remainder in $H^1\times L^2$ costs $O(|h|^{7/4})$ locally.
[Exact packets (E2)](../work/A11-01-tests.md) attain the power.

For a path $E(a)$ of admissible data the [one-sided comparison
(L1)–(L3)](../work/A11-01-local.md) uses only energy continuity
and the local error against $\epsilon(E_1,\mathcal A)$ on a
fixed input ball. The output radius loses elapsed time. Openness
is used separately at each $a$. For [locally bounded states
(2)](../work/A11-01.md), the [normalized velocity](../work/A11-01-traces.md)
gives canonical traces including at the initial face. Subtract
the tangent plane at a timelike point and scale by $\rho$.
[S4–S6](../work/A11-01-rescale.md) give a cutoff path of size
$O(\rho^{1/4})$ and local uniqueness on the exact shrinking balls.

## Spatial localization and reconstruction · A12

With $G(y)=q[D]\big(Ry\big)$ the [Taylor estimates](../work/A12-01-data.md)
give for $l\ge s=7/4$ and $0<R\le1$
$$
 \|F\|_{\ell^2_i\mathcal H^l}\simeq_l
       \|\partial_yG\|_{H^{l-1}},\qquad
 \|F\|_{\ell^4_i\mathcal H^s}\lesssim R^{1/4}\|q[D]\|_{\dot H^s}.
$$
On the inner ball the derivative of each cutoff slope equals
the translated derivative of $G$. The low frequency estimate
uses $\|\partial_yG_-\|_4$ and the homogeneous Sobolev embedding.
In particular $\|F\|_{\ell_i^3\mathcal H^s}\lesssim\|q[D]\|_{H^s}$.

At $R=2^{-J}$ write $m=k-J$ for physical output $k$, with input
$j$ in the unit chart. After the volume factor the [kernel (S1)](../work/A12-01-synthesis.md)
for $\ell_i^c L^p_\tau L^{b_1}_z$ is bounded by
$$
 C_M 2^{-M|j-\max(m,0)|}
           2^{3(1/c-1/b_1)\min(m,0)},\qquad
 2\le c\le\min(p,b_1),\quad c<\infty .
$$
Thus even zero weight works for $L^3_tL^6_x$ at $c=3$ with
the common input decay. [Separate time windows](../work/A12-01-zero.md)
force $\sqrt{1+J}$ in $X_0$. All positive energy weights avoid
that loss. [The conditional array bounds](../work/A12-01-sums.md)
use the A10 sizes. [A13](../work/A13-01.md) applies them to
the graph after agreement on the overlaps.

## Comparison on physical balls and regularity · A13

Use [A10](../work/A10-01.md) through [A12](../work/A12-01.md).
At chart time $a$, subtract the mean of the full height difference
$H$ on $\Omega=B\cap B_3$. Convexity and exchange of endpoints
in the variance integral give
$$
 \|H-\bar H_\Omega\|_{L^2(\Omega)}^2
    \le 54\|\partial_z H\|_{L^2(\Omega)}^2.
$$
This pays the derivative of the auxiliary cutoff in [B6](../work/A13-01-balls.md)
from the original input ball. For $t,t_0\in[-R,R]$,
$h=|t-t_0|<\rho$, bounded overlap and at most two physical steps
give [S1](../work/A13-01-stability.md) and by translation [M1](../work/A13-01-moduli.md),
$$
 \begin{aligned}
 \|\Delta q(t)\|_{L^2(B_{\rho-h})}
   &\lesssim_{P,q_*}\|\Delta q(t_0)\|_{L^2(B_\rho)},\\
 \|(\partial q,\Theta,\mathbf\Gamma,k)(t)\|_{L^2(B_{\rho-h})}
   &\lesssim_{P,q_*}\|\partial_x q(t_0)\|_{L^2(B_\rho)} .
 \end{aligned}
$$
Here $P$ bounds the initial pointwise slopes. The second line
concerns one graph. The [global reconstruction](../work/A13-01-energy.md)
subtracts the initial slope before synthesis. Its time-independent
plane terms cancel exactly. In the differentiated fields the
factor $R^{-1}$ on components combines with $R^{3/2-(l-1)}$
to give the same power $R^{3/2-l}$ as for the slope in $X_l$.
The sharp derivative count is tested by [tilted waves](../work/A13-01-tests.md).

## Physical cutoff error · A14

For the full graph start the [frame recursion (B4)](../work/A14-01-background.md)
at a fixed $j_*$ where $\sum_{j>j_*}\|P_jq\|_{C_I L^\infty}$
is small compared to the timelike margin. Use the columns
$T(S_{j_*}q),\partial_1,\partial_2,\partial_3$. By A13 the
actual time slots are controlled in
$\|\partial q\|_{L^3_I L^6_x}$. Thus
$\|\partial S_j q(t)\|_\infty\lesssim2^{j/2}\|\partial q(t)\|_6$.
The full connection errors sum with power $1/2-11/18=-1/9$.
This gives an integrable coefficient for the [vertical estimate
(V1)](../work/A14-01-variation.md) on the bounded graph.

Write $q^{(i)}$ for the exact slope with data $S_iD$ on the
original physical interval. For each integer $m\ge1$,
[subdivision on the data segment](../work/A14-01-data.md) yields
$$
 \sum_{a=0}^m2^{-ai}
    \|\partial^a(q^{(i)}-q^{(i-1)})\|_{C_I L^2}
 \lesssim_{m,A,q_*}\|P_iq[D]\|_2,\qquad i>J_0(A,q_*) .
$$
The [unit chart proof](../work/A14-01-cells.md) needs only
scaled derivative bounds after localization. Raw samples can
lose $(R2^i)^{3/2}$ in the weak comparison norm. In (C4)
subtracting the mean height and fixing the plane avoids this
loss. For $l\ge7/4$, [the error in $X_l$](../work/A14-01-tail.md)
is comparable to the physical data tail, also [recoverable
from spatial entries of $\Theta$](../work/A14-01-recovery.md)
in $X_{l-1}$ by observations at $0,\delta 2^{-k}$ for $k\ge J$.

## Negative energy and low output · A15

At zero slope weight A14 (T2) has no decay for $k\le i$.
On the same physical graph let $A^{\alpha\beta}=Q^{-1/2}
\mathbf g^{\alpha\beta}$ and $\pi_z=-A^{0\beta}\partial_\beta z$.
For $\mathcal L^\phi z=-\partial_\alpha\mathcal R^\alpha$
and a homogeneous vertical terminal wave $w$, [N4](../work/A15-01-dual.md)
gives
$$
 \left[\int(z\pi_w-w(\pi_z-\mathcal R^0))\,dx\right]_{t_0}^{t}
    =\int_{t_0}^t\!\!\int\mathcal R^\alpha\partial_\alpha w\,dx\,ds .
$$
For a step on a data segment $\pi_z-\mathcal R^0$ is the exact
difference of $q_0/\sqrt Q$. The inverse velocity map and the
forward map give multipliers on $\dot H^{-1}$ by duality with
$\dot H^1\subset L^6$. The $O(h^{8/7})$ flux error disappears
after subdivision. Thus [A15 (1)](../work/A15-01.md) gains
$2^{-i}$ on an increment in $C_I\dot H^{-1}$ and $2^{k-i}$
on its $k$th output in $C_I L^2$, including the ball.

[Fractional energy (F1)](../work/A15-01-fractional.md) improves
the low-output factor to $2^{(1+e)(k-i)}$ for $0<e<1/44$
and gives $2^{-e(k-i)}$ at high output for a linear wave.
[Summation and subdivision](../work/A15-01-tail.md) and
[restart](../work/A15-01-pairs.md) give two-sided $X_a$ control
for arbitrary pairs from any slice, $-1-e<a<e$.
[The product calculation (G3)](../work/A15-01-fields.md)
requires $a\ge-3/4$ for the differentiated fields, sharp even
for finite cutoff tails.

## Sharp slope stability · A16

[C6](../work/A16-01-charts.md) applies interval energy from
one slice before summing the spatial cells. With divergence
and curl retained, [S1](../work/A16-01-slabs.md) costs
$2^{65j/87}$ in $L^3L^6$ for a projected physical one-form
of unit energy. For $w=Q^{-1/2}z$ the height in $L^3L^{10}$
has summable power $-23/435$. Applied also to
$\mathbf D dy$ contracted with the full frame on a free
scalar wave, the companion $L^2L^\infty$ estimate gives
[F2](../work/A16-01-free.md).

Write $D=(\mathbf g^{00})^{-1}\square_{\mathbf g}$ and
$V=(\mathbf g^{00})^{-1}\Theta_{\alpha\beta}\Theta^{\alpha\beta}$.
For the upward normal, $D\nu=-V\nu$. Pair $\nu$ with
$\nu_m=\nu(S_m q)$ using the signed ambient metric. At input
$j$ take $m=j+J_*$ and
$$
 h_m=\bar m(\nu,\nu_m)
       =1-\tfrac12\bar m(\nu-\nu_m,\nu-\nu_m),\qquad
 w=\sum_j h_{j+J_*}P_j y .
$$
[N3](../work/A16-01-normal.md) cancels the unsmoothed
potential. [P5](../work/A16-01-products.md) uses $A^{00}=1$
in $D=A^{ab}\partial_a\partial_b$ to remove the double time
commutator. With $r=3/4$ and $\epsilon=1/128$, the strict
absorption in [E5](../work/A16-01-energy.md) yields
$$
 \|Dy\|_{L^1_I H^r}+\|d(w-y)\|_{X_r(I)}
       \lesssim \|dz(t_0)\|_{H^{r-\epsilon}} .
$$
The free estimate gives $X_r$. On a terminal test at output
$k$, [T4–T5](../work/A16-01-pairs.md) use this error at cost
$2^{-\epsilon k}$ after Cauchy–Schwarz over inputs $j>k$.
This gives $X_{-7/4}$ with the time supremum inside the sum.
For the sharp range, including arbitrary bounded pairs, see
[A16 (1)–(4)](../work/A16-01.md).

## Differentiability on the physical graph

Let $T_a(K,\cdot)$ be the $X_a$ tail above $K$.
For vertical waves $Z_D[E]$ with $\|E\|_{\mathcal H^{7/4}}\le1$,
[A17 (H1)](../work/A17-01-tail.md) gives
$$
 T_r(K,dZ_D[E])\lesssim 2^{-2K/9}
    +\sum_{h=0}^K 2^{-(K-h)/4} T_{7/4}(h-C,d\phi[D]).
$$
This is uniformly small along strongly convergent backgrounds.
For the difference $z=Z_n[E]-Z_l[E]$, the flux on graph $n$
is $R^a=(A_n^{ab}-A_l^{ab})\partial_bZ_l[E]$ with
$A^{ab}=Q^{-1/2}\mathbf g^{ab}$. [C2–C6](../work/A17-01-comparison.md)
use $p=\pi_{z,n}-R^0$ on both faces. Even with zero initial
height and velocity the initial corrected momentum is $-R^0(0)$.
The moving endpoint adds $B^{-1}R^0$ to the velocity,
$B=Q^{-1/2}n^{-2}$ with $n$ the lapse.
[D1–D5](../work/A17-01-flow.md) give a continuous first
differential of the slope in $X_{3/4}$ and a continuous
second differential in $X_{-1}$.

## Sharp second differential · A18

On the same physical family take vertical waves $z,w$.
Write $U=\mathbf g^{-1}q$, $F=\partial q=\sqrt Q\,\Theta$.
The [plane correction (I2)](../work/A18-01-identity.md)
$U(zw)$ leaves a Hessian on variable graphs. The
[packet test (P1)](../work/A18-01-packet.md) rules out
uniform $L^1 H^{3/4}$ control of the raw mixed time flux.
Use the [recursion (V2)](../work/A18-01-fields.md) from
$V_{z,0}=0$,
$$
 V_{z,j}=V_{z,j-1}+U(S_j q)
                 \big(P_j z-(P_j q)(V_{z,j-1})\big),\qquad j\ge1.
$$
Extend $U$ smoothly off the exact slope range. With $V_z$
the limit and $E_{z,a}^c=\mathbf D_a V_z^c-U^c\partial_a z$,
$$
 \|E_z\|_{L^1 L^\infty}+\|\partial E_z\|_{L^2 H^{1/3}}
       \lesssim\|dz(0)\|_{H^{3/4}} .
$$
Freeze $V_z,V_w$ at one point in the translation identities.
For the mixed second variation $Y$, subtract
$$
 \mathcal B=V_z(w)+V_w(z)-F(V_z,V_w).
$$
The [remaining Hessians (I5)](../work/A18-01-identity.md)
carry the full derivative errors. [W3](../work/A18-01-waves.md)
gives $L^3 L^{21/4}$ on the gradients. The spatial product
rule in [E7](../work/A18-01-estimate.md) then bounds the
normalized source of $Y-\mathcal B$ in $L^1 H^{-1/4}$.
Both initial traces of $-\mathcal B$ enter the energy.
[A18 (1)](../work/A18-01.md) gives the continuous second
differential in $X_{-1/4}$. [A19](../work/A19.md) asks for
the third variation at $-5/4$.
