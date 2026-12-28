# F2-01 · Frame equations and the graph averages

21 December 2026 · [Main argument](F2-01.md) · [Return to spatial projections](F2-01-transfer.md)

Use [F0-01](F0-01.md) and [(B1)–(B7)](F1-01-blocks.md), with standard
coordinate seeds. Take a subinterval $I$ with $X=X_I\le1$. Put $s=3/4$,
$h_j=2^{-j}$, $\mu_j=2^j$. All $L^p_x$ bounds can use $dx$.
The letter $\partial$ includes all four graph derivatives. Constants may
depend on a fixed radius for the kernels below.

## Constant contractions in the frame

Use $Y^{(j)},V_j,\nu_j,\Pi_j$ of F0-01, with the four columns understood.
To keep frame indices constant in the principal equations put
$$
G_j=\bar m(V_j,V_j),\quad C_j=(m^{-1}G_j)^{-1/2},\quad
Z^{(j)}=Y^{(j)} C_j,\quad V_j^*=V_j C_j .
$$
These are matrices, with the near-identity power series for $C_j$.
Indeed $G_{-1}=m$, and the projection gives
$G_j-G_{j-1}=-d_j^T d_j$, $d_j=\bar m(\nu_j,V_{j-1})=O(|q_j|)$.
The matrix $m^{-1}G_j$ is $m$-self-adjoint, hence
$C_j^T G_j C_j=m$. Thus $Z^{(j)}$ is an orthonormal frame for
$m+s_j\otimes s_j$, $s_j=S_jq$. Write $Z,V^*,C$ for the limits,
$\zeta^a$ for the coframe of $Z$ and
$$
\mathcal U(F)=F_{ab}\,\zeta^a\otimes\zeta^b,\qquad
f_{ab}=\Theta(Z_a,Z_b),\qquad \mathcal U(f)=\Theta .
$$
The symbol $V_j^*$ denotes the normalized ambient columns, with no dualization.
The multiplier in the current will still be $Y_0$.

The following estimates are for all $j\ge0$, $h=h_j$, at each admissible time.
$$
\begin{aligned}
\|\partial s_j\|_\infty+\|\partial V_j^*\|_\infty
 &\lesssim \min(h^{-1/2} B,\epsilon h^{-3/4}),&
\|\Pi_j\partial V_j^*\|_\infty&\lesssim B^2,\\
\|q-s_j\|_\infty+\|Z-Z^{(j)}\|_\infty&\lesssim\sqrt h B,&
\|\mathbf D Z\|_\infty&\lesssim B^2,\\
\|Z-I_4\|_{H^{7/4}}+\|\partial Z\|_{H^s}
 +\|\mathbf D Z\|_{H^s}&\lesssim\epsilon^2,&
 \|\mathbf D Z\|_{H^{5/4}}&\lesssim\epsilon B .
\end{aligned} \tag{F1}
$$
For the first line use (3)–(6) of F0-01 and Bernstein on
$\|\partial q\|_{H^s}\lesssim\epsilon$. In the recursion for $\partial Y^{(j)}$
the differentiated factors cost $C\epsilon\min(2^{j/2} B,\epsilon 2^{3j/4})$.
Also $\partial G_j$ only sees $\Pi_j\partial V_j$, and
$|C_j-C_{j-1}|\lesssim |q_j|^2$. Summing the tails gives the second line.
For the last line, (B6) gives both bounds on $Y-I_4$ and $\mathbf DY$ at
indices $7/4$ and $5/4$. In its proof, replacing $2^{j/2}B$ by
$\epsilon 2^{3j/4}$ bounds the increment of $\Pi_j\partial V_j$
in the scaled norm $X_j^2$ of (B6) by
$C\epsilon 2^{3j/4}\|q_j\|_2$. Two spatial derivatives and bounded overlap
then give even the $H^1$ bound $C\epsilon^2$ for $\mathbf DY$.
Use $\partial Y=\mathbf DY-\mathbf\Gamma Y$,
$\mathbf\Gamma=O_q(q\,\Theta)$ and metric compatibility
$\partial G=\mathbf g(\mathbf DY,Y)+\mathbf g(Y,\mathbf DY)$
in the power series. All smooth frame coefficients used below are analytic
on this small range. A constant plus $H^{7/4}$ multiplies $H^\alpha$ for
$|\alpha|\le7/4$ as in (B3).

