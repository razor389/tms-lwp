# D01b · From scalar waves to one-forms

22 December 2026 · [Conventions](../notes/notation.md) · [Scalar comparison](D01-waves.md)

We work on the smooth normalized graph of D01a, with $1/3\le\gamma\le3/8$ and
$\lambda=2^j\ge2$. The only input from the wave construction is (1) and the elementary
slope estimates of D01a §2. This argument also gives a recovery inequality for columns
of the second form, used in [D01c](D01-graph.md).

## 1. Claim and current

Write
$$
 \mathcal L G=(\mathbf D^\alpha G_\alpha,dG),\qquad
 \mathcal E_K(G)=\sup_{t\in K}\|G(t)\|_2+\|\mathcal LG\|_{L^1_K L^2_x}.
$$
For every fixed smooth annular symbol $Q_{\rm out}$ let $Q_\lambda=Q_{\rm out}(D_x/\lambda)$.
For every closed subinterval $K\subset I$, measurable $D\subset K$ and locally $C^1$
one-form $G$ of finite $\mathcal E_K$ up to the faces, the proposed estimate is
$$
 \boxed{\ \|Q_\lambda G\|_{L^4_D L^\infty_x}
       \lesssim W_\lambda(|D|)\mathcal E_K(G).\ } \tag{1}
$$
The constants and smallness thresholds may depend on the fixed output. There is no frequency
condition on $G$. Real and imaginary parts may be estimated separately.

We construct an orthonormal frame $e=(e_0,e_1,e_2)$, $e_0$ future, with
$\|\mathbf D e\|_\infty\lesssim B^2$. For such a frame and any $s_1\in K$,
$$
 \mathcal E_K(G)\lesssim\|G(s_1)\|_2+\|\mathcal LG\|_{L^1_K L^2}. \tag{2}
$$
Indeed put $S[G]_{\alpha\beta}=G_\alpha G_\beta-\mathbf g_{\alpha\beta}H_q(G,G)/2$
for a real form and $J^\alpha=-S[G]^\alpha{}_\beta e_0^\beta$.
Its divergence is
$$
 -((\mathbf D^\alpha G_\alpha)G_\beta+G^\alpha(dG)_{\alpha\beta})e_0^\beta
   -S[G]^\alpha{}_\beta\mathbf D_\alpha e_0^\beta .
$$
The slice mass $\mathcal H=\int\varrho J^0 dx=\int S[G] (T,e_0)d\mu_g$
is comparable to $\|G\|_2^2$ by closeness of $e_0,T$ to $\partial_t$.
Integrate with a spatial cutoff at radius $R$ and let $R\to\infty$.
Its derivative costs $O(|K|\sup_K\|G\|_2^2/R)$.
Thus $|\mathcal H'|\lesssim\|\mathcal LG\|_2\sqrt{\mathcal H}+B^2\mathcal H$
in the integrated sense. Apply Gronwall in either direction to $(\mathcal H+\eta)^{1/2}$
and send $\eta$ to zero, using $\mathcal I(I)\le1$.

## 2. Frame by successive tangent projections

Use $s_l=S_lq$, $\mu_l=2^l$ and $c_l=\mu_l^{1/2}\|q_l\|_\infty$.
For the time derivative apply the solved equation before smoothing.
The low/high splitting in D01a §2 with individual blocks gives, at fixed time,
$$
 \mu_l^{-1/2}\|\partial s_l\|_\infty
 \lesssim \sum_{k\le l+4}2^{(k-l)/2}c_k+
    \varepsilon\sum_{k>l+4}2^{l/2-(1/2+\gamma)k}c_k . \tag{3}
$$
For the tail put the coefficient above frequency $\mu_k/4$ in $L^2$, the derivative
in $L^\infty$, then use the spatial output cost $\mu_l$. Both kernels act on $\ell^2$.
In particular
$$
 \sum_l\|q_l\|_\infty(\|\partial s_l\|_\infty+\|\partial s_{l-1}\|_\infty)\lesssim B^2,\qquad
 \|\partial s_l\|_\infty\lesssim \min(\mu_l^{1/2}B,\varepsilon\mu_l^{1-\gamma}).
$$
The second entry follows from $\|\partial q\|_{H^\gamma}\lesssim\varepsilon$.

