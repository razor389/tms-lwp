# L47-03 · Independent article review of §8

26 December 2026

**Proposition 21 is supported under the stated inputs.** I found no unsupported inference in (8.1)–(8.19). The first possible overextension is to insert the full error of (7.25) directly as a smooth symbol in (8.6). The article explicitly leaves this application open.

I reviewed the frozen article in `review/2026-12-26-publication-06-submitted/`. The mathematical inputs are its §§1–7 as stated, the notation in `../tex/krs.sty` and elementary analysis. I read the proposition before the proof and independently derived the frequency divergence identity and the need for a uniform local bound. All line numbers below refer to `sections/operators.tex` unless another file is named.

## Claims and scope

| Claim | Lines | Verdict |
|---|---|---|
| (8.1)–(8.5), scales, tail and definitions | 12–77 | Supported including $M=1$ and $\tau=0$. |
| (8.6), first estimate | 79–95, 389–395 | Supported for each sign on the whole spatial output. |
| (8.6), second estimate | 79–95, 337–389 | Supported for general two-point amplitudes with the stated nine derivatives. |
| (8.6), third estimate | 79–95, 397–415 | Supported with $C^{10}$ and the factor $D+\tau$. |
| (8.7) | 108–139 | Supported including both time rows and the $E^6$ term. |
| (8.8)–(8.10) | 141–190 | Supported with independent parameters until evaluation. |
| (8.11)–(8.12) | 192–232 | Supported for compact annular profiles and for the weight by truncation. |
| (8.13)–(8.16) | 236–332 | Supported with the supremum in (8.15) outside the sum. |
| (8.17)–(8.18) | 337–383 | Supported on the fixed frequency annulus used here. |
| (8.19) | 397–415 | Supported after extracting the three rough coefficients. |

The chart is (2.2)–(2.4) with $|p|\le A_1$, $Q_p\ge q_1>0$, and unaltered physical slices. Use the smooth exact graph (2.10), $q=dF$, $5/3\le1+\gamma\le7/4$, $E=\sup_J\|q\|_{H^{1+\gamma}}$, $0<|J|\le1$. The interval $I\subseteq J$ is closed of length $d>0$. Use any common $t_*$ from (7.5), $M=2^k$, $k\ge0$, and $D=(Md\mathcal J)^{1/2}$ from (7.1), (7.4). For fixed $C_0$ take $\lambda=2^j\ge\max(2,M)$ with $M\mathcal P_M=M(1+Md)\le C_0\lambda$. Thus $M/m_*\le C_0$, $M\sqrt{d/\lambda}\le\sqrt{C_0}$. Only $E,D$ need be small. Constants allow the fixed plane bounds, profiles, annuli, $C_0$ and derivative orders.

The estimates hold separately at every $t\in I$ including both faces, for each $\epsilon=\pm1$ and every $0\le\theta\le1$. Restrictions keep the original parameters. This is uniformity of operator norms, with no time maximal function, interval sum or time derivative of the operators. Both branches use $d\xi=\rho^2d\rho\,d\omega$ since the antipodal map preserves area. Spatial integration is Lebesgue in the chart by (2.4) and (8.5). No flux, null lapse or graph volume appears. I use $D_x=-\mathrm i\partial_x$ as in the convention of (1.2).

## Scales and jets

By (1.2), $\widehat h=(1-\chi(\zeta/M))\widehat F$ annihilates a neighborhood of zero, including any constant part of $F$. Off zero,
$\widehat F=-\mathrm i\zeta\cdot\widehat q_{\rm sp}/|\zeta|^2$.
Consequently
\[
 M\|h\|_\infty+\|\partial_x h\|_\infty
 \le\tau\lesssim E
 \left(\int_M^\infty r^{2-2(1+\gamma)}\,dr\right)^{1/2}
 \lesssim E M^{-\delta},\qquad \delta=\gamma-\tfrac12.
\]
The constant stays bounded at $\gamma=2/3$. At $\tau=0$ the tail vanishes on this slice and setting $z_x=0$ is legitimate. The proof never differentiates $z_x$.

