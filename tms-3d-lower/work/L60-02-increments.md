# L60-02 · The two signs of the launch increment

27 December 2026 · [Assignment](L60.md) · Focused calculation for separate review, edition 17

Take Lemma 3, the interior smoothing error, the short smooth comparison and physical restart at the end of §16, and smooth speed-one cone equality in §15 as inputs. Check those separately in a whole-paper reading. The reference has local slope order $5/3<r\le7/4$. The competing distributional graph has local $L^\infty_\tau H^{5/3}_z$ slope and a locally uniform positive timelike margin up to included faces.

## What a local difference can pay for

Use physical coordinates, after dilation of space and time by $R$ and division of height by $R$. For a compatible row $V=(f,\partial_y h)$ the negative norm is the sum of
$$
 \inf_c\|h-c\|_{L^2(B_\rho)},\qquad
 \sup_{\psi\in C_c^\infty(B_\rho),\,\|\partial_y\psi\|_2\le1}
       |\langle f,\psi\rangle|.
$$
Both are monotone under restriction. Their sum obeys $\mathcal N_\rho(V)=\rho^{5/2}\mathcal N_1(V(\rho\,\cdot))$ since the rescaled primitive divides by $\rho$ and an admissible unit-ball test scales by $\rho^{-1/2}$. Thus the distance $D(a)$ with $\rho(a)=1-2^{-j}-a$ is continuous for rows continuous in local $L^2$. Uniformly for $1/2\le\rho\le1$ we may use a local $L^2$ bound or a global compatible $\dot H^{-1}$ bound. Only tests extend by zero in the latter assertion.

A concrete test rules out zero extension of the velocity itself. Put $f_\delta=\delta^{-1}\eta((\rho-|y|)/\delta)$ with a nonnegative bump of integral one supported in $(1/4,3/4)$ and set the spatial row to zero. A test vanishing on $\partial B_\rho$ has $L^2$ norm in the collar bounded by $C\delta\|\partial_y\psi\|_2$ by the radial fundamental theorem and $\rho\ge1/2$. Thus the local norm is $O(\delta^{1/2})$. A fixed global test equal to one on $B_1$ shows that the negative norm of the zero extension is bounded below by a positive constant. The ratio persists under arbitrary scalar rescaling of the trace.

The reflection resolves this issue. For $c=(-10,40,-45,16)$,
$$
 \sum_i c_i=1,\quad \sum_i i c_i=-1,\quad
 \sum_i i^2 c_i=1,\quad \sum_i c_i/i=-1.
$$
The first three match the two-sided jets through order two. The last kills the trace of the dual test after the collar substitution, whose radial Jacobian at the boundary is $1/i$. The radii stay above $3/8$ in the open collars. The pulled-back test therefore costs $O(\|\partial_y\psi\|_2)$ in $H^1$, including the cutoff by global Sobolev. For the spatial row, extend the centered primitive first. Its $L^2$ bound gives the required global negative norm of its gradient. Replacing the reflected profile by the interior formula continued a short distance outside costs $O_F(\delta^{1/2})$ in $H^3$ for each fixed smooth scalar $F$ by the matching jets. Consequently the resulting compatible smooth traces converge in $H^2$ and in the global negative norm. This replacement can depend on the launch.

The $H^2$ and $L^2$ bounds give the block kernel $2^{-(l-k)_+/3-5(k-l)_+/3}$ at order $5/3$. The ratio of the two window weights consumes at most $\sqrt{1+|l-k|}\,2^{|l-k|/32}$. Hence the extension costs at most $C_E$ in $R_j$. In local comparison, replace the second of two smooth traces by the first plus a smooth approximation of the extended difference. The limiting cost is at most $(1+2C_E)c_L=c_{\rm ph}/2$. The approximation can therefore be chosen admissible. Smooth equality on the cone fixes the left side as the approximation varies. Global comparison and passage to the limit on the right give the local comparison with factor $C_L$, uniformly in $j,\rho$.

## First contact and the two directions of time

Take $\theta=9/5,\ \sigma_0=67/100,\ \sigma_1=84/125,\ \sigma_2=501/500$ for a test. Then $8\sigma_1/3-\theta=-1/125$ and $\sigma_0-2\sigma_2/3=1/500$. In the proof any choices satisfying the strict gaps work. Fix the plane family, these gaps and all smooth constants first. The small radius for uniqueness may depend on both graphs by local continuity. On a finite cover choose the trace size $\delta_0$ first, then the radius $R$ using $R^{b-3/2}\le R^{1/6}$ and the oscillation of the central slope. Shrink the available time at an included face. With $a\le1/4$ and $j\ge2$, the target ball always has radius at least $1/2$.

