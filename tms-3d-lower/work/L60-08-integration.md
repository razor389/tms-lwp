# L60 · From the skeptical reading to the integrated text

27 December 2026 · [Card](L60.md) · [Examined paper](../review/2026-12-27-publication-17-final/main.tex) · [Revised paper for fresh review](../review/2026-12-27-publication-18-submitted/main.tex)

The [skeptical report](L60-06-skeptical.md) works from the complete prior article and ordinary mathematics. Its reader used the notation guide for conventions. The [focused test](L60-05-interim.md) and [six remaining original editions](L60-07-references.md) are separate inputs.

## 1. One threshold in the spacetime bound

Fix the compact plane bounds, profiles and finite list in §12. Take the minimum transfer threshold, after fixing the constants for this list. On an arbitrary closed $K$ of positive length $d$ the one-slice estimate in §11 is
$$
 \|P_j Z\|_{L^\infty_KL^2_x}\lesssim\mathfrak D_j(K),
 \qquad Z\in\{w,\Theta,\Theta(\cdot,e_b),\partial_{t,x}q\},
$$
component by component. In the product $A'w^0$ the low coefficient drops out by support. For $j\ge4$ the tail costs $O(2^{-j}\mathfrak D_j(K))$ in $L^2$ and $w^0$ costs $O(2^j E)$ in $L^\infty$. For $j<4$ take $w^0=0$ as there. The rest is controlled by the difference bound. For the ball use the last argument of §11 before integration in time.

Put $a_*=9/28$, $b_*=1/2-a_*$ and $a=1/p_t$, $1/p_x=1/2-a$. The observation lemma for $a_*$ bounds each of these blocks in $L^{1/a_*}_K L^{1/b_*}_x$ by
$$
 C_*\mathcal W_j(a_*,d)\mathfrak D_j(K),\qquad
 \mathcal W_j(a_*,d)=\mu_j^{7a_*/3}d^{a_*/3}
                \min(1,(\mu_j d)^{2a_*/3}).
$$
This block estimate holds even when $7a_*/3=3/4>\gamma$. Summation at $a_*$ would then be unjustified. Interpolate the block first. For $0<a\le3\gamma/7\le a_*$ set $\vartheta=a/a_*$. Apply spatial Hölder at each time, since $1/p_x=(1-\vartheta)/2+\vartheta b_*$. Take the time norm using $\vartheta p_t=1/a_*$. Thus
$$
 \|P_j Z\|_{L^{p_t}_K L^{p_x}_x}
 \lesssim d^{a/3}\mu_j^{7a/3-\gamma}
             \min(1,(\mu_j d)^{2a/3})c_j(K).
$$
The ball costs $d^a c_0(K)$. Now $7a/3-\gamma\le0$ and the telescoping inequality followed by the triangle inequality in $L^{p_t/2}$ gives $d^{a/3}\|c(K)\|_2$. Its constant may depend on the exponents. No new smallness is required as $a$ varies. At $\gamma=2/3$ only $a\le8/28$ follows. In particular $a=1/3$ still has a positive block cost. The Jacobi argument keeps its finite list.

## 2. Order of choices and the trace gap

In §8 the two adjoints each include $\sqrt{W_\lambda}$. Modulating a test on its cube preserves its norm. The summable weights after the eight-variable expansion leave $H_*^{1/2}$ twice. The original all-frequency $H_*$ is finite by integrability and coefficient separation does not change the domain of integration. Thus $C(D+\tau)H_*$ can be absorbed. This concerns the same sign and time.

For the unrestricted one-form supremum in §11 the first source coefficient in the contraction is $C\sqrt{2/N}$. Its constant must be fixed before choosing the band. Choose $N$, then the two band edges so the discarded traces are small relative to $1/\sqrt{N}$, then reduce $\eta$ in the interval budgets. Divide the source for each individual form. No higher norms enter the threshold. Subdivision into optical pieces and summation of output norms on their intersections with an observation set come later.

In §16 choose
$$
 (\theta,\sigma_0,\sigma_1,\sigma_2)=(9/5,67/100,84/125,401/400).
$$
Then $\theta-8\sigma_1/3=1/125$, $\sigma_0-2/3=1/300$, $3\sigma_0/2-\sigma_2=1/400$ and $11/6-\theta=1/30$. In §17 choose $a_*$ (there a physical duration) after $C_4$ with $a_*\log_2 C_4<1/30$. On any initial segment through first contact,
$$
 2^{\theta j}D(a)\le a_* C_4^{1+a_*}
     2^{-(1/30-a_*\log_2 C_4)j}=o(1).
$$
The trace window extends past $2j/3$. For a large fixed $C_4$ comparison may require very short intervals. This leaves the common existence time unchanged since repetition involves only identification. Signed increments and extensions at both faces are detailed in the [focused review](L60-03-cones.md).