Start at $Y_{-1}=I_3$, $s_{-1}=0$. At step $l$ use $v=s_l$, $v_-=s_{l-1}$,
$w=q_l$, and a minus subscript for the previous value. Set
$$
 Y_l=(I_3-U_v\otimes w)Y_-,\quad V_l=E_vY_l,\quad
 G_l=V_l^T\bar m V_l,\quad D_{\alpha,l}=\partial_\alpha Y_l+(U_v\otimes\partial_\alpha v)Y_l.
$$
In this section $G_l$ is a Gram matrix. Orthogonal projection onto the tangent plane at $v$
is denoted $\Pi_v$. Since $V_l=\Pi_v V_-$,
$$
 G_l-G_-=-a_v^2(wY_-)^T(wY_-),\qquad
 \Pi_v\partial_\alpha V_l=E_v D_{\alpha,l}.
$$
Differentiating $\mathbf g_v U_v=\ell+v$ gives
$dU_v[h]=a_v^2H_vh-h(U_v)U_v$. Subtracting the corresponding equation for $v_-$ yields
$U_v-(I_3-U_v\otimes w)U_{v_-}=a_{v_-}^2 H_v w$.
By the product rule the terms containing $U_v\otimes\partial_\alpha w$ cancel, leaving
$$
 D_{\alpha,l}-D_{\alpha,-}
 =-(U_v\otimes w)D_{\alpha,-}
   +\big(a_{v_-}^2(H_vw)\otimes\partial_\alpha v_-
       -a_v^2(H_v\partial_\alpha v)\otimes w\big)Y_- . \tag{4}
$$
This holds for every $\alpha$, including time. The product of the norms of the factors of $Y_l$
is bounded by $\exp(C\sum_l\|q_l\|_\infty)\le\exp(C\varepsilon)$.
Consequently $Y_l=I_3+O(\varepsilon)$ and (3)–(4) give $\|D_l\|_\infty\lesssim B^2$.

Let $C_l=(m^{-1}G_l)^{-1/2}$ by its convergent series near identity and
$e^{(l)}=Y_l C_l$, $\bar e^{(l)}=V_l C_l$.
Self-adjointness for $m$ gives $C_l^TG_l C_l=m$. Moreover
$\partial_\alpha G_l=D_{\alpha,l}^T\mathbf g_vY_l+Y_l^T\mathbf g_vD_{\alpha,l}$.
Thus $\|\Pi_v\partial\bar e^{(l)}\|_\infty\lesssim B^2$.
The series and smooth limit give $e=e^{(\infty)}$, $\|\mathbf De\|_\infty\lesssim B^2$,
including the full skew connection. Smooth convergence on the given graph follows by
differentiating the factors and summing the rapidly decreasing blocks with any fixed
number of derivatives, using the solved equation for time derivatives. All quantitative
estimates here are independent of those higher norms.

For later use put $\Lambda_l=\min(\mu_l^{1/2}\widetilde B,\varepsilon\mu_l^{1-\gamma})$.
The first and second coordinate derivatives of $s_l,Y_l,e^{(l)},\bar e^{(l)}$
are bounded respectively by $C\Lambda_l,C\mu_l\Lambda_l$.
Indeed D01a (2) bounds the derivatives of $s_l$. A differentiated factor
of $Y_l$ at $k\le l$ costs $O(\Lambda_k)$ and a twice differentiated one
$O(\mu_k\Lambda_k)$ by the chain rule. Sum geometrically and use $\Lambda_l\lesssim\mu_l$
for two differentiated factors. Apply smooth composition for the remaining matrices.
In particular the first derivative bound also holds with $B$ in place of $\widetilde B$
by (3). The increments of the undifferentiated quantities are $O(|q_l|)$.
The tails from $l+1$ onward are bounded in supremum by
$C\min(\mu_l^{-1/2}B,\varepsilon\mu_l^{-\gamma})$.
At a separation $r\le1$, cutting at $\mu_l\simeq r^{-1}$ and integrating the low derivative
along the segment gives
$$
 [q]_{C^\gamma_{t,x}}+[e]_{C^\gamma_{t,x}}+
 [e^{(l)}]_{C^\gamma_{t,x}}+[\varrho]_{C^\gamma_{t,x}}\lesssim\varepsilon . \tag{5}
$$
For a partial frame use the smaller of its cutoff and the reciprocal separation.
Larger separations follow from closeness to the constant states.

## 3. Averages and a differentiated estimate

For a frame column $w=(w_a)$ define
$$
 \mathcal P_e w=(m^{ca}e_cw_a,\ e_cw_a-e_aw_c).