The smoothed perturbations of the common plane have small $H^{5/3}$ and small $2^{-j/32}H^{5/3+1/32}$ norms. At the reference trace the middle weight costs $O_r(\delta_0)$ by $r>5/3$. Before a first contact $D(a)=2^{-\theta j}$, and including it, the reflected difference in the middle range costs
$$
 \sup_{l\le\sigma_1 j}\sqrt{1+l}\,2^{5l/3}
       \|P_l\mathsf E_{\rho(a)}(A^1-A^0)\|_2
 \lesssim \sqrt{1+j}\,2^{(8\sigma_1/3-\theta)j}.
$$
The additional power $2^l$ is exactly the inverse negative weight, valid on the ball too. Above this range the middle weight is bounded. The other two bounds pass through the block kernel. Thus taking $j$ large after $\delta_0,R$ gives $R_j\le c_L/(4C_{\rm ph})$ for each limiting trace. Smooth approximation raises this to at most $c_L/(2C_{\rm ph})$. After one restart the cost is at most $c_L/2$, still inside the local comparison radius. These estimates do not request an observation of the competitor.

Fix $a$ on one step $[a_-,a_+]$ of length at most $(1+j)^{-1}$. For either choice of physical orientation $\epsilon$, the smooth solution $U^a$ exists in both directions from $s=\epsilon a$. It agrees at launch with $A(a)$ on an open ball containing the closed base, by the smooth correction. On a slightly larger fixed ball inside this agreement set and $B_{3/2}$,
$$
 A(a+h)-U^a(\epsilon(a+h))=
   \epsilon h f_j(a)+o_{a,j}(|h|)\quad\text{in }L^2 .
$$
Only the left path and the single fixed solution are differentiated. The collar includes $B_{\rho(a+h)}$ even for sufficiently small negative $h$. Apply the local $L^2$ restriction to the remainder and the global $\dot H^{-1}$ restriction to the compatible row $f_j(a)$ with zero spatial part. Both estimates are valid for this radius. Compare the restart and the new launch over the exact duration $\rho(a+h)-\rho(a_+)$, obtaining (17.14) for the common target $Y(a)$.

The two-sided increments give continuity relative to the segment, including its last point. Subtract $(C2^{-11j/6}+\delta)(a-a_-)$ from the distance to $Y(a_-)$. A strictly positive terminal value would force a minimum before the terminal face, inconsistent with the negative upper right derivative there. Let $\delta\downarrow0$. Compare the two launches from $a_-$ once, adding the two path errors. With $C_4$ independent of $j$ this yields
$$
 D(a_+)\le C_4D(a_-)+C_4(a_+-a_-)2^{-11j/6}.
$$
There is no repeated comparison cost at the scale of the infinitesimal increments, and no uniformity in the little-oh or the collar width is required.

Take $a_*\le1/4$ so that $\kappa=11/6-\theta-a_*\log_2 C_4>0$. Since $D(0)=0$ by compact smoothing, iteration to a hypothetical first contact gives
$$
 2^{\theta j}D(a)\le a_* C_4^{1+a_*}\,2^{-\kappa j}<1
$$
for large $j$. The same estimate now holds through the entire segment. First restrict to a fixed interior ball and take $j\to\infty$, then exhaust and use continuity. Choose $R<R_0-d$ uniformly for the original cone by compactness. At a step of physical duration $h\le a_*R$ the radii of the center ball and the propagated balls sum to $(R_0-t-R)+(R-h)=R_0-t-h$. This proves the claimed covering for either orientation. The original heights differ by a constant.

I find the comparison supported given the named inputs. The collar test is a failure of a possible replacement for the extension. It does not furnish two solutions with a common trace.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [theorem](../review/2026-12-27-publication-17-final/sections/theorem.tex) | competitor and estimates | 7BA10FD03844 |
| [geometry](../review/2026-12-27-publication-17-final/sections/geometry.tex) | Lemma 3 | 13622645D624 |
| [completion](../review/2026-12-27-publication-17-final/sections/completion.tex) | smooth cone equality | 61C5D5860187 |
| [short](../review/2026-12-27-publication-17-final/sections/short.tex) | smoothing, trace weights, comparison, restart | E49073CD95F2 |
| [cones](../review/2026-12-27-publication-17-final/sections/cones.tex) | all of §17 | 000FA001E00B |
