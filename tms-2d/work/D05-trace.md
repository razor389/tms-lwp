# D05b · Comparison with the flat trace

22 December 2026 · [Operator bound](D05-weight.md) · [D01a](D01-waves.md) · [One-forms](D01-forms.md)

## 1. The difference amplitude

Keep D05a (2)–(4) and assume the first inequality of D05a (1).
In this part we prove the second inequality and check the application
at a common arbitrary trace time. As before $\eta_0=\varepsilon+\delta$.
For $G$ smooth and supported in a fixed rescaled annulus, put
$$
 A_G(x,y,w,J,\xi)=G(\xi/\lambda)
      -G\big((\xi+B_c)/\lambda\big)\det(I_2+\partial_\xi B_c).
$$
This is the amplitude of D05a (5) for $g(\xi)=G(\xi/\lambda)$ when
$w=z_y$ and $J=J_h$. Keep $w,J$ independent for now. The support in
$\xi/\lambda$ remains in a fixed enlarged annulus by the two-sided
bound for $\Xi_{w,J}$ of D05a §3.

Let $[\,\cdot\,]_k$ use D05a §1 with $J$ a parameter. On that annulus
$$
 [B_c/\lambda]_{10}+[\partial_\xi B_c]_{10}
       \lesssim\eta_0+\rho+|J| . \tag{1}
$$
For the mixed matrix of $U$ the ten derivatives in D05a (2) suffice.
For the segment term involving $C_{\rm ph}$ one needs the same ten
derivatives of $M^{-1}\partial_x\partial_\xi C_{\rm ph}$. This accounts
for the eleventh derivative in D05a (2), which always has at least
one spatial slot. The $J$ term takes at most ten derivatives of
$\partial_\xi C_{\rm ph}$. The factor $B_c/\lambda$ follows by Euler's
identity since $[\xi/\lambda]_{10}\lesssim1$. Each endpoint derivative
on the segment average has coefficient in $[0,1]$.

At $J=0$ use the mean value formula from $G(\xi/\lambda)$ and expand
the determinant about identity. For $J$ derivatives use the affine
dependence in D05a (4). The product and chain rules give
$$
\begin{aligned}
 [A_G|_{J=0}]_{10}&\lesssim_G\eta_0+\rho,\\
 [\partial_J^\alpha A_G]_{10}&\lesssim_G 1\qquad(1\le|\alpha|\le3),\\
 \sup|(M\partial_\xi)^\beta\partial_J^\alpha A_G|
       &\lesssim_G 1\qquad(|\alpha|=4,\ |\beta|\le3).
\end{aligned} \tag{2}
$$
The bounds are uniform for $J$ in the small ball. Thirteen ordinary
derivatives of $G$ suffice. This calculation uses the forward change
of variables. No derivative of its inverse with a spatial endpoint
held fixed is required.

## 2. Restoring the gradient on the chord

Taylor expand in $J$ through degree three at zero and take $J=J_h$.
For the constant term use the first line of (2) and D05a (1).
For each monomial of degree $k=1,2,3$ use the Fourier representation
D05a (8) of its $k$ factors. For each choice of modulation parameters
the operator is the composition of a spatial modulation, the paired
operator for a Taylor coefficient and another spatial modulation.
Both modulations are isometric on $L^2_x$ and no output band is
specified. The coefficient measures have product mass bounded by
$C\rho^k$. Thus the polynomial costs at most
$C_G(\eta_0+\rho+\rho^2+\rho^3)$ in operator norm.
One may do this calculation on finite spatial boxes before exhausting
the plane.

Substitute the actual $z_y,J_h$ into the integral remainder $R_G$.
Since these variables are independent of frequency,
$$
 \sup_{|\alpha|\le3}|(M\partial_\xi)^\alpha R_G|
      \lesssim_G\rho^4 . \tag{3}
$$
For $x\ne y$ let $r=|x-y|$, $\omega=(x-y)/r$ and
$D=M\omega\cdot\partial_\xi$. The phase difference is
$(x-y)\cdot(\xi+B_h)$, so
$$
 v=\frac{D(\Phi(x,\xi)-\Phi(y,\xi))}{Mr}
  =\omega\cdot(I_2+\partial_\xi B_h)\omega\ge\tfrac12,\qquad
 |D^k v|\lesssim1\quad(0\le k\le3).
$$
The derivative bounds follow from (1) evaluated after frequency
differentiation. When $Mr\ge1$, integrate by parts three times with
$D/(iMr v)$. When $Mr<1$ integrate absolutely. The kernel and its
Schur bound satisfy
$$
\begin{aligned}
 |K_R(x,y)|&\lesssim_G\rho^4\lambda^2(1+M|x-y|)^{-3},\\
 \|K_R\|_{2\to2}
   &\lesssim_G\rho^4\lambda^2 M^{-2}
    \lesssim_G\varepsilon^4 M^{-1/3} .
\end{aligned} \tag{4}
$$
Indeed $\lambda^2/M^3\in\{1,2,4\}$ and the spatial integral of the
decay factor costs $C M^{-2}$. This includes $M=1$.
Since $\rho\lesssim\varepsilon$, this proves D05a (1).

