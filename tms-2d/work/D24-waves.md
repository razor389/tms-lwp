# D24b · From the corrected phase to one-forms

23 December 2026 · [Phase](D06-correction.md) · [Trace](D05-trace.md) · [One profile](D13-comparison.md)

## 1. Two budgets on a given smooth graph

Fix the normalized plane family $|p|\le A_1$, $Q_p\ge q_1>0$
of the conventions. Work with an exact $q=dF\in C_I H^\infty$.
For $\lambda=2^j\ge2$, $r=\lambda^{-1}$ require
$$
 \sup_I\|q\|_{H^{4/3}}\le\varepsilon,\qquad
 \max(|I|,\mathcal I(I))\le\delta\lambda^{-1/3},\qquad
 B^2=\sum_{l\ge0}2^l\|P_lq\|_\infty^2 .
 \tag{1}
$$
Here $\mathcal I(I)=\int_I B^2\,dt$. Use $M_c=2^{\lfloor2j/3\rfloor}$,
$a=S_{\log_2 M_c}F$, $h_c=F-a$. D06a (2), (6)–(7) give,
with $X=\int_I(B+\varepsilon)^2$ and
$A(t)=\min(M_c^{1/2}(B+\varepsilon),\varepsilon M_c^{2/3})$,
$$
\begin{aligned}
 K_c&=A(t_*)+M_c X,\quad (B(t_*)+\varepsilon)^2\le2X/|I|,\\
 \int_I(A+K_c)^2&\lesssim M_cX,\qquad |I|K_c\lesssim\delta,\\
 \int_I(\|dh_c\|_\infty+M_c\|h_c\|_\infty)^2&\lesssim X/M_c .
\end{aligned} \tag{2}
$$
The common anchor $t_*$ serves both signs and all traces.
D06b §§2–5 transport $S=\mathbf D_a^2u$ from
$u(t_*,x,\omega)=x\cdot\omega$. With $V=H_{da}du$ future,
$\mathbf D_{a,V}S=-SH_{da}S-\mathbf R_a(\cdot,V,\cdot,V)$.
Gauss bounds the curvature by $C A^2$ without minimality of
$a$. The factors $(M_c|I|X)^{1/2}\lesssim\delta$ and
$M_c(1+M_c|I|)/\lambda\lesssim1$ control the inverse
ray map and allow $M_c\partial_\xi$ in D06c (6).
The coarse phase is optical. The phase used in the integral
is $\widetilde u=u+h_c(\ell+da)(V)$.

## 2. An operator estimate at every trace

Use D06c (7) with phases $\pm|\xi|\widetilde u(t,x,\pm\xi/|\xi|)$,
a smooth radial cutoff $\chi(\xi/\lambda)$ and prefactor
$(2\pi\lambda)^{-1}$. The two inputs of $\psi_f$ form an
orthogonal sum. For $\mathcal A=(\lambda\psi_f,i\partial_t\psi_f)$,
$\mathcal B=(\mathcal A,\partial_x\psi_f)$ as operators on $f$,
$$
 \mathcal B_t\mathcal A_t^*
  =2\chi(\zeta)^2
       \begin{pmatrix}1&0\\0&|\zeta|^2\\ i\zeta&0\end{pmatrix}
    +O_{2\to2}(\varepsilon+\delta),\qquad \zeta=D_x/\lambda .
 \tag{3}
$$
D05a §§3–5 use the change of frequency along the spatial
segment. On a cube of side $M_c^{-1}$ the relative error in
the positive weight $(1+|\xi|^2/\lambda^2)^{-2}$ including
the Jacobian costs $O(\varepsilon+\delta)$ times the squared
local operator norm. Absorb there. Three integrations between
distant cubes give a summable weight in two dimensions.
D05b §§1–3 restore the tail gradient using
$\||\xi|\widehat h_c\|_1\lesssim\varepsilon M_c^{-1/3}$.
Order ten for the amplitudes and eleven for the correction
matrix are available from D06b–c. The error in (3) includes
the output ball. Invert the displayed top matrix only on a
band where $\chi=1$.

By D06c (5) the leading defect before adding $h_c\,d((\ell+da)(V))$
is $-a_q^2(Vh_c)^2$. Harmonicity cancels the trace of
$\partial^2(a+h_c)$. Applying D05a (10) to the remaining
amplitudes, D05b (7) and (2) give
$$
 \|\square_{\mathbf g}\psi_f\|_{L^1_I L^2_x}
 \lesssim(\lambda X/M_c+|I|K_c+X)\|f\|_2
 \lesssim\delta\|f\|_2 .
 \tag{4}
$$
The factors involving $dh_c$ stay outside the operators.

## 3. Observation on a grid and energy

For a grid of time cells $C_k$ of length $r$, put
$$
 \mathcal N_Z(U)=\lambda^{-1}
    \left(\sum_k\sup_{t\in Z\cap C_k}\|U(t)\|_\infty^4\right)^{1/4}
$$
with empty terms zero. D07a (1), (5)–(6) bound the angular
length of $|\Delta\widetilde u|\le\nu$ by
$C\min(1,\sqrt{\nu/(|t-s|+|x-y|)})$ for $\nu\ge r$.
Radial integration with $d\xi=\rho\,d\rho\,d\omega$ and
equal-sign pairings gives the kernel bound
$C\lambda^2(1+\lambda|t-s|)^{-1/2}$ for each row times
its adjoint. At one arbitrary point per cell the resulting
sequence kernel costs $C\lambda^2$ from $\ell^{4/3}$ to
$\ell^4$, including adjacent cells. D07c §§2–3 and D10a §3
thus give $\mathcal N_I(d\psi_f)\lesssim_\chi\|f\|_2$.

