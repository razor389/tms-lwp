# L6-02 · From projected recovery to observation of one-forms

24 December 2026 · [Card C](L6.md) · [Conventions](../notes/notation.md)
· [Chord](L2-04-result.md) · [Trace inversion](L4-02-error.md)
· [Scalar observation](L5-04-result.md)

**Conditional result.** Assume (L6.2) with its uniform constants on
each closed subinterval of $I$ of length at least $r$. Then (L6.3)
holds on every closed $K\subseteq I$ of positive length, even for
$L^{3,2}(d\sigma)L^6_x$ in its second line. The argument only needs
$z=\infty,6$ of (L6.2). The input is the full energy and source
of one form. The localization needed on a Codazzi column is separate.

## Hypotheses and one fixed interval

Use the slice-preserving chart $y=C_pX$ renamed $(t,x)$ for a
given smooth exact minimal graph with $|p|\le A_1$, $Q_p\ge q_1>0$,
$Q(p+C_p^Tq)\ge Q_p/2$, $q=dF\in C(J,H^\infty)$, $J$ closed,
$E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$, $2/3\le\gamma\le3/4$.
Use closed $I\subseteq J$ with $0<d_I=|I|\le |J|\le1$. Put
$$
 \begin{gathered}
 \lambda=\mu_j\ge2,\quad r=\lambda^{-1},\quad
 1\le M=\mu_k\le\lambda,\quad A=\sum_l\min(M,\mu_l)\|P_l q\|_\infty,
 \quad B^2=\sum_l\mu_l\|P_lq\|_\infty^2,\\
 \mathcal J=\int_I A^2/M\,dt,\quad D^2=Md_I\mathcal J,\quad
 \Delta=D+D^2,\quad\mathcal I(U)=\int_U B^2\,dt,\quad
 L_p=|p|+E,\quad \delta_p=L_p E,\\
 P_M=1+Md_I,\qquad MP_M\le C_0\lambda,\qquad
 D,\ (\lambda/M)\mathcal J,\ \mathcal I(I)\le\eta_0 .
 \end{gathered}                                                  \tag{C1}
$$
Use small $\varepsilon,\eta_0$. One interior anchor $t_*$ with
$d_I A(t_*)^2\le 2M\mathcal J$ serves throughout. The coarse slope
is $v=d\mathsf S_k F$, the height tail $h=F-\mathsf S_k F$.
The aperture $\min(1,(\lambda d_I)^{-1/2})$ has transverse radius
$\max(\lambda^{-1},\sqrt{d_I/\lambda})\lesssim M^{-1}$. We use
the whole sphere. Constants and thresholds depend on the plane
bounds, $C_0$, fixed cutoffs and profiles, including the assumed
recovery constants. They are uniform in the scales, $\lambda/M$,
$\gamma$, graph higher norms, all intervals, signs and observations.

Use $dx,dt$ and positive component norms. On any closed interval
$P\subseteq I$ of positive length take a real or complex one-form
$G$ locally $C^1$ through its faces, with
$$
 E_P=\sup_{t\in P}\|G(t)\|_2,\quad
 F_P=\int_P\|\mathcal L G(t)\|_2\,dt,\quad
 \mathcal E_P(G)=E_P+F_P<\infty,\qquad
 \mathcal L G=(\mathbf D^\alpha G_\alpha,dG).
$$
Thus $E_P=E_G(P)$ and $F_P=\mathcal F_G(P)$ in the card.
For a finite positive observation measure $\sigma$ supported in $P$
let $\mathfrak m=m_r(\sigma)=\sup_a\sigma([a,a+r])$, $u_T=\sigma(P)$,
and define for $u_T>0$
$$
 \begin{aligned}
 Z_2(\sigma)&=\lambda^{3/2}\sqrt{\mathfrak m\log(1+u_T/\mathfrak m)},&
 Z_3(\sigma)&=\lambda\mathfrak m^{1/3},\\
 z_2&=\infty,& z_3&=6 .
 \end{aligned}
$$
Both costs are zero at zero measure. Each decreases under restriction,
since $\log(1+x)\ge x/(1+x)$ for $x\ge0$. For $l=2,3$ put
$$
 \mathcal O_l(G,\sigma)^2
 = 2\int_0^\infty u\,
   \sigma\{t:\|\Pi_\lambda G(t)\|_{z_l}>u\}^{2/l}\,du,\qquad
 \Pi_\lambda=\pi(D_x/\lambda).
$$
Here $\pi$ is the smooth spatial profile of L6 supported on
$1/2\le|\zeta|\le2$. The claim is
$$
 \mathcal O_l(G,\sigma)\lesssim Z_l(\sigma)\mathcal E_P(G).
                                                                    \tag{C2}
