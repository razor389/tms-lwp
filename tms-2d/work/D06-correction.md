# D06c · The correction and its derivatives

22 December 2026 · [Flow](D06-flow.md) · [Operator requirements](D05-audit.md)

## 1. The first label derivative

Retain D06a–b, in particular $P=1+Md_I$ and
$|\,\cdot\,|_{\le k}$ for derivatives in $M^{-1}\partial_x$ and
$P^{-1}\partial_\eta$. We first take one unscaled derivative in
$\eta$. Euler's identity and D06b (5) give
$$
\begin{aligned}
 Y_{\rm sp}&=(B^*)^T\eta,\qquad
 \partial_\eta Y=(-B^*w,\ B^*),\\
 \partial_\eta\mathcal C&=B^*(U_v^{\rm sp}-U_v^0w),
 \qquad v=da .
\end{aligned} \tag{1}
$$
In the second identity the label index runs over rows. In the last
one $\mathcal C=Y(U_v)$ and $U_v$ is independent of $\eta$.
All expressions on the right have bounded scaled derivatives
through every fixed order.

More precisely, $|v|_{\le k}\lesssim_k\varepsilon$ by the spatial
cutoff, and $|Y_{\rm sp}-\eta|_{\le k}\lesssim_k\Delta_1$ by (1).
With $e_\eta=\eta/|\eta|$, the root and velocity formulas in D06b (2) give
$$
 |Y-(-|\eta|,\eta)|_{\le k}
 +|w-e_\eta|_{\le k}\lesssim_k\varepsilon+\Delta_1 .
$$
At fixed $v$, the first derivative in $\eta$ of
$w$ is the derivative of the velocity function in its momentum
variable times $(B^*)^T$. The momentum is within $O(\Delta_1)$
of $\eta$ and the derivative of the function is smooth on an
enlarged annulus. Therefore
$\|w-\omega\|_{C^1_\omega}\lesssim\varepsilon+\Delta_1$ on the
circle, with no factor $P$.

## 2. Two spacetime derivatives

For $J=\partial^2 a$, D06b (4) reads
$$
 d\mathcal C=S(U_v,\cdot)+a_v^2J(V,\cdot).
$$
Consequently
$$
 |d\mathcal C|_{\le k}\lesssim_k E_1,\qquad
 |\partial^2\mathcal C|_{\le k}\lesssim_k M E_1 . \tag{2}
$$
For the second inequality write
$\partial_t S=-w\cdot\partial_x S+\mathcal T S$.
The first term costs $C_k M K$ by D06b (1) through order $k+1$.
The coordinate equation of D06b §3 gives
$|\mathcal T S|_{\le k}\lesssim_k E_1^2$.
For spatial directions use $|\partial_x S|_{\le k}\lesssim_k MK$.
All first spacetime derivatives of $v,V$ cost $C_k E_1$ by D06a
(2) and D06b (4), and $\partial J$ costs $C_k MA$, including
$\partial_t J_{00}$. Differentiating the formula for $d\mathcal C$
therefore costs $C_k(MK+MA+E_1^2)\lesssim_k ME_1$ for every pair
of indices. This proves (2) also for two time slots.

An unscaled label derivative of $d\mathcal C$ needs more care.
Applying $P$ to the entire first estimate in (2) would give $PE_1$.
Instead differentiate the identity itself. The factors $U_v,a_v,J$
carry no label. Equation (1) gives $|\partial_\eta V|_{\le k}\lesssim_k1$,
and D06b (1) gives $|\partial_\eta S|_{\le k}\lesssim_k PK$.
Thus
$$
 |\partial_\eta d\mathcal C|_{\le k}
 \lesssim_k PK+A\lesssim_k M(\varepsilon+\delta),\qquad
 \frac{PK}{M}=\frac{K}{M}+d_I K . \tag{3}
$$
Use D06a (7) in the last step. This argument only multiplies
the uniform Hessian bound by $P$. It does not require a pointwise
bound on $d_I A(t)$.

Alternatively differentiate the last line of (1) in spacetime.
The derivative of $B^*$ costs $O_k(M\Delta_1+E_1)$ since
$\partial_t B^*=-w\cdot\partial_x B^*-B^*G$.
Together with $|\partial w|_{\le k}\lesssim_k E_1$ this
reproduces the final bound in (3).

On the unit circle set $c=\mathcal C|_{\mathbb S^1}$ and
$\widetilde u=u+h c$. For the correction we now have
$$
 \|d(hc)\|_{L^\infty_x C^1_\omega}
 \lesssim\|dh\|_\infty+M\|h\|_\infty
 \lesssim\min(M^{-1/2}B,\varepsilon M^{-1/3}). \tag{4}
$$
This follows from $d(hc)=c\,dh+h\,dc$, (1)–(3) and D06a (2).
The differential on the left includes time.

## 3. The ambient projection and the two defects

For this calculation use the unit label and $V=H_{da}du$,
$S=\mathbf D_a^2 u$. Since $q=v+dh$, the coarse null vector
in ambient coordinates admits the two expressions
$$
 E_v V=E_q V-Z\,Vh=E_q(V-U_q Vh)-a_q(Vh)\nu_q .
