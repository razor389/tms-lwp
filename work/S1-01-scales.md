# S1-01 · Shorter frequency losses from the improved slope bound

21 December 2026 · [Question](S1.md) · [Continuation and stability](S1-01.md) · [Conventions](../notes/notation.md)

## Claim

Use exactly the small smooth hypotheses of [O1-01 (E1)](O1-01-energy.md)
on $J=[t_0,t_1]$, $|J|\le1$, translating time as needed. Put
$q=d\phi$, $e=\sup_J\|q(t)\|_{H^{7/4}_x}\le e_*$ and
$e_0=\|q(t_0)\|_{H^{7/4}_x}$. Use the inhomogeneous spatial blocks of
[F0-01](F0-01.md), with
$$
 B_\sigma(t)^2=\sum_{j\ge0}2^{2\sigma j}\|P_jq(t)\|_\infty^2,\qquad
 X_{\sigma,I}=\int_I B_\sigma^2\,dt .
$$
Assume $X_{1/2,J}<\infty$. Decreasing $e_*$ by a fixed factor if necessary,
we obtain
$$
 \boxed{\displaystyle
 X_{11/18,J}^{1/2}+
 \sum_{j\ge0}\|P_j\Theta\|_{L^3_J L^6_x}
 \lesssim e_0,\qquad
 \|\Theta\|_{L^2_J L^6_x}\lesssim |J|^{1/6} e_0 .} \tag{A1}
$$
Tensor norms are positive coordinate norms, uniformly equivalent to the
positive $T$-frame norms. Spatial norms use $dx$. The constants are
independent of higher derivatives, the number of intervals and any upper
frequency cutoff. A singleton is immediate.

We use (E1) **first**, at its original scales. Thus $e+\sqrt{X_{1/2,J}}
\lesssim e_0$. The following change uses only a value of $\sigma$ for
which the time integral is already controlled. We give the changes to
the optical and operator arguments explicitly.

## Scale choices and coarse graph derivatives

For $1/2\le\sigma\le2/3$, dyadic $\lambda=2^j\ge2$ and a closed
slab $I\subset J$ put
$$
 \begin{gathered}
 M=2^{j_*}\simeq\lambda^{1/(1+\sigma)},\quad
 H=M^{1-\sigma}\simeq\lambda^\alpha,\quad
 \alpha=\frac{1-\sigma}{1+\sigma},\quad
 \ell=|I|>0,\quad X=X_{\sigma,I},\quad
 \ell,X\le\delta\lambda^{-\alpha},\\
 a=S_{j_*}\phi,\quad h=\phi-a,\quad \mathbf g_a=m+da\otimes da,\quad
 \mathbf g=m+q\otimes q,\quad
 A=\min(HB_\sigma,eM^{3/4}),\quad D=H\sqrt{\ell X},\quad P=1+M\ell .
 \end{gathered} \tag{A2}
$$
Take a fixed dyadic rounding, for instance down. Here $H$ is a scale,
distinct from the matrix coefficients below. The bounds
$D\lesssim\delta$, $\lambda M^{-2\sigma}X\lesssim\delta$ and
$MP\lesssim\lambda$ follow from $\lambda\simeq M^{1+\sigma}$.
For $\lambda\ell\ge1$ the wave packet aperture $(\lambda\ell)^{-1/2}$
corresponds to radius $\sqrt{\ell/\lambda}\lesssim M^{-1}$.
Use the whole sphere at shorter lengths. No cap count enters the proof.

With $\partial=\partial_{t,x}$ the replacement for
[O1-01 (3), (D1)](O1-01-derivatives.md) is
$$
 \begin{aligned}
 \|dh\|_\infty+M\|h\|_\infty
     &\lesssim\min(M^{-\sigma} B_\sigma,eM^{-1/4}),\\
 \|\partial_x^k\partial^r a\|_\infty
     &\lesssim_k M^{k+r-2}A,\qquad r=2,3,\quad k\ge0 .
 \end{aligned} \tag{A3}
$$
The tail follows by summing the annuli above $M$ with one inverse
spatial derivative for $h$. Use the exact Fourier cutoff throughout.
On a dyadic input $m$ write $q_m$ for the corresponding block,
including the ball at $m=1$. We have
$$
 \|\partial_x q_m\|_\infty\lesssim
        \min(m^{1-\sigma} B_\sigma,e m^{3/4}),\qquad
 \|\partial_x q_m\|_2\lesssim e m^{-3/4}.