Put $\eta=\epsilon\xi/\lambda$. By (7.9)–(7.11), (7.21)–(7.23),
\[
 (\Psi,C)=\epsilon\lambda(\mathcal U,\mathcal C)(t,x,\eta),\qquad
 \partial_{\xi_i}\partial_{x_j}\Psi=\mathcal Z_{ij}(t,x,\eta),
 \qquad \partial_\xi C=\partial_\eta\mathcal C(t,x,\eta).
\]
The signs cancel on the first frequency differentiation. Subsequent $m_*\partial_\xi$ give $\epsilon\mathcal P_M^{-1}\partial_\eta$. Euler gives $\partial_x\Psi-\xi=(\mathcal Z-I_3)^T\xi$. For $\partial_t\Psi$ use $-\epsilon\lambda\mathcal H(t,x,Y_{\rm sp})$ from (7.12). The momentum differs from $\eta$ by $O_l(D)$ in the scaled jets by the same Euler formula. The root stays on a compact set away from zero, giving $-\epsilon\rho+O_l(\lambda(E+D))$ by (7.7). Equations (7.11), (7.23) give the remaining first jets in (8.7). In the second coordinate derivative of $C$ the exceptional term is $\epsilon\lambda a_v^2 V^0\partial_t^3 A$ in the $00$ entry. Its scaled norm is $O_l(\lambda M(\Lambda+E^6))$ by (7.2), with the other terms $O_l(\lambda M R)$. These checks use Lemma 18, Proposition 19 and Lemma 20 of `sections/rays.tex`, lines 35–50, 158–178 and 456–488. Degree zero extends the first line of (8.7) with scaled spatial derivatives to every $\xi\ne0$.

## Chord and integration in frequency

Writing $r_{xy}=x-y$, the product difference in the correction is
\[
 h(y)r_{xy}\cdot\langle\partial_x C\rangle
       +(r_{xy}\cdot a_h)C(x,\xi).
\]
This proves (8.8) at $w=z_y,a=a_h$. Fourier inversion of $\partial_xh$ gives (8.9). Each integrand multiplies the two sides of an operator by unitary modulations, also after cube restrictions. Their total absolute weight per component is at most $\tau$. The identity can first be paired against bounded compact tests, using local boundedness of the kernel. A mere pointwise bound on $a_h$ would give no such operator argument.

With $a,w$ still independent, $\partial_\xi p_c$ consists of the averaged mixed derivative error, a term $\tau w\langle M^{-1}\partial_x\partial_\xi C\rangle$, and $a\otimes\partial_\xi C(x,\xi)$. Scaled endpoint derivatives inside an average bring factors in $[0,1]$. This gives (8.10), since $p_c=(\partial_\xi p_c)\xi$ and $m_*/\lambda\le1$. For $l=9$ it suffices to use the first line of (8.7) through order nine on the mixed derivative error and ten on $\partial_\xi C$. All are available from §7. With spatial derivatives alone one may replace $\lambda$ by $|\xi|$ in the denominator for all $\xi\ne0$. For small fixed $|a|,E,D$, the derivative norm is $\le1/4$ at every nonzero frequency. Extending by zero and splitting a segment through zero gives the global contraction estimate. The inverse solves $\xi=\zeta-\theta p_c(\xi)$ and the determinant stays positive by continuity from $\theta=0$.

For the sign in (8.11), let $A_{ij}=\partial_{\xi_j}\Xi_i$, $J=\det A$, $B=\operatorname{adj}(A)p_c$, with $\theta$ suppressed. The columns of $\operatorname{adj}(A)$ are cyclic cross products of gradients, hence divergence free. Directly,
\[
 \partial_{\xi_i}B_i=(\operatorname{adj}A)_{ij}\partial_{\xi_i}(p_c)_j
      =\partial_\theta J,\qquad
 B\cdot\partial_\xi e_\theta
      =\mathrm i e_\theta r_{xy}\cdot AB
      =J\partial_\theta e_\theta .
\]
Every column perturbation involving $a$ is parallel to $a$, including in the determinant with a column replaced by $p_c$ for $B_i$. Multilinearity eliminates two or more such factors. Thus $J,B$ are affine in $a$ exactly.

