# L14-04 · The differentiated Codazzi source and its time input

24 December 2026 · [Card](L14.md) · [TeX](../tex/source.tex)
· [Offline copy](../review/2026-12-24-source.html)
· [Independent audit](L14-03-audit.md)

## Verdict

**Both (L14.1) and (L14.2) hold on the stated graphs.** Lemmas 1
and 2 give the second module for the [strict proof](L12-05-result.md).
The mixed estimate (2) below sharpens the old cutoff estimate.
An exact example distinguishes the input needed for a time
derivative even after contraction of the full source.

Use the chart of [the frame estimate](../tex/frame.tex),
$|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$ on a
smooth exact graph, $0<|J|\le1$ closed, $2/3\le\gamma\le3/4$,
$\delta=\gamma-1/2$, $E_t=\|q(t)\|_{H^{1+\gamma}}$ and
$\sup_J E_t$ sufficiently small. At either face take the
one-sided limit in increasing time. All norms use positive
components and $dx,dt$. Threshold and upper constants use only
the plane bounds and spatial cutoff. The estimates require no
integrated bound and no control by higher norms.

## The low output

Write $M=\mu_j=2^j$, $s_j=\mathsf S_j q$, $q_k=P_kq$,
$d_k=\|q_k(t)\|_\infty$, $f_k=\mu_k^{1+\gamma}\|q_k(t)\|_2$,
$c_k=\sqrt{\mu_k}d_k$, $B=\|c\|_{\ell^2}$ and
$\Lambda_j=\sum_k\min(M,\mu_k)d_k$. Let $E_{>j},B_{>j}$ denote
the $\ell^2$ norms of $f,c$ for $k>j$.
For the solved matrices $\partial_t q=A^i(q)\partial_i q$,
differentiation under the exact equation gives
$$
 \begin{aligned}
 \partial_t^2q&=\partial_i(A^i A^h\partial_h q)+\mathcal R,\\
 \mathcal R&=dA^i[\partial_t q]\partial_iq-dA^i[\partial_i q]\partial_t q,\\
 \|\mathsf S_j\mathcal R\|_\infty&\lesssim M^{3/2-\delta} E_t B,\\
 \|\partial_{t,x}^2s_j\|_\infty&\lesssim M\Lambda_j+M^{3/2-\delta} E_t B
                    \lesssim M^{3/2}B .
 \end{aligned}                                                        \tag{1}
$$
[Geometry (G3)–(G8)](L14-01-geometry.md) and
[energy (T1)–(T5)](L14-02-time.md) agree. For $V=q_{\rm t}$,
$z=\partial_x V$, $W=\partial_x q_{\rm sp}$ symmetric and
$D=\operatorname{tr}W$, the quadratic part of the time component
of $\mathcal R$ is
$4\ell_0(|z|^2-D^2)+\partial_h[V\ell_i(\delta_{ih}D-W_{ih})]$.
The spatial components vanish. The single derivative kernel
uses $\|\mathsf S_j\|_{L^3\to L^\infty}\lesssim M$.
For products with upper input $\mu_k>M$, the $L^2$ kernel
costs $M^{3/2}$ and the input sum costs at most
$C\sum_{k>j}\mu_k^{-\delta}f_k\sum_{n\le k}2^{-(k-n)/2}c_n$.

Keeping $M\Lambda_j$, for $\vartheta=1/(1-2\delta)$ one has
$$
 \|\partial_{t,x}^2s_j\|_\infty
   \lesssim M\Lambda_j+
       M^{3/2}(|\ell_0| E_{>j} M^{-\delta})^\vartheta B_{>j}.       \tag{2}
$$
In the manuscript the upper input above $M$ and lower input
at most $L_*\ge M$ cost $CM^{1/2}\Lambda_j E_t L_*^{1-\gamma}$
per unit of coefficient. In the cubic remainder take
$L_*=M^\vartheta$ and put both inputs above it in $L^2$,
paying $CM^3\Lambda_j E_t^2 L_*^{-2\gamma}$.
Here $\gamma\vartheta\ge1$ just reaches equality at $2/3$.
For the quadratic time tilt remove the pairs with lower input
at most $M$ first. Choose $L_*$ by
$|\ell_0| E_{>j} L_*^{1-\gamma}=\sqrt M$ when the coefficient
is nonzero. The upper tail costs
$CM^{3/2}|\ell_0| E_{>j} L_*^{-\delta} B_{>j}$, giving (2).
An independent interpolation on the lower derivative in (T14)–(T15)
gives the same exponent without choosing this threshold.

For the exact test take $F(0)=0$ and
$\partial_t F(0)=A\psi(Mx)\cos(\lambda x_1)$,
$A=\eta M^{3/2}\lambda^{-1-\gamma}$, $\lambda\ge8M$.
Section 4 uses an even low envelope with value one and
vanishing Laplacian at zero. At every fixed $\ell_0\ne0$ the
extra mixed-tilt terms are cubic and miss the low output, so
$(\partial_t^2 s_j)_{\rm t}(0,0)
=(\mathsf S_j\mathcal R_{\rm t})(0,0)=2\ell_0 A^2\lambda^2$.
The residual power in (1) is attained at $\lambda=8M$.
The ratio to $M\Lambda_j$ grows at fixed $M$ as
$|\ell_0|\eta\lambda^{1-\gamma}/\sqrt M$. Taking
$\lambda\simeq C_* M^\vartheta (|\ell_0|\eta)^{-2\vartheta}$
with large fixed $C_*$ tests the sharp powers of $M$ and the
upper slope norm in (2), and of $|\ell_0|$ when admissible
nonzero time components tend to zero. At $\ell_0=0$ the
first term alone suffices. Section 3.1 of the frame module
supplies the compatible smooth examples on either time face.