## 3. The two signed columns

For the remaining sections we also use D01a (2), (7) and the other
lines of (8) through order ten. Keep the common anchor $t_*$ of D01a
fixed. With $f=(f_+,f_-)\in L^2_\xi\oplus L^2_\xi$ and $\chi$ a real
smooth radial annular cutoff, set
$$
\begin{aligned}
 \psi_f(t,x)&=\frac{1}{2\pi\lambda}\sum_{\sigma=\pm1}
       \int e^{i\Phi_\sigma(t,x,\xi)}\chi(\xi/\lambda) f_\sigma(\xi)\,d\xi,\\
 \mathcal A_t f&=(\lambda\psi_f,i\partial_t\psi_f)(t),\qquad
 \mathcal B_t f=(\mathcal A_t f,\partial_x\psi_f(t)).
\end{aligned}
$$
The column of $\mathcal B_t$ in the normalization of D05a (10) is
$\chi(1,-\partial_t\Phi_\sigma/\lambda,i\partial_x\Phi_\sigma/\lambda)^T$.
For $\zeta=\xi/\lambda$ keep the true exponential and replace the
column by $\chi(1,\sigma|\zeta|,i\zeta)^T$. To estimate the error use
$$
 d\Phi_\sigma=dU+C_{\rm ph}\,dh+h\,dC_{\rm ph} .
$$
In D05a (10) the three relevant seminorms are those of
$(dU-(-\sigma|\xi|,\xi))/\lambda$, $C_{\rm ph}/\lambda$ and
$dC_{\rm ph}/\lambda$, bounded by $C\eta_0,C,C E_1(t)$ respectively.
The two multipliers $dh,h$ act on the output. Thus the column change
has operator norm
$$
 \lesssim_\chi \eta_0+\|dh\|_\infty+\|h\|_\infty E_1(t)
 \lesssim_\chi \eta_0
$$
since $E_1/M\lesssim\varepsilon M^{-1/3}+\delta M^{-1/2}$.
This proves uniform boundedness and permits replacement in each factor
of $\mathcal B_t\mathcal A_t^*$.

The input is a direct sum. Consequently this product has only equal-sign
pairs. For one sign the amplitude in the comparison of §§1–2 is
$$
 \chi^2\begin{pmatrix}
 1&\sigma|\zeta|\\
 \sigma|\zeta|&|\zeta|^2\\
 i\zeta&i\sigma|\zeta|\zeta
 \end{pmatrix}.
$$
The odd entries cancel after comparing each sign to the flat multiplier.
We obtain at every time, including both faces,
$$
\begin{aligned}
 \|\mathcal B_t\|_{2\to2}&\lesssim_\chi1,\qquad
 \|\mathcal B_t\mathcal A_t^*-\mathcal M(D_x/\lambda)\|_{2\to2}
     \lesssim_\chi\varepsilon+\delta,\\
 \mathcal M(\zeta)&=2\chi(\zeta)^2
       \begin{pmatrix}1&0\\0&|\zeta|^2\\i\zeta&0\end{pmatrix}.
\end{aligned} \tag{5}
$$
On the affine graph $q=0$ this matrix is exact since the signed phases
reduce to the flat phases. The reversed product
$\mathcal A_t^*\mathcal A_t$ would include mixed signs.

## 4. What is inverted

Fix $0<c_1<c_2<\infty$, take $\chi=1$ on $c_1\le|\zeta|\le c_2$,
and let $\Pi$ be the sharp projection of trace data onto this band.
Set $D_0=\operatorname{diag}(1,|D_x|/\lambda)$ there.
For any band data $d=(d_0,d_1)$ and any selected time $t$, take
$f=\mathcal A_t^*(2D_0^2)^{-1}d$. Then
$$
 \|f\|_2\lesssim\|d\|_2,\qquad
 \|\mathcal B_t f-(d_0,d_1,\partial_x d_0/\lambda)\|_2
     \lesssim(\varepsilon+\delta)\|d\|_2 . \tag{6}
$$
Indeed multiply the matrix in (5) by the band inverse. The norm of the
error is on the entire spatial plane with no final projection. In D01b
§6 the data are $d=(\lambda w_0,iw_1)$, so (6) gives the desired
comparison with $\partial_x w_0$ in the spatial rows. All constants
here may depend on the band and on $\chi$.

For exact equality on the projected top two rows, replace $2D_0^2$
by $\Pi\mathcal A_t\mathcal A_t^*\Pi$ on the band. This is an
$O_\chi(\varepsilon+\delta)$ perturbation of $2D_0^2$. Fix the band
and cutoff first and then take the smallness parameters so the product
of this error with the flat inverse has norm below $1/2$. The Neumann
series gives a uniform inverse and the resolvent identity bounds its
difference from the flat inverse by $O_{\chi,c_1,c_2}(\varepsilon+\delta)$.
Thus (6) persists and $\Pi\mathcal A_t f=d$. This does not give a
uniform inverse down to $\zeta=0$. Throughout, the sharp projection is
on the physical trace data and the input cutoff $\chi$ is smooth.