$$
Solve $q_t=H^i(q)\partial_i q$ by the graph equation as in F0-01 (3).
For any analytic matrix $C(q)$ used below,
$\|C(q)-C(0)\|_{H^{7/4}}\lesssim e$.
In $S_{j_*}(C(q)\partial_i q)$ the inputs $m\le16M$ cost
$O(H B_\sigma)$ by the integrable kernel. Above this range, the coefficient
below $m/8$ with cutoff $S_{\log_2 m-3}$ has zero contribution. The
remainder costs at most
$$
 C M^{3/2}\sum_{m>16M} e m^{-7/4}m^{1-\sigma} B_\sigma
 \lesssim e M^{3/4-\sigma} B_\sigma .
$$
Here the $L^2\to L^\infty$ bound is on the **output**. Independently,
$C(q)\partial_i q$ is $O(e)$ in $H^{3/4}$, giving $O(eM^{3/4})$
by summing Bernstein bounds. This proves the second derivative
estimate. Any extra spatial derivative costs $O(M)$.

The remaining time derivative uses the exact identity
$$
 q_{tt}=\partial_i(H^i H^l\partial_l q)
        +dH^i[q_t]\partial_i q-dH^i[\partial_i q]q_t .
$$
The first term costs $O(MA)$ after smoothing. In the other terms
substitute for $q_t$. The old global product bound
$M^{3/2}e B_\sigma$ would exceed the target power $M^{2-\sigma}$
for $\sigma>1/2$. Order the two spatially differentiated inputs
$n_1\le m$ and leave the remaining coefficients bounded. For
$m\le M$ use both inputs in $L^\infty$. For $m>M$ use the larger
one in $L^2$ before applying the output kernel. The two costs are
$$
 \begin{aligned}
 &C eB_\sigma\sum_{m\le M}m^{3/4}\sum_{n_1\le m} n_1^{1-\sigma}
       \lesssim e B_\sigma M^{7/4-\sigma},\\
 &C M^{3/2}e B_\sigma\sum_{m>M}m^{-3/4}\sum_{n_1\le m} n_1^{1-\sigma}
       \lesssim e B_\sigma M^{7/4-\sigma}.
 \end{aligned}
$$
These dyadic sums include a product with output at zero. The last sum
converges because $1/4-\sigma<0$. Independently $L^4\cdot L^4$
costs $Ce^2 M^{3/2}$ after smoothing. Together they give $O(MA)$,
also after factoring out $M^k$ for any further spatial derivatives.
The same $H^{3/4}$ and product bounds justify the convolution identities
and $C_t^3$ regularity as in (D1). This needs no integrability of
higher time derivatives at infinity. The $B_\sigma$ bounds are needed
only almost everywhere.

## Geometry, derivatives and the wave error

Choose one interior anchor for all directions with
$B_\sigma(t_*)^2\le2X/\ell$ and put
$K_0=e A(t_*)+H^2 X$, $E=A+K_0$. If $X=0$ the graph has zero
slope throughout $I$. In time norms,
$$
 \|A\|_2\le H\sqrt X,\quad \|A\|_1\le D,\quad
 \ell K_0\lesssim eD+D^2,\quad
 \sqrt\ell K_0\lesssim(e+D)H\sqrt X,\quad
 K_0\lesssim e^2M^{3/4}+\delta H . \tag{A4}
$$
In particular $E\lesssim M$ even for an arbitrarily short slab.
By (A3), $M^{-k}\partial_x^k(\Gamma_a,\mathbf R_a)$ costs
$O_k(eA,A^2)$ by the graph connection and Gauss. This calculation
uses the full coarse curvature, including
$\mathbf{Ric}_a(V,V)=(\operatorname{tr}_{\mathbf g_a}\Theta_a)\Theta_a(V,V)
-\mathbf g_a^{-1}(\Theta_a(V,\cdot),\Theta_a(V,\cdot))$.

Use the future root and $u(t_*)=x\cdot\omega$,
$V=L'_a=\mathbf g_a^{-1}du$, $b_a^{-1}=-T_a(u)$,
$S=\mathbf D_a^2u$, $c=V(a)$ and $v=u+ch$ as in
[O1-01 (5)–(9)](O1-01.md). The Hamiltonian momentum change is
$O(eD)$. The initial Hessian costs $CeA(t_*)$ because
$S_{ij}=-c a_{ij}$ and $S(V,\cdot)=0$. Along either direction in
graph time the Riccati inequality gives
$$
 |S|\le C K_0+C\int_I (|S|^2+eA|S|)\,dt