Write $\mathcal P_Z f$ for the list
$$
 m^{ca}Z_c f_{ab},\qquad Z_c f_{ab}-Z_a f_{cb}.
$$
These differentiate the scalar components. Codazzi and minimality give
$$
 \mathcal P_Z f=\mathcal S,\qquad
 \mathcal S=\sum A(q,Y)\,(\mathbf D Y)\,\Theta . \tag{F2}
$$
In fact $Z_c f_{ab}=(\mathbf D_{Z_c}\Theta)(Z_a,Z_b)
+\Theta(\mathbf D_{Z_c} Z_a,Z_b)+\Theta(Z_a,\mathbf D_{Z_c} Z_b)$.
The first term vanishes upon the indicated contraction or antisymmetrization.
The differentiated normalization was accounted for by $\partial G$.
Conversely the scalar one-forms $F_{ab}\zeta^a$ for each $b$ have divergence
and exterior derivative given in this frame by $\mathcal P_Z F$ plus
terms bounded by $CB^2|F|$, since $|\mathbf D\zeta|\lesssim B^2$.

## Slice estimates and translates

For a bounded smooth coefficient $A=A(q,Y)$ used above, with constant part $A_0$,
$$
\begin{aligned}
\|A-A_0\|_{H^{7/4}}+\|\partial A\|_{H^s}+
\|f\|_{H^s}+\|\partial f\|_{H^{s-1}}&\lesssim\epsilon,\\
\|S_j(\partial A,f)\|_\infty&\lesssim 2^{j/2}B,\qquad
[A]_{C_x^{1/2}}\lesssim B,\\
\|\mathcal S\|_{H^{1/4}}&\lesssim\epsilon^2 B .
\end{aligned} \tag{F3}
$$
For the second line, $\partial A,f$ are sums of $A_1(q,Y)\partial_i q$
and $A_2(q,Y)\mathbf DY$. Use the low output argument of F0-01 (3)
on the first term with the same $H^{7/4}$ coefficient bound.
On the second use $\|S_j(A_2\mathbf DY)\|_\infty\lesssim 2^{j/4}\epsilon B$
by (B6). Invert spatial derivatives on annuli to get the Hölder estimate,
using the derivative bound on the bottom block and
$\|A-A_0\|_\infty\lesssim B$ from F0-01 (2), (5) for large displacements.
For the last line use (B6) and $\Theta\in H^s$. For instance at largest
input $k$, putting the lower factor in $L^\infty$ costs at most
$C2^{k/4}\epsilon B$ for $\mathbf DY$ and $C2^{3k/4}\epsilon$ for $\Theta$.
Both orders give a square summable bound even at $1/2$, with geometric
decay for lower outputs. The first line follows from (F1) and the solved
system (B3) for coordinate columns of $\Theta$. In particular
$$
 \partial_t f=\partial_i(A^i f)+R,\qquad \|R(t)\|_2\lesssim\epsilon^2 .
 \tag{F4}
$$
Here $A^i$ act on the entire component array. After changing frame in (B3),
differentiated coefficients and the coordinate sources are products
bounded by $L^4_x\times L^4_x$, using $H^s\hookrightarrow L^4$.

For later summation keep the time supremum inside each block. Define
$$
 e_k=2^{sk}\sup_{t\in I}\|P_k f(t)\|_2,\qquad
 a_k^*= \sum_{|l-k|\le6} e_l+\epsilon^2 2^{-k/4},\qquad
 \Omega_j=\sum_{k\ge0}2^{-|k-j|/4}a_k^* .
$$
At this stage $e_k\lesssim\epsilon$ individually. From (F4),
$$
 2^{-k/4}\sup_t\|P_k\partial f(t)\|_2\lesssim a_k^* .
