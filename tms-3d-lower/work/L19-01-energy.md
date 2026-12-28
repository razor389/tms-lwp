# L19-01 · Flat residual and midpoint comparison

25 December 2026 · [Card](L19.md) · [Conventions](../notes/notation.md)

**Verdict.** (L19.1)–(L19.3) hold on the stated smooth exact
graphs. The two flat tests have equal norms on every input and
different actions on an annulus. The residual attains the factor
$\delta_p\mu_jD_j$ on a family of exact graphs below. This is
an independent derivation with a self-check, pending fresh review.

## Inputs and conventions

The following local files were used, with SHA-256 prefixes.

| File | Version | Locator and use |
|---|---|---|
| [L19](L19.md) | 03FF03B15988 | Statements (L19.1)–(L19.4) |
| [Notation](../notes/notation.md) | F19C3033D2F3 | Physical chart, frame, spatial blocks |
| [Frame](../tex/frame.tex) | B24472725A08 | §§1–2, eq:frame-solved, eq:frame-recurrence, eq:frame-normalization, eq:frame-main. §3.1 and §3.2 only for tests |
| [Source](../tex/source.tex) | 002E316EA05A | eq:src-slots, eq:src-main for the two frame slots in the chord estimate |
| [Translations](../tex/translations.tex) | 1738BD775796 | eq:tr-difference, with displacement fixed |
| [Current](../tex/current.tex) | 726E074326D3 | eq:cur-one in the averaged current |
| [Reconstruction](../tex/reconstruction.tex) | A3C6ECB7473C | eq:rec-rows, eq:rec-maps, eq:rec-coeff, eq:rec-main including one slice. eq:rec-realization for the test |
| [Chords](../tex/chords.tex) | B8FFB05CA7B9 | §3, eq:ch-profiles, eq:ch-average, eq:ch-support, eq:ch-jacobian, eq:ch-difference, eq:ch-flat, eq:ch-main |

Work on a smooth graph $\phi=c_0+p\cdot X+f$ solving
$\partial_{X^\alpha}(Q^{-1/2}m^{\alpha\beta}\partial_{X^\beta}\phi)=0$,
$m=\operatorname{diag}(-1,1,1,1)$, $Q=1+m^{-1}(d_X\phi,d_X\phi)>0$.
Write $X=(\tau,z)$ and use the fixed slice chart
$$
 D_p=(I+p_{\rm sp}p_{\rm sp}^T)^{1/2},\qquad
 y=(t,x)=C_pX=\left(\frac{\sqrt{Q_p}}{\det D_p}\tau,\,
 D_p z+p_0 D_p^{-1}p_{\rm sp}\tau\right).
$$
Here $|p|\le A_1$, $Q_p=1+m^{-1}(p,p)\ge q_1>0$.
Let $q=dF$, $F=f\circ C_p^{-1}$, $\ell=C_p^{-T}p$.
For $v$ near zero set
$$
 \mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v,\quad
 H_v=\mathbf g_v^{-1},\quad U_v=H_v(\ell+v),\quad
 a_v=Q(p+C_p^Tv)^{-1/2},\quad \varrho_v=a_0/a_v .
$$
Thus $\mathbf g=\mathbf g_q$ and, for the upward normal,
$\Theta=a_q\partial q$. Use positive component norms in $dx,dt$.
The shift is retained and $\partial_t$ is the graph coordinate
derivative. Assume $q\in C(J,H^\infty(\mathbb R^3))$ on a closed
interval $0<|J|\le1$, $2/3\le\gamma\le3/4$ and
$E=\sup_J\|q(t)\|_{H^{1+\gamma}}$ sufficiently small. Write
$\delta_p=E(|p|+E)$. In particular $Q\ge Q_p/2$, $-H_q^{00}\ge1/2$.
Constants and smallness use only $A_1,q_1$, cutoff and profiles.
They apply to every smooth exact approximant meeting these same
bounds, through both faces, with no dependence on higher norms,
truncation, interval length, frequency, sign or $\gamma$.