$$
with the integral restricted to the segment of continuation.
The bootstrap $2CK_0$ improves to $3CK_0/2$ by (A4).
The spatial ray Jacobian differs from the identity by at most
$\exp(C(eD+\ell K_0))-1<1/2$. The same continuation and contraction
argument as in O1-01 (6) gives a global spatial inverse and
$b_a^{-1}\simeq1$. Here $V$ is affine and $L_a=b_aV=T_a+N_a$.

For $p$ in a fixed unit annulus extend $u,c$ homogeneously to $U,C$.
Use the scaled derivatives $\mathcal D^{k,j'}$ from (D2) with
$M^{-1}\partial_x,P^{-1}\partial_p$. The derivative induction there
uses precisely
$$
 F=K_0+eA\lesssim M,\quad \int_I(F+M/P)\lesssim1,\quad
 \int_I A^2\le K_0,\qquad \int_I F\lesssim eD+D^2.
$$
Indeed a spatial derivative of the velocity at scaled order costs
$F/M$, a derivative involving momentum costs $P^{-1}$, and the
transport commutator restores one $M$. Thus the coefficients for
the differentiated $dU$ are $O(F+M/P)$ and the differentiated Hessian
source is $O((F+M/P)K_0+A^2)$. The initial scaled estimates follow
from (A3). Equations (D2)–(D4) therefore give, for every fixed order,
$$
 \begin{aligned}
 |\mathcal D^{k,j'}\mathbf D_a^2 U|&\lesssim K_0,\quad
 |\mathcal D^{k,j'}(dU,\mathbf g_a^{-1}dU)|\lesssim P^{-1}
                    &&(j'\ge1\text{ for the second bound}),\\
 |\mathcal D^{k,j'} C|&\lesssim eP^{-\mathbf 1_{j'\ge1}},\quad
 |\mathcal D^{k,j'}dC|\lesssim E,\quad
 |\mathcal D^{k,j'}\partial^2 C|\lesssim M E .
 \end{aligned} \tag{A5}
$$
The Hessian bound includes $j'=0$. For $j'=0$ the first derivatives
$dU,\mathbf g_a^{-1}dU$ are bounded, with cost $F/M$ for $k>0$.
In particular $\partial_x\partial_p U=I_3+O(eD+D^2)$ by the inverse
ray map. We also need the **unscaled** estimate $|d\partial_p C|\lesssim M$.
Spatial components use (A5) for $\mathbf g_a^{-1}dU$. For the time component
write $V_p=\mathbf g_a^{-1}dU$, $W_p=V_p/V_p^0=(1,w_p)$.
Differentiate
$\partial_t V_p=-w_p\cdot\partial_x V_p-\Gamma_a(W_p,V_p)$
once in $p$. The spatial derivative after that differentiation costs
$O(M)$ and the other terms cost $O(F)$ by (D2). Now differentiate
$C=V_p(a)$. This also gives
$|\partial_p d(hC)|\lesssim e M^{-1/4}$ by (A3), so the corrected
mixed derivative stays close to the identity.

The exact signed principal and transport defects are
$$
 \begin{aligned}
 p_{\mathbf g}(dv)&=-Q^{-1}(Vh)^2+
 2h\,\mathbf g^{-1}(du+c\,dh,dc)+h^2p_{\mathbf g}(dc),\\
 \square_{\mathbf g}v&=\mathbf g^{\alpha\beta}
 (S_{\alpha\beta}+2\partial_\alpha c\,\partial_\beta h)+h\square_{\mathbf g}c .
 \end{aligned} \tag{A6}
$$
These use the ambient normal projection and cancellation of
$c\,\mathbf g^{\alpha\beta}a_{\alpha\beta}$ on the full minimal graph.
The coarse graph need not be minimal. We have $-T(v),|\nabla v|_g\simeq1$
from $du=(-1,\omega)+O(e^2+eD)$ and (A3)–(A5).
Using $\|E\|_2\lesssim H\sqrt X$,
$\|dh\|_{L^2_I L^\infty}+M\|h\|_{L^2_I L^\infty}
\lesssim M^{-\sigma}\sqrt X$ and $M\|h\|_\infty\lesssim e$ gives
$$
 \begin{aligned}
 \lambda\|n\,p_{\mathbf g}(dv)\|_{L^1_I L^\infty_{x,\omega}}
  &\lesssim\lambda M^{-2\sigma} X,\\
 \|\square_{\mathbf g}v\|_{L^1_I L^\infty_{x,\omega}}
  &\lesssim eD+D^2+M^{1-2\sigma}X .
 \end{aligned} \tag{A7}
$$
In particular $h\partial^2 c$ costs $M^{-\sigma}H X$.
For $l$ angular derivatives the additional factor is at most $C_l P^l$.
For an affine plane $h=0$ and both errors vanish. For the parallel
profile $\phi=f(t-x^1)$, $\omega=e_1$, one has $u=x^1-(t-t_*)$,
$V=\partial_t+\partial_1$, $S=c=0$. These local tests do not require
a global Sobolev bound.

## Full operator, initialization and angular displacement

Use $\Phi_\pm(t,x,\xi)=\pm|\xi|v(t,x,\pm\xi/|\xi|)$ and
$T_\pm$ with smooth input cutoff $\chi(\xi/\lambda)$ as in
[O1-01 (P1)–(P6)](O1-01-operator.md). The following checks keep
the full spatial output, including zero.

* In actual frequency variables each homogeneous factor has a leading
  $\lambda$. For $j'\ge1$ the differentiated bounds in (P2) cost
  $M^k(P/\lambda)^{j'-1}\lesssim M^{k+1-j'}$ by (A5).
  The scaled amplitude seminorms (P3) use $M^{-1}\partial_x,M\partial_\xi$,
  so each new frequency derivative costs at most a constant.
  The mixed derivative is close to the identity and the first frequency
  derivative of the homogeneous correction coefficient is $O(e)$.
* The fixed-time tail (P4) uses only the original spatial $H^{7/4}$
  slope and $M$. On cubes of side $M^{-1}$ the input pair argument
  starts at separation $M$. For separation $d_1\ge M$ set
  $\kappa=d_1(M/d_1)^{1/20}$. The smooth Schur and rough
  Hilbert–Schmidt factors in (P5) are respectively
  $(d_1/M)^{3-N_1/20}$ with $N_1>60$ and
  $e M^{-1/4}(d_1/M)^{-9/80}$. Both sum uniformly up to
  $d_1=O(\lambda)$, with boundedly many partners per cube at each
  scale. Spatial cube pairs still have the summable bound
  $C(1+M|x_i-x_j|)^{-5}$ of (P6). Its integrations by parts use
  (P2)–(P3) and treat $Mh$ as a bounded parameter.
* In (A6) put $h,dh,Q^{-1},\mathbf g^{-1}$ outside the integrals.
  The remaining factors after homogeneity satisfy (P3) with
  seminorms bounded by (A5). The principal and transport costs at
  each time are bounded by
  $C\lambda(\|dh\|_\infty^2+\|h\|_\infty E+\|h\|_\infty^2 E^2)$
  and $C(K_0+\|dh\|_\infty E+M\|h\|_\infty E)$. The input cutoff
  has no spacetime derivative. Thus for either sign and input $f_0$
  $$
   \begin{aligned}
   \|(T_\pm,\lambda^{-1}\partial T_\pm)f_0\|_{L^\infty_I L^2_x}
      &\lesssim\|f_0\|_2,\\
   \lambda^{-1}\|\square_{\mathbf g}T_\pm f_0\|_{L^1_I L^2_x}
      &\lesssim(eD+D^2+M^{1-2\sigma}X+\lambda M^{-2\sigma}X)\|f_0\|_2 .
   \end{aligned} \tag{A8}
  $$
  Reflection changes the sign of the imaginary transport contribution.
  No positive part was differentiated.
* For [initialization (I1)–(I5)](O1-01-initialization.md) use
  $\rho_0=C e M^{-1/4}$. The two-point estimate uses the same
  separated cube bounds. In (I3) the perturbation of the identity
  frequency Jacobian has size $O(eD+D^2+\rho_0+e|J_{\rm chord}|)$,
  where $J_{\rm chord}$ denotes the spatial average of $\partial_x h$
  along the chord. All scaled derivatives with independent parameters
  are bounded by (P2), $M/\lambda\lesssim1$ and the factor $M^{-1}$
  on the spatial derivative of the correction coefficient. Thus the
  constant term is small by the same finite-order interpolation, and
  degrees one through seven cost $O(\rho_0^k)$ at degree $k$ by the
  Fourier representation of the chord. The eighth degree remainder
  has Schur cost
  $$
    C\rho_0^8(\lambda/M)^3\lesssim e^8 M^{3\sigma-2}\lesssim e^8 .
  $$
  The powers are $-2/7,-1/6$ at $4/7,11/18$. The normalized derivative
  rows incur $O(\rho_0)$ from $h\,dC,C\,dh$ and $o(1)$ from the
  coarse momentum change, by the bounds used for (I4). Choose $\chi=1$
  on the prescribed fixed annular data band. For
  $\psi_f=\lambda^{-1}\sum_\pm T_\pm f_\pm$ the opposite temporal
  signs again cancel in the off-diagonal entries of the Gram matrix
  of $(\lambda\psi_f,i\partial_t\psi_f)$. The flat diagonal symbols
  $2\chi^2,2|\xi/\lambda|^2\chi^2$ are bounded below there. This gives
  the same exact projected right inverse with $o(1)$ leakage in the
  full energy at any $s\in I$, including endpoints, as $e+\delta\to0$
  at fixed band. The proof uses a separate comparison of the spatial
  derivative row.

For [dispersion (S3)–(S6)](O1-01-dispersion.md) set
$\tau=t-s>0$, $R=|x-y|$ and $\Delta v=v(t,x,\omega)-v(s,y,\omega)$.
The geometric mean in the old (S5) gives $O(eM^{-3/4}\sqrt\tau)$,
which can exceed $e\sqrt{\tau/\lambda}$ by $M^{\sigma/2-1/4}$.
Instead (A3) and the unscaled first angular bound following (A5) yield
$$
 \|d(hc)(t)\|_{L^\infty_x C^1_\omega}
   \lesssim\min(M^{-\sigma}B_\sigma(t),e M^{-1/4}).
$$
For $R\le2\tau$ integrate along the straight segment from $(s,y)$
to $(t,x)$ parametrized by graph time. Its spatial speed is at most two.
For arbitrary $R$ also use the second bound pointwise. This gives
$$
 \begin{aligned}
 \|\Delta(hc)\|_{C^1_\omega}
   &\lesssim M^{-\sigma}\sqrt{\tau X}
        \lesssim \sqrt\delta\,\sqrt{\tau/\lambda} && (R\le2\tau),\\
 \|\Delta(hc)\|_{C^1_\omega}
   &\lesssim e M^{-1/4}(\tau+R) &&(\text{all }R).
 \end{aligned} \tag{A9}
$$
In (S4) the backwards ray endpoint is still $x-\tau\omega$
up to $O_{C^1_\omega}((e^2+eD+D^2)\tau)$ by the inverse Jacobian
and the differentiated velocity bound of (D3). With fixed small
$c_1>0$ and $b_0/\tau$ small, the interior $R\le(1-c_1)\tau$
has no sublevel $|\Delta v|\le b_0$, and for $R\ge(1+c_1)\tau$
the second line of (A9) is a small perturbation of the exterior
meridian estimate with derivative $\le-cR\sin\theta$ on the sublevel.
In the remaining belt use the minimizing direction in (S4).
When $b_0\ge\lambda^{-1}$ the cap $\theta\le\sqrt{b_0/\tau}$ costs
$O(b_0/\tau)$. Outside it the new angular error is at most
$C\sqrt\delta\,\tau\theta$. Thus the value estimate still bounds
the radial offset by $C\tau\theta$ on the sublevel, and the meridian
derivative is $\le-c\tau\theta$. Changing to $1-\cos\theta$ gives
the same $O(b_0/\tau)$ area. For $\lambda\tau<1$ use the sphere area.

The same-sign kernel after radial integration is consequently bounded
by $C\lambda^3/(1+\lambda\tau)$, also for normalized derivatives.
Reverse time by adjoint symmetry and estimate the two signs separately.
Young's inequality, or the finite exponent argument of (S2), gives
$\lambda\sqrt{\log(2+\lambda |I'|)}$ at $(2,\infty)$ and
$C_p\lambda^{2/p}$ at $2<p<\infty$, $1/p+1/\varrho=1/2$
on any subinterval $I'\subset I$.

## Returning to the graph outputs

In the [one-form proof (W1)–(W13)](O1-01-oneform.md) only the comparison
wave (W3) uses the optical scale. It now follows from (A8), the projected
inverse and (A9). Keep the frame controlled by $B=B_{1/2}$ and the
density $\sqrt Q$ in (W6) throughout. All transfers there are at
$r=\lambda^{-1}$ with $X_{1/2,I}\le X$. In particular (W11) controls
the complement of the band down to zero with cost
$C(e^2+a_0+A_0^{-2})$ for band $[a_0\lambda,A_0\lambda]$.
The small comparison remainder in (W12) is estimated in full energy
before reusing the fixed output projection. With forcing fraction
$\kappa_0$ the at most $1+\kappa_0^{-1}$ pieces and their halves
leave the same absorption coefficient at most
$$
 C\kappa_0^{-1/2}
 (\kappa_0+a_0+A_0^{-2}+e^2+\delta+o_{a_0,A_0}(1)).
$$
Fix the smooth spatial annular output $Q_\lambda$ first, or a bounded
family of profiles supported in a common compact annulus. Choose
$\kappa_0$ small, then $a_0,A_0^{-2}\le\kappa_0$, then $e_*,\delta$
small. Thus for any closed subinterval $I'\subset I$ and locally $C^1$ one-form
$G$ of finite energy
$E_{I'}(G)=\sup_{I'}\|G\|_2+\|(\operatorname{div}_{\mathbf g},d)G\|_{L^1_{I'} L^2}$,
$$
 \begin{aligned}
 \|Q_\lambda G\|_{L^2_{I'} L^\infty}
     &\lesssim\lambda\sqrt{\log(2+\lambda|I'|)}E_{I'}(G),\\
 \|Q_\lambda G\|_{L^3_{I'} L^6}
     &\lesssim\lambda^{2/3} E_{I'}(G).
 \end{aligned} \tag{A10}
$$
This comparison at each interval needs no iteration of approximate
propagators across boundaries.

Take $U_0$ to be $\Theta$ or $\partial_i q$ for any spatial $i$.
We claim the following estimates on each slab with (A2).
$$
 \begin{aligned}
 \|P_j U_0\|_{L^2_I L^\infty}&\lesssim
       e\lambda^{1/4}\sqrt{\log(2+\lambda\ell)},\\
 \|P_j U_0\|_{L^3_I L^6}&\lesssim e\lambda^{-1/12}.
 \end{aligned} \tag{A11}
$$
For $\ell<C_*r$ use the $H^{3/4}$ slice bound and Bernstein, costing
$Ce\lambda^{3/4}\ell^{1/2}$ and $Ce\lambda^{1/4}\ell^{1/3}$.
Otherwise use [the transfer (E3)](O1-01-energy.md) on both halves
with $f_{ab}=\Theta(Z_a,Z_b)$ in the orthonormal frame and
$P_j f=Q_\lambda P_r^\psi f$ for the compact mean-zero profile there.
This step uses [F2-01 (6)](F2-01.md), [the bounds (F3), (F10)](F2-01-frame.md)
and [the errors (T5), (T7)](F2-01-transfer.md) with small $X_{1/2,I}$.
Write $s_0=3/4$. In each half $I'$ the fixed-profile one-forms
$G_{\nu,b}=(\mathcal T_j[K_\nu]f_{ab})\zeta^a$ in the parameter
series have
$$
 E_{I'}(G_{\nu,b})\lesssim (1+|\nu|)^{-20}e r^{s_0},\qquad
 \|R_{\rm tr}\|_{L^2_{I'} L^2}\lesssim e r^{5/4}
$$
for the total transfer remainder $R_{\rm tr}$ before $Q_\lambda$.
The outside coefficients $A_\nu$ are bounded with
$[A_\nu]_{C^{1/2}_x}\lesssim(1+|\nu|)B$.
Commute them through $Q_\lambda$ and apply (A10) to the main terms.
The $L^2$ kernel half moment gives
$$
 \|[Q_\lambda,A_\nu]G_{\nu,b}\|_\infty
 \lesssim (1+|\nu|)\lambda B\|G_{\nu,b}\|_2 .
$$
The series in 16 parameters sums absolutely with this factor.
The projected transfer remainder costs $Ce\lambda^{3/2}r^{5/4}$ in
$L^2_{I'}L^\infty$. In $L^\infty_{I'}L^2$ it costs $Ce r^{s_0}$
by the transfer identity itself, since the zero mass gives
$\|P_r^\psi f\|_2\lesssim r^{s_0}\|f\|_{H^{s_0}}$ and the series
has that same bound. The summed commutators have this bound as well
by boundedness of the multipliers and coefficients.

Finally $U_0=A f$ with $A_{\alpha\beta}^{ab}=\zeta^a_\alpha\zeta^b_\beta$
for $\Theta$, or its $i$ row times $\sqrt Q$ for $\partial_i q$.
By (F3), $[A]_{C^{1/2}_x}\lesssim B$ and
$\|\partial_x A\|_4+\|f\|_4\lesssim e$. The kernel half moment
in $L^{4/3}$ and first moment in $L^1$ yield
$$
 \|[P_j,A]f\|_\infty\lesssim e\lambda^{1/4} B,\qquad
 \|[P_j,A]f\|_2\lesssim\lambda^{-1}\|\partial_x A\|_4\|f\|_4 .
$$
The latter follows by integrating the derivative along each spatial
translation, using Hölder before the kernel integral. All commutator
bounds include unrestricted spatial outputs. The errors just listed
cost $Ce\lambda^{1/4}$ in $L^2_I L^\infty$ and $Ce\lambda^{-3/4}$
in $L^\infty_I L^2$. Interpolating these errors with weights $2/3,1/3$
gives $Ce\lambda^{-1/12}$ in $L^3_I L^6$. The main terms use the
second line of (A10) directly, giving $Ce\lambda^{2/3-3/4}$.
This proves (A11) without a logarithm in its second line.

## Iteration and summation

For each $\lambda$ split $J$ at successive multiples of
$\delta\lambda^{-\alpha}$ in the additive measure $dt+B_\sigma^2dt$.
This gives at most $1+\delta^{-1}\lambda^\alpha(|J|+X_{\sigma,J})$
pieces, each meeting both requirements in (A2). A single burst of mass $m_0$
over width $r_0$ could make an endpoint anchor cost
$e\ell H\sqrt{m_0/r_0}$ if only its mass were used. Averaging as in
(A4) bounds the actual initial contribution by $CeD$.
Many separated bursts cost their total mass in this division.
Assume $X_{\sigma,J}^{1/2}\lesssim e_0$. Sum squares for the first
line of (A11) and cubes for the second over these disjoint time pieces.
Invert one *spatial* derivative on the annulus for $q$ to obtain
$$
 \|P_j q\|_{L^2_J L^\infty}\lesssim
 e_0\lambda^{-3/4+\alpha/2}\sqrt{\log(2+\lambda)},\qquad
 \|P_j\Theta\|_{L^3_J L^6}\lesssim e_0\lambda^{-1/12+\alpha/3}. \tag{A12}
$$
The unit blocks cost $Ce_0$ by Bernstein. By Tonelli, summing the
squares of the first estimate weighted by $\lambda^{2\sigma'}$ gives
$X_{\sigma',J}^{1/2}\lesssim_{\sigma,\sigma'}e_0$ whenever
$\sigma'<3/4-\alpha/2$. The successive exponents are

| Known $\sigma$ | $\log_\lambda M$ before rounding | $\alpha$ | Strict ceiling for $\sigma'$ | Power for $\Theta$ in $L^3_J L^6$ |
|---|---|---|---|---|
| $1/2$ | $2/3$ | $1/3$ | $7/12$ | $1/36$ |
| $4/7$ | $7/11$ | $3/11$ | $27/44$ | $1/132$ |
| $11/18$ | $18/29$ | $7/29$ | $73/116$ | $-1/348$ |

The first transition already follows from (E4). At the second,
$27/44-11/18=1/396>0$, enough for the logarithm. Use the last row
on the same graph. Absolute dyadic summation in $L^3_J L^6$ is now
valid, since $\sum_{j\ge1}2^{-j/348}<\infty$. The limit represents
$\Theta$ by spatial distributional convergence. Time Hölder proves
(A1). Even interpolation of the first line of (A11) for $\Theta$
with its slice bound would only add $\log^{1/3}(2+\lambda)$ here.
The [continuation proof](S1-01.md) uses (A1) only after these two
strict improvements.
