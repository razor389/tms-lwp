# D08c · The current and the differentiated average

22 December 2026 · [Frame](D08-frame.md) · [Chord](D08-chord.md) · [Original estimates](D01-forms.md)

## 1. Energy from any slice

Work under D08a. On any closed subinterval $J\subset I$ take a
locally $C^1$ one-form $G$ up to both faces, with
$$
 \mathcal L G=(\mathbf D^\alpha G_\alpha,dG),\qquad
 E_G=\sup_{t\in J}\|G(t)\|_2<\infty,\qquad
 \mathcal F_G=\|\mathcal LG\|_{L^1_JL^2_x}<\infty .
$$
There is no frequency restriction on $G$. For any $s_1\in J$,
$$
 E_G+\mathcal F_G\lesssim \|G(s_1)\|_2+\mathcal F_G . \tag{1}
$$
Here the only interval requirement is $\mathcal I(J)\le1$.
For complex forms estimate real and imaginary parts separately.

For a real form use the stress tensor and future current
$$
 S_{\alpha\beta}=G_\alpha G_\beta
             -\tfrac12\mathbf g_{\alpha\beta}H_q(G,G),\qquad
 \mathfrak j^\alpha=-S^\alpha{}_\beta e_0^\beta .
$$
By metric compatibility and the torsion-free identity
$(dG)_{\alpha\beta}=\mathbf D_\alpha G_\beta-\mathbf D_\beta G_\alpha$,
$$
 \mathbf D_\alpha\mathfrak j^\alpha=
 -\big((\mathbf D^\alpha G_\alpha)G_\beta+
                   G^\alpha(dG)_{\alpha\beta}\big)e_0^\beta
 -S^\alpha{}_\beta\mathbf D_\alpha e_0^\beta . \tag{2}
$$
The last contraction sees only the symmetric part of the
lowered derivative. D08a (1) bounds it by $C B^2 |G|^2$.

Use the slice metric $g=(\mathbf g_{ij})$ and the shift
$\beta^i=g^{ij}\mathbf g_{0j}$ with $g^{ij}$ the spatial inverse.
Then
$$
 T=n^{-1}(\partial_t-\beta^i\partial_i),\qquad
 T^\flat=-n\,dt,\qquad \varrho=n\sqrt{\det g}.
$$
All these coefficients are uniformly bounded and $n=1+O(\varepsilon)$,
$\beta=O(\varepsilon)$, $g=I_2+O(\varepsilon)$ by the graph
formula in the conventions. Write $e_0=aT+V$ with $V$ tangent
to the slice. Then $a>0$, $a^2-|V|_g^2=1$ and $a+|V|_g$ is bounded
by D08a (1). With $G_{\rm sp}$ the pullback to the slice,
$$
\begin{aligned}
 \varrho\mathfrak j^0
 &=\sqrt{\det g}\,S(T,e_0)\\
 &=\sqrt{\det g}\left(
 \frac a2\big(G(T)^2+|G_{\rm sp}|_g^2\big)+G(T)G(V)\right)
 \simeq |G|^2 .
\end{aligned} \tag{3}
$$
Indeed $a-|V|_g=(a+|V|_g)^{-1}$, and $(G(T),G_{\rm sp})$
is uniformly equivalent to the coordinate array.

Put $\mathcal H(t)=\int\varrho\mathfrak j^0\,dx$.
Integrate $\partial_\alpha(\varrho\mathfrak j^\alpha)$ between
two arbitrary slices against a spatial cutoff equal to one
on the ball of radius $R_0$ and zero beyond $2R_0$.
The spatial derivative costs at most $C |J| E_G^2/R_0$.
By (2) the spacetime source is absolutely integrable.
Pass to the limit at each end and in the interior to get an
absolutely continuous mass satisfying almost everywhere
$$
 |\mathcal H'|\lesssim
 \|\mathcal LG(t)\|_2\sqrt{\mathcal H}+ B^2\mathcal H .
$$
Apply the integrating factor inequality in either direction
from $s_1$ to $(\mathcal H+\eta)^{1/2}$ for $\eta>0$.
The exponential is at most $\exp(C\mathcal I(J))$.
Letting $\eta$ decrease to zero proves (1), including both faces.

In fact $G\in C_J L^2_x$. Write (3) as $|M(t,x)G|^2$ with
$M$ the positive square root of the uniformly positive matrix.
The local continuity and the uniform bound give weak continuity
of $MG$ by compactly supported tests and density. Its norm is
continuous by the mass identity, hence $MG$ is strongly continuous.
The bounded inverses $M^{-1}(t,\cdot)$ act strongly continuously
on any fixed $L^2$ vector by dominated convergence.

## 2. Differentiating the mass