## The actual source

For $w_a=\Theta(e_a,e_b)$ take
$\mathcal S=(m^{ca}e_c w_a,e_c w_a-e_a w_c)$.
The normal part of ambient flatness yields full symmetry of
$\mathbf D\Theta$ and its trace vanishes by minimality. Thus
$\mathcal S=(-M_{00,b}+\sum_i M_{ii,b},M_{ca,b}-M_{ac,b})$
with both connection terms of the manuscript's formula (1.6).
Use $F_{\rm src}=\mathcal S$ or $\varrho_q\mathcal S$.
At each scale insert its density before differencing. In the
connection use the actual $\partial_t s_j=\mathsf S_j\partial_t q$.
Only the algebraic form uses $a_{s_j}A^i(s_j)\partial_i s_j$
for its time row.

For the scaled brackets of (3.1) with
$\alpha_j=M\|q_j\|_2$ and
$\beta_j=\alpha_j+\sum_\alpha\|\partial_\alpha q_j\|_2$,
$$
 [\Delta_j F_{\rm src}]^x_{j,2}\lesssim B^2\alpha_j,\qquad
 [\Delta_j F_{\rm src}]_{j,2}\lesssim B^2\beta_j .                  \tag{3}
$$
After normalization the source is a smooth bilinear coefficient
of $(s_j,Y_j)$ acting on $(D_j,\partial_x s_j)$. Here $D_j$
is the full covariant derivative of the unnormalized columns.
By [G9–G15](L14-01-geometry.md), differentiating the recurrence
once costs $\Lambda_k^2+d_k\mu_k^{3/2}B\lesssim\mu_k B^2$
at each step $k\le j$. Thus $[D_k]_{j,\infty}\lesssim B^2$.
In the last step measure $q_j$ in the scaled $L^2$ norm,
either $\beta_j/M$ or at most $C\alpha_j/M$ for the spatial
bracket. The $\partial_t^2s_j$ and $\partial_t^2s_{j-1}$ terms
remain in scaled supremum. The three differences of coefficient,
connection and spatial row therefore cost per unit of input
$$
 C\left(B^2\Lambda_j/M+
           (B^2+\sqrt M B)\Lambda_j/M+B^2\right)\lesssim B^2 .
$$
Use $\Lambda_j\lesssim\min(E_tM,\sqrt M B)$. This permits
arbitrarily large $B$. [T8–T13](L14-02-time.md) independently
give $[D_k]_{j,\infty}\lesssim\min(B^2,E_t\sqrt M B)$.
On the fixed smooth graph uniform rapid decay of $\beta_j$
gives absolute convergence through one derivative in $C(J,L^2)$.
No spatial localization of the source increments is used.

**Why the time input matters.** [R13–R15](L14-03-audit.md),
the [reconstruction](L14-03b-source.md) and the
[second review](L14-03c-check.md) test two high carriers
separated by frequency two above a low quadratic height.
On a plane with $\ell_0\ne0$, $P_1 q=0$ on the time face,
yet $\rho=(\partial_t P_1q)_{\rm t}(0,0)\ne0$. For column zero,
the normalized trace derivative at the origin is
$-2Q_p^{-3/2}\epsilon^2\rho$ for both densities. This refutes
replacement of $\beta_j$ by $\alpha_j$ in the full bracket.
It leaves the first inequality of (3) intact.

## Next manuscript line

[L15](L15.md) takes up field increments and translations.
For $h=(\tau,z)$ and $I_\tau=I\cap(I-\tau)$ the first source
test there is
$$
 \sup_{|h|\le C_0a}\int_{I_\tau}\|\delta_h F_{\rm src}(t)\|_2\,dt
 \stackrel{?}{\lesssim}_{C_0}
 \int_I B^2\sum_l\min(1,a\mu_l)\beta_l(t)\,dt .
$$
The weighted $\theta$ power in (L15.2) requires its own check.
No unweighted endpoint well-posedness conclusion follows from (3).

## Reviewed versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Task](L14.md) | (L14.1)–(L14.2) | B1DC47916EF9 |
| [Frame](../tex/frame.tex) | lem:frame, eq:frame-before, sec:frame-series | B24472725A08 |
| [Source](../tex/source.tex) | lem:src-time, eq:src-mixed, lem:src-increments, eq:src-main, eq:src-obstruction | 002E316EA05A |
| [Geometry](L14-01-geometry.md) | (G1)–(G15) | 8C1C9DDE5B88 |
| [Energy](L14-02-time.md) | (T1)–(T17) | 00E8F7639617 |
| [Review](L14-03-audit.md) | (R1)–(R15) | 5B2C05A0A0F1 |
| [Additional test](L14-03b-source.md) | (1)–(6) | BB8FDAFC86C0 |
| [Second review](L14-03c-check.md) | Empty block and signed trace | 32953F5FBE43 |

The review copy uses local MathML. The TeX source governs.
Native TeX compilation and box widths remain unchecked.
