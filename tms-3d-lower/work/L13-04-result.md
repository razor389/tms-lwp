# L13-04 · Full frame, absolute convergence and the mixed tail

24 December 2026 · [Card](L13.md) · [TeX](../tex/frame.tex)
· [Review copy](../review/2026-12-24-frame.html) · [Fresh audit](L13-03-audit.md)

## Verdict

**Proved on a given smooth graph.** Lemma 1 of the manuscript
establishes (L13.1)–(L13.4). This is the first manuscript module
for the [reviewed strict proof](L12-05-result.md). Its argument
starts from the physical divergence equation. The proof of
Lemma 1 uses no source estimate or assumption about later
optical or endpoint estimates.

Let $|p|\le A_1,\ Q_p\ge q_1>0$, take the fixed affine plane
chart of (1.2), and let $q=dF\in C(J,H^\infty)$ come from a
smooth exact graph on a closed interval $0<|J|\le1$.
Take $2/3\le\gamma\le3/4$ and $E=\sup_J\|q(t)\|_{H^{1+\gamma}}$
sufficiently small. Constants use only $A_1,q_1$ and the spatial
cutoff. With $s_j=\mathsf S_jq$, $q_j=P_jq$, $\mu_j=2^j$,
$d_j=\|q_j(t)\|_\infty$, set
$$
 \Lambda_j=\sum_{k\ge0}\min(\mu_k,\mu_j)d_k,\qquad
 B_{>l}^2=\sum_{j>l}\mu_j d_j^2,\qquad B=B_{>-1}.
$$
All norms use positive components and $dx$ or $dt$. Truncated
arrays $K_j=\mathbf D^{s_j}e^{(j)}$ are compared at the same
chart point, $K_{-1}=0$. Uniformly for $l\ge-1$, at either face
and in the interior,
$$
 \begin{aligned}
 \|\partial_{t,x}s_j\|_\infty&\lesssim\Lambda_j,\qquad
 \sup_j\|e^{(j)}-I_4\|_\infty+\|e-I_4\|_\infty\lesssim E,\\
 \|\mathbf D e-K_l\|_\infty
 &\le\sum_{j>l}\|K_j-K_{j-1}\|_\infty
 \lesssim\sum_{j>l} d_j\Lambda_j\\
 &\lesssim B_{>l}^2+
   \left(\sum_{k\le l}\mu_kd_k\right)\left(\sum_{j>l}d_j\right)
 \lesssim B B_{>l}.
 \end{aligned}                                                     \tag{1}
$$
At $l=-1$ this gives the full connection bound. Integration gives
absolute convergence in $L^1_J L^\infty_x$ with remainder at most
$C\|B\|_{L^2(J)}\|B_{>l}\|_{L^2(J)}$. Higher norms are used
only for smooth convergence on a fixed graph and existence of the
examples.

## Checks at the two critical steps

* The projection calculation [L13-01 (P1)–(P13)](L13-01-projection.md)
  and coordinate calculation [L13-02](L13-02-time.md) agree with
  [L13-03 (R2)](L13-03-audit.md). For $v=s_j$, $w=s_{j-1}$,
  $R=I_4-U_v\otimes q_j$, the residual of the unnormalized
  derivative after subtracting $R D_{\alpha,j-1}$ is
  $[a_w^2 H_v q_j\otimes\partial_\alpha w-
  a_v^2 H_v\partial_\alpha v\otimes q_j]Y_{j-1}$.
  Both terms retain the undifferentiated block. The bound
  $\|D_{\alpha,j-1}\|_\infty\lesssim E\Lambda_j$ pays for
  $(R-I_4)D_{\alpha,j-1}$ and for changing the coefficients of
  the normalized derivative. This gives actual increments
  in (1). The remaining kernel on $\sqrt{\mu_k}d_k$ is
  $2^{-|j-k|/2}$.
* For the time component, integration by parts on the high tail
  uses $\|\partial_x K^{\rm cut}_j\|_1+
  \|K^{\rm cut}_j\|_{3/2}\|\partial_xq\|_3\lesssim\mu_j(1+E)$.
  The sharper reviewed calculation (T5) bounds
  $\|\partial_t s_j-A^i(s_j)\partial_i s_j\|_\infty$ by
  $C E_t\mu_j^{1/2-\gamma}\Lambda_j$. Neither step applies the
  solved equation to the truncated slope.

## Exact tests and next calculation

In §3.2 a pure time tilt $\ell=\kappa\,dt\ne0$ gives $s_0=0$
but $\partial_t(s_0)_{\rm t}(0,0)=2\kappa\lambda a^2+
O(a^2/\lambda+\lambda a^3)$ with $a=c\lambda^{-1-\gamma}$.
In §3.3 the horizontal plane gives
$(\mathbf D_1e_1-\mathbf D^{s_0}_1 e_1^{(0)})(0,0)
=-A\epsilon(1-\epsilon^2)^{-1}\partial_t$.
At fixed large carrier $\lambda$, $B_{>0}^2\simeq\lambda\epsilon^2$
cannot bound this as $\epsilon\downarrow0$. At
$\epsilon=A\lambda^{-3}$ it realizes the mixed term in (1)
even with growing separation. The time component test (T14)
gives an independent example. Section 3.1 justifies the short
exact realizations. These tests require the indicated planes.

The next manuscript calculation is [L14](L14.md). The stronger
shortcut $\|\partial_t^2s_j\|_\infty\lesssim\mu_j\Lambda_j$
fails for a time tilt by the last test in L13-03. Reconstruct
the estimate with the additional low output term and then
$$
 [\Delta_j F_{\rm src}]_{j,2}\lesssim B(t)^2\beta_j(t)
$$
for the two densities in [L0-04 (1)](L0-04-result.md).
This is a new exposition and review of an existing strict input.
No unweighted endpoint assertion has been deduced.

## Reviewed inputs

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Task](L13.md) | (L13.1)–(L13.4) | 41471C5BB48B |
| [Projection](L13-01-projection.md) | (P1)–(P13), examples | 8099D865A1E9 |
| [Time](L13-02-time.md) | (T1)–(T14) | EF604CB61F39 |
| [Review](L13-03-audit.md) | (R1)–(R3), exact graphs | 80D4CE9BA6A0 |
| [Manuscript](../tex/frame.tex) | lem:frame, eq:frame-tail, eq:frame-recurrence, eq:frame-witness | B24472725A08 |
| [Strict proof](L12-05-result.md) | (1)–(3) | 4FC0B284A006 |
| [Next input](L0-04-result.md) | (1), (3)–(6) | D3AA92EC7352 |

The standalone TeX source is authoritative. No native TeX compiler
was available. The offline MathML copy checks formula rendering
and navigation. TeX line breaks and box widths remain unverified.
