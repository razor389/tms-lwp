# L48-03 · Independent reading of §9, Comparison waves and their Cauchy data

26 December 2026

**Verdict.** Proposition `prop:waves`, Lemma `lem:wave-lift` and the concluding comparison are supported under the stated inputs. I found no unsupported formula in §9. The extra inequality $\eta_*\le\beta_0^2$ for inversion matters. These results concern a given smooth graph.

I used the article in `review/2026-12-26-publication-07-submitted/`, the shared `../tex/krs.sty` and elementary analysis. After reading the statements I derived the phase and inverse formulas before reading the two proofs. References give file lines in that submission. There is no external import in the argument.

## Quantifiers and inputs

* Use the original graph slices with $y=C_pX$ from geometry.tex 34–78, $|p|\le A_1$ and $Q_p\ge q_1>0$. Take a smooth exact graph on closed $J$, $0<|J|\le1$, $q=dF\in C(J,H^\infty)$, $5/3\le r=1+\gamma\le7/4$ and $E=\sup_J\|q\|_{H^r}$ small (geometry.tex 103–115, 156–168). The coefficient ball gives $Q(P(q)),Q(P(v))\ge3Q_p/4$ and bounded $H_q,U_q,a_q$. Hilbert norms and adjoints use $dx,d\xi$.
* On any closed $I\subseteq J$ of length $d>0$, use $M=2^k\ge1$, $A=\mathsf S_k F$, $v=dA$, $h=F-A$, $\mathcal J=M^{-1}\int_I\Lambda^2$, $D=(Md\mathcal J)^{1/2}$ small, and one $t_*\in I^\circ$ with $d\Lambda(t_*)^2\le2M\mathcal J$. Set $K=\Lambda(t_*)+M\mathcal J$, $R=\Lambda+K$, $\mathcal P_M=1+Md$ (rays.tex 23–111).
* Use $\lambda=2^j\ge\max(2,M)$ and $M\mathcal P_M\le C_0\lambda$. Operators.tex 12–25, 62–95 gives the column and paired bounds on the full space for either sign. The costs are nine scaled amplitude derivatives and ten ordinary derivatives of a smooth multiplier profile for comparison. The latter error is $O(D+\tau)$ with $\tau\lesssim E M^{-(\gamma-1/2)}$ by operators.tex 39–54.
* Fix $0<b_0<b_1<\infty$ and real radial $\vartheta\in C_c^\infty(\mathbb R^3\setminus\{0\})$ equal to one on the closed band. Use a fixed compact annulus containing its entire support. Constants may depend on the band, profile, $C_0$, plane family and fixed graph cutoff. Wave estimates hold for every $f\in L^2_\xi\oplus L^2_\xi$. The lift holds for every $s\in I$ and projected $d_s\in L^2_x\oplus L^2_x$ subject to the inversion inequality. Both time faces are included with inward derivatives. Neither $\mathcal I(q,J)$ nor $(\lambda/M)\mathcal J$ is assumed small. Higher smooth norms need no uniform bound.

## Wave identities and estimates

For $\rho=|\xi|$, $\zeta=\xi/\lambda$, $\eta=\epsilon\xi/\lambda$ take $Y=d\mathcal U$, $V=H_vY$, $S=(\mathbf D^v)^2\mathcal U$, $\mathcal C=(\ell+v)(V)$ at $\eta$. The future direction is $\eta/|\eta|$ for both signs. Positive homogeneity gives
\[
 \Phi_\epsilon=\epsilon\lambda(\mathcal U+h\mathcal C),\qquad
 V=|\eta|\,b_v^{-1}L_v,\qquad L_v=T_v+N_v.
\]
The flat time row is $-\epsilon\rho$ and the spatial row is $\xi$ (rays.tex 132–178, 393–440). Thus $\mathrm i\partial_t$ and $\partial_x$ in waves.tex 17–27 give exactly $-\partial_t\Phi_\epsilon/\lambda$ and $\mathrm i\partial_x\Phi_\epsilon/\lambda$. Differentiation under the integral is local. On compact spacetime sets all needed derivatives are bounded on the fixed frequency support and $f_\epsilon$ is integrable there.

In $d\Phi_\epsilon=d\Psi+C\,dh+h\,dC$, keep the same exponential. Operators.tex 108–139 bounds $(d\Psi-(-\epsilon\rho,\xi))/\lambda$, $C/\lambda$ and $dC/\lambda$ through order nine by $O(E+D),O(1),O(R)$. Indeed $M\partial_\xi$ on label fields is $\epsilon(M\mathcal P_M/\lambda)\mathcal P_M^{-1}\partial_\eta$. Leave $dh,h$ outside the columns. Rays.tex 35–49, 96–105 then gives
\[
 \|\mathcal B_t^0\|\lesssim1,\qquad
 \|\mathcal B_t-\mathcal B_t^0\|
 \lesssim E+D+\Lambda/M+\Lambda R/M^2\lesssim E+D.
\]
This verifies waves.tex 44–79 without expanding $e^{\mathrm i h C}$ or differentiating the auxiliary normalization of $h$.