The tilted trace example in [the reader's report](L60-06-skeptical.md) checks what is available before time integration. Write $p=(0,p_1,0,0)$, $p_1\ne0$, and add only velocity $v=\epsilon N^{-1/6}w(Nz)$ for $w$ smooth with compact support. The mixed solved coefficient is $2p_1v/(1+p_1^2)$. Hence the velocity error at $N=2^j$ is
$$
 \frac{p_1}{1+p_1^2}\partial_1(S(v^2)-(Sv)^2).
$$
Choose $w$ varying on an open set of positive kernel density. Its variance is compactly supported and nonzero, so its first derivative in direction one cannot vanish identically. Its size is $\epsilon^2 N^{-1/3}$ before differentiation and spatial $L^2$ scaling adds $N^{-3/2}$. This gives precisely $N^{-5/6}$ in $L^2$ and $N^{-11/6}$ in $\dot H^{-1}$ for fixed $\epsilon$. Keep this single-estimate test for specialist review.

## 3. Scope and standard facts

The revised abstract specifies fixed $s$, the physical slope and the competitor class. On a given graph with small $E$, the envelope and the interval count improve the temporary bounds. The term with $\Delta^{-3}$ at $e=c\sqrt\Delta$ costs $O(c^6)$, enough for a mass bootstrap by one. For a uniform quadratic bound one needs $\Delta^{-3}e^4=O(1)$, supplied by $e\le c\Delta^{3/4}$. One then constructs first smooth and then rough graphs, with a second comparison for arbitrary competitors. These arguments need neither an extension of the count to infinite unweighted endpoint chains nor any external geometric uniqueness transfer.

| Where | Ordinary inputs checked | Limits of use |
|---|---|---|
| §§2–6 | Plancherel with finite annular overlap, Bernstein by smooth enlargement, Young, Sobolev embedding in dimension three, integration by parts and Gronwall | The ball is included. The trace argument uses weak compactness after solving for momentum, and the frame and chord estimates are derived. |
| §§7–10 | Smooth ODEs and the inverse function theorem, Fourier series on fixed boxes, Cauchy–Schwarz, Schur and interpolation | Uniform estimates for the ODE, angular sublevels, adjoints, input profiles and the kernel are proved in the paper. No rough Fourier integral theorem is imported. |
| §§11–15 | Spatial convolution, Hilbert duality, homogeneous $\dot H^1\to L^6$, local existence for a locally Lipschitz cutoff equation, Cauchy convergence and dominated convergence | The full one-form transfer, square summation at equality, continuation, Jacobi comparison and frequency returns are proved. The short argument for the Sobolev inequality in homogeneous form is in §14. |
| §§16–19 | Hölder, Poincaré on balls of uniformly comparable radii, compactness of fixed cylinders, finite overlap and completeness | Extension of compatible data, moving-ball comparison, localization at real orders and persistence are supplied in the text. No uniqueness or rough solution theorem is presumed. |

The full source comparison is in the two reports below. In particular the data sizes and conclusions of the immersion paper are reported separately. The full graph proof has no dependence on its gauge choices. The article uses $\mathcal R_j$ for the excess count in §§1 and 12 and $\mathcal Y_j$ for the trace norm in §§16–17. The frame notation stays local to its construction. No threshold, time coordinate, equation label or theorem hypothesis changed.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Focused disposition](L60-05-interim.md) | comparison and first source | 756F3DD11505 |
| [Skeptical reading](L60-06-skeptical.md) | full reader report | 3F75C5A21D9E |
| [Original editions](L60-07-references.md) | remaining six editions | 73B0C1FBB89F |
| [main.tex](../review/2026-12-27-publication-18-submitted/main.tex) | edition 18 submitted | 2C017AF26A8E |
| [cones.tex](../review/2026-12-27-publication-18-submitted/sections/cones.tex) | edition 18 submitted | 853F372CE3E7 |
| [counting.tex](../review/2026-12-27-publication-18-submitted/sections/counting.tex) | edition 18 submitted | 0EC746C5CD44 |
| [introduction.tex](../review/2026-12-27-publication-18-submitted/sections/introduction.tex) | edition 18 submitted | 056AA8816982 |
| [operators.tex](../review/2026-12-27-publication-18-submitted/sections/operators.tex) | edition 18 submitted | DFD0B9C1B80E |
| [short.tex](../review/2026-12-27-publication-18-submitted/sections/short.tex) | edition 18 submitted | B8DE50AA7F2C |
| [theorem.tex](../review/2026-12-27-publication-18-submitted/sections/theorem.tex) | edition 18 submitted | 865276B71319 |
| [transfer.tex](../review/2026-12-27-publication-18-submitted/sections/transfer.tex) | edition 18 submitted | 81FD964BEF0F |