$$
Dyadic decomposition in $u$ identifies this norm up to constants
with the expression of [L5, (7)](L5-04-result.md). It controls the
ordinary $L^l(d\sigma)$ norm by $\ell^2\subseteq\ell^l$ on levels.
If sets cover $P$, the squared observation is bounded by the sum
of the squared observations on the restrictions, by subadditivity
of the power $2/l$. Overlap at atoms is allowed. A pointwise sum
of two observables costs a fixed factor by splitting at level $u/2$.
Only a bounded number of such additions will precede each square sum.

## Admissible traces and the current

For any such form $U$ (also below for a difference), write
$Y=e_0$, $T=-nH_q\,dt$, $n^{-2}=-H_q^{00}$, $\partial_t=nT+\beta_{\rm sh}$.
For a real form set $S=U\otimes U-\tfrac12\mathbf g H_q(U,U)$ and
$\mathfrak j^\alpha=-S^\alpha{}_\beta Y^\beta$. For a complex form
sum the two real stresses. On each real part the product rule gives
$$
 \begin{aligned}
 \varrho_q^{-1}\partial_\alpha(\varrho_q\mathfrak j^\alpha)
  &=-U(Y)\mathbf D^\alpha U_\alpha
    -U^\alpha Y^\beta(dU)_{\alpha\beta}
    -\tfrac12 S^{\alpha\beta}\,{}^{(Y)}\pi_{\alpha\beta},\\
 \varrho_q\mathfrak j^0\,dx&=S(T,Y)\,d\mu_g,\qquad
 dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g .
 \end{aligned}
$$
Indeed the trace term in $\mathbf D^\alpha S_{\alpha\beta}$
subtracts $U^\alpha\mathbf D_\beta U_\alpha$, leaving the displayed
curl. The face density is uniformly positive by [L1-01, (C3)](L1-01-current.md).
The L0 bound $\|\mathbf D e\|_\infty\lesssim B^2$ controls the last
term. The integrated spatial cutoff error of radius $R$ is bounded
by $CR^{-1}|P|E_U(P)^2$. All remaining terms are integrable by
the finite energy and source bounds. Thus the cutoff identity holds
in the limit for **any** two times by dominated convergence, even
without a prior $C(P,L^2)$ assumption.

The mass $\mathcal M=\int S(T,Y)\,d\mu_g$ is absolutely continuous,
with $|\mathcal M'|\lesssim B^2\mathcal M+
\sqrt{\mathcal M}\|\mathcal L U\|_2$ a.e. In particular the traces
are strongly continuous in $L^2$. Indeed write the face quadratic
form in $dx$ as $|W^{1/2}U|^2$ with $W$ continuous, bounded and
uniformly positive. Local continuity and the uniform bound give
weak continuity of $W^{1/2}U$ by density of compact tests. Its
norm is continuous by the mass identity. Multiply by $W^{-1/2}$
using dominated convergence on each fixed $L^2$ vector. Consequently
the projected observations are measurable, including the supremum
norm by the fixed-scale $L^2\to L^\infty$ convolution bound.
Integrating the inequality for $\sqrt{\mathcal M+\epsilon^2}$ and
sending $\epsilon\downarrow0$ gives, on both sides of any $s\in P$,
$$
 E_U(P)\lesssim e^{C\mathcal I(P)}
         \big(\|U(s)\|_2+\mathcal F_U(P)\big).                    \tag{C3}
$$
This extends [L1-01, (C1)–(C5)](L1-01-current.md) to the stated class
with one-sided derivatives at the faces. The sign of the upper
face is positive in the increasing-time divergence identity.

## The fixed average for an unrestricted form

Take $r\le |P|$. On the first closed half $P^+$ take $\iota=+1$,
on the second $P^-$ take $\iota=-1$. Keep both traces at their
common endpoint. Let $\mathcal T=\mathcal T_j^\iota$ be exactly the
subtracted chord of [L2.B](L2.md) with interval $P$, spatial profile
$\psi=-\Delta_xg_*$ and time profile $\zeta$. Write
$$
 w=e^T G,\qquad V=\mathcal T w,\qquad H=G_*^\iota=e^{-T}V .