Use $\widehat f(\xi)=\int e^{-\mathrm i x\cdot\xi}f(x)\,dx$,
$\mu_l=2^l$, $l\ge0$, $\mathsf S_l=\chi(-\mathrm i\partial_x/\mu_l)$
for the real even smooth cutoff, equal to one on $|\xi|\le1$
and zero on $|\xi|\ge2$. Set $\mathsf S_{-1}=0$,
$P_l=\mathsf S_l-\mathsf S_{l-1}$, $s_l=\mathsf S_l q$, $q_l=P_lq$.
Use $q_{\rm t},q_i^{\rm sp}$ for coordinate components.
Take $r=\mu_j^{-1}$ and
$$
 b_l=\mu_l\sup_J\|q_l\|_2+\sum_{\alpha=0}^3
          \sup_J\|\partial_\alpha q_l\|_2,\qquad
 D_j=\sum_{l\ge0}\min(1,r\mu_l)b_l,\qquad
 B(t)^2=\sum_l\mu_l\|q_l(t)\|_\infty^2,\qquad
 \mathcal I(J)=\int_J B^2\,dt .
$$
Each supremum stays in its block. All sums below are justified
first on this given smooth graph. Rapid decay for $q_l$ and
$\partial_t q_l$ follows from the exact equation and higher
spatial regularity. The estimates on the sums are uniform.

## Coefficients, including the temporal row

Expanding the divergence and multiplying by $\sqrt Q$ gives the
inverse physical metric contracted with the Hessian. Conjugating
by the fixed chart gives $H_q^{\alpha\beta}\partial_\alpha q_\beta=0$.
With $dq=0$,
$$
 \partial_t q_i^{\rm sp}=\partial_i q_{\rm t},\qquad
 \partial_t q_{\rm t}=
 -\frac{2H_q^{0i}\partial_iq_{\rm t}+H_q^{ik}\partial_iq_k^{\rm sp}}{H_q^{00}}.
 \tag{1}
$$
Thus $\|\partial_{t,x}q\|_3\lesssim E$ on each slice by Bernstein
and (1). Indeed for $d_l=\|q_l(t)\|_\infty$,
$d_l+\|\partial_x q_l(t)\|_3\lesssim
\mu_l^{1/2-\gamma}\mu_l^{1+\gamma}\|q_l(t)\|_2$.
The first factor is uniformly square summable and the remaining
sequence has square norm $O(E)$ by bounded overlap. In particular
$\sum_l d_l\lesssim E$ and $\|\partial_\alpha s_l\|_3\lesssim E$
for every $\alpha$, since $\partial_\alpha s_l=\mathsf S_l\partial_\alpha q$.

Here is a check of the full frame derivative at this exponent.
Take $Y_{-1}=I_4$, $R_l=I_4-U_{s_l}\otimes q_l$,
$Y_l=R_lY_{l-1}$, $G_l=Y_l^T\mathbf g_{s_l}Y_l$,
$e^{(l)}=Y_l(m^{-1}G_l)^{-1/2}$, $e=\lim e^{(l)}$.
For $\partial=\partial_\alpha$, put
$Z_l=\partial Y_l+(U_{s_l}\otimes\partial s_l)Y_l$.
This is the full coordinate array $\mathbf D^{s_l}_\alpha Y_l$.
The frame recurrence with $v=s_l$, $v_-=s_{l-1}$ reads
$$
 Z_l=R_l Z_{l-1}+
 \big[a_{v_-}^2(H_vq_l)\otimes\partial v_-
       -a_v^2(H_v\partial v)\otimes q_l\big]Y_{l-1}.
 \tag{2}
$$
Products of $R_l$ are bounded by $\exp(C(|p|+E)\sum d_l)$.
Starting at zero, (2) gives $\|Z_l\|_3\lesssim E\sum_{k\le l}d_k
\lesssim E^2$. The Gram derivative is
$Z_l^T\mathbf g_vY_l+Y_l^T\mathbf g_v Z_l$ by compatibility.
The inverse square root near the identity is smooth. Consequently
$$
 \|\mathbf D^{s_l}e^{(l)}\|_3\lesssim E^2,\qquad
 \|\partial e^{(l)}\|_3\lesssim E^2+\|U_{s_l}\|_\infty E
 \lesssim\delta_p,\qquad
 \|\partial e\|_3\lesssim\delta_p .
 \tag{3}