Now take $J,J',r,\iota$ as in D08b, and use its box and weights
$D=\mathcal A_r B(t)$, $B_P=B(t)$, $B_R=B(t')$.
Fix a smooth profile $K_1$ in the box and another such profile
$\kappa_0\ge0$ of integral one. Define, component by component,
$$
\begin{aligned}
 B_{K_1}w(P)&=\int k_{K_1}(P,R)w(R)\,dV_{\mathbf g}(R),
       &m_{K_1}&=B_{K_1}1,\\
 \mathcal T[K_1]&= B_{K_1}-\alpha B_{\kappa_0},
       &\alpha(P)&=m_{K_1}(P)/m_{\kappa_0}(P).
\end{aligned}
$$
Use the entire slab $J$ for the input. All derivatives below
hold with the profile fixed, including at a face by one-sided
limits. The kernels have locally uniform compact support in $R$.

Since the full support is covered once, D08b (8)–(9) give
$$
 \left|m_{K_1}-\int K_1\,d\theta\right|
 \lesssim\min\big(\|K_1\|_1\varepsilon^2 r^{2/3},
                         \|K_1\|_\infty rD^2\big) . \tag{4}
$$
For the second estimate use
$\int_{\rm box} B_R\,d\theta\lesssim D$ by $d\theta\lesssim r^{-3}dR$
and the spatial area $O(r^2)$. In particular $m_{\kappa_0}\ge1/2$
and $|\alpha|\lesssim\|K_1\|_1$.

Differentiate in $P$ at fixed $R$ before changing variables.
By D08b (1),
$$
 e_b m_{K_1}=-r^{-1}\int(\partial_b K_1)(\theta)
                         \mathcal J(P,R)\,d\theta+\mathcal U_b,\qquad
 |\mathcal U_b|\lesssim\|K_1\|_{C^1}
           \min(\varepsilon^2 r^{-1/3},D B_P).
$$
The leading integral has only $\mathcal J-1$ left since
$\int\partial_b K_1=0$. Apply (4) to $\partial_b K_1$.
The quotient rule yields
$$
 |e_b m_{K_1}|+|e_b\alpha|
 \lesssim\|K_1\|_{C^1}\min(\varepsilon^2 r^{-1/3},D(D+B_P)).
 \tag{5}
$$
This argument avoids differentiating the density of the full graph.

## 3. Commutation and constants

For the commutator $[e_b,B_{K_1}]=e_b B_{K_1}-B_{K_1}e_b$
integrate in $R$ with the graph measure. Its kernel is
$$
 \mathcal D_{b,K_1}=(e_b^P+e_b^R)k_{K_1}
                 +(\operatorname{div}_{\mathbf g} e_b)(R)k_{K_1}.
$$
The plus sign follows from
$\varrho\operatorname{div}_{\mathbf g}e_b
 =\partial_\alpha(\varrho e_b^\alpha)$.
There is no end term by D08b §5. The kernel of
$[e_b,\mathcal T[K_1]]$ is consequently
$$
 \mathcal D_{b,K_1}-\alpha\mathcal D_{b,\kappa_0}
                             -(e_b\alpha) k_{\kappa_0}. \tag{6}
$$
The integral against $1$ vanishes since $\mathcal T[K_1]1=0$.
By D08a (1) the divergence costs $C B_R^2$. For this term we
retain the full square even though D08b (10) and (5) give
stronger bounds on the other terms. Thus (6) is bounded by
$$
 C\|K_1\|_{C^1}\mathcal B_r(h)
       \big(B_P^2+B_R^2+\mathcal A_r(B^2)(t)\big). \tag{7}
$$
For $\mathcal T[K_1]$ itself the bound has the weight in
parentheses replaced by one. For $q=0$ the frame and density
are constant, the chord is $h$ in frame coordinates, and
(6) vanishes identically.

## 4. The list of derivatives

Write $w_a=G(e_a)$, $e^a$ for the dual coframe, and
$G_{K_1}[w]=(\mathcal T[K_1]w_a)e^a$. Set
$$
 \mathcal P_e w=(m^{ca}e_c w_a,\ e_c w_a-e_a w_c),\qquad
 \mathbf D_{e_c}e_a=e_d A(e_c)^d{}_a .
$$
Define $\mathfrak C w$ by the same contractions with
$w_d A(e_c)^d{}_a$ in place of $e_c w_a$. In the frame,
$(\mathcal LG)_e=\mathcal P_e w-\mathfrak C w$ and
$|\mathfrak C|\lesssim B^2$ by the full connection estimate.
The derivative list of the reconstructed form is exactly
$$
\begin{aligned}
 (\mathcal L G_{K_1}[w])_e
  &=\mathcal T[K_1](\mathcal LG)_e+\mathcal T[K_1](\mathfrak C w)\\
  &\quad +[\mathcal P_e,\mathcal T[K_1]]w
                         -\mathfrak C\mathcal T[K_1]w .
\end{aligned} \tag{8}
$$
The two connection terms are bounded using $B_R^2$ and $B_P^2$
respectively. They satisfy the same kernel majorant as (7).

To take the norms, first dominate by the displayed kernels and
$dV_{\mathbf g}(R)\lesssim dR$. For fixed $h=(\tau,z)$ the time
set is $J_h=J'\cap(J-\tau)$. Translation by $z$ preserves $L^2_x$,
and the time integral of the weight satisfies
$$
 \int_{J_h}\big(B(t)^2+B(t+\tau)^2+\mathcal A_r(B^2)(t)\big)\,dt
 \le (2+2C_0)\mathcal I(J)
$$
by Fubini. For the first term of (8) use
$\int_{J_h}\|\mathcal LG(t+\tau)\|_2\,dt\le\mathcal F_G$.
Minkowski in $h$ with $\int\mathcal B_r(h)\,dh\lesssim1$ now gives
$$
\begin{aligned}
 \sup_{J'}\|G_{K_1}[w]\|_2
     &\lesssim\|K_1\|_{C^1}E_G,\\
 \|\mathcal L G_{K_1}[w]\|_{L^1_{J'}L^2_x}
     &\lesssim\|K_1\|_{C^1}\big(\mathcal F_G+\mathcal I(J)E_G\big).
\end{aligned} \tag{9}
$$
This proves D01b (8)–(9) for either half, with time outermost.
A family of profiles evaluated at a variable matrix will require
a separate argument. No derivative in (8) acts on such a choice.