$$
If $w_a=G(e_a)$, the divergence and curl in the frame equal
$\mathcal P_e w-\mathfrak C w$, where $\mathfrak Cw$ consists of the same contractions
with $w_d(A(e_c))^d{}_a$ in place of $e_cw_a$, $\mathbf D e_a=e_d(A)^d{}_a$.
Hence $|\mathfrak C|\lesssim B^2$.

On a closed interval $J\subset I$ denote either half by $J'$, with $\iota=+1$ on the
first half and $-1$ on the second. Assume $r=\lambda^{-1}\le c_*|J|$.
For $P=(t,x)$, $R=P+h=(t',x+z)$, $h=(\tau,z)$, freeze
$v=s_j(P)$, $\widehat e=e^{(j)}(P)$ and set
$$
 \pi=m^{-1}(\bar e^{(j)}(P))^T\bar m,\qquad
 r\theta=\pi(X(R)-X(P)),\qquad
 \epsilon_F=F(R)-F(P)-v(h).
$$
The ambient resolution of $Z$ gives
$$
 r\widehat e\theta=h+U_v\epsilon_F,\qquad
 r\partial_R\theta=\widehat e^{-1}(I_3+U_v\otimes(q(R)-v)).
 \tag{6}
$$
Use profiles $K_1$ supported in a fixed box $|\theta|\le H$, $\iota\theta^0\ge c>0$.
Take $\varepsilon,c_*$ small depending on that box. Since the displacement map is
identity plus a perturbation of Lipschitz norm $O(\varepsilon)$,
the support lies in $|h|\le C_0 r$, $\iota\tau\ge cr/2$ strictly inside the time domain
for $R$ and $P\in J'$. Every profile point is covered by solving (6) by contraction
in a ball of radius $O(\varepsilon Hr)$ around $r\widehat e\theta$.
Define $k_{K_1}=r^{-3}K_1(\theta)$, $B_{K_1}w(P)=\int k_{K_1}w(R)dV_{\mathbf g}(R)$,
$m_{K_1}=B_{K_1}1$. With a fixed smooth nonnegative unit mass profile $\kappa_0$ in the box set
$$
 \mathcal T[K_1]w=B_{K_1}w-(m_{K_1}/m_{\kappa_0})B_{\kappa_0}w,\qquad
 G_{K_1}[w]=(\mathcal T[K_1]w_a)e^a.
$$
Here $e^a$ is the coframe. The determinant in (6) and $\det\widehat e=\varrho_v^{-1}$,
$\varrho_v=Q_p^{-1/2}/a_v$, give the density ratio
$\varrho(R)/(\varrho_v(1+(q(R)-v)(U_v)))=1+O(\varepsilon r^\gamma)$ by (5) and the tail bound.
Thus $m_{\kappa_0}\ge1/2$ and $|m_{K_1}|\lesssim\varepsilon r^\gamma\|K_1\|_1$
for zero-integral $K_1$.

For the derivative we need the stronger estimate
$$
 |(e_b^P+e_b^R)k_{K_1}|\lesssim
 \|K_1\|_{C^1} r^{-3}\mathbf1_{|h|\le C_0r}
  (B(t)^2+B(t')^2+\mathcal A_r(B^2)(t)),\qquad
 \mathcal A_r f(t)=r^{-1}\int_{J\cap\{|l-t|\le C_0r\}}f(l)\,dl .
 \tag{7}
$$
To see this, follow the path from $P$ first in time at $x$ and then in space at $t'$.
The bounds following (4), using $B$, control the variation of the partial slope and
partial frame by $C\sqrt r(\mathcal A_r B(t)+B(t'))$.
Integrating $q-v$ with the tail estimate gives
$|\epsilon_F|\lesssim r^{3/2}(\mathcal A_r B(t)+B(t'))$.
In the simultaneous derivative of $r\theta$, the differentiated projection pairs
the tangential derivative $O(B(t)^2)$ with a chord of size $O(r)$, and its normal part
$O(r^{-1/2}B(t))$ with $a_v\epsilon_F$. The remaining term is
$\pi(\bar e^{(\infty)}_b(R)-\bar e^{(\infty)}_b(P))$.
Along the path at a point $A$,
$$
 |\pi\partial\bar e^{(j)}(A)|\lesssim
 B(t_A)^2+|s_j(A)-v|r^{-1/2}B(t_A).
$$
Indeed $\pi\nu_v=0$ and the normal depends smoothly on the slope.
Integration costs $O(r(\mathcal A_r(B^2)(t)+B(t')^2))$ by Cauchy–Schwarz.
For each endpoint the tail uses
$$
 \bar e^{(l)}-\bar e^{(l-1)}
 =a_{s_l}\nu_{s_l}\otimes(q_lY_{l-1}C_l)+V_{l-1}(C_l-C_{l-1}).
$$
The second term costs $O(|q_l|^2)$ by the Gram increment. The first gains
$O(|s_l-v|)$ after projection. Sum using
$\sum_{l>j}|q_l(A)|\lesssim\sqrt r B(t_A)$ and the partial slope variation.
This gives the same bound with $r B(t)^2$ added. Division by $r$ proves (7).

For a fixed profile the commutator $[e_b,B_{K_1}]$ has kernel
$(e_b^P+e_b^R)k_{K_1}+(\operatorname{div}_{\mathbf g} e_b)(R)k_{K_1}$ by integration by parts.
Apply this to $1$ and use the quotient rule to differentiate $m_{K_1}/m_{\kappa_0}$.
Thus $[e_b,\mathcal T[K_1]]$ satisfies (7) as well, and kills constants.
For $w_a=G(e_a)$ the reconstructed list in the frame is
$$
 \mathcal T[K_1]\mathcal P_e w+
 [\mathcal P_e,\mathcal T[K_1]]w-\mathfrak C\mathcal T[K_1]w .
 \tag{8}
$$
Majorize kernels by box densities, then integrate over constant displacements.
Each weight in (7) has time integral $O(\mathcal I(J))$ at fixed displacement.
Writing $E_G=\sup_J\|G\|_2$ and $\mathcal F_G=\|\mathcal LG\|_{L^1_J L^2}$ yields
$$
 \sup_{J'}\|G_{K_1}[w]\|_2\lesssim\|K_1\|_{C^1}E_G,\qquad
 \|\mathcal L G_{K_1}[w]\|_{L^1_{J'}L^2}
 \lesssim\|K_1\|_{C^1}(\mathcal F_G+\mathcal I(J)E_G). \tag{9}
$$
The estimate of a derivative is always for a fixed profile.

## 4. Recovering the spatial convolution

Let $\psi$ be smooth, even, compactly supported and of mean zero in $\mathbb R^2$.
Write $P_r^\psi w=\int\psi(z)w(t,x+rz)\,dz$. Construct a profile family $K_{\widehat e}$
smooth in nine entries near $I_3$. Freeze the profile before evaluating the average at $P$.
For $w_a=G(e_a)$ the assertion is
$$
 P_r^\psi G=\varrho^{-1}G_{K_{\widehat e}}[w]+\mathcal R_G,\qquad
 \|\mathcal R_G(t)\|_2\lesssim_\psi
    \varepsilon r^\gamma E_G+
    r\mathcal A_r(\|\mathcal LG\|_2+B^2 E_G)(t). \tag{10}
$$
The profile at identity is spatially even with zero spatial integral for each time.

**A frozen test.** With $\widehat e$ constant, write $\Lambda=\widehat e m^{-1}\widehat e^T$,
$\widehat\square=m^{cd}\widehat e_c\widehat e_d$ and $(D',C')=\mathcal P_{\widehat e}w$.
Commuting the constant derivatives gives
$\widehat\square w_a=\widehat e_a D'+m^{cd}\widehat e_c C'_{da}$.
Use dimensionless variables $(\sigma,z)$ and set
$$
 a_*=\Lambda^{00},\qquad b_*^i=\Lambda^{0i}/a_*,
 \qquad C_*=(b_*b_*^T-(\Lambda^{ij}/a_*)_{ij})^{1/2}.
$$
The root is positive near identity and $a_*<0$.
With $\chi_0$ smooth, one on $[-1,1]$ and supported in $(-2,2)$, set
$$
 V(\sigma,z)=\frac{\sigma}{2\pi a_*}\int_{|y|<1}
  \frac{\psi(z-\sigma b_*+\sigma C_* y)}{\sqrt{1-|y|^2}}\,dy,\qquad
 W=\iota\mathbf1_{\iota\sigma>0}\chi_0 V .
$$
The probability measure in this integral is normalized area on $\mathbb S^2$ projected
to its first two coordinates. Rotating in three variables and integrating the polar cosine
yields the spatial multiplier $e^{-i\sigma b_*\cdot\xi}\sin(\sigma|C_*^T\xi|)/(a_*|C_*^T\xi|)$.
Thus $\widehat\square V=0$. The disk keeps the interior of the two-dimensional light cone.
For either sign the right-minus-left jumps are $[W]_0=0$, $[\partial_\sigma W]_0=\psi/a_*$.
Write
$$
\begin{aligned}
 \widehat\square W&=\delta_0(\sigma)\psi-\Psi_{\widehat e},\\
 \Psi_{\widehat e}&=-\iota\mathbf1_{\iota\sigma>0}
 \big(a_*(2\chi_0'\partial_\sigma V+\chi_0'' V)+2\Lambda^{0i}\chi_0'\partial_i V\big),\\
 (H_{\widehat e}(D',C'))_a&=-(\widehat e_a W)D'-m^{cd}(\widehat e_c W)C'_{da}.
\end{aligned}
$$
Both kernels have zero spatial integral at each time. They depend smoothly on the matrix
by differentiating translations under the finite measure. The first is smooth and supported
in $1\le\iota\sigma\le2$. The second is piecewise smooth with jump
$-\psi(\widehat e_a^0 D'+m^{cd}\widehat e_c^0 C'_{da})/a_*$ on the indicated inputs.
Set $K_{\widehat e}(\theta)=\Psi_{\widehat e}(\widehat e\theta)$. Its integral vanishes by
change of variables, its support fits one fixed box of §3, and at identity the stated
spatial cancellation and parity follow from the disk formula.

Testing a column $v_1$ with $r^{-1}W(h/r)$ and integrating one derivative off the source gives
$$
 P_r^\psi v_1(P)=\int r^{-3}\Psi_{\widehat e}(h/r)v_1(R)\,dR
    + r\int r^{-3}H_{\widehat e}(h/r)\mathcal P_{\widehat e}v_1(R)\,dR . \tag{11}
$$
The delta term scales as $r^{-2}\delta(\tau)\psi(z/r)$.
The formula extends to locally $C^1$ columns by approximation with one-sided limits at the faces.

**Error bounds.** In (11) take $v_1(R)=\varrho(R)w_P(R)$.
For (10) use $w_P=w$. We will also use $w_P=w-w(P)$ for the graph columns.
At fixed $P$ the density formula for divergence gives
$$
 \widehat e_c v_1=\varrho e_c w_P+
 \partial_{R^\alpha}((\widehat e_c^\alpha-e_c^\alpha(R))v_1)
       +(\operatorname{div}_{\mathbf g}e_c)v_1 .
 \tag{12}
$$
Suppose $\|w_P(P+h)\|_{L^2_x}\le D_*$ for constant displacements in the box.
On the spatial diagonal move $\varrho$ and, for (10), the coframe back to the center,
at cost $O(\varepsilon r^\gamma D_*)$ by (5).
In the first integral replace $h$ by $h+U_v\epsilon_F$. The error has the same bound
by $|\epsilon_F|\lesssim\varepsilon r^{1+\gamma}$ from (5).
This gives $B_{K_{\widehat e}}w_P$ by (6). Subtracting the mass to get
$\mathcal T[K_{\widehat e}]w$ costs $O(\varepsilon r^\gamma D_*)$.
In the second integral integrate the divergence term of (12) by parts.
The differentiated kernel including the prefactor $r$ is a regular piece bounded by
$C r^{-3}$ on the box plus a time jump bounded by $C r^{-2}\delta(\tau)$ on the spatial disk.
Both retain the factor $\widehat e-e(R)=O(\varepsilon r^\gamma)$.
The last term of (12) costs $O(r\mathcal A_r(B^2)D_*)$.
Use these majorants before integrating in constant displacements.
The only term left is
$$
 r\int r^{-3}H_{\widehat e}(h/r)\,\varrho(R)\mathcal P_e w(R)\,dR. \tag{13}
$$
For (10) take $D_*\lesssim E_G$ and apply §3 to bound the source by
$C(\|\mathcal LG\|_2+B^2 E_G)$ at each time. Divide by $\varrho(P)$ and reconstruct
with $e^a(P)$. This proves (10). The alternative with a subtracted column has exactly
the errors above and the same source (13), since a fixed constant has zero derivatives.

## 5. The finite supremum

Take the supremum $\mathfrak S$ of the quotient in (1) over all $K,D,G$ with positive
denominator at this fixed graph, slab and frequency. It is finite by
$\|Q_\lambda G\|_{L^4_D L^\infty}\lesssim\lambda |D|^{1/4}\sup_K\|G\|_2$.
Choose $\psi$ as in §4 within $1/4$ in $L^1$ of the kernel of an even annular
multiplier equal to one on the support of $Q_{\rm out}$. Truncate the Schwartz kernel and
correct its mean with a unit mass bump. Commuting spatial convolutions gives
$$
 \|Q_\lambda G\|_{L^4_D L^\infty}\le \tfrac43\|Q_\lambda P_r^\psi G\|_{L^4_D L^\infty}.
$$
Put $E_*=\mathcal E_K(G)>0$. Partition $K$ into at most $1+\kappa^{-1}$ intervals $J$
by successive masses $\kappa E_*$ of $\|\mathcal LG(t)\|_2dt$, $0<\kappa<1$.
Use both halves $J'$ and $D'=D\cap J'$. For $0<a_0<1<A_0$ chosen below, use the elementary
spatial bound if $\lambda|D'|\le1$ or $\lambda|J|<\max(c_*^{-1},2/a_0)$.
It costs at most $C_{\psi,a_0}W_\lambda(|D'|)E_*$.
On all remaining pieces $W_\lambda(|D'|)=\lambda^{3/4}$ and $a_0\lambda|J'|\ge1$.

Cut off the matrix parameter smoothly near $I_3$ and expand periodically.
Writing $z_\nu=\exp(i c_1\nu\cdot(\widehat e-I_3))$ for the period factor $c_1$,
$$
 K_{\widehat e}=\sum_{\nu\in\mathbb Z^9}z_\nu K_\nu,\qquad
 \sum_\nu\langle\nu\rangle\|K_\nu\|_{C^1}\lesssim_\psi1 .
$$
Twelve parameter derivatives suffice and all supports lie in the common box.
Write $K_*=K_{I_3}=\sum_\nu K_\nu$, $G_*=G_{K_*}[w]$.
The main term of (10) is $\varrho^{-1}G_*+\sum_\nu A_\nu G_{K_\nu}[w]$ with
$A_\nu=\varrho^{-1}(z_\nu-1)$. By (5),
$\|A_\nu\|_\infty+[A_\nu]_{C^\gamma_x}\lesssim\varepsilon\langle\nu\rangle$,
and likewise for $\varrho^{-1}-1$ without the weight.

The full commutator obeys
$$
 \|[Q_\lambda,A]U\|_\infty\lesssim
 \lambda^{1-\gamma}[A]_{C^\gamma_x}\|U\|_2
$$
by taking the $L^2$ norm of the kernel times $|z|^\gamma$, including high inputs
returning to low output. Its time cost fits $\lambda^{3/4}$ since
$|J'|\le1$ and $\gamma\ge1/4$. For (10) use the same power for the first term and
$$
 \|r\mathcal A_r f\|_{L^4_{J'}}\lesssim r^{1/4}\|f\|_{L^1_J}
 \tag{14}
$$
by convolution with the time indicator. The spatial $L^2\to L^\infty$
cost $\lambda$ leaves exactly $\lambda^{3/4}$. Apply (9) and the same $\mathfrak S$
on $J',D'$ to the terms multiplied by $A_\nu$ after commuting. This gives
$$
 \|Q_\lambda P_r^\psi G\|_{L^4_{D'}L^\infty}
 \le C_\psi W_\lambda(|D'|)(1+\varepsilon\mathfrak S)E_*
      +C\|Q_\lambda G_*\|_{L^4_{D'}L^\infty}. \tag{15}
$$

## 6. A comparison at a selected trace

The flat convolution $\int K_*(\tau,z)G(t+r\tau,x+rz)\,d\tau dz$ differs from $G_*$
in $L^\infty_{J'}L^2$ by at most $C_\psi\varepsilon E_*$.
Indeed (6), the frame and density differ from their flat counterparts by $O(\varepsilon)$,
and the mass correction has the same bound. Use the box kernel $C_\psi\varepsilon r^{-3}$
for the difference. Spatial parity and cancellation at each $\tau$ give the Fourier bound
$C_\psi\min(|\xi|^2,|\xi|^{-2})$ on the unscaled profile by Taylor expansion and two integrations by parts.
For the sharp spatial projection $\Pi$ onto $a_0\lambda\le|\xi|\le A_0\lambda$,
Plancherel at fixed time displacement and integration give
$$
 \sup_{J'}\|(1-\Pi)G_*\|_2
 \lesssim_\psi(\varepsilon+a_0^2+A_0^{-2})E_* . \tag{16}
$$
Choose $s_1$ in the interior of $J'$ with
$\|d_xG_{*,{\rm sp}}(s_1)\|_2\lesssim_\psi(\kappa+\delta)E_*/|J'|$ by (9).
For $H=G_*(s_1)$ take
$$
 w_1=\Pi H_0,\qquad
 \widehat w_0=-i\mathbf1_{\operatorname{band}}|\xi|^{-2}\xi^i\widehat H_i .
$$
The squared spatial transverse error on the band equals the integral of
$|\widehat{(d_xH_{\rm sp})_{12}}|^2/|\xi|^2$ there. Its norm costs at most
$C_\psi(\kappa+\delta)E_*$ since $a_0\lambda|J'|\ge1$.
The coefficient of $\kappa$ is independent of the band endpoints.

Take a smooth $\chi$ equal to one on the rescaled band and use D01a (1) on the original $I$.
With $D_0=\operatorname{diag}(1,|D_x|/\lambda)$ on the band choose the approximate data
$$
 f=\mathcal A_{s_1}^*(2D_0^2)^{-1}(\lambda w_0,iw_1).
$$
Their norm is at most $C_{\psi,a_0,\chi}E_*$. Applying $\mathcal M(D_x/\lambda)$
to the band vector after the diagonal inverse gives exactly
$(\lambda w_0,iw_1,\partial_xw_0)$. Thus (1) of D01a bounds the full gradient error at $s_1$
and the integrated wave error together by $C_{\psi,a_0,\chi}(\varepsilon+\delta)E_*$.
An approximate trace suffices since the current controls the error. The anchor stays fixed.

Set $R_*=G_*-d\psi_f$. It is locally $C^1$ up to the faces by the fixed-profile
construction and the local $C^2$ assertion in D01a §§1 and 6, also for the $L^2$ input
selected at $s_1$. Its source is $\mathcal LG_*-(\square_{\mathbf g}\psi_f,0)$.
Equations (2), (9), (16) and the transverse error give
$$
 \mathcal E_{J'}(R_*)\le
 \big(C_\psi(\kappa+a_0^2+A_0^{-2})+
       C_{\psi,a_0,A_0,\chi}(\varepsilon+\delta)\big)E_* .
$$
Apply $\mathfrak S$ to this difference, and the spatial $L^1$ kernel bound and D01a (1)
to the comparison wave. Substitute in (15), include the short pieces, and add fourth powers
over disjoint interiors. Monotonicity of $W_\lambda$ gives
$$
 \mathfrak S\le C_{\psi,a_0,A_0,\chi}\kappa^{-1/4}
 +\kappa^{-1/4}\big(C_\psi(\kappa+a_0^2+A_0^{-2})
     +C_{\psi,a_0,A_0,\chi}(\varepsilon+\delta)\big)\mathfrak S .
$$
Choose $\kappa$ so $3C_\psi\kappa^{3/4}<1/4$, then $a_0^2,A_0^{-2}\le\kappa$,
fix $\chi$, and finally decrease $\varepsilon,\delta$ so the total multiplier is below $1/2$.
Absorb using initial finiteness. This proves (1) subject to the scalar comparison argument.

## 7. Free propagation test

On a flat graph choose a patch where the output multiplier is nonzero and take
$G=d\psi$ with $\psi$ a free half-wave of frequency $\lambda$, divided by $\lambda$.
Use $L^2$-unit Fourier data with radial width $c\lambda$ and angular width
$\theta=c\min(1,(\lambda d)^{-1/2})$. Choose the input phase to remove the phase
of the multiplier on this patch. Along the central ray on a time interval of length $d$
the remaining phase oscillation is $O(\lambda d\theta^2)$.
For $c$ small, the time component has magnitude $\gtrsim\lambda\sqrt\theta$
after projection, while $\mathcal LG=0$ and $\sup\|G\|_2\simeq1$.
Its $L^4_t L^\infty_x$ norm is at least a constant times $W_\lambda(d)$.
This tests the local power for contiguous intervals. It does not show that disjoint
intervals must lose the fourth root of their count.