$$
Smooth convergence and Fatou suffice at the limit. Also
$\|e-I_4\|_\infty\lesssim\delta_p$ by the product and
$\|\mathbf g_v-m\|_\infty\lesssim\delta_p$ for $v=s_l,q$.
This proves the time estimate without summing time derivatives
of the individual blocks in $L^\infty$.

In the averaged current below, the contraction of the symmetric
deformation of $e_0$ with stress uses only the symmetric part.
The curl term in eq:src-slots contains
$\Theta(\mathbf D_{e_c}e_a-\mathbf D_{e_a}e_c,e_b)$ and terms
differentiating $e_b$. A symmetric multiplier estimate alone
does not supply (2), (3) or those terms. The full $L^\infty$
bound $\|\mathbf De\|_\infty\lesssim B^2$ used in eq:ch-main
comes separately from eq:frame-main.

## Freezing and the differentiated product

Let $\mathcal D z=(\operatorname{div}_x z_{\rm sp},\partial_x z_0)$
on the first index of each column. Freeze the reconstruction
$w=e^Ta_q(\partial q)e=\mathsf F(q,e)\partial_x q$
at $(0,I_4)$ after filling the temporal row by (1). Explicitly
$$
 \begin{aligned}
 h&=\partial_t q_{\rm t}-\partial_iq_i^{\rm sp}
   =-\frac{2H_q^{0i}}{H_q^{00}}\partial_i q_{\rm t}
    +\left(-\frac{H_q^{ik}}{H_q^{00}}-\delta^{ik}\right)
                \partial_i q_k^{\rm sp},\\
 z_{00}&=\partial_iq_i^{\rm sp},\qquad
 z_{0k}=z_{k0}=\partial_k q_{\rm t},\qquad
 z_{ik}=\partial_i q_k^{\rm sp},\\
 w&=a_0 z+\big(\mathsf F(q,e)-\mathsf F(0,I_4)\big)\partial_x q .
 \end{aligned}
 \tag{4}
$$
Here $h$ denotes the scalar defect, and $a_0=Q_p^{-1/2}$.
The array $z$ equals $\partial q$ with $h$ subtracted in slot
$00$. By closure the residual of $\partial q$ has row zero
$\partial_b h$ and vanishing spatial rows. Subtraction cancels
$\partial_t h$ and leaves
$$
 ((\partial_t-\mathcal D)z)_{00}=((\partial_t-\mathcal D)z)_{ik}=0,
 \qquad
 ((\partial_t-\mathcal D)z)_{0k}
 =((\partial_t-\mathcal D)z)_{k0}=\partial_k h .
 \tag{5}
$$
In particular the surviving spatial rows have a plus sign.

Every coefficient $C$ multiplying $\partial_i q$ in $h$ or in
$w-a_0 z$ satisfies
$$
 \|C\|_\infty+\sum_{\alpha=0}^3\|\partial_\alpha C\|_3
       \lesssim\delta_p .
 \tag{6}
$$
Indeed $d\mathbf g_v$ as a derivative in $v$ has size $O(|p|+E)$,
$dH_v=-H_v(d\mathbf g_v)H_v$ and
$d\log a_v[\eta]=-\eta(U_v)$. Hence the same gain applies to
the slope derivatives of every ratio in (1) and of $\mathsf F$
at fixed frame. The frame derivatives of the map are bounded.
Use (1)–(3), vanishing at the frozen arguments and the mean value
theorem. These bounds use only the exact graph. In particular
$\partial_t s_l=A^i(s_l)\partial_i s_l$ would be an invalid
substitution for (1). The example in frame §3.2 has $s_0=0$
at a face while $\partial_t(s_0)_{\rm t}\ne0$.