**A sharp symbol test.** In the abstract fixed-time hypotheses take
$U=(1+\tau)x\cdot\xi$ with small $\tau>0$ and $h=C_{\rm ph}=0$.
The resulting paired operator for $G$ is the multiplier
$(1+\tau)^{-2}G(\zeta/(1+\tau))$. If $G$ were the indicator of
$1\le|\zeta|\le2$, the error relative to $G(\zeta)$ would have
absolute value one throughout $1<|\zeta|<1+\tau$. Thus the
comparison of smooth symbols cannot be replaced by the corresponding
assertion for a sharp cutoff using just the fixed-time hypotheses.
The dilation is a symbol test, with no claim about the evolution
from the optical anchor.

## 5. The associated wave error

For completeness check the $L^1_I L^2_x$ conclusion in D01a §6 under
its stated phase and derivative inputs. The future unit-frequency
phase has $V=H_{da}du$, $c=(\ell+da)(V)$ and
$S=\mathbf D_a^2 u$ on the coarse graph.
The ambient null vector $E_{da}V$ has pairing $-a_q Vh$ with the
normal to the true graph. Its tangent projection has dual covector
$du+c\,dh$ and norm squared $-a_q^2(Vh)^2$.
Since $d(u+hc)=du+c\,dh+h\,dc$, putting $H=H_q$ gives
$$
\begin{aligned}
 H(d\widetilde u,d\widetilde u)
 &=-a_q^2(Vh)^2+2hH(du+c\,dh,dc)+h^2H(dc,dc),\\
 \square_{\mathbf g}\widetilde u
 &=H^{\alpha\beta}(S_{\alpha\beta}
       +2\partial_\alpha c\,\partial_\beta h)+h\square_{\mathbf g}c .
\end{aligned}
$$
For the last line $\partial^2 u=S+c\partial^2 a$ by the coarse
Christoffel formula. Harmonicity on the true graph cancels the trace
of $c\partial^2(a+h)$. No equation for the trace of $\partial^2 a$
by itself is used.

On sign $\sigma$, evaluate at $\omega=\sigma\xi/|\xi|$. The two lines
acquire factors $|\xi|^2$ and $\sigma|\xi|$ respectively. The wave
multiplier on the exponential is
$-H(d\Phi_\sigma,d\Phi_\sigma)+i\square_{\mathbf g}\Phi_\sigma$.
On the annulus the order-ten seminorms of $du,V,c$ are bounded by
a constant, those of $dc,\partial^2c,S$ by $CE_1,CME_1,CK$
respectively. These are D01a (8) and the scaled derivatives of
$H_{da}$ from D01a (2). Passing from homogeneous labels to the sphere
uses $\lambda/|\xi|$ on the annulus with bounded scaled derivatives.
Put $H_q,a_q,h,dh$ outside the operators as spatial multipliers.
For $\alpha=\|dh\|_\infty+M\|h\|_\infty$, D05a (10) and the
$\lambda^{-1}$ in $\psi_f$ give
$$
 \|\square_{\mathbf g}\psi_f(t)\|_2
 \lesssim_\chi \left[
  \lambda\left(\alpha^2+\alpha E_1/M+\alpha^2 E_1^2/M^2\right)
       +K+\alpha E_1\right]\|f\|_2 . \tag{7}
$$
Use the D01a §2 budgets
$$
\begin{aligned}
 X_I&=\int_I(B+\varepsilon)^2dt\lesssim\delta\lambda^{-1/3},\qquad
 D_1=(M|I|X_I)^{1/2}\lesssim\delta,\\
 \int_I\alpha^2dt&\lesssim X_I/M,\qquad
 \int_I E_1^2dt\lesssim M X_I,\qquad
 |I|K\lesssim D_1+D_1^2 .
\end{aligned}
$$
Cauchy–Schwarz gives $\int_I\alpha E_1dt\lesssim X_I$.
Since $\sup_I E_1/M\lesssim1$ and $\lambda^{2/3}/M\le2$,
integration of (7) yields
$$
 \|\square_{\mathbf g}\psi_f\|_{L^1_I L^2_x}
     \lesssim_\chi (\lambda X_I/M+D_1+D_1^2+X_I)\|f\|_2
     \lesssim_\chi\delta\|f\|_2 .
$$
For fixed smooth graph and cutoff the integrand before integration
in $\xi$ has locally bounded spacetime derivatives through order two
apart from the $L^1_\xi$ input $\chi f_\sigma$. This justifies
differentiation also for $L^2$ data and one-sided derivatives at faces.

All conclusions here are on a single slab. Partitioning a larger
interval by masses $\delta\lambda^{-1/3}$ of $(1+B^2)dt$ would use
at most $1+\delta^{-1}\lambda^{1/3}(|J|+\mathcal I(J))$ pieces on $J$.
The estimate of an individual trace inverse provides no bound on
products of those inverses. The angular and spacetime estimates in
D01a §§7–8 remain separate.