For the principal defect, set $P'=Y+\mathcal C\,dh$. Pairing $\mathcal E_v V=\mathcal E_q V-Z(Vh)$ with the true tangent plane and normal gives
\[
 H_qP'=V-(Vh)U_q,\qquad H_q(P',P')=-a_q^2(Vh)^2 .
\]
The ambient vector is null and the removed normal has positive squared length (geometry.tex 82–101). Differentiating $\mathcal C$ and using $\mathbf D^v_\alpha V=H_v S_{\alpha\cdot}$ gives
\[
 \partial_\alpha\mathcal C=S_{\alpha U_v}+a_v^2 A_{\alpha V},
 \qquad d\mathcal C(V)=a_v^2 A_{VV},
\]
since $S(V,\cdot)=0$. With $\widetilde{\mathcal U}=\mathcal U+h\mathcal C$ my expansion gives
\[
\begin{aligned}
 H_q(d\widetilde{\mathcal U},d\widetilde{\mathcal U})
 &= -a_q^2(Vh)^2+2h a_v^2 A_{VV}
    -2h(Vh)d\mathcal C(U_q)+h^2H_q(d\mathcal C,d\mathcal C),\\
 \square_{\mathbf g}\widetilde{\mathcal U}
 &=H_q^{\alpha\beta}
    (S_{\alpha\beta}+2\partial_\alpha h\,\partial_\beta\mathcal C
                            +h\,\partial_{\alpha\beta}\mathcal C).
\end{aligned}
\]
In the trace, $\partial^2\mathcal U=S+\mathcal C\partial^2 A$ combines with $\mathcal C\partial^2h$ to give $\mathcal C\partial^2F$ of zero $H_q$ trace. This requires exactness only on the true graph. The two identities have degrees two and one in positive radial scaling. The factor $\lambda^{-1}$ in the wave therefore yields the coefficients $-\lambda,\mathrm i\epsilon$ in waves.tex 81–93. This verifies the extension of rays.tex 469–479 off the unit sphere.

For the pure time jet, differentiating the vertical identity gives $a_v^2 V^\rho\partial_{\alpha\beta\rho} A$ plus terms of size $O(MK+R^2)$ through nine scaled derivatives. Indeed rays.tex 284–291, 456–466, 491–514 controls $\partial_t S$ by transport using one further spatial derivative, and $R/M\lesssim1$. Every third derivative of $A$ with a spatial index costs $O(M\Lambda)$. The exceptional term is $a_v^2 V^0\partial_t^3 A$ only for $\alpha=\beta=0$. It uses $\partial_t^3 A=\mathsf S_k\partial_t^2 q_{\rm t}$. Sources.tex 29–119 differentiates the exact evolution before cutting off. For $0<E_t\le1$, the split at $\mu_*=M^{3/2}E_t^{-3}$ gives $M^{1/2}\Lambda E_t\mu_*^{1/3}=M\Lambda$ and $M^3 E_t^2\mu_*^{-4/3}=M E_t^6$ even for returns to $M=1$. Zero slope on the slice makes both terms zero. Thus $\partial_t^3 A$ can be taken outside the column at cost $O(M(\Lambda+E^6))$.

Apply operators.tex 79–95 after extracting all $q$ coefficients, $h,dh$ and this pure time jet. The four principal terms cost, respectively,
\[
 C\lambda\left(\frac{\Lambda^2}{M^2},\
 \frac{\Lambda^2}{M^2},\ \frac{\Lambda^2R}{M^3},\
 \frac{\Lambda^2R^2}{M^4}\right)
\]
in operator norm. The second uses the contraction with $V$ before taking derivatives, so it costs no $\Lambda K$ term. The trace costs $O(K+\Lambda R/M+\Lambda(\Lambda+E^6)/M)$. This recovers waves.tex 95–160 on every output. Integrating uses
\[
 \int_I \lambda\Lambda^2/M^2=(\lambda/M)\mathcal J,\quad
 dK\le\sqrt2 D+D^2,\quad
 \int_I\Lambda R/M\lesssim\mathcal J,\quad
 \int_I E^6\Lambda/M\le E^6D/M.
\]
The third estimate is Cauchy–Schwarz using $\int_I R^2\lesssim M\mathcal J$. Since $\lambda\ge M$, these imply the claimed source bound.

