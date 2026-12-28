# L23-04 · Angular sublevels and observation on one interval

25 December 2026 · [Card](L23.md) · [Manuscript](../tex/dispersion.tex)
· [Offline copy](../review/2026-12-25-dispersion.html)
· [Geometry](L23-01-cone.md) · [Observation](L23-02-observation.md)
· [Full scalar test](L23-02b-degenerate.md)
· [Independent referee](L23-03-audit.md) · [Geometry audit](L23-03b-check.md)

## Verdict

**(L23.1)–(L23.3) hold** for bounded $G^2\mathcal V$, where
$G=E M^{-\delta}$ and $\mathcal V=(\lambda/M)\mathcal J$.
This includes every interval needed by the strict proof and
the [D3 grid](M0.D-22-grid.md) at the original frequency.
**All three can fail** if the forcing budget is unrestricted.
The counterexample uses one allowed spatial tilt and anchor
on a smooth exact graph and the corrected comparison operator.
It leaves the well-posedness question at $s=8/3$ open.

Use the original slices $y=C_p X=(t,x)$, $|p|\le A_1$,
$Q_p\ge q_1>0$, $\ell=C_p^{-T}p$, $q=dF\in C(J,H^\infty)$
on an exact smooth graph. Use $dt,dx$, positive component
norms, surface area, $d\xi=\rho^2d\rho\,d\omega$ and unitary
Fourier transform. Let $I\subseteq J$ be closed,
$0<d=|I|\le|J|\le1$, $2/3\le\gamma\le3/4$,
$\delta=\gamma-1/2$, $E=\sup_J\|q\|_{H^{1+\gamma}}$.
Keep the cutoff, notation and thresholds of
[Section 1](../tex/dispersion.tex), in particular
$$
 \begin{aligned}
 M&=2^k\ge1,\quad \lambda=2^j\ge\max(2,M),\quad
 M(1+Md)\le C_0\lambda,\\
 \Lambda&=\sum_l\min(M,2^l)\|P_l q\|_\infty,\qquad
 \mathcal J(P)=\int_P\Lambda^2/M\,dt,\quad
 \mathcal J=\mathcal J(I),\quad D=\sqrt{Md\mathcal J}.
 \end{aligned}
$$