For a coordinate one-form $G$ write
$$
 \mathcal L G=(\mathbf D^\alpha G_\alpha,dG),\qquad
 \mathcal E_Z(G)=\sup_Z\|G\|_2+\|\mathcal LG\|_{L^1_ZL^2_x}.
$$
D08a (2)–(7) projects a frame successively onto the tangent
planes at $S_lq$. Each new connection term retains $q_l$
beside $\partial S_lq$ or $\partial S_{l-1}q$. With
$c_l=2^{l/2}\|q_l\|_\infty$ the cost after orthonormalization is
$$
 \|\mathbf D e\|_\infty\lesssim
         \sum_{l,k}2^{-|l-k|/2}c_l c_k\lesssim B^2 .
 \tag{5}
$$
This includes time by the solved slope equation. Use
$S[G]=G\otimes G-\mathbf g H_q(G,G)/2$ on real forms,
adding the tensors of real and imaginary parts for complex $G$.
D08c (1)–(3) use $\int S[G] (T,e_0)\,d\mu_g\simeq\|G\|_2^2$.
Only the symmetric deformation enters this current. With
$dV_{\mathbf g}=\varrho\,dt\,dx$ it controls $\mathcal E_Z$
by the trace at any one time and the source, at exponential
cost in $\mathcal I(Z)$.

## 4. Recovering the spatial projection

We need D10a (3) on every closed $K\subset I$,
$$
 \mathcal N_K(Q_\lambda G)\lesssim_Q\mathcal E_K(G).
 \tag{6}
$$
Here $G$ is locally $C^1$ up to the faces, with finite right
side. Only the spatial output is projected. First fix one
smooth annular plateau covering the support of the unit
symbol $P$ of $P_j$ and a reflected enlargement. Take this
plateau for $Q$. The outputs $P,-i\zeta_i P/|\zeta|^2$ and
their enlarged versions follow by integrable spatial kernels.

On $Z\subset K$ with $r\le c_*|Z|$ use D13d §§1–3.
On each half $Z^\iota$ average $G(e_a)$ in the variables
$$
 r e^{(j)}(P_*)\vartheta
 =H+U_v(F(P_*+H)-F(P_*)-v(H)),\qquad v=S_jq(P_*) ,
$$
where $P_*$ is the observation point. Take the profile
$\eta^{-1}k(\iota\vartheta^0/\eta)(-\Delta\psi_0)(\vartheta_{\rm sp})$
with smooth unit masses $k$ in $(1,2)$ and $\psi_0$ near
zero, even in space with $|z\cdot\zeta|\le1/2$ on the product
of its support and the plateau support. Use $r^{-3}dV_{\mathbf g}$, subtract
the mass using the profile with $\psi_0$ and reconstruct
with the full coframe. Denote the form by $G_\iota^*$.

The divergence system controls variation of $Q_\lambda G$
over $\eta r$ by D13d (3). Commute the output past the
variable kernel before replacing the partial frame by identity.
The spatial inverse of the profile symbol is smooth on the
chosen annulus. The commutators cost
$C_\eta\varepsilon r^{1/3}(2+|Z|/r)^{1/4}\mathcal E_Z(G)$.
The coefficient on the enlarged local supremum costs
$3^{1/4}(C\eta+C_\eta\varepsilon)$. Fix $\eta$ and then a
slope bound making this less than $1/2$. Absorb on $Z$
as in D13d (5) before summing pieces.

## 5. The second absorption

Fix $I,\lambda$ and the grid. The supremum $\mathfrak S$
of the ratio in (6) over $K,G$ with positive finite denominator
is finite by Bernstein. Divide $K$ at masses $\kappa\mathcal E_K$
of $\|\mathcal LG\|_2\,dt$. On each piece $Z$ write $\beta_Z$
for its relative mass. Then $\sum\beta_Z^4\le\kappa^3$.
For $r>c_*|Z|$ the grid has bounded count and Bernstein
suffices. Otherwise use §4 and D08b–c. The differentiated
kernel uses both ends of the chord, the divergence at the
remote end and the derivative of the subtracted mass.
D08c (8)–(9) give
$$
 \|\mathcal L G_\iota^*\|_{L^1_{Z^\iota}L^2_x}
       \lesssim_\eta(\beta_Z+\delta)\mathcal E_K .
$$
At any trace the flat average has tails of size
$O_\eta(a_0^2+A_0^{-2})\mathcal E_K$ outside
$a_0\lambda\le|\xi|\le A_0\lambda$. Its transverse component
costs $C_\eta\beta_Z\mathcal E_K$ by spatial curl and time
averaging. D13e (2)–(4) therefore give gradient data
$(w_1,\partial_xw_0)$ up to these errors and $O_\eta(\varepsilon)\mathcal E_K$.
Apply (3) to $(\lambda w_0,iw_1)$ as in D05b (6).
For $G_\iota^*-d\psi_f$ use (4), the current and $\mathfrak S$.
D13e §3 gives
$$
\begin{aligned}
 \mathfrak S&\le C_{\rm band}+\rho_*\mathfrak S,\\
 \rho_*&\le C_\eta\kappa^{3/4}+(1+\kappa^{-1})^{1/4}
 \big(C_\eta(a_0^2+A_0^{-2})+C_{\rm band}(\varepsilon+\delta)\big).
\end{aligned} \tag{7}
$$
Choose $\kappa$, then the band and smooth input plateau
$\chi$, then $\varepsilon,\delta$ so each contribution is
below $1/6$. Thus (6) holds independently of the number of
cells. The single trace comparison is never iterated.