$$
Smooth coefficients and the compact integration region strictly
inside the input time faces give local $C^1$ up to the output faces.
In $dt'\,dy$ the kernel is supported at
$|(\tau,z)|=|(t'-t,y-x)|<r/3$, $r/64<\iota\tau<r/8$ and bounded by
$Cr^{-4}$ by [L2-04, (4)](L2-04-result.md). Minkowski at each
fixed displacement gives $E_H(P^\iota)\lesssim E_P$, and
$\|\mathcal T f\|_{L^1_{P^\iota}L^2_x}\lesssim\|f\|_{L^1_P L^2_x}$.

For a scalar column $w$ with four entries use
$\mathcal R w=(m^{ca}e_c w_a,(e_c w_a-e_a w_c)_{ca})$.
Its difference from $(\mathbf D^\alpha G_\alpha,dG(e_c,e_a))$
consists of $m^{ca}G(\mathbf D_{e_c}e_a)$ and $G([e_c,e_a])$.
Thus $\|\mathcal Rw\|_{L^1_P L^2_x}\lesssim F_P+\mathcal I(P)E_P$.
In $\mathcal R V-\mathcal T\mathcal Rw$ each commutator has
kernel in graph volume
$$
 (e_c^{(t,x)}+e_c^{(t',y)})\mathcal K+
    (\operatorname{div}_{\mathbf g}e_c)(t',y)\mathcal K ,
$$
by integration by parts without a boundary term. By L2-04 (5) its
absolute value costs $Cr^{-4}$ on the support times
$$
 B(t)^2+B(t+\tau)^2+r^{-1}\mathcal I(P\cap[t-r,t+r]).
$$
For fixed displacement integrate on $t\in P^\iota$, $t+\tau\in P$.
The three time integrals cost at most $\mathcal I(P),\mathcal I(P)$
and $2\mathcal I(P)$, respectively. The displacement volume cancels
$r^{-4}$. Reassemble $H$ by subtracting the same connection terms
with $H$ in place of $G$. We have proved
$$
 E_H(P^\iota)\le C E_P,\qquad
 \mathcal F_H(P^\iota)\le C\big(F_P+\mathcal I(P)E_P\big).
                                                                    \tag{C4}
$$
This uses the full frame derivative, all six curls and no estimate
of an individual derivative of $G$ in $L^2$.

For $0<\beta_0<1/2$, $\beta_1>2$, write $\mathbb P$ for the sharp
spatial data projection onto $\beta_0\lambda\le|\xi|\le\beta_1\lambda$,
on the indicated number of components. From L2-04 (4) and
[L1-02, (B3)](L1-02-reconstruction.md),
$$
 \left\|H(t)-\int \zeta(u)\,\psi_r*G(t+\iota ru)\,du\right\|_2
 \lesssim \delta_p E_P,\qquad \psi_r(z)=r^{-3}\psi(z/r).
$$
Indeed both frame factors differ from $I_4$ by $O(\delta_p)$, and
the kernel comparison in $dt'\,dy$ includes $\varrho_q$ and the
subtraction. The convolution orientation uses evenness. Its multiplier
is bounded by $C\min((r|\xi|)^2,(r|\xi|)^{-2})$, zero at $\xi=0$.
Hence uniformly through both time faces,
$$
 \|(1-\mathbb P)H(t)\|_2\le
     C(\delta_p+\beta_0^2+\beta_1^{-2})E_P .                      \tag{C5}
$$
The constants in (C4)–(C5) are independent of the two band edges.

## A trace time and the two scalar columns

Choose $s$ in the interior of $P^\iota$ such that
$\|d_x H_{\rm sp}(s)\|_2\le4\mathcal F_H(P^\iota)/|P|$ by averaging
in **graph time**. This includes the case of zero integral. At that
time put
$$
 \widehat w_0=-\mathrm i|\xi|^{-2}\xi\cdot
     \widehat{\mathbb P H_{\rm sp}(s)},\qquad
 w_1=\mathbb P H_0(s)
$$
with zero extension outside the band. Use the coordinate component
$H_0=H(\partial_t)$, retaining the shift. The spatial gradient of
$w_0$ is the longitudinal part on the band. For a complex spatial
vector $z$,
$\sum_{i<k}|\xi_i z_k-\xi_k z_i|^2=|\xi|^2|z|^2-|\xi\cdot z|^2$.
Thus the two transverse directions together cost
$$
 \|\mathbb P H_{\rm sp}(s)-\partial_x w_0\|_2
 \le (\beta_0\lambda)^{-1}\|d_x H_{\rm sp}(s)\|_2
 \le \frac{C}{\beta_0\lambda|P|}
              \big(F_P+\mathcal I(P) E_P\big).                  \tag{C6}
$$
The Fourier identity holds distributionally since the spatial curls
here are in $L^2$. Use the scalar comparison only if
$\beta_0\lambda|P|\ge1$. This keeps the source coefficient in (C6)
independent of the band. For the other pieces we use Bernstein below.

Fix a smooth real radial $\vartheta$ supported in a compact annulus
away from zero and equal to one on $[\beta_0,\beta_1]$ in radius.
Use the [L3 phase](L3-04-result.md) on $\mathbf g_v$ from the
original $t_*$ with $u(t_*)=x\cdot\omega$, $V_v=L'_v=H_vdu$,
$b_v^{-1}=-T_v(u)$, $b_vV_v=T_v+N_v$, $c=(\ell+v)(V_v)$,
$\widetilde u=u+hc$. Thus the flat future phase is
$x\cdot\omega-(t-t_*)$. Use unitary Fourier normalization and
$d\xi=\rho^2\,d\rho\,d\omega$ in polar coordinates. For a pair
$f=(f_+,f_-)$ in $L^2_\xi\oplus L^2_\xi$ put
$$
 \begin{aligned}
 \Phi_\epsilon&=\epsilon|\xi|
          \widetilde u(t,x,\epsilon\xi/|\xi|),\qquad \epsilon=\pm1,\\
 \psi_f&=(2\pi)^{-3/2}\lambda^{-1}
     \sum_{\epsilon=\pm1}\int e^{\mathrm i\Phi_\epsilon}
               \vartheta(\xi/\lambda) f_\epsilon(\xi)\,d\xi .
 \end{aligned}
$$
The amplitude is independent of spacetime. Pointwise the wave
coefficient on the exponential, with $\lambda^{-1}$, is
$(\mathrm i\square_{\mathbf g}\Phi_\epsilon-
H_q(d\Phi_\epsilon,d\Phi_\epsilon))/\lambda$,
where $d\widetilde u=du+c\,dh+h\,dc$. L3-04 (8) retains the $h\,dc$
terms, including $h\,\partial_t^2 c$ in the scalar trace. For the
operator estimates we invoke [L4-04, (2), (8)–(10)](L4-04-result.md)
and [L5-04, (1)–(7)](L5-04-result.md) on $I$. They include the
scaled derivatives through order 15 in $M^{-1}\partial_x,M\partial_\xi$
on the coarse factors with the rough factors outside, and the first
unscaled angular derivative for the phase difference. In particular
$\partial_x\partial_\xi\Phi_\epsilon=I_3+O(E+\Delta)$ by L3-04 (10),
and L5 uses angular area at widths $\ge\lambda^{-1}$ with same-sign
kernels. We impose no angular condition on $f$.

Write $\mathcal A_t f=(\lambda\psi_f,\mathrm i\partial_t\psi_f)(t)$,
$\mathcal B_t f=(\mathcal A_t f,\partial_x\psi_f(t))$,
$d_0=(\lambda w_0,\mathrm i w_1)$,
$D_0=\operatorname{diag}(1,|D_x|/\lambda)$ on the band.
For $\zeta_\xi=\xi/\lambda$ the flat comparison columns are
$(1,\epsilon|\zeta_\xi|,\mathrm i\zeta_\xi)^T$. Taking their products
against the first two rows and summing in the direct sum of inputs
gives
$$
 2\vartheta^2\begin{pmatrix}1&0\\0&|\zeta_\xi|^2\\
                        \mathrm i\zeta_\xi&0\end{pmatrix}.
$$
The error for $\mathcal B_s\mathcal A_s^*$ is at most
$\kappa=C_\vartheta(E+\Delta)$ on all outputs by L4-04 (8). Require
$\kappa\le\beta_0^2$. Then $S_s=\mathbb P\mathcal A_s\mathcal A_s^*
\mathbb P$ on the data band has $S_s\ge D_0^2$ and
$\|D_0^{-2}S_s-2I\|\le1$. Take
$$
 f=\mathcal A_s^*\mathbb P S_s^{-1}d_0,\qquad
 \mathbb P\mathcal A_s f=d_0,\qquad
 \|f\|_2^2=\langle d_0,S_s^{-1}d_0\rangle
           \le\|D_0^{-1}d_0\|_2^2\le C\beta_0^{-2}E_P^2 .
$$
The final estimate uses $\|\partial_x w_0\|_2+\|w_1\|_2\lesssim E_P$.
The sharp projection acts on the data. No sharp input cutoff is made.
Spatial differentiation commutes with $\mathbb P$ and the flat
matrix has zero output off the band on band data. Consequently, as in
[L4-02, (B7)–(B9)](L4-02-error.md),
$$
 \begin{aligned}
 \|d\psi_f(s)-(w_1,\partial_x w_0)\|_2
   &\le\kappa\|S_s^{-1}d_0\|_2
      \le\kappa\|D_0^{-2}d_0\|_2
      \le C\kappa\beta_0^{-2}E_P,\\
 \|\square_{\mathbf g}\psi_f\|_{L^1_I L^2_x}
   &\le C_\vartheta\big(\Delta+\mathcal J+
                              (\lambda/M)\mathcal J\big)\|f\|_2,\\
 \mathcal O_l(d\psi_f,\sigma')&\le C_{\vartheta,\pi}Z_l(\sigma')\|f\|_2
 \quad(l=2,3).
 \end{aligned}                                                   \tag{C7}
$$
The last line uses L5-04 (7) for every finite positive measure
$\sigma'$ on $I$ at full aperture followed by the uniform $L^1$
kernel bound for $\Pi_\lambda$. The derivative rows are the factors
$\mathrm i\,d\Phi_\epsilon/\lambda$ inside the two integrals. Apply
the two sign estimates separately and add, at cost at most a fixed
factor since $\sum_\epsilon\|f_\epsilon\|_2\le\sqrt2\|f\|_2$.
No opposite-sign time decay or projection of the wave error occurs.

## The residual and the band-independent source coefficient

The compact frequency support of $\vartheta(\xi/\lambda)f_\epsilon$
gives local differentiability through order two by domination on
compact spacetime sets up to the faces. By L4-04 (8) and the
bound on $\mathcal B_t$ preceding it, $E_{d\psi_f}(I)\lesssim_\vartheta
\|f\|_2$. Its source is $(\square_{\mathbf g}\psi_f,0)$ by symmetry
of the scalar Hessian. Thus (C4) and (C7) show admissibility of
$H,d\psi_f$ and $R=H-d\psi_f$ on $P^\iota$ before estimating the
residual. In particular $dR=dH$, including the $0i$ terms.

Apply (C3) on both sides of $s$ to $R$. Use (C5)–(C7) for the
trace and (C4), (C7) for the source. With $\mathcal I(I)\le1$,
$\beta_0\lambda|P|\ge1$, this yields
$$
 \begin{aligned}
 \mathcal E_{P^\iota}(R)&\le C F_P+\rho_* E_P,\\
 \rho_*&=C\big(\beta_0^2+\beta_1^{-2}+\delta_p+\mathcal I(I)\big)
      +C_{\beta_0,\beta_1,\vartheta}
          \big(E+\Delta+(\lambda/M)\mathcal J\big).
 \end{aligned}                                                   \tag{C8}
$$
Here $\mathcal J\le(\lambda/M)\mathcal J$. The unmarked constants
are independent of $\beta_0,\beta_1,\vartheta$. Specifically,
(C6) charges the source without a large band factor, and (C7)
involves only $E_P$ on its right after substitution. The current
cost is at most $C e^{C\mathcal I(P^\iota)}$ in either direction.
All low and high leakage of the trace is included in (C8).

## Absorption without restarting the phases

For the fixed graph, $I,\lambda,M,\pi$ let $\mathfrak C$ be the
supremum of the ratios in (C2) over $l=2,3$, all $P$, all nonzero
measures and all admissible forms of positive $\mathcal E_P$.
It is finite. In fact Bernstein gives
$\|\Pi_\lambda G(t)\|_{z_l}\lesssim\lambda^{3/l} E_P$ and a cover
by intervals of length $r$ gives $u_T\le(1+\lambda|P|)\mathfrak m$.
Since $\log(1+u_T/\mathfrak m)\ge\log2$, the ratios are bounded by
$C(1+\lambda d_I)^{1/2}$. More particularly, if
$\beta_0\lambda|P|<1$ the direct bound is
$$
 \mathcal O_l(G,\sigma)\le C(1+\beta_0^{-1})^{1/2} Z_l(\sigma) E_P .
                                                                    \tag{C9}
$$
This covers even $|P|<r$ and measures concentrated at a single time.

On each longer piece with $\beta_0\lambda|P|\ge1$ use (L6.2) on
$P^\iota$, with time cells $C_m$ of length $r$ on a uniform grid,
$W_m=P\cap(C_m+[-4r,4r])$, $\eta_m^2=\mathcal I(W_m)$.
Each observation error on the cell is bounded pointwise in time by
$$
 C\lambda^{3/l}\big(L_p\eta_m E_P+\mathcal F_G(W_m)\big).
$$
Every cell has mass at most $m_r(\sigma)$. The squared error
observation summed over the cells is at most
$$
 C\lambda^{6/l}m_r(\sigma)^{2/l}
 \left(L_p^2\mathcal I(P) E_P^2+F_P^2\right),
$$
since the windows have bounded overlap and
$\sum_m\mathcal F_G(W_m)^2\le(\sum_m\mathcal F_G(W_m))^2$.
This estimates the error as a single function on the half by
squaring only the errors over cells, e.g. assign each shared
endpoint to the first available cell. Keep the principal observable
$\|\Pi_\lambda H(t)\|_{z_l}$ on the **whole half** before applying
(C7) and the definition of $\mathfrak C$ to $R$. Otherwise a cell
count could multiply the principal comparison.

On $P^\iota$ use $\sigma|_{P^\iota}$ and then monotonicity of $Z_l$.
Use the cover by both closed halves, (C7)–(C8), the last error
bound and $L_p\sqrt{\mathcal I(I)}\lesssim1$. This gives
$$
 \mathcal O_l(G,\sigma)
 \le Z_l(\sigma)
   \left[
      C_{\beta_0,\beta_1,\vartheta,\pi}(E_P+F_P)
        +C\mathfrak C\big(F_P+\rho_*E_P\big)
   \right] .                                                     \tag{C10}
$$
The constant on $\mathfrak C$ is independent of the band and its
extension. By enlarging only the first constant this holds on the
short pieces by (C9) as well. We may use zero for restrictions of
zero mass. Atoms at the midpoint can be counted in both half bounds
with the displayed constant.

Now take any $K\subseteq I$ in the supremum and any admissible $G$
there. Fix an integer $n_*\ge1$. If $F_K>0$ divide $K$ into $n_*$
closed positive-length consecutive pieces $P$ each with
$F_P=F_K/n_*$. The cumulative integral in $dt$ is continuous, even
for forcing concentrated near a face. If $F_K=0$ use just one piece.
Apply (C10) to their restrictions of the measure, using
$Z_l(\sigma|_P)\le Z_l(\sigma)$, and sum in squares. In particular
$$
 \Big(\sum_P E_P^2\Big)^{1/2}\le\sqrt{n_*}\,E_K,\qquad
 \Big(\sum_P F_P^2\Big)^{1/2}\le n_*^{-1/2}F_K .
$$
These bounds do not require disjointness of the restricted measures.
Taking the supremum gives
$$
 \mathfrak C\le C_{\beta_0,\beta_1,\vartheta,\pi}\sqrt{n_*}
     + C\big(n_*^{-1/2}+\sqrt{n_*}\rho_*\big)\mathfrak C .        \tag{C11}
$$
Choose $n_*$ so the first coefficient of $\mathfrak C$ is at
most $1/4$. Choose the two band edges so the contribution of
$\beta_0^2+\beta_1^{-2}$ is at most $1/8$, then fix their smooth
extension. Finally decrease $\varepsilon,\eta_0$ to meet all input
thresholds, $\kappa\le\beta_0^2$, and bound the remaining coefficient
by $1/8$. This proves (C2) by strict absorption. Without the source
partition the coefficient of $F_K$ in (C8) need not be small.

There are at most $2n_*$ comparison times per application of (C10)
across the pieces of $K$. Each uses (C1) on the original $I$ with
its original phases even when $t_*\notin P$. The full forcing bound
on $I$ was paid for each comparison and the energy errors combine
in squares as in (C11). No comparison input is propagated across
a cut. For a bound directly from one trace of $G$ at $t_0\in K$
replace $\mathcal E_K(G)$ in (C2) by
$$
 C e^{C\mathcal I(K)}
       \big(\|G(t_0)\|_2+\mathcal F_G(K)\big)
$$
using (C3) once on $K$. The separate exponential on residuals
was already bounded in (C8).

## Measures, low output and tests on a plane

For $d\sigma=\mathbf1_{K'}dt$ with $K'\subseteq K$ measurable and
$d=|K'|$, use $m_r\le\min(d,r)$ and monotonicity. The two costs are
$$
 C\lambda\sqrt{\log(1+\lambda d)},\qquad
 C\lambda^{2/3}\min(1,(\lambda d)^{1/3}).                        \tag{C12}
$$
With one unit sample per closed grid cell of length $r$ meeting $K$,
there are $L_*\le2+\lambda|K|$ samples and $m_r\le3$, counting
multiplicity. The respective costs are
$C\lambda^{3/2}\sqrt{\log(1+L_*)}$ and $C\lambda$.
Continuity allows maximization on each closed cell intersection
separately for each norm. The unit output ball uses only Bernstein
with $|K|\le1$. The cost for $P_0G$ is $C\sigma(K)^{1/l}E_K$,
the same order as $Z_l(\sigma)E_K$ at $\lambda=1$. The chord
multiplier vanishes at frequency zero.

For limiting tests take any admissible affine plane $q=0$ in its
normalized chart, $M=1$, $I=J=[0,1]$, and large $\lambda$.
The phases reduce to $x\cdot\xi-\epsilon(t-t_*)|\xi|$ with both
defects zero. Also on a local parallel profile
$F=f_0(x\cdot\omega-t)$, at this direction $u=x\cdot\omega-t+t_*$
and $c$ depends only on $x\cdot\omega-t$ by the parallel calculation
after L3-04 (9). Thus $d\widetilde u$ and its Hessian are multiples
of the null differential and its square. Both signed defects vanish.
That parallel test alone has no transverse decay.

**Curl near a face.** Let $W$ be a spatial divergence-free Schwartz
field of unit $L^2$ norm supported in Fourier space where
$1/2<|\xi|<2$. Such a field is obtained by projecting a vector
bump transverse to $\xi$ there. Put $W_\lambda=\lambda^{3/2}W(\lambda x)$,
$G=(0,\chi_0(\lambda t)W_\lambda)$ with $\chi_0$ smooth, one near
$[0,1/8]$ and zero for arguments above $1$. Then $E_G(I)\simeq1$,
$\mathbf D^\alpha G_\alpha=0$, the spatial curl has size comparable
to $\lambda$ on the plateau, and $\mathcal F_G(I)\simeq1$ including
the $0i$ curls. For the first averaged half $H(0)=(0,\psi_r*W_\lambda)$.
Its transverse part has norm bounded below by L2-04 (7), since the
spatial multiplier is bounded below there. Hence (C6) would fail
with prescribed $s=0$ as $\lambda\to\infty$ at fixed band. One can
choose a trace with zero spatial curl away from this burst.
Reflection gives the same test on the upper face. A stationary
transverse input of frequency comparable to
$\beta_0\lambda$ just inside the band has spatial curl of size
$\simeq\beta_0\lambda$ times its norm at all times, also after flat
averaging. This gives the factor in (C6) relative to the integral
of its own curl. Omitting spatial curls from the source altogether
would give zero source on a stationary transverse input. For instance
choose the Fourier support of $W$ in a patch where $\pi$ is nonzero
and take $G=(0,W_\lambda)$ on $I$. Its two observations in ordinary
time have sizes comparable to $\lambda^{3/2}$ and $\lambda$ by
spatial scaling, exceeding (C12) with only the energy on the right.

**Sharp powers and logarithm.** Assume $\pi$ nonzero. Take a real
nonnegative smooth bump $\chi_1$ where $|\pi|$ is bounded below,
in a small ball around a frequency on the positive first axis
after choosing the spatial basis. Write $\zeta=(a,z)$ there with
$a>0$, $z\in\mathbb R^2$, and choose $\chi_1(a,0)$ nonzero on a
subinterval. For $\|f_0\|_{L^2_\zeta}=1$ take $G=d\Psi$ with
$$
 \Psi=\lambda^{1/2}\int e^{\mathrm i\lambda(x\cdot\zeta-t|\zeta|)}
          \frac{\mathrm i\,\chi_1(\zeta)}{|\zeta|\pi(\zeta)}
                     f_0(\zeta)\,d\zeta .
$$
The amplitude quotient is extended by zero off the patch. Then
$\mathcal L G=0$, $E_G(I)\lesssim1$ by scaling and Plancherel, and
$$
 (\Pi_\lambda G)_0=\lambda^{3/2}\int
     e^{\mathrm i\lambda(x\cdot\zeta-t|\zeta|)}
          \chi_1(\zeta)f_0(\zeta)\,d\zeta .
$$
A nonnegative $f_0$ supported on the patch with positive pairing
gives size $\gtrsim\lambda^{3/2}$ at $|x|,t\le c/\lambda$ for fixed
small $c>0$. Thus the spatial $L^6$ norm is at least $c'\lambda$.
This attains the $L^3$ costs above on ordinary intervals starting
at zero and on the grid with a sample at zero. It also tests the
short-time and single-atom powers at $l=2$.

To see the logarithm, take $L_*$ samples at $t_k=k/\lambda$ for
$0\le k<L_*\le\lambda$, and points $x_k=(k,Z_k)/\lambda$.
Here $Z_0=0$, with independent centered standard two-dimensional
Gaussian increments. Divide the sum of the sampled time components
by $\lambda^{3/2}$. Its squared norm as a functional of $f_0$ has
expectation
$$
 L_* K_0+2\sum_{h=1}^{L_*-1}(L_*-h)\operatorname{Re} K_h,\qquad
 K_h=\int \chi_1(a,z)^2
        e^{\mathrm i h(a-\sqrt{a^2+|z|^2})}e^{-h|z|^2/2}\,da\,dz .
$$
This follows by expanding the squared norm and using the Gaussian
Fourier transform on each increment. Change variables $z=y/\sqrt h$.
Dominated convergence and polar integration give
$$
 h K_h\ \longrightarrow\
   \int \frac{2\pi\,\chi_1(a,0)^2}{1+\mathrm i/a}\,da ,
$$
whose real part is positive. The finitely many small separations
cost at most $O(L_*)$, so for large $L_*$ the expectation is bounded
below by $cL_*\log L_*$. Choose points attaining at least half this
bound and a unit norming $f_0$. Cauchy–Schwarz on the sum gives
a lower bound $c\lambda^{3/2}\sqrt{\log L_*}$ for the sampled
$\ell^2 L^\infty$ norm. The points have no speed restriction.

For ordinary time on $[0,L_*/\lambda]$ take the mean on
$[k/\lambda,(k+c)/\lambda]$ at $x_k$ in place of each sample.
The multiplier $\chi_1^2$ above acquires the factor
$|c^{-1}\int_0^c e^{-\mathrm i u|\zeta|}\,du|^2$, bounded below
on the patch for small $c$. The same calculation and
Cauchy–Schwarz on each mean give the lower bound
$c'\lambda\sqrt{\log L_*}$ in $L^2_tL^\infty_x$. These examples
are gradients on a single graph with zero source. They verify a
worst-case cost on one interval and impose no condition on
observations across distinct phase constructions.

## First remaining localization

For $w_{ab}=\Theta(e_a,e_b)$ and $G_b=\Theta(\cdot,e_b)$ the
average $H_b^\iota=e^{-T}\mathcal T_j^\iota w_{\cdot b}$ on
$K^\iota$ already satisfies
$\mathcal E_{K^\iota}(H_b^\iota)\lesssim(1+\mathcal I(K))D_j(K)$
by L2-04 (6) and the estimate following it, when $|K|\ge r$.
Here $D_j(K)=\sum_{a\ge0}\min(1,\mu_a/\lambda)b_a(K)$ uses the
separate suprema of L2-04 (1). Thus (C2) gives the desired input
size on these averages. Direct application of (L6.2) to $G_b$
still charges $E_{G_b}(K)$ and $\mathcal F_{G_b}(W_m)$.

The case $|K|<r$ has a direct estimate. By the solved time row
of L1-02 (B1) write $G_b=A(q,e)\partial_x q$ for a smooth matrix
map on the slope and frame range. Take $s_a=\mathsf S_a q$,
$A_a=A(s_a,e^{(a)})$ for $a\ge0$, with $s_{-1}=0$, $e^{(-1)}=I_4$,
and telescope $A_a\partial_x s_a$ using
$$
 U_a=A_a\partial_x q_a+(A_a-A_{a-1})\partial_x s_{a-1},
 \qquad q_a=P_a q .
$$
These are approximations to the solved formula. No cutoff graph
equation is needed. With the scaled norm of L1-02 (B4), $A_a$
is bounded in scaled $L^\infty$, its increment costs $C\|q_a\|_2$
in scaled $L^2$ and $\partial_x s_{a-1}$ costs $C\mu_a E$ in
scaled $L^\infty$ by Bernstein. Hence
$\|U_a\|_2+\mu_a^{-1}\|\partial_x U_a\|_2\lesssim\mu_a\|q_a\|_2$.
Use the value or invert one spatial derivative on the output to
gain $\min(1,\mu_a/\lambda)$. For the slope itself use the finite
overlap of spatial blocks. This proves
$$
 \sup_J\left(\sum_b\|\Pi_\lambda G_b\|_2+
                      \lambda\|\Pi_\lambda q\|_2\right)
      \lesssim D_j(J).
$$
Bernstein suffices when $|K|<r$ since $m_r(\sigma)=\sigma(K)$.

For $|K|\ge r$ a sufficient **open** replacement, for $l=2,3$,
$t\in C_m\cap K^\iota$ and fixed cutoff profiles, is
$$
 \begin{aligned}
 \sum_b\|\Pi_\lambda G_b(t)\|_{z_l}
       +\lambda\|\Pi_\lambda q(t)\|_{z_l}
 &\ \stackrel{?}{\lesssim}\
    \sum_{b,\nu}\|\Pi_{\lambda,\nu}H_b^\iota(t)\|_{z_l}
             +\lambda^{3/l}\epsilon_{jm},\\
 \sum_m\epsilon_{jm}^2 &\ \stackrel{?}{\lesssim}\ D_j(J)^2 .
 \end{aligned}
$$
Use a fixed finite family of allowed output profiles in the first
line. This calls for localization of recovery and the coefficient
errors in $\partial q=a_q^{-1}e^{-T}w e^{-1}$. Even given such
bounds, summing ordinary time over $L_*$ independent intervals
with a common input bound would cost up to $L_*^{1/2}$ and
$L_*^{1/3}$, respectively, times the largest
single-interval cost in (C12). Controlling that external count
and improving $\mathcal I(J)$ are separate from (C11).

## Inputs

The only conditional estimate used is (L6.2) in [the card](L6.md).
The tests and transfer above use the local results below and
elementary calculations. This is a derivation for separate review.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [L6](L6.md) | Setting, (L6.2)–(L6.3) | 8A59FCCD6F83 |
| [Notation](../notes/notation.md) | Physical and normalized slopes, frames and spatial blocks | F19C3033D2F3 |
| [L0-04](L0-04-result.md) | (1), (6), smooth convergence | D3AA92EC7352 |
| [L1-01](L1-01-current.md) | (C1)–(C5) | 5E965E162F25 |
| [L1-02](L1-02-reconstruction.md) | (B1)–(B4) | 3A8E1E07937E |
| [L2](L2.md) | A–B, subtracted profiles | 585378C78709 |
| [L2-04](L2-04-result.md) | Definitions before (1), (3)–(7) | D13B131FD99B |
| [L3-04](L3-04-result.md) | (4)–(10), parallel limit | 47582C77F0D3 |
| [L4-02](L4-02-error.md) | (B3)–(B9) | 340891FE77CE |
| [L4-04](L4-04-result.md) | (1)–(2), (8)–(10) | 490EEDC2A1A4 |
| [L5-04](L5-04-result.md) | (1)–(9) | 4EC3D07D5F48 |