$$
Indeed for $k\ge5$ retain the coefficient below $k-4$ against comparable
inputs, and use $\|(1-S_{k-4})A^i\|_4\lesssim\epsilon 2^{-k}$
against $f$ in $L^4$ before the output derivative. For $k<5$ the same
estimate uses the constant coefficient and the $H^{7/4}$ remainder.
It follows for any fixed $c$ that
$$
 h_j^{-s}\sup_{\substack{t,t'\in I,\ |t'-t|\le c h_j\\ |z|\le c h_j}}
 \|f(t',\cdot+z)-f(t)\|_2\lesssim_c\Omega_j . \tag{F5}
$$
Use a derivative below $j$ and both endpoints above $j$. The bound applies
to spatial translations independent of $x$.

The next estimate for the source needs a different order of norms.
For translations with both times in the slab, set
$$
 b_j^*=h_j^{-s}\sup_{|\delta|+|z|\le c h_j}
 \int_{I\cap(I-\delta)}\|\mathcal S(t+\delta,\cdot+z)-\mathcal S(t)\|_2\,dt .
$$
The same upper bound applies to restrictions of the time integral. We have
$$
 \|b^*\|_{\ell^2}\lesssim_c \epsilon X . \tag{F6}
$$
The supremum stays outside the time integral. Here are the derivative
details for this assertion. Let $D^{(m)}$ be the horizontal part of
$\Pi_m\partial V_m$ in F0-01 (6), $D^{(-1)}=0$, $M=2^m$.
For $R_0=\Theta$ or $\partial q$, write $R_0=H^i(q)\partial_i q$.
Then $\partial R_0=\partial_i(H^i(q)\partial q)+O_q((\partial q)^2)$.
Thus $\|\partial R_0\|_{H^{-1/4}}\lesssim\epsilon$ and
$\|S_m\partial R_0\|_\infty\lesssim M^{3/2}B$. For the latter use F0-01
(3) on $H^i\partial q$ and Bernstein on the quadratic remainder,
whose $L^2$ norm is $\lesssim\epsilon B$ by the product estimate following
(B5) with $\partial q$ in place of $\Theta$.

In (5) of F0-01, differentiating twice now gives
$\|\partial^2 Y^{(m)}\|_\infty\lesssim\epsilon M^{3/2}B$.
Products of first derivatives cost at most
$C(M^{1/2}B)(\epsilon M^{3/4})$, and the undifferentiated iteration factor
is $1+C\epsilon\|q_m\|_\infty$. In the increment formula of (B6),
$\Delta_m D=q_m\cdot H_m$ with $\|H_m\|_\infty\lesssim M^{1/2}B$,
$\|\partial H_m\|_\infty\lesssim M^{3/2}B$. Indeed each difference of
projections factors through $q_m$ by the integral mean value formula,
and $H_m$ has one derivative on a slope or a partial frame.
Consequently
$$
\begin{aligned}
\|\Delta_m D\|_2&\lesssim M^{1/2}B\|q_m\|_2,\\
\|\partial\Delta_m D\|_2&\lesssim M^{1/2}B(\|\partial q_m\|_2+M\|q_m\|_2),\\
\|\partial D^{(m)}\|_\infty&\lesssim M B^2 .
\end{aligned}
$$
The last line sums $\|\partial\Delta_mD\|_\infty\lesssim M B^2$ geometrically.
Decompose each term of (F2) as the sum of
$$
 \mathcal S_m=A(q,Y)\left(D^{(m)}P_m\Theta+\Delta_m D\, S_{m-1}\Theta\right).
$$
The sum telescopes before multiplication by $A$, with partial sums
$D^{(m)}S_m\Theta$. They converge in $L^1_I L^2_x$ by the local limit
in F0-01, the bound $CB^2$ and dominated convergence. With
$$
 d_m=M^{7/4}\|q_m\|_2+M^{3/4}(\|\partial q_m\|_2+\|P_m\Theta\|_2)
        +M^{-1/4}\|P_m\partial\Theta\|_2,\qquad \|d(t)\|_{\ell^2}\lesssim\epsilon,
$$
the displayed bounds imply
$$
 M^s\|\mathcal S_m\|_2+M^{s-1}\|\partial\mathcal S_m\|_2
 \lesssim B^2(d_m+\epsilon^2 M^{-1/4}).
$$
A derivative on $A$ uses $\|\partial A\|_4\lesssim\epsilon$ and the
parenthesis in $L^4$ bounded by $C\epsilon B^2$.
A derivative on $S_{m-1}\Theta$ uses the $M^{3/2}B$ bound.
Integrate in time. For $m\le j$ integrate a derivative along the translation,
for $m>j$ use the endpoint values. Translation of the integration variables
and Minkowski give the two summable kernels $2^{-(j-m)/4}$ and
$2^{-3(m-j)/4}$ respectively. This proves (F6).

## A commutator on the graph

Fix a constant $c_1$ large enough for the compact profiles in the
[transfer argument](F2-01-transfer.md). For $h=h_j\le c_* |I|$ take
a fixed smooth profile $K_0$ supported in
$\{\theta^0\ge 1/2,\ |\theta|\le c_1\}$ on the first half of $I$.
On the other half use $\theta^0\le-1/2$. Choose $c_*$ sufficiently small.
Take a nonnegative smooth profile $\kappa$ of integral one strictly inside
the same allowed region, chosen separately for each sign. Define
$$
\begin{aligned}
 P&=(t,x),\quad R=(t',y),\quad
 \mathfrak e_j^a(P) W=m^{ab}\bar m(V^*_{b,j}(P),W),\\
 k_j[K_0]\big(P,R\big)&=h^{-4} K_0\big(\mathfrak e_j(P)(X(R)-X(P))/h\big),\\
 B_j[K_0]f(P)&=\int k_j[K_0]\big(P,R\big) f(R)\,dV_{\mathbf g}(R),\\
 A_j f&=B_j[\kappa] f/B_j[\kappa]1,\qquad
 \mathcal T_j[K_0]f=B_j[K_0] f-(B_j[K_0]1)A_j f .
\end{aligned} \tag{F7}
$$
Here $X(P)$ in a chord denotes the immersion. The map on coordinate
displacements differs from the identity by $O(\epsilon^2)$ in Lipschitz
norm. This follows from $Z^{(j)}-I_4=O(\epsilon^2)$, the vertical components
$O(\epsilon)$ and $|q|\lesssim\epsilon$. Thus $|R-P|\le C h$, the sign
of $t'-t$ is fixed and the support stays strictly inside the slab.
The mass $B_j[\kappa]1\simeq1$ follows by comparison with the flat kernel
since $dV_{\mathbf g}=\sqrt Q\,dt'\,dy$. Shrink the absolute slope threshold
for the fixed profiles. No geometric change of time coordinate occurs.

For $\|K_0\|_{C^1}\le1$, set
$\mathfrak b_j(t)=h^{-1}\int_{I\cap\{|u-t|\le C h\}} B(u)^2\,du$,
enlarging the fixed $C$ as needed. We claim
$$
 |(Z_b^P+Z_b^R) k_j[K_0]\big(P,R\big)|
 \lesssim h^{-4}\mathbf 1_{|R-P|\le Ch}
   \big(B(t)^2+B(t')^2+\mathfrak b_j(t)\big).
 \tag{F8}
$$
To see this, write $\Delta X=X(R)-X(P)$. Before division by $h$,
the differentiated argument is
$$
 (Z_b\mathfrak e_j)(P)\Delta X+
 \mathfrak e_j(P)(V_b^*(R)-V_b^*(P)).
$$
For the first term the tangential derivative costs $Ch B(t)^2$ by (F1).
The normal derivative costs $Ch^{-1/2}B(t)$ times
$|\bar m(\nu_j(P),\Delta X)|\lesssim h^{3/2}(B(t')+\sqrt{\mathfrak b_j(t)})$.
Indeed integrate $q-s_j(P)$ first along the vertical coordinate segment
at $x$ and then spatially at $t'$. The tail costs $\sqrt h B$ pointwise
and the coarse slope varies by integrating $h^{-1/2} B$.
For the second term first take $V_j^*$ at both points. Integrating along
the same path, the projected tangential derivatives cost
$Ch(\mathfrak b_j(t)+B(t')^2)$. Each normal derivative has the extra factor
$|\mathfrak e_j(P)\nu_j|\lesssim\sqrt h(\sqrt{\mathfrak b_j(t)}+B(t'))$
along the path, by variation of $s_j$ and $\mathfrak e_j(P)\nu_j(P)=0$.
Finally $\Delta_l V^*$ at either endpoint, $l>j$, consists of a multiple
$O(|q_l|)$ of $\nu_l$ there plus $O(|q_l|^2)$ from the Gram normalization.
Use $\sum_{l>j}\|q_l\|_\infty\lesssim\sqrt h B$ at that endpoint,
and compare $\nu_l$ to $\nu_j$ there and then to $\nu_j(P)$.
This proves (F8), including the high input tails.

For $Z_b$ acting on scalar components, let
$D_b k=(Z_b^P+Z_b^R)k+(\operatorname{div}_{\mathbf g} Z_b)(R) k$.
Integration by parts in $R$ gives exactly
$$
 [Z_b,\mathcal T_j[K_0]] f
 =\int\left(D_b k_j[K_0]-
    \frac{B_j[K_0]1}{B_j[\kappa]1}D_b k_j[\kappa]\right)
             (f(R)-A_j f(P))\,dV_{\mathbf g}(R). \tag{F9}
$$
The divergence is $O(B(t')^2)$, and the subtracted average includes the
derivative of its mass. In (F9) insert $f(P)$ between the two values.
Majorize both kernels by the indicated box bounds before taking spatial
$L^2$, including the product of two averages. By (F5),
$$
 h^{-s}\|[Z_b,\mathcal T_j[K_0]] f(t)\|_2
 \lesssim (B(t)^2+\mathfrak b_j(t))\,\Omega_j .
$$
In particular $\int_I\mathfrak b_j\lesssim X$, also for masses concentrated
on intervals much shorter than $h$.

## Energy and flux of these averages

Put $F_j=\mathcal T_j[K_0]f$. The principal system is exactly
$\mathcal P_Z F_j=\mathcal T_j[K_0]\mathcal S+
 [\mathcal P_Z,\mathcal T_j[K_0]] f$. By (F6), the first term has
$h^{-s}L^1_tL^2_x$ norm at most $C b_j^*$ on either half, because the
constant at $P$ drops and the majorant is a box average of fixed translations.
Combining (F5), (F9) and the coframe terms gives
$$
 h^{-s}\|F_j\|_{L^\infty_tL^2_x}\lesssim\Omega_j,\qquad
 h^{-s}\|(\operatorname{div}_{\mathbf g},d)(F_{j,ab}\zeta^a)_b\|_{L^1_t L^2_x}
 \lesssim b_j^*+X\Omega_j . \tag{F10}
$$
Both estimates are uniform over the profiles of this size, even when
a different fixed profile is chosen for each $j$.

For each half $I'$ one has a stronger initial estimate in time average,
$$
 \sum_{h_j\le c_*|I|}\frac{h_j^{-2s}}{|I'|}
     \int_{I'}\|F_j(t)\|_2^2\,dt\lesssim\epsilon^2 . \tag{F11}
$$
Use the mass cancellation to estimate differences. Split at $S_j f$.
The high part costs $C\|(1-S_j)f\|_{L^2_I L^2_x}$, the low part
$Ch_j\|S_j\partial f\|_{L^2_I L^2_x}$, by Minkowski on the fixed box.
After squaring and summing, bounded overlap and the geometric series give
$C\int_I(\|f\|_{H^s}^2+\|\partial f\|_{H^{s-1}}^2)\,dt$ before division.
No exchange of a supremum and a sum is used.

Use [F1-01 (3)–(4)](F1-01.md) for the four one-forms $F_{j,ab}\zeta^a$
and $Y_0$ separately on each half. The ordinary energy is comparable to
$\|F_j(t)\|_2^2$. Its square root has variation bounded by the integral of
$C(B^2\|F_j\|_2+\|(\operatorname{div}_{\mathbf g},d)(F_{j,ab}\zeta^a)_b\|_2)$,
as follows by regularizing the square root. Start at a time of at most
mean square size on each half and integrate in both directions. For the flux
start at the left endpoint of the half, now controlled, and use the same
source bound and $\lambda\int\|np_+\|_\infty$ times the squared supremum.
There is no current differentiated across the midpoint. Spatial exhaustion
works as in F1-01, since all source products are integrable. With
$D=1+X+\lambda\|n p_+\|_{L^1_I L^\infty_x}$ this gives
$$
 h_j^{-s}\left[
 \sup_I\|F_j(t)\|_2+
 D^{-1/2}\sup_\tau\left(\int_{I\times\mathbb R^3}
 w_\lambda(v-\tau)\mathcal G_v(\mathcal U(F_j))\,dV_{\mathbf g}\right)^{1/2}
 \right]\lesssim l_j+X\Omega_j,\quad \|l\|_{\ell^2}\lesssim\epsilon . \tag{F12}
$$
Here $l_j$ includes both half means in (F11) and $b_j^*$.
One-sided values are used at the midpoint. The unweighted bound is
independent of $v$. Scaling the profile scales the bounds by its $C^1$ norm.
All arguments used only scalar currents on the original graph. In particular
no phase direction or weight has passed through a kernel.