Integrate first in $\theta$ and restrict all frequency integrals, including the multiplier, to the same finite annulus. The kernel with $gJ_\theta$ minus the multiplier with symbol $g$ equals the **negative** integral of the kernel with $\partial_\xi g\cdot B_\alpha$ up to the boundary flux. Adding the kernel with $g(1-J_\theta)$ gives (8.12). A sign check is $\Xi_\theta=(1+\theta c_1)\xi$ with constant $c_1$. The derivative at zero of the multiplier is $-3c_1g(\xi)-c_1\xi\cdot\partial_\xi g(\xi)$.

For $g=W_\lambda$ the flux at radius $L$ is bounded by $C L^3 W_\lambda(L)$ from $|B_\alpha|\lesssim L$. This tends to zero at both ends for each fixed $\lambda$. The remaining absolute majorant is $C W_\lambda$ since $\partial_\xi W_\lambda/W_\lambda=-4\xi/(\lambda^2+|\xi|^2)$. The order of operations matters. The moment $\int|\xi|W_\lambda\,d\xi$ diverges logarithmically. No frequency derivative estimates of order two at the origin are used.

## Local bound and absorption

The squared Hilbert–Schmidt norm in (8.13) is
\[
 (2\pi)^{-3} M^{-3}4\pi\lambda^3
       \int_0^\infty\frac{r^2}{(1+r^2)^2}\,dr
 =\frac{1}{8\pi}(\lambda/M)^3 .
\]
This proves finiteness for fixed scales before absorption. The value assigned to the phase at $\xi=0$ is immaterial.