Take $E,D$ small, $d\Lambda(t_*)^2\le2M\mathcal J$ at a common
interior anchor, $K=\Lambda(t_*)+M\mathcal J$. On
$\mathbf g_v$ for $v=dA$, $A=\mathsf S_kF$ keep
$u(t_*)=x\cdot\omega$, $L'_v=H_vdu$, $L_v=b_vL'_v=T_v+N_v$,
$c=(\ell+v)(L'_v)$ and $\widetilde u=u+hc$ with $h=F-A$.
Restrict this same family to smaller sets. The constants allow
the fixed plane bounds, $C_0$, cutoff profiles, annuli, exponents
and indicated budget bound. They are uniform in signs, scales,
slices, higher graph norms, angular masks and sampling measures.

## Moving the pole

For $\tau=|t-s|$, $R_0=|x-y|$, $S_0=\tau+R_0>0$, take
$s\le t$ by exchange. For any width $\nu>0$ and small $E,D$
alone, put $e_{st}=\min(G,\sqrt{\mathcal J([s,t])/(M\tau)})$,
retaining the first entry at equal times. The manuscript proves
$$
 |\{|\Delta\widetilde u|\le\nu\}|\lesssim
 \min(1,\nu/S_0+\mathbf1_{\{\tau/2\le R_0<2\tau\}}a_{st}^2),
 \qquad a_{st}=\min(e_{st},G(e_{st}+K/M)).
                                                                    \tag{1}
$$
In homogeneous label notation let $Z=\partial_\eta\mathcal U$,
$\mathcal Z=\partial_x Z$, $w=(L'_v)^{\rm sp}/(L'_v)^0$,
$B=U_v^{\rm sp}-U_v^0 w$ with $U_v=H_v(\ell+v)$.
Transport gives $\partial_\eta\mathcal C=\mathcal Z B$.
Thus the pole can be chosen with the extra displacement
$\Delta h B(s,y)$ inside the ray chord. The remaining label
gradient costs $O(G S_0(e_{st}+K/M))$ plus a small multiple
of the displaced chord length. Pair that gradient at the fixed
events with the radial and meridian directions. Clipping on
meridians avoids any global monotonicity assumption.

As $dK^2\lesssim M\mathcal J$, near the cone
$\lambda S_0 a_{st}^2\lesssim G^2\mathcal V$.
The independent displacement argument of
[L23-01 (7)–(8)](L23-01-cone.md) also allows replacing $a_{st}$
by $\mathbf1_{\{MS_0<1\}}D m_h|\Delta h|/S_0$,
$m_h=M\sup_{I,x}|h|$. Thus even bounded $D^2m_h^2\mathcal V$
suffices and $MS_0\ge1$ needs no forcing restriction.
A value-only perturbation fails in the scalar cutoff test
after L23-01 (5).

The [first referee](L23-03-audit.md) found an error in the
initial parallel check. For $z=x\cdot\omega_0-t$,
$A=A(z)$, $F=F(z)$, the coefficient is
$c=\alpha_0/(1+A'\alpha_0)$, $\alpha_0=\ell(m^{-1}dz)$.
It need not vanish. The corrected differential remains null
since it is proportional to $dz$. The final text also
specifies the finite Lorentz sum, plateau and coarse prefactor.

## Observation

With bounded $G^2\mathcal V$ the two same-sign rows from the
card have kernel bounded by
$C\lambda^3\min(\alpha^2,(1+\lambda S_0)^{-1})$, including
the diagonal. This uses radial integration with both row factors
and the volume weight. Opposite signs can give size $\lambda^3$
at $t+s=2t_*$, $x=y$ on the plane. Combine signs after norm
estimation. For angular support of area at most $4\pi\alpha^2$,
$0<\alpha\le1$, and positive finite nonzero observation measure
$\sigma$ let $m_\alpha$ be its largest mass in a closed interval
of length $1/(\lambda\alpha^2)$ and $m_T=\sigma(I)$.

The $L^2(d\sigma)L^\infty_x$ and $L^{p_t,2}(d\sigma)L^{p_x}_x$
costs per unit input are respectively bounded by
$$
 C\lambda^{3/2}\alpha\sqrt{m_\alpha\log(1+m_T/m_\alpha)},\qquad
 C_{p_t}(\lambda^3\alpha^2 m_\alpha)^{1/p_t},
 \quad 2<p_t<\infty,\quad 1/p_t+1/p_x=1/2 .                       \tag{2}
$$
This includes atoms. For ordinary time on any measurable set
of length $d'$ and full input the two costs at $p_t=3$ are
$C\lambda\sqrt{\log(1+\lambda d')}$ and
$C\lambda^{2/3}\min(1,(\lambda d')^{1/3})$.
At unrestricted forcing [L23-02 (7)](L23-02-observation.md)
allows adding $C\mathcal V$ inside the first logarithmic
factor, i.e. replacing the logarithm by
$\log(1+m_T/m_\alpha)+C\mathcal V$.

**M0.B revisited.** For a flat scalar cap of radius $\alpha$
in radians, with observation speed at most $1+\upsilon$,
$0\le\upsilon\le1$, set $w=\min(\upsilon,\alpha^2)$.
Let $\mathscr K_w$ on $L^2(d\sigma)$ have kernel
$w/(1+\lambda w|t-s|)$. The sharp squared norm, maximized
over paths, is comparable to
$\lambda^3(\alpha^2m_\alpha+\|\mathscr K_w\|)$.
For unrestricted sampling take $\upsilon=1$. See L23-02
(10)–(13) and its real-gradient realization (14)–(19).
For example on $I=[0,\lambda^{-1/3}]\subset J=[0,1]$,
real exact slope examples of annular data size
$a_\lambda=\lambda^{5/3}\|q(0)\|_2$ have
$$
 \lambda^{1/2}\|P_j q\|_{L^2_I L^\infty_x}
       \asymp a_\lambda\lambda^{-1/6}\sqrt{1+j},\qquad
 H_{2/3}(J)\asymp c_j(J)\asymp a_\lambda .                        \tag{3}
$$
Take $a_\lambda=a_*\lambda^{-1/2}$ on any fixed admissible
plane, or small fixed $a_\lambda=a_*$ on a horizontal plane.
Every exact causal sample costs at most
$C a_\lambda\lambda^{-1/6}$ in the first norm.
The manuscript gives a separate proof allowing arbitrarily
small amplitude. A single such example does not decide the sum
over a partition of one evolution.

## Failure at unrestricted forcing

The construction [L23-01 (S1)–(S11)](L23-01-cone.md) uses
an admissible spatial tilt with $\ell_1>0$, $\ell_2\ne0$.
It gives an exact graph on $[0,1]$, $\gamma=2/3$, with
arbitrarily small $E,D$ and a good anchor at $1/2$.
A tilted graph obtained by the spatial shear in (S4)
retains the original time slices. The key sizes are
$M^{-1/30}$ for $\sigma$ in that construction,
$\sigma M^{-3/2}$ for the tail height, $\sigma M^{-2/5}$
for its time derivative, and $\sigma M^2$ for the differentiated
launch contribution (S9). Their last three factors multiply
to order one.

The saddle gives a logarithmic excess on one fixed sector.
Varying the velocity amplitude gives a stationary direction
with Hessian of rank one as in [L23-02b](L23-02b-degenerate.md).
Fix this graph and $M$ before letting $\lambda$ grow.
For $T_0=\lambda^{-3/4}$ and $L_0=\lambda T_0$ the coherent
area $\gtrsim_M L_0^{-5/6}$ contradicts (L23.1).
On the **full** scalar row the lower bounds on $[0,T_0]$ are
$$
 c_M\lambda L_0^{1/12},\qquad
 c_{M,p_t}\lambda^{2/p_t} L_0^{1/(6p_t)}
                                                                    \tag{4}
$$
in the two norms of (2). The first holds on a single path,
contradicting the unmasked kernel bound by Schur. Following
the stationary direction as in [the referee calculation](L23-03-audit.md)
after (R15) allows $T_0=\lambda^{-1/4}$ in this test and
gives the first lower bound $c_M\lambda^{17/16}$.
The [geometry review](L23-03b-check.md) checks the exact
construction and both tests. These are restrictions with
the original anchor. No failure for every anchor or for
the physical Cauchy evolution follows.

## Handoff

The first new manuscript estimate is the local projection
recovery [L24.1](L24.md), before transferring (2) to the
spatially projected one-form system and then to the actual
slope. The [endpoint application](M0.D-22-grid.md) still
requires the signed operator estimate (5) or a replacement.
The offline copy has 332 source-matched MathML formulas,
16 numbered equations and 23 labels. Native TeX layout
remains unchecked.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Manuscript](../tex/dispersion.tex) | Sections 1–3 | DB6E57711D97 |
| [Geometry](L23-01-cone.md) | (1)–(9), (S1)–(S11) | E2A8E866EAA1 |
| [Observation](L23-02-observation.md) | (1)–(20) | E8B7CED835BF |
| [Full test](L23-02b-degenerate.md) | (1)–(4) | 7EC9B5B36965 |
| [Audit](L23-03-audit.md) | (R1)–(R15), moving center | 4241E7E2D1AF |
| [Geometry check](L23-03b-check.md) | Exact example, full kernel and D3 | 99D07887B9C8 |