Take $\Pi_j=P_j$ or $\psi_r*$ with $\psi_r(x)=r^{-3}\psi(x/r)$,
$\psi=-\Delta g_*$ as below. Its spatial kernel $K_j$ satisfies
$$
 \|K_j\|_1\lesssim1,\qquad
 \|\partial_x K_j\|_1+\|K_j\|_{3/2}\lesssim\mu_j .
$$
Scaling covers the ball and the noncompact Fourier support of
$\psi_r$. The worst outer derivative is $\alpha=0$.
When $l\le j$, expand the product directly. The two costs are
$$
 \begin{aligned}
 \|\Pi_j((\partial_\alpha C)\partial_i q_l)\|_2
   &\lesssim\delta_p\|\partial_i q_l\|_6
      \lesssim\delta_p\mu_l b_l,\\
 \|\Pi_j(C\partial_i\partial_\alpha q_l)\|_2
   &\lesssim\delta_p\mu_l\|\partial_\alpha q_l\|_2
      \lesssim\delta_p\mu_l b_l .
 \end{aligned}
$$
All $\partial_\alpha q_l$ keep their spatial support. For $l>j$
commute the interior spatial derivative by the exact identity
$$
 \Pi_j\partial_\alpha(C\partial_i q_l)
    =\partial_i\Pi_j(C\partial_\alpha q_l)
      +\Pi_j\big((\partial_\alpha C)\partial_i q_l
                     -(\partial_i C)\partial_\alpha q_l\big).
 \tag{7}
$$
The mixed derivatives of $C$ cancel if one first writes
$C\partial_i q_l=\partial_i(C q_l)-(\partial_i C)q_l$ and
differentiates. The first term of (7) costs
$C_*\mu_j\delta_p b_l$ by the differentiated kernel. Each of
the last two costs the same by
$L^3 L^2\subset L^{6/5}$ in space and convolution
$L^{6/5}\to L^2$ at cost $\|K_j\|_{3/2}$. In commutator
notation $[\Pi_j,C]v=\Pi_j(Cv)-C\Pi_jv$, the first term
equals
$$
 C\partial_i\Pi_j\partial_\alpha q_l+
 (\partial_i C)\Pi_j\partial_\alpha q_l+
 \partial_i[\Pi_j,C]\partial_\alpha q_l .
$$
The expanded commutator is
$\int (\partial_iK_j)(x-y)(C(y)-C(x))v(y)\,dy
-(\partial_i C)(x)\Pi_jv(x)$, with $v=\partial_\alpha q_l$.
Its two terms also cost $O(\mu_j\delta_p b_l)$, using the
kernel in $L^{3/2}$ for $L^2\to L^6$. There is no requirement
that the high input miss the low output after multiplication.

Summing (4)–(7) gives
$$
 \|\Pi_j(\partial_t-\mathcal D)w(t)\|_2
 \lesssim\delta_p\left(\sum_{l\le j}\mu_l b_l+
                         \mu_j\sum_{l>j}b_l\right)
 =\delta_p\mu_jD_j .
 \tag{8}
$$
The direct bound $\delta_p\sum_{l>j}\mu_l b_l$ loses
$2^{l-j}$ on a single high input. It would not justify (8).
No half-wave assumption, density change, or differentiated
solution equation for a smoothed graph enters this calculation.

## Unitary propagation and graph volume

Write $U(\tau)=e^{\tau\mathcal D}$. Its spatial Fourier matrix
is the exponential of $\mathrm i\tau$ times the real symmetric
matrix
$$
 A(\xi)=\begin{pmatrix}0&\xi^T\\ \xi&0_{3\times3}\end{pmatrix}.
$$
The group is unitary on the positive component $L^2(dx)$ and
commutes with both tests. Integrating the derivative of
$U(t-\sigma)\Pi_jw(\sigma)$ gives, for either order of $s,t$,
$$
 \|\Pi_j w(t)-U(t-s)\Pi_jw(s)\|_2
 \lesssim \delta_p\mu_j |t-s|D_j .
 \tag{9}
$$
In particular the difference of norms has this bound. For $j=0$
or $r>|J|$ the factor $\mu_j|t-s|$ is at most one.
This proves (L19.2) directly. Over a longer interval at large
$j$, summing (9) with absolute values would retain $\mu_j|J|$.