Restriction to increasing balls gives strongly measurable $L^2_x$ source by local continuity and pointwise $L^2$ convergence. The complex one-form $d\psi_f$ is locally $C^1$, finite in $L^2$ on each slice, with $\mathfrak L(d\psi_f)=(\square_{\mathbf g}\psi_f,0)$. Thus energy.tex 24–45, 84–120 gives strong continuity of the gradient up to both faces. The mass $\mathcal I(q,I)$ is finite by smoothness (geometry.tex 170–178, 342–353). Its size never enters the wave bound. Integrating the continuous velocity against compact tests yields equality in $L^2_x$ with $\psi_f(t)-\psi_f(s)$, since each $\psi_f(t)$ is in $L^2_x$. Together these give $C(I,H^1_x)\cap C^1(I,L^2_x)$ as in waves.tex 162–176.

## Both traces and all returns

For waves.tex 179–235 first replace the two column factors with their flat amplitudes, keeping the corrected phases. The operator cost is $O(E+D)$ by the two bounds above and the adjoint norm identity. The direct sum gives only equal-sign products, each with smooth profile
\[
 G_\epsilon=\vartheta^2(1,\epsilon|\zeta|,\mathrm i\zeta)^T
                                     (1,\epsilon|\zeta|).
\]
Compact spatial tests justify the kernel identity by Fubini. Applying operators.tex 398–416 separately before summing gives
\[
 \mathcal M=2\vartheta^2
 \begin{pmatrix}1&0\\0&|\zeta|^2\\\mathrm i\zeta&0\end{pmatrix}
\]
up to operator error $\eta_*=C_\vartheta(E+D)$. The cancellation of odd entries occurs in the multipliers. No sharp projector is differentiated.

Put $P_s=\Pi_2\mathcal A_s$. On $\operatorname{ran}\Pi_2$, $\mathcal G_s=P_sP_s^*=2D_0^2+R_s$ with $\|R_s\|\le\eta_*$. Consequently $\mathcal G_s\ge\beta_0^2 I$ if $\eta_*\le\beta_0^2$, including equality. Coercivity gives closed range and self-adjointness gives dense range there. For $y=\mathcal G_s^{-1}d_s$ the solution $P_s^*y$ is orthogonal to the kernel of $P_s$ and has squared norm $\langle d_s,y\rangle\le\beta_0^{-2}\|d_s\|^2$. This proves unique minimum norm. The first projected row commutes with spatial differentiation on $H^1$, giving exactly $\partial_x w_0$ after division by $\lambda$.

Left multiplication by $D_0^{-2}$ yields
\[
 (2I+D_0^{-2}R_s)y=D_0^{-2}d_s,\qquad
 2\|y\|\le\|D_0^{-2}d_s\|+\|y\|.
\]
This uses only $\|D_0^{-2}R_s\|\le1$, with no commutation. Since $\mathcal M(D_x/\lambda)y$ is band supported, the full product error bounds $(1-\Pi_5)\mathcal B_sP_s^*y$ by $\eta_*\|D_0^{-2}d_s\|$, including the ball and arbitrarily high returns (waves.tex 237–255).

The change $(\epsilon,\xi)\mapsto(-\epsilon,-\xi)$ fixes $\eta$ and reverses $\Phi_\epsilon$. Conjugation with this change is an isometry on inputs. It acts on data by $(d_1,d_2)\mapsto(\overline d_1,-\overline d_2)$ because the velocity carries $\mathrm i$. Real even profile and band preserve the symmetry. Real data are fixed, hence the unique minimizing input is fixed and the wave is real on $I$. Removing the harmless $\mathrm i$ in the error norm and using $\|D_0^{-2}\|\le\beta_0^{-2}$ proves waves.tex 257–280. Restricting the source integral to either side of $s$ keeps the original parameters, with no relaunch.

## Attempts to break the estimates

* On every admissible affine graph $\phi=c_0+p\cdot X$, $q=0$, $Q=Q_p>0$ and the constant flux has zero divergence. The phases are $x\cdot\xi-\epsilon(t-t_*)\rho$. On the band the exact minimum lift is
  \[
  f_\epsilon(\xi)=\tfrac12 e^{\mathrm i\epsilon(s-t_*)\rho}
       \left(\widehat d_{s,1}+\epsilon|\zeta|^{-1}\widehat d_{s,2}\right),
  \]
  zero elsewhere. The error vanishes, including for either face. Removing one sign leaves rank one. With $d_{s,1}=0$ and unit second row concentrated near the inner edge, the norm tends to $1/(\sqrt2 b_0)$. This rules out band-independent inversion down to zero, which §9 avoids.