On the two enlarged boxes use continuous representatives in the eight real variables $(X,Y)$, as for all the smooth coefficients in this proof. After the cutoffs in lines 267–270 the $H^5$ norm on a fixed torus is bounded by $C L_0$ uniformly in $\xi$. Parseval gives (8.15). For modes $k=(n,n')\in\mathbb Z^8$ the tail of the absolute sum past $R'$ is bounded by
$C L_0(\sum_{|k|>R'}\langle k\rangle^{-10})^{1/2}\to0$.
This justifies evaluation at the actual heights and integration on the finite cubes with weight $W_\lambda$. In the pairing the $x$-mode requires $S_{\theta,i}^*(\overline{m_n}g)$ before conjugation, while the $y$-mode requires $S_{\theta,l}^*(m'_{n'}f)$. These give the claimed signs of the exponentials and the factor $(2\pi)^{-3}$.

At fixed frequency use (8.15) and
$\langle(n,n')\rangle^{-10}\le\langle n\rangle^{-5}\langle n'\rangle^{-5}$.
Cauchy–Schwarz in $\xi$ then costs at most
$C L_0 H_*\|g\|_2\|f\|_2$ since the two weights sum separately over $\mathbb Z^4$. This proves (8.14) for every pair of cubes.

**Test of the order of summation.** Choose disjoint measurable frequency sets indexed by $R'\le|k|\le2R'$ in $\mathbb Z^8$. On each set take a single periodic mode $k$ of size $(R')^{-5}$. The five box derivatives and (8.15) are uniformly bounded. Yet $\sum_k\sup_\xi|b_k(\xi)|$ grows like $(R')^3$. A fixed nonnegative box cutoff of positive mean preserves the lower bound at the selected modes. Lines 290–305 avoid this false interchange.

For $g=W_\lambda$ factor $W_\lambda$ out of both errors in (8.12). At $a=0$ the five box derivatives of $1-J_\theta$ and $-4\xi\cdot B_\alpha/(\lambda^2+|\xi|^2)$ cost $C(D+\tau)$ by (8.10) on the punctured space. Their affine coefficients cost $C$. Apply (8.14) first, then (8.9). On a single cube the left kernel with weight $W_\lambda$ is $S_{\theta,i}S_{\theta,i}^*$ and the compressed multiplier has norm at most one. Hence
\[
 H_*\le1+C(D+\tau)H_*\le1+\tfrac12 H_* .
\]
The same finite $H_*$ controls every intermediate $\alpha$. Thus (8.16) has no iteration over enlarging annuli or residual $(\lambda/M)^3$ cost.

## From cubes to the three estimates

For bounded $R_0=|i-l|$ use (8.14) on $B/W_\lambda$ since the fixed annulus has a uniform lower bound for $W_\lambda$. For large $R_0$, $e=(i-l)/R_0$, set $Z_\Psi=\partial_\xi\partial_x\Psi-I_3$. I obtain at independent $z,w$
\[
 v_\theta=\frac{M}{R_0}e\cdot(x-y)
  +\theta\frac{M}{R_0}e\cdot\langle Z_\Psi\rangle(x-y)
  +\theta\frac{\tau}{R_0}
       e\cdot\big(z\partial_\xi C(x,\xi)-w\partial_\xi C(y,\xi)\big).
\]
The three sizes on the enlarged boxes are $1+O(R_0^{-1})$, $O(D)$ and $O(\tau/R_0)$. This gives the uniform positive lower bound in (8.18). Up to five box derivatives and four $M e\cdot\partial_\xi$ derivatives together are controlled by (8.7) with $l=9$, since $M/m_*\le C_0$. This second line of (8.18) uses the fixed annulus. An optional clarification at line 358 is to insert “and on the fixed annulus in $\xi/\lambda$”. Higher frequency derivatives of a degree-zero function can blow up at zero.

Four integrations by parts on the smooth support use $-\mathcal D_e(B/(\mathrm i R_0 v_\theta))$ each time. Derivatives of $1/v_\theta$ of the indicated orders stay bounded. Including the final five box derivatives uses at most nine total derivatives of the original amplitude. Division by $W_\lambda$ after these integrations only requires its lower bound. Substitution and (8.14), (8.16) give (8.17) with $R_0^{-4}$, without any derivative on the evaluated heights.

The sequence $(1+|i|)^{-4}$ is in $\ell^1(\mathbb Z^3)$ by shell counting. Convolution against the cube $L^2$ norms controls the output in $\ell^2$, uniformly over finite cube unions. For compactly supported input take increasing output unions and monotone convergence of squared norms, then density for the paired estimate. On each finite output union the annular column is Hilbert–Schmidt and its product with its adjoint has symbol $\sigma(x,z,\xi)\overline{\sigma(y,w,\xi)}$ of norm $\le C|\sigma|_{9,M}^2$. Taking square roots and exhausting the output proves the column estimate. No projection removes low spatial frequencies.

For the multiplier, expand $g(1-J_\theta)$ and $\partial_\xi g\cdot B_\alpha$ before inserting $a_h$. The derivative $\partial_\xi g=\lambda^{-1}(\partial G)(\xi/\lambda)$ pays exactly for the column $p_c$. Every further scaled derivative on the profile costs $M/\lambda\le1$. The constant terms contain a small factor $D+\tau$ and the three linear coefficients are bounded with the same nine derivatives by (8.10). This verifies (8.19) with at most ten derivatives of $G$. The paired estimate followed by the modulation estimate gives the third line of (8.6). Pair first with bounded compact tests to integrate in $\alpha$, then extend by the uniform bound. No norm continuity in $\alpha$ is required.

## Tests and application boundary

* On any admissible affine plane $q=0$, $Q_p>0$, $\Theta=0$, the equation is exact, $D=\tau=0$, $\Psi=x\cdot\xi-\epsilon(t-t_*)\rho$ and $C=\epsilon\ell_0\rho+\ell'\cdot\xi$. The time term cancels exactly in the paired kernel, so the multiplier difference vanishes even for a tilted plane.
* At $p=0$ a profile of $x\cdot\omega-t$ has $Q=1$ and Hessian proportional to the square of a null covector, so the graph equation holds. The coarse gradient is parallel to that covector and $c=0$ in the aligned direction $\epsilon\xi/\rho=\omega$. This is only an algebraic sign test. A nonconstant plane profile on all of space fails the slope norm in (2.10).
* For a slice test take real Schwartz $H_1\ne0$ with frequencies in $3\le|\zeta|\le4$ and $F=h=e_0 M^{-1-\delta}H_1(Mx)$, $\partial_tF=0$ there. Then $\|\partial_x F\|_{H^{1+\gamma}}\simeq e_0$ and $\tau\simeq e_0 M^{-\delta}$. The timelike margin persists for small $e_0$. At launch on a nonzero tilt and a direction with $C/\lambda\ne0$, $\lambda\|h\|_\infty$ can grow arbitrarily at fixed $M$. This tests expansion of the exponential, without assuming existence from these slice data. The proof uses the modulation cost and retains the full exponential. Multiple separated spatial inputs are handled by the $\ell^1$ convolution above. Multiple time bursts do not enter a fixed-time estimate.

The first missing step in a direct application of (8.6) to (7.25) would be a bound for nine scaled spatial derivatives of the full error. Section 7 disclaims this estimate at `sections/rays.tex`, lines 551–555. A testable way to apply the proposition is to expand (7.24) into components and place $h,dh,H_q,U_q,a_q$ outside the integral as spatial multipliers, using (7.2) for $h,dh$. For example $a_q^2(Vh)^2$ gives factors $a_q^2\partial_\alpha h\,\partial_\beta h$ multiplying smooth columns with $V^\alpha V^\beta$. Their radial factor after normalization and annular cutoff is $\rho^2/\lambda$, of scaled size $O(\lambda)$. Thus this term costs $O(\lambda\Lambda^2/M^2)$ per slice on unit data, or $O((\lambda/M)\mathcal J)$ in $L^1_I L^2_x$. This illustrates the needed factorization. Proposition 21 itself gives neither the full wave error nor matching of Cauchy data, a two-time estimate, propagation across slabs or well-posedness. The boundaries in `sections/introduction.tex`, lines 145–162 and 212–217, are consistent.

## Frozen inputs

Paths of submitted files are relative to the frozen directory. The style path is relative to the subproject.

| File | SHA256 |
|---|---|
| `main.tex` | `7846316B3C463BEA11442EEDA6EF8E1B73FDEC012C18A19BE6CDAAA162EFC691` |
| `references.tex` | `8A60E3F5EC123C01BEB0AC3C776070A633A9C88B291AD20FD6949343D80584E0` |
| `sections/energy.tex` | `64824FCC7B0689E2A6D83305E36BB3A06B30EA88AB387385FD60EC0198E9A15A` |
| `sections/geometry.tex` | `13622645D6242A7455BA0A327CA405A9AAA0D4B455EBDF43A0B345541A9A6596` |
| `sections/introduction.tex` | `1FFA500FBFD7937758AFFD854B15CF7DB68BD9D5252528604B58926127E35805` |
| `sections/operators.tex` | `A25402A928A8CAB861704C5E9239FB2B847AC1A5061BF367FABC9D1BA360D383` |
| `sections/propagation.tex` | `45392886B5482E7221304B1301B251859432B79A8C92C3499C1AA18DEADAC8F6` |
| `sections/rays.tex` | `BCADC91BEE7B64FC6390B3408F0D78A43C932826E74746F2EF0C29D20C090B77` |
| `sections/reconstruction.tex` | `49DC7541BDA3ABCC341A08F514CEA27F4C600031BEBF4C3BF44216A98D775C29` |
| `sections/sources.tex` | `F56409F9D2C002F9A96A6D311FF1BB7F76259C1EA343E0382B8FD8D294E517E8` |
| `sections/theorem.tex` | `7BA10FD038443A8B655A84C0C338331F445CF6FDA581F947D3665A1CFB7576FF` |
| `sections/traces.tex` | `651A0D6CA84714419324AA1BEB1823F8B0DA3C630DC177E7600C29D88F2F89B6` |
| `../tex/krs.sty` | `96D39B73944DF059CA36D66E46D170D6D7564A3B3A6DCBE2F4E1A8B660B305F0` |
