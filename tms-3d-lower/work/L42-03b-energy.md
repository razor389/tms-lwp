# L42-03b. Independent review of the integrated slice energies

26 December 2026

## Verdicts

- **Lemma `lem:energy`, lines 27–120. Supported under its stated inputs.** The single finite trace suffices, including backward evolution. The coefficient of the initial frame norm in `eq:unit` is one. This is an additive estimate with an error involving the supremum on the intervening interval.
- **Proposition `prop:columns`, lines 129–205. Supported under its stated inputs.** Both estimates hold for every starting slice. The first uses one exponential. The second uses a conserved coordinate density and has no time integral in its constant.

I found no unsupported mathematical line in these two arguments. The first publication issue is the operator glyph on line 16. Resolutions are below. I read the statements first and derived the stress, column and relative area identities independently before reading the proofs.

## Reviewed versions

Paths in the table are relative to `tms-3d-lower/publication/`. The mathematical inputs were confined to these files. The main theorem proof and introductory discussion are outside this review.

| File | SHA-256 |
|---|---|
| `main.tex` | `45A8A82259D9F63C4CEA72776D266257487824DF6DFB0A4B765A0CA39A762F73` |
| `sections/theorem.tex` | `7BA10FD038443A8B655A84C0C338331F445CF6FDA581F947D3665A1CFB7576FF` |
| `sections/geometry.tex` | `880BBB66E601CF1149A33136FF11C1DDBDA97E2FA9B0E2A734FB818793D66D83` |
| `sections/traces.tex` | `FBF22C2D7262DA2E30E552089718D72C12AE3A8EF0449349561B9B3C64B3AC55` |
| `sections/energy.tex` | `7F9D592BAC2C8CF29D9197741C9C532A0A482C20D204E88E066F92A351AD1993` |
| `../../tex/krs.sty` | `96D39B73944DF059CA36D66E46D170D6D7564A3B3A6DCBE2F4E1A8B660B305F0` |

## Inputs and scope

Use `theorem.tex` 10–18, 28–45 and `geometry.tex` 34–78, 89–133, 156–217, 342–353. Take any $|p|\le A_1$, $Q_p\ge q_1>0$ and the linear chart $y=C_pX$, with the same time slices. Assume a smooth exact graph on a closed normalized interval $0<|J|\le1$, $q=dF\in C(J,H^\infty)$, $E=\sup_J\|q\|_{H^r}\le\varepsilon$, $5/3\le r\le7/4$. Constants depend only on $A_1,q_1$ and the cutoff. In particular $\delta_p=(|p|+E)E$ is uniformly small. Proposition `prop:frame` supplies the full $\|\mathbf D e\|_\infty\lesssim B^2$ and the $O(\delta_p)$ coefficient bounds. Smoothness makes $\int_I B^2=\mathcal I(q,I)$ finite without requiring its smallness. Neither `lem:trace` for rough graphs nor a later spacetime bound enters. These estimates concern a given graph.

## Current and traces

Take a locally $C^1$ one-form up to both faces, with one $L^2(dx)$ trace and $(f,\Omega)=(\mathbf D^\alpha G_\alpha,dG)\in L^1_J L^2_x$. For real components, metric compatibility gives
$$
\mathbf D^\alpha S_{\alpha\beta}
=fG_\beta+G^\alpha(\mathbf D_\alpha G_\beta-\mathbf D_\beta G_\alpha).
$$
Contracting with $-e_0$ differentiates the multiplier with the minus sign of `eq:divergence`. Since $T^\flat=-n\,dt$ and $\varrho\,dx=n\,d\mu_g$, the positive density is $D=2\varrho\mathfrak j^0$. In the $e$ frame,
$$
2\mathfrak j=|\widehat G|^2 e_0-2G(e_0)\sum_i G(e_i)e_i .
$$
The spatial length is bounded by the time component. Writing $\mathfrak j=aT+Y$ gives $a=n\mathfrak j^0$, $|Y|_g\le a$, $\mathfrak j^{\rm sp}=Y-\beta_{\rm sh}\mathfrak j^0$. This proves the speed bound in `eq:speed`. The same frame formula gives $D=|\widehat G|^2+O(\delta_p)|G|^2$ and $D\simeq|G|^2$. These estimates sum over real and imaginary components and all columns. Pointwise Cauchy–Schwarz on the array gives $|W|\lesssim B^2|G|^2+|G||(f,\Omega)|$ with no dependence on its finite size.

For either $\epsilon=\pm1$, differentiating the compactly supported integral at $s+\epsilon\sigma$ gives the side term $\vartheta'(2D+\epsilon V\cdot x/|x|)\le0$. Here $R>3$ keeps the profile constant near the origin throughout. The local source integral costs $CB^2 M_R+C\sqrt{M_R}\|(f,\Omega)\|_2$. Regularization by $\zeta^2$, integration, then $\zeta\downarrow0$ and $R\uparrow\infty$ justify lines 93–98 without an assumed global bound on $G$.