$$
Here $Z$ is the ambient unit vertical. Pairing the vector with
$E_q$ gives $du+c\,dh$ because its pairing with $Z$ is $c$.
Its normal has positive squared norm $a_q^2(Vh)^2$. Thus
$H_q(du+c\,dh,du+c\,dh)=-a_q^2(Vh)^2$.
Restoring $h\,dc$ yields
$$
\begin{aligned}
 H_q(d\widetilde u,d\widetilde u)
 &=-a_q^2(Vh)^2+2hH_q(du+c\,dh,dc)+h^2H_q(dc,dc),\\
 \square_{\mathbf g}\widetilde u
 &=H_q^{\alpha\beta}(S_{\alpha\beta}
              +2\partial_\alpha c\,\partial_\beta h)
                       +h\square_{\mathbf g}c .
\end{aligned} \tag{5}
$$
For the second line use $\partial^2 u=S+c\partial^2a$. The
two remaining traces with coefficient $c$ combine into
$c H_q^{\alpha\beta}\partial_{\alpha\beta}(a+h)=0$ by the exact
equation. Only the true metric has been used to take the wave trace.

## 4. Both signs and the fixed-time estimate

Let $\sigma=\pm1$, $\eta=\sigma\xi/\lambda$ on a fixed annulus
in $\xi/\lambda$. Use the signed phase and correction
$$
 U=\sigma\lambda\mathcal U(t,x,\eta),\qquad
 C_{\rm ph}=\sigma\lambda\mathcal C(t,x,\eta),\qquad
 \Phi_\sigma=U+h C_{\rm ph}.
$$
Positive homogeneity identifies these with the phases of D01a.
Write $[\,\cdot\,]_k$ for total order at most $k$ in
$M^{-1}\partial_x,M\partial_\xi$ on any fixed enlarged annulus.
The first derivatives $\partial_\xi\partial_x U$ and
$\partial_\xi C_{\rm ph}$ equal $B^*$ and $\partial_\eta\mathcal C$
in label-first order, since the two signs cancel. Each subsequent
frequency derivative uses
$$
 M\partial_\xi=\sigma\frac{MP}{\lambda}P^{-1}\partial_\eta,
 \qquad \frac{MP}{\lambda}\lesssim1.
$$
Consequently, at each time and every fixed order $k$,
$$
\begin{aligned}
 [\partial_\xi\partial_x U-I_2]_k+
 [(dU-(-\sigma|\xi|,\xi))/\lambda]_k&\lesssim_k\varepsilon+\delta,\\
 [\partial_\xi C_{\rm ph}]_k+[C_{\rm ph}/\lambda]_k&\lesssim_k1,\\
 [dC_{\rm ph}/\lambda]_k+
 M^{-1}[\partial^2 C_{\rm ph}/\lambda]_k&\lesssim_k E_1,\\
 [\mathbf D_a^2 U/\lambda]_k&\lesssim_k K .
\end{aligned} \tag{6}
$$
These are D01a (8). The first label derivatives with purely
spatial words are homogeneous of degree zero, hence controlled on
all $\xi\ne0$. Higher frequency derivatives are used on annuli.

## 5. Inputs for the operator argument

The extra derivative for the flat comparison is supplied by (3),
$$
 [M^{-1}\partial_x\partial_\xi C_{\rm ph}]_{10}
 \lesssim\varepsilon+\delta .
$$
The weaker order-one bound needed for D05b also follows
from (6) at order eleven. The original D05c pair calculation can
take seventeen scaled spatial derivatives of $\partial_\xi C_{\rm ph}$.
In deriving (2) and (3) through order ten we used D06b (1)
through order eleven. In particular the second time derivative
in the wave error is covered by the same induction.

**Consequence with D05.** The tail in D06a (2) and the phase in (6)
supply the inputs for D05a–b. With the fixed real smooth radial annular
cutoff $\chi$ and $f\in L^2_\xi\oplus L^2_\xi$, take
$$
\begin{aligned}
 \psi_f&=(2\pi\lambda)^{-1}\sum_{\sigma=\pm1}
     \int e^{i\Phi_\sigma}\chi(\xi/\lambda)f_\sigma(\xi)\,d\xi,\\
 \mathcal A_t f&=(\lambda\psi_f,i\partial_t\psi_f)(t),\qquad
 \mathcal B_t f=(\mathcal A_t f,\partial_x\psi_f(t)).
\end{aligned}
$$
The amplitude is constant in spacetime. D05b (5) and §5 give
the first three estimates of D01a (1) on this slab,
$$
\begin{aligned}
 \sup_I\|\mathcal B_t\|_{2\to2}&\lesssim_\chi1,\\
 \sup_I\|\mathcal B_t\mathcal A_t^*-\mathcal M(D_x/\lambda)\|_{2\to2}
  &\lesssim_\chi\varepsilon+\delta,\\
 \|\square_{\mathbf g}\psi_f\|_{L^1_I L^2_x}
  &\lesssim_\chi\delta\|f\|_2,\qquad
 \mathcal M(\zeta)=2\chi(\zeta)^2
       \begin{pmatrix}1&0\\0&|\zeta|^2\\ i\zeta&0\end{pmatrix}.
\end{aligned} \tag{7}
$$
Here $D_x=-i\partial_x$. The trace estimates include low output and
every time, with a single anchor. Projection onto a data band inside
the plateau of $\chi$ enters only the inversion in D05b §4.
The operator argument there is essential for (7).

Cutting a larger interval $J_0$ at successive masses
$\delta\lambda^{-1/3}$ of $(1+B^2)dt$ costs at most
$1+\delta^{-1}\lambda^{1/3}(|J_0|+\mathcal I(J_0))$ pieces.
This count is insensitive to the number of bursts. No estimate of
products of inverses follows from (7). The next missing calculation
in the independent review is D01a (10), the length of an angular
sublevel set for this same $\widetilde u$.