* At $p=0$, $F=H(x\cdot\omega-t)$ has $Q=1$ and solves the equation by nullity. Spatial smoothing preserves the profile direction. For $\eta$ a positive multiple of $\omega$, $Vh=\mathcal C=S=0$ in the launch family, and both errors vanish for the corresponding signed frequencies. This is a local identity test. A nonconstant profile lacks the global $L^2$ slope required here.
* As a numerical time concentration test take $\Lambda=L$ on a portion of length $a\ll d$ and zero elsewhere. An allowed launch lies outside the burst, giving $D=L\sqrt{da}$ and $dK=D^2$. A launch at the peak would cost $dL=D\sqrt{d/a}$. This explains why the prescription time $s$ can be arbitrary only with the original launch retained in this proof. The model makes no assertion of realization by an exact graph.

## Scope and editorial points

No mathematical repair is needed in §9. I would define $D_x=-\mathrm i\partial_x$ at operators.tex 89 and specify “the mass $\mathcal I(q,I)$” at waves.tex 173. The signs and the continuity argument already determine the intended meanings.

The first subsequent dispersive estimate suggested by introduction.tex 156–162 remains outside the submitted proof. For example, writing $T_\epsilon(t)=\mathcal T_1^\epsilon[\vartheta(\xi/\lambda)]$ at time $t$, the distinct-time test is
\[
 \|T_\epsilon(t)T_\epsilon(t')^*\|_{L^1_x\to L^\infty_x}
 \lesssim_\vartheta \lambda^3(1+\lambda|t-t'|)^{-1}.
\]
The equal-time product in §9 does not establish this bound. The manuscript explicitly defers dispersion and the transfer to one-forms (introduction.tex 212–217).

## Submitted sources

SHA-256 on the raw files. TeX paths are relative to the submitted directory. The final row is the shared style file.

| Source | SHA-256 |
|---|---|
| `main.tex` | `ff096122533338b1e0dd3a73aad72cd1da1bffefefd6554e536f3925cd598da1` |
| `references.tex` | `8a60e3f5ec123c01beb0ac3c776070a633a9c88b291ad20fd6949343d80584e0` |
| `sections/energy.tex` | `64824fcc7b0689e2a6d83305e36bb3a06b30ea88ab387385fd60ec0198e9a15a` |
| `sections/geometry.tex` | `13622645d6242a7455ba0a327ca405a9aaa0d4b455ebdf43a0b345541a9a6596` |
| `sections/introduction.tex` | `5f2c8b601103d9ae2f3ff967b225d6b24abee21e25b6491c5a11c33dcb7c0c9d` |
| `sections/operators.tex` | `760751259d08582aa157692711c7504ed2bcde09a88d3dd3ea4ca610dfe5892c` |
| `sections/propagation.tex` | `45392886b5482e7221304b1301b251859432b79a8c92c3499c1aa18deadac8f6` |
| `sections/rays.tex` | `bcadc91bee7b64fc6390b3408f0d78a43c932826e74746f2ef0c29d20c090b77` |
| `sections/reconstruction.tex` | `49dc7541bda3abcc341a08f514cea27f4c600031bebf4c3bf44216a98d775c29` |
| `sections/sources.tex` | `f56409f9d2c002f9a96a6d311ff1bb7f76259c1ea343e0382b8fd8d294e517e8` |
| `sections/theorem.tex` | `7ba10fd038443a8b655a84c0c338331f445cf6fda581f947d3665a1cfb7576ff` |
| `sections/traces.tex` | `651a0d6ca84714419324aa1beb1823f8b0da3c630dc177e7600c29d88f2f89b6` |
| `sections/waves.tex` | `c76c1bf497d335bfebc56df5d7c601c98cc3c4760e51741c915cfa71f4d6f746` |
| `krs.sty` | `96d39b73944df059ca36d66e46d170d6d7564a3b3a6dcbe2f4e1a8b660b305f0` |

## Separate check of the live edits

After completing the submitted review I compared the live article in `publication/`. Only two files differ. Operators.tex (399f9eafdd49) defines $D_x=-\mathrm i\partial_x$ after `eq:op-pair`, consistent with the positive exponential. Waves.tex (0c67af3d07ac) identifies $\mathcal I(q,I)<\infty$ from the smooth class after applying `lem:energy`. Indeed spatial Bernstein bounds $\mathcal I(q,I)$ by $C|I|\sup_I\|q\|_{H^2}^2$ for this finiteness check alone. Both edits address the observations above and preserve the estimates.