Now $V,W\in L^1(dt\,dx)$. Fixed spatial cutoffs remove the boundary flux and give absolute continuity of $\mathcal E$. Dividing by $2\sqrt{\mathcal E+\zeta^2}$ bounds the absolute derivative of this square root by $C(B^2\|G\|_2+\|(f,\Omega)\|_2)$. After integration the bound survives at $\zeta=0$. At each face divide the integrated density error by $\sqrt{\mathcal E}+\|\widehat G\|_2\gtrsim\|G\|_2$, with zero handled directly. The two additive errors cost $C\delta_p\sup_I\|G\|_2$, yielding precisely `eq:unit` in either order. Continuity of total and fixed-ball mass yields locally uniform small tails, hence strong continuity at every time. For a finite family the joint energy controls $\sup_t\|G(t)\|_{L^2_x\ell^2}$. To place the square sum outside the supremum, apply the lemma separately to the components and use $\|(\|F_j\|_{L^1_tL^2_x})_j\|_{\ell^2}\le\|F\|_{L^1_t L^2_x\ell^2}$ for the sources.

## Columns and area

For every $b$,
$$
\mathbf D_\alpha G^{(b)}_\beta
=(\mathbf D_\alpha\Theta)(\partial_\beta,e_b)
 +\Theta(\partial_\beta,\mathbf D_\alpha e_b).
$$
Codazzi and zero trace remove the first term upon antisymmetrization or $H$-contraction. For $e_c w_{ab}$ the additional term is $G^{(b)}(\mathbf D_{e_c}e_a)$, whose difference under interchange of $c,a$ is $G^{(b)}([e_c,e_a])$. This confirms lines 141–160 including mixed indices. The solved time entries and $a_q$ bounded above and below give $|G|\simeq|w|\simeq|\partial_xq|$ for the full arrays. Thus the combined source is at most $CB^2|G|$. The global identity already justified for finite arrays gives $|\mathcal E'|\le CB^2\mathcal E$ directly.

Independently, $C_p m^{-1} C_p^T=(m-\ell\otimes\ell)^{-1}=m^{-1}+c^{-1}\ell^\sharp\otimes\ell^\sharp$ with $c=Q_p^{-1}=1-m^{-1}(\ell,\ell)$. Expanding $cQ(P(v))$ yields $A(v)^2+c\,m^{-1}(v,v)$. Differentiation gives both expressions for $R_v$ in lines 182–190. The constant chart converts the divergence of $C_p m^{-1}P/\sqrt{Q(P)}$ exactly into the physical equation. Hence
$$
\partial_\alpha\mathfrak h^\alpha
=R_{v_\alpha}(\partial_t q_\alpha-\partial_\alpha q_{\rm t})
 -q_{\rm t}\partial_\alpha R_{v_\alpha}=0 .
$$
The time dual has sign $m^{00}=-1$, so the leading density is $c(m^{-1}(q,q)/2+q_{\rm t}^2)=c|q|^2/2$. The error from $|\ell|\,|q|^3$ is $O(\delta_p)|q|^2$ even at $p=0$. Spatial exhaustion costs $O(R^{-1})\int_J\|q\|_2^2dt$. Conservation with $dx$ and $c\ge(1+A_1^2)^{-1}$ yields the stated factor after taking square roots.

## Adversarial checks and resolutions

On any admissible affine graph $q=0$, the normalized metric is $m$. Set $J=[0,1]$, $\psi_\lambda=\lambda^{1/2}\psi(\lambda x)$ for nonconstant smooth compactly supported $\psi$. Let $G=(0,\chi_\lambda(t)\partial_x\psi_\lambda)$ with a smooth monotone rise from zero to one on the final $\lambda^{-2}$ interval. The final norm is $\|\partial_x\psi\|_2$, the divergence costs at most $\lambda^{-1}\|\Delta\psi\|_2$ in $L^1L^2$, and the spatial curl vanishes. The mixed entries $(\Omega_{0i})_{i=1}^3$ cost exactly $\|\partial_x\psi\|_2$. This breaks a spatial-curl-only variant and confirms the need for the retained terms. As a local sign test, at $q=h(x^1-t)(-1,1,0,0)$ with small $h$, $\varrho=A$, $R=0$ and $\mathfrak h^0=\mathfrak h^1=ch^2/A$. The null profile checks the density identity only, since it lacks transverse decay.

1. **Resolve the glyph before typesetting.** `energy.tex` 16, 29, 33, 41, 60, 94, 108 use `\mathscr L`. No provider appears in the reviewed preamble or shared style. Use a defined symbol such as `\mathfrak L` consistently, or provide `\mathscr` in the publication preamble. Keep it distinct from the vertical linearization $\mathcal L_q$. Verify with a native build when available. This was a source inspection.
2. **Notation.** Rename the elapsed time $u$ on lines 84–96 to $\sigma$ to keep $u$ for the optical function of `geometry.tex` 134–138.

I request no mathematical change to either statement. I have made no claim-status decision.