For $j\ge1$ and $r\le |J|$ take $J^+$ the first closed half
and $J^-$ the second, with signs $\iota=+1,-1$, respectively.
Use the normalized nonnegative smooth profiles $\zeta,g_*$
from chords §3 with supports in $(1/32,1/16)$ and $|z|<1/4$
respectively, $g_*$ even. At $P=(t,x)$ put $R=P+h'$,
$h'=(\tau,z')$, and $K^\iota(\theta)=\zeta(\iota\theta^0)
\psi(\theta_{\rm sp})$. With $\mathcal K$ the corrected kernel
of eq:ch-average,
$$
 V^\iota(P)=\int\mathcal K(P,R)w(R)\varrho_{q(R)}\,dt'\,dy',
 \qquad dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g .
$$
The mean subtraction in $\mathcal K$ is in graph volume.
After converting to coordinate measure, eq:ch-difference gives
$$
 L(P,h')=\varrho_{q(R)}\mathcal K(P,R)-r^{-4}K^\iota(h'/r),
 \qquad \int L(P,h')\,dh'=0,\qquad |L|\lesssim\delta_p r^{-4}.
$$
The support has $|h'|<r/3$ and $r/64<\iota\tau<r/8$.
Indeed the chord distortion and $\varrho_q-1$ cost $O(\delta_p)$
after scaling. The correction coefficient is $O(E^2)$ by
eq:ch-jacobian and eq:ch-normalize. Dropping the density would
remove the stated cancellation. Subtract $w(P)$ in the
difference and use eq:tr-difference at each fixed $h'$ before
integrating $O(r^4)$ volume. This recovers eq:ch-flat,
$$
 \sup_{J^\iota}\|V^\iota-\mathcal T^0w\|_2\lesssim\delta_p D_j,
 \qquad
 \mathcal T^0w(t)=\int\zeta(s)(\psi_r*w(t+\iota rs))\,ds .
 \tag{10}
$$
The shift in space originally evaluates $w$ at $x+z'$, giving
this convolution by evenness. The time substitution uses the
positive Jacobian $r$ for both signs. The input times stay in
$J$, also for $r=|J|$ and both midpoint choices. Apply (9)
from $t$ to $t+\iota rs$ with $\Pi_j=\psi_r*$ inside (10).
Since $\mu_jr=1$,
$$
 T_j^\iota z=\int\zeta(s)U(\iota rs)(\psi_r*z)\,ds,\qquad
 \sup_{J^\iota}\|V^\iota(t)-T_j^\iota w(t)\|_2\lesssim\delta_pD_j .
 \tag{11}
$$

## The signs, matching and leakage

At $\xi\ne0$ set $\rho=|\xi|$, $\theta=\xi/\rho$.
The orthonormal vectors $2^{-1/2}(1,\pm\theta)$ have eigenvalues
$\pm\rho$ for $A(\xi)$. Write $E_\pm$ for their orthogonal
projections and $E_{\rm st}$ for the projection onto
$\{(0,v):\theta\cdot v=0\}$ of dimension two. Let
$M(a)=\int\zeta(s)e^{\mathrm i as}\,ds$. The symbol is
$$
 \widehat{T_j^\iota}(\xi)=
 (r\rho)^2\widehat g_*(r\xi)
 \big(M(\iota r\rho)E_++M(-\iota r\rho)E_-+E_{\rm st}\big).
 \tag{12}
$$
At zero the group is the identity and the test is zero.
Since $M(-a)=\overline{M(a)}$, the positive matrices
$(T_j^\iota)^*T_j^\iota$ agree for both signs. On
$1/2\le r\rho\le2$, $\widehat g_*(r\xi)\ge\cos(1/2)$
and $\Re M(r\rho)\ge\cos(1/8)$ by support and normalization.
These lower bounds include the stationary modes through their
factor one. Therefore, for every component array in $L^2$,
$$
 \|P_j z\|_2\lesssim\|T_j^+z\|_2=\|T_j^-z\|_2 .
 \tag{13}
$$
This proves (L19.3) with (11). The operators differ even on
real inputs. Take one column with any nonzero real temporal
entry supported in frequency inside this annulus and zero
spatial entries. The difference symbol on it is
$2\mathrm i(r\rho)^2\widehat g_*(r\xi)\Im M(r\rho)(0,\theta)$
times the scalar transform. Here $\Im M(r\rho)>0$.
Also (13) fails on the ball in place of the annulus as the
test vanishes quadratically at zero.

Set $m_j(t)=\|T_j^+w(t)\|_2=\|T_j^-w(t)\|_2$.
By (11), $|m_j(t)-\|V^\iota(t)\|_2|\lesssim\delta_pD_j$
on the corresponding closed half. In particular the two
independent midpoint norms differ by at most $C\delta_pD_j$.
Use the change of norm in eq:ch-main once on each required half,
with enlargements $J^\iota+\iota[0,r/8]\subset J$.
Splitting at the common midpoint if necessary gives
$$
 |m_j(t)-m_j(s)|\lesssim(\delta_p+\mathcal I(J))D_j,\qquad
 s,t\in J .
 \tag{14}
$$
This is additive with coefficient one on the starting norm.
Recover $P_j$ by (13) only after this comparison.

For initial leakage, for each fixed integer $M_*>0$ let
$$
 a_{jl}=\begin{cases}
 2^{-2(j-l)},&0\le l\le j,\\
 2^{-M_*(l-j)},&l>j .
 \end{cases}
$$
By (12), $|M|\le1$ and rapid decay of $\widehat g_*$,
$\|T_j^\iota P_lz\|_2\lesssim_{M_*} a_{jl}\|P_lz\|_2$.
The first line includes $l=0$ and only uses the upper support
bound. The multiplier preserves each support. Hence finite
overlap and $\sum_lP_l=I$ give
$$
 m_j(t_0)\lesssim_{M_*}
 \left(\sum_{l\ge0}a_{jl}^2\|P_lw(t_0)\|_2^2\right)^{1/2}.
 \tag{15}
$$
The same majorant covers the direct initial tests
$\|P_jw(t_0)\|_2$ from (9). For the weights of L19, conjugating
$a_{jl}$ by $\omega_j\mu_j^\gamma$ leaves decay exponents
$2-\gamma-\nu_+$ and $M_*+\gamma-\nu_-$, strictly positive
even at the closed weight margins. Summing the squares in (15)
then costs $O(E_{\gamma,\omega}(t_0))$ in the weighted sequence
norm by the single-slice eq:rec-main. All time tests use the
undensitized $w$. No smallness of $\mathcal I(J)$ has entered.

## Exact stress test for (8)

For this test take an admissible pure time tilt
$\ell=(\kappa,0,0,0)$, allowing $\kappa=0$ when that plane
belongs to the family. Take a fixed real Schwartz $f_0$ of
frequency radius $1/8$ with $f_0(0)=1$. Choose a real Schwartz
$f_1$ with smooth nonzero Fourier bumps sufficiently close to
$\pm(1,0,0)$ so the annular cutoff
$\chi(\xi)-\chi(2\xi)$ is bounded below there. For
$\lambda=2^j\gg1$, $0<\eta\ll1$, $\delta=\gamma-1/2$, put
$$
 F(0)=0,\qquad q_{\rm t}(0,x)=W(x)=s_* f_0(x)+d f_1(\lambda x),
 \quad s_*=\eta\,\operatorname{sgn}_+(\kappa),\qquad
 d=\eta\lambda^{-\delta},
$$
where the sign at zero is plus. The face slope size is
$\simeq\eta$. Frame §3.1 with frequency radius $2\lambda$
realizes the data on either adjacent closed interval of
length $c/\lambda$ for a fixed sufficiently small $c>0$.
This use of the test series comes after the comparison.
Here $E\simeq\eta$ and $D_j\simeq\eta\lambda^{-\gamma}$.
Indeed eq:rec-realization and eq:rec-main give
$\|(\mu_l^\gamma b_l)_l\|_{\ell^2}\lesssim\eta$, so
Cauchy–Schwarz on both sides of $j$ gives the upper bound.
The single initial $j$th block gives the lower one.

On this face $H_q^{0i}=0$, $\partial_t q_{\rm t}=0$,
$\partial_t q_i^{\rm sp}=\partial_iW$. Write
$D(W)=1-2\kappa W-W^2$. The frame has $e_i=\partial_i$ and
$e_0=D(W)^{-1/2}\partial_t$ there, since each projection is
diagonal and preserves the spatial columns. Also $a_q=a_0D(W)^{-1/2}$.
Thus $w_{01}=a_0D(W)^{-1}\partial_1 W$, and differentiation
before restriction of $w_{11}$ gives
$$
 \begin{aligned}
 ((\partial_t-\mathcal D)w)_{11}
 &=a_0\big(D(W)^{-1/2}-D(W)^{-1}\big)\partial_{11} W\\
 &\quad+2a_0D(W)^{-1/2}(\partial_t e_1^0)\partial_1W
       -2a_0(\kappa+W)D(W)^{-2}(\partial_1W)^2 .
 \end{aligned}
 \tag{16}
$$
In particular equality of the frame with the coordinate
spatial columns on the face does not discard their derivatives.

Set $r_p=|p|+\eta$. By the finite product for the frame at the
face, $|\partial_t e_1^0|\lesssim r_p\sum_l|P_l\partial_x W|$.
Indeed $\partial_t q$ and $q$ have only the ball and a bounded
number of blocks at scale $\lambda$, and the derivative of
each $R_l$ costs
$C(|q_l||\partial_t s_l|+r_p|\partial_t q_l|)$. Normalization
has the same bound after summation by differentiating the Gram
matrix. The low gradient blocks have $L^2,L^\infty$ sizes
$O(\eta)$, the high ones $O(d\lambda^{-1/2}),O(d\lambda)$,
respectively. The last two terms of (16) therefore cost in $L^2$
$$
 O\big(r_p(\eta^2+\eta d\lambda^{-1/2}+d^2\lambda^{1/2})\big)
 =o(r_p\eta^2\lambda^{1-\gamma}) .
$$
The high-high ratio is $\lambda^{-\delta}$. In the first line
of (16) the low Hessian costs $O(r_p\eta^2)$. Freeze its
coefficient at $W=s_*$ against the high Hessian. The coefficient
error is bounded by $C r_p(\eta|x|+d)$, so the relative error
in $L^2$ is $O(\lambda^{-1}+\lambda^{-\delta})$ by the first
spatial moment of $\partial_{11}f_1$. The frozen coefficient
has size comparable to $r_p\eta$ since
$1-D(s_*)=2|\kappa|\eta+\eta^2$ and $|\kappa|\simeq |p|$.
Both $P_j$ and $\psi_r*$ retain the high Hessian by their
symbols on its support. Consequently, on either face at zero,
$$
 \|\Pi_j(\partial_t-\mathcal D)w(0)\|_2
 \gtrsim r_p\eta\,d\lambda^{1/2}
 \simeq\delta_p\mu_jD_j .
 \tag{17}
$$
This tests the absolute residual. It gives no lower bound for
a signed norm change or for the discrepancy of averaged norms.

## Handoff

The next implication for the separate weighted step is
$$
 H_{\gamma,\omega}(J)+W_{\gamma,\omega}(J)
 \ \stackrel{?}{\lesssim}_{\kappa}\
 e^{C_\kappa\mathcal I(J)}E_{\gamma,\omega}(t_0)
$$
with $\kappa$ now the positive weight margin of (L19.4).
Equations (9), (13)–(15) leave the error sequence
$(\delta_p+\mathcal I(J))D_j$. Absorption on a common partition
and the strict margins are separate from matching. A bound
on $\int_J\sum_l\mu_l\|P_l q(t)\|_\infty^2\,dt$ from the trace
alone still requires spacetime estimates. No construction of
a general flow, stability or endpoint conclusion follows here.
