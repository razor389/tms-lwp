# D41 · Derivatives of the masses at a time face

24 December 2026 · [Original question](D41.md) · [Section 25](../review/D41.pdf#page=132) · [TeX](../tex/masses.tex) · [Next question](D42.md)

## Result on the given smooth graph

[Proposition 25.1](../review/D41.pdf#page=132) proves
[(24.33)](../review/D41.pdf#page=131). The loss of
$\eta^{-1}$ is necessary for the time derivative with
the cutoff quantity on the right. The full $B(t)^2$
controls each derivative uniformly in $\eta$ at each
radius. The distinction persists on every allowed plane.

Use [§21](../review/D41.pdf#page=84) in normalized harmonic
graph coordinates. The plane satisfies $|p|\le A_1$,
$Q_p\ge q_1>0$. Assume $0<|J|\le1$,
$E=\sup_J\|q\|_{H^{4/3}}\le e_*$ and $\mathcal I(J)\le1$.
Take $r=r_j=2^{-j}$, $j\ge1$, $0<\eta<1/16$, $d=\eta r$,
$8d\le|J|$ and $E(|\ell_0|+E)\le c\eta$ as in
[§24.4](../review/D41.pdf#page=121). Use $P=(t,x)$,
$R=(s,y)$, $\iota=1$ on the earlier closed half and
$\iota=-1$ on the later half. Use both at their midpoint.
All derivatives at the faces are one-sided. For
$f=\psi_0,\psi=-\Delta_x\psi_0$, set
$$
 K_f=\eta^{-1} k(\iota\vartheta^0/\eta)f(\vartheta_{\rm sp}),
 \qquad m_f=\int r^{-3}K_f\,dV_{\mathbf g}(R),
 \qquad \alpha=m_\psi/m_{\psi_0}.
$$
The profiles are fixed as in [(24.14)](../review/D41.pdf#page=123).
Let $M_{c,j}$ be the sum of the three absolute $e_c$ derivatives.
With $\mu_l=2^l$, $q_l=P_lq$ and $C_0\ge2$, put
$$
\begin{aligned}
 \Lambda_k(\sigma)&=\sum_{l\ge0}\min(\mu_l,\mu_k)\|q_l(\sigma)\|_\infty,
 &B(\sigma)^2&=\sum_{l\ge0}\mu_l\|q_l(\sigma)\|_\infty^2,\\
 \underline\Lambda_k&=\min_{\sigma\in J,\ |\sigma-t|\le C_0r_k}\Lambda_k(\sigma),
 &j_+&=j+\lfloor\log_2(1/\eta)\rfloor-1 .
\end{aligned}
$$
For $i=1,2$,
$$
\begin{aligned}
 M_{i,j}&\lesssim r\underline\Lambda_j^2,\\
 M_{0,j}&\lesssim\min\{\eta^{-1}r\underline\Lambda_j^2,\mathcal U_j\},
 &\mathcal U_j&=\sum_{k=j}^{j_+}r_k\underline\Lambda_k^2
 \lesssim\min_{\sigma\in J,\ |\sigma-t|\le3d} B(\sigma)^2 .
\end{aligned}
$$
The constants are uniform in the centers, both signs, radii,
thickness, interval and higher norms. The same estimates hold
in coordinate directions since the coefficient of $e_0$ in
$\partial_i$ is $O(\eta)$ by the time row in (24.11).

## Derivative at fixed endpoint

In [(25.4)](../review/D41.pdf#page=133) only the center
varies. Set $v=s_j(P)$, $Y=e_c(P)$, $\zeta=q(R)-v$.
By (13.22), $e_c^P(r\vartheta)$ is the constant column
$-\pi_P\bar e_c(P)$ plus $-r\mathsf A_j(Y)\vartheta$
and $C_c\epsilon_F$. For density one the constant
integrates to zero and the matrix has trace zero. By
(24.12), integration by parts in the last term gives
$$
 -a_v^2\int K_f\,\frac{H_v(\zeta,\partial_Y s_j)}
                          {1+\zeta(U_v)}\,d\vartheta .
$$
This is a signed Lorentzian contraction. Use (13.2)
and (24.13) to bound it by $C r\underline\Lambda_j^2$.

Against $\mathfrak J-1$, (24.13) supplies the thickness
lost in the size of $K_f$. The time derivative of $K_f$
can cost a second $\eta^{-1}$. The difference of the
moving column from $-\mathbf u_c$ is $O(E^2 r^{2/3})$
by the proof of (24.6). Hence only the constant time
column still needs an estimate. We used
$dV_{\mathbf g}(R)=\varrho_q\,ds\,dy=n\,ds\,d\mu_g$ once.

At fixed $P$ let $D(w)=\widehat e^{-1}(\mathbf u_0+U_v(w-v)_0)$,
$\mathcal V(w)=\varrho_v(1+(w-v)(U_v))$ and
$G(w)=(\varrho_w-\mathcal V(w))/D^0(w)$. Indeed
$r\partial_s\vartheta=D(q)$ and
$d\vartheta=r^{-3}\mathcal V(q)\,ds\,dy$. With $K=\eta K_f$,
[(25.8)](../review/D41.pdf#page=134) gives
$$
 e_0m_f=-\frac1{dr^2}\int(\partial_s K)G(q)\,ds\,dy
              +O(r\underline\Lambda_j^2).
$$
Here $G(v)=G'(v)=0$. By (24.11) the profile satisfies
$|K|+r|\partial_y K|+d|\partial_s K|\lesssim1$.
The support in $R$ stays interior at both faces.

## Which frequencies enter

Write $b=r_{j_+}\in[2d,4d)$ and $\lambda_*=\underline\Lambda_{j_+}$.
For $k=j,\ldots,j_+$ every window used for the minimum contains
the entire time support. Estimate (13.2) from the minimizing
time controls the true time derivatives of the spatial
cutoffs. In particular the term at low output in (11.3)
is retained. On the ball $|s_k-v|\lesssim r\underline\Lambda_k$.

For $w=s_{j_+}$ integrate $\partial_s K$ against $G(w)$
by parts in time. A single estimate pairing the bottom
variation with the top derivative would contain
$r\underline\Lambda_j\underline\Lambda_{j_+}$. Even the
sequence with equal $\sqrt{\mu_l}\|q_l\|_\infty$ at
$j,j_+$ and zero elsewhere would cost order
$\sqrt{r/b}$ times the square sum by this majorant
at one time. In [(25.13)](../review/D41.pdf#page=136)
telescope the differentiated function. The increment at
$k>j$ costs $C r_k\underline\Lambda_k^2$ after spatial
integration with $r^{-2}$. For the term
$G'(s_{k-1})\partial_s q_k$ invert the spatial divergence
on that annulus. Its primitive costs $C r_k\underline\Lambda_k$
and the derivative of $K G'(s_{k-1})$ costs $C\underline\Lambda_k$.
The bottom cutoff needs no inverse.

For $h_q=q-w$ use (13.5) on $b$-balls, then cover the
$r$-ball and sum squares. In the uniform local root mean
square on $r$-balls this costs $C b\lambda_*$. A spatial
primitive of $h_q$ costs $C b^2\lambda_*$ by summing the
inverse kernels above $b^{-1}$. The quadratic remainder of
$G$ therefore costs $C d^{-1} b^2\lambda_*^2$. In
[(25.15)](../review/D41.pdf#page=138) only the term
linear in $h_q$ uses $D(w)$ in place of $D(q)$ in
$d\partial_s K$. Keep the true argument $\vartheta$.
The error is quadratic. Spatial integration by parts
against that primitive gives the same bound for the
linear term. It is controlled by the last summand of
$\mathcal U_j$. No equation for a truncated graph is used.

Transfer both estimates by the quotient rule and
$m_{\psi_0}\ge1/2$. By (11.3) the sequence
$\sqrt{r_k}\Lambda_k(\sigma)$ is a convolution with
$2^{-|k-l|/2}$. Use any common $\sigma$ before summing.
At $\sigma=t$ each $k$ is charged at most
$\lfloor\log_2(1/\eta)\rfloor$ times. Thus
[(25.16)](../review/D41.pdf#page=139) costs $C B(t)^2$
for the sum of the spatial suprema of $M_{i,j}$ and
$C(1+\log(1/\eta)) B(t)^2$ for $M_{0,j}$.

## Fixed slice estimate

For $|\sigma-t|\le3d$, $\sigma\in J$, and every $s$ on the
support, [(25.18)](../review/D41.pdf#page=140) gives
$$
 \|q(s)-q(\sigma)\|_{L^2(B_r(x))}
       \lesssim d\|\partial_x q(\sigma)\|_{L^2(B_{Cr}(x))}.
$$
Apply (13.4) on each $d$-ball against the mean on its
enlargement by $6Cd$, then use Poincaré and sum squares
by bounded overlap. Subtract $G(q(\sigma,y))$ under
$\partial_s K$ since its time integral vanishes for
each $y$. The second factor in the difference of $G$
costs $C r^2\Lambda_j(\sigma)$ in spatial $L^2$ by
the proof of (24.13). Hence
$$
 M_{0,j}\lesssim r\Lambda_j(\sigma)^2+
      \Lambda_j(\sigma)\|\partial_x q(\sigma)\|_{L^2(B_{Cr}(x))}.
$$
At $\sigma=t$, Bernstein at $l\le j$ and the global
$L^2$ bound above $j$ give the summable kernels in
[(25.20)](../review/D41.pdf#page=141). For every $0<\gamma<1$,
$$
 \sum_{j\ge1,\ 8\eta r_j\le|J|}r_j^{1-2\gamma}
       \sup_x M_{c,j}(t,x)
       \lesssim_\gamma\|q(t)\|_{H^{1+\gamma}}^2 .
$$
The weight is $r_j^{1/3}$ at $H^{4/3}$. Using the
unweighted version requires $H^{3/2}$ here. This
argument concerns one slice and does not propagate
a sum of time suprema.

## Three tests on exact graphs

Use [§21.4](../review/D41.pdf#page=88) for real compatible
$L^2$ initial slopes of compact Fourier support. With the
frequency parameters fixed, take the amplitude $a$ small.
The series gives $q=a q^{\rm lin}+O(a^2)$ in $C^1_sH^4_y$
by rescaling its homogeneous terms. When the linear
support is in $|\xi|>2/r$, the cutoffs through $j$ vanish
at linear order, also after differentiation. At fixed
$\vartheta$ the inverse is $R=P+r\vartheta+O(a)$ in $C^1_P$.
By (24.12) the leading term of the mass derivative is
[(25.21)](../review/D41.pdf#page=142), the profile integral
of $a^2\partial_c Q_{\rm lin}/Q_p$ at the flat inverse,
where $Q_{\rm lin}=m^{-1}(q^{\rm lin},q^{\rm lin})/2$.
The quotient has the leading term of the $\psi$ mass.
A single flat traveling wave has zero signed quadratic
density. Such a wave alone would miss the effect.

- [One carrier](../review/D41.pdf#page=143) uses zero
  height data and $a g(x/r)\cos(Mx^1/r)$ as velocity.
  Take $\lambda=M/r$, $\eta=c_0/M$, $J=[-4d,4d]$.
  At $(0,0)$ the two squares add in the time derivative.
  After division by $a^2\lambda$ the linear limit is
  $\iota(2Q_p)^{-1}\int k(b)\sin(2c_0 b)\,db\int f g^2+O(M^{-1})$.
  Both integrals are positive for the prescribed $g$.
  Fix $c_0$ small, then $M$ large and $a$ small. Each
  absolute derivative has size $a^2\lambda\simeq B(0)^2$,
  while $r\Lambda_j(0)^2\simeq a^2/r$.
- [Spatial derivatives](../review/D41.pdf#page=144) use
  the annular data of (24.21) with free amplitude at
  $(0,rz_0)$. The two profile integrals against $g(z+z_0)^2$
  have negative definite Hessians at zero by Fourier
  positivity. Choose one small $z_0$ for which all four
  partial derivatives are nonzero. For small fixed $\eta$
  each spatial cost is of order $a^2/r$. Fixing the
  dimensionless parameters in either test, varying $r$
  and taking $a$ small after $r$ forces any nonnegative
  weight in (25.19) to be $O(r^{1-2\gamma})$ by scaling.
- [Proposition 25.3](../review/D41.pdf#page=145) uses one
  carrier with envelope $A=\sum_{j\in\mathcal D} b(x/r_j)$,
  $b(z)=z^1g(\epsilon z)$, at separated radii. This gives
  $\int\psi b^2<0<\int\psi_0 b^2$. For
  $V=A\cos(\lambda x^1)$ prescribe $aV/\lambda,aV$.
  The identity at zero is
  $$
   \partial_s Q_{\rm lin}=\lambda A^2+\lambda^{-1}\cos^2(\lambda x^1)
                         (|\partial_x A|^2-A\Delta_x A).
  $$
  The discrepancy in the normalized quadratic moment
  is $O(2^{-L_0}+2^{-2C_1}+c_0)$, independent of the number
  of radii. Fix the separation $L_0$ and the gap $C_1$
  large, $c_0$ small, then $M=2^N$ large. Choose $a$
  after this finite family. For both signs at the same
  midpoint and spatial point, the sum of the minima
  of the three absolute time derivatives dominates
  $\log(1/\eta) B(0)^2$ up to a fixed constant.

These are lower bounds for the specified estimates.
They require no uniform expansion at fixed amplitude as
the frequency tends to infinity. They imply no sharp
threshold for local well-posedness.

## Review and boundary of the conclusion

Three independent AI derivations examined the projection,
frequency estimates and exact tests. Three fresh AI referees
checked the moving projection and frequency argument,
the fixed slice comparison and Sobolev weights, and the
exact-graph examples. They supported the implications under
the named hypotheses. The final draft specifies $L^2$ slopes,
explains the amplitude rescaling, and records the weight test
for the time derivative as well. No new external estimate
was imported. Human review is pending.

The [finite checks](../tools/check.py) cover the time windows,
multiplicity, Sobolev powers and both carrier identities.
The [147-page PDF](../review/D41.pdf) was printed from the
[offline reader](../review/D41.html). Earlier section and
subsection starts agree with D40. The 29 numbered equations
in §25 were checked against the page index. Native LaTeX
compilation remains untested.

The normalization term satisfies [(25.28)](../review/D41.pdf#page=147).
The next step is the full commutator [(25.29)](../review/D41.pdf#page=147)
in [D42](D42.md). Propagation of the projected energies,
the nonlinear theorem and its verification remain separate.
