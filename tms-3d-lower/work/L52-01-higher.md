# L52-01 · Integer energies on a smooth exact graph

27 December 2026 · [Card](L52.md) · Independent calculation and comparison with [L26](L26-04-result.md)

**Conclusion.** The first assertion of L52 follows from §§2–3 of the integrated paper and spatial estimates. One choice of the lower threshold works for every integer order. No upper bound on the mass or additional trace assumption enters the argument. The calculation is conditional on an existing smooth exact graph, including at $r=5/3$.

## Statement and conventions

Use the slice-preserving chart $y=C_p X=(t,x)$ of §2, $|p|\le A_1$, $Q_p\ge q_1>0$, $\phi=c_0+p\cdot X+F(C_pX)$, $q=dF$. Let $q\in C(J,H^\infty)$ be an exact solution on a closed interval $0<|J|\le1$, $5/3\le r\le7/4$,
$E=\sup_J\|q(t)\|_{H^r}\le\varepsilon$ as in eq:smooth-class. Thus $Q(p+C_p^Tq)\ge3Q_p/4$. On each slice put
$$
 D_m=\|\partial_x^m q\|_2=\|q\|_{\dot H^m},\qquad
 B^2=\sum_{j\ge0}2^j\|P_j q\|_\infty^2,\qquad
 \mathcal I(q,K)=\int_K B^2\,dt .
$$
All ordered spatial derivatives occur in $D_m$, and $D_0=\|q\|_2$. For every closed subinterval $K\subseteq J$, $s_0\in K$ and integer $m\ge0$,
$$
 \sup_K D_m\lesssim_m e^{C_m\mathcal I(q,K)}D_m(s_0).
 \tag{1}
$$
Constants are uniform in $r$, higher norms, frequency truncations, interval and time orientation. They can depend on the plane bounds, the cutoff profile and the displayed order. The threshold has no order dependence.

Take the upward immersion normal and $\Theta=a_q\partial q$. Use $\mathbf g=\mathbf g_q$, $H=\mathbf g^{-1}$, $T=-nHdt$, $n=(-H^{00})^{-1/2}$, $\partial_t=nT+\beta_{\rm sh}$, $\beta_{\rm sh}^i=n^2H^{0i}$. The spacetime volume is $\varrho\,dt\,dx=n\,dt\,d\mu_g$ with $\varrho=a_0/a_q$, $d\mu_g=\sqrt{\det g}\,dx$. The positively oriented orthonormal frame $e$ from Proposition prop:frame has future column $e_0$. In general $e_0\ne T$. The whole array $\|\mathbf D e\|_\infty\lesssim B^2$ includes time. Norms use positive component lengths, $dx$ and $dt$. The integer subscript in $D_m$ is unrelated to the flat metric.

## 1. Commute tensors before inserting the frame

Write $V^{(1)}=\Theta$, $V^{(i+1)}=\mathbf D V^{(i)}$, outermost index first. Denote the divergence and curl in the first slot by $P^{(i)}$ and $C^{(i)}$. For a list of coordinate indices $I$ set
$$
 (\mathcal R_{\mu\nu}Z)_I
 =-\sum_h\mathbf R^\rho{}_{i_h\mu\nu}Z_{I[h\mapsto\rho]} .
$$
This is the commutator on a covariant tensor in the curvature convention of eq:gauss. Codazzi and minimality give $P^{(1)}=C^{(1)}=0$. For $i\ge2$,
$$
 \begin{aligned}
 C^{(i)}_{\mu\nu I}
   &=(\mathcal R_{\mu\nu}V^{(i-1)})_I,\\
 P^{(i)}_{\beta A}
   &=\mathbf D_\beta P^{(i-1)}_A
      +H^{\alpha\lambda}(\mathcal R_{\lambda\beta}V^{(i-1)})_{\alpha A}
      +\mathbf D^\alpha C^{(i-1)}_{\alpha\beta A}.
 \end{aligned}                                                   \tag{2}
$$
Indeed in the trace replace $\mathbf D_\alpha V^{(i-1)}_{\beta A}$ by $\mathbf D_\beta V^{(i-1)}_{\alpha A}+C^{(i-1)}_{\alpha\beta A}$ and commute past $\mathbf D_\beta$. The action on $\alpha$ contributes $+\mathbf{Ric}_\beta{}^\rho V^{(i-1)}_{\rho A}$, including when $\alpha$ is a derivative slot. For $i=2$ this is $-\Theta H\Theta H\Theta$. The action on the other slot contributes $+\Theta H\Theta H\Theta-(\Theta:\Theta)\Theta$, whence
$$
 P^{(2)}=\square_{\mathbf g}\Theta
 =-\operatorname{tr}(H\Theta H\Theta)\Theta.
$$
The trace is signed. For $i\ge3$ the last term of (2) differentiates both factors of $-\mathbf R^\rho{}_{a\alpha\beta} V^{(i-2)}_{\ldots\rho\ldots}$ at every contracted slot. In particular
$$
 \mathbf D^\alpha\mathbf R^\rho{}_{a\alpha\beta}
 =\Theta^{\rho\alpha}\mathbf D_\alpha\Theta_{a\beta}
   -(\mathbf D^\alpha\Theta^\rho{}_\beta)\Theta_{a\alpha}
$$
by Gauss and zero divergence of $\Theta$. Thus by induction both terms on the left of (2) are sums of contractions of $V^{(i_1)},V^{(i_2)},V^{(i_3)}$ with $i_b\ge1$ and $\sum i_b=i+1$. Derivatives on the inverse metric vanish covariantly.

For $m\ge2$ and each ordered list $A$ of $m$ frame labels set $G_{A,\nu}=V^{(m)}(\partial_\nu,e_A)$. Write $\mathbf D_\mu e_A$ for the sum with one column replaced in turn. The coordinate equations are
$$
 \begin{aligned}
 f_A&=P^{(m)}(e_A)+H^{\lambda\nu}V^{(m)}(\partial_\nu,\mathbf D_\lambda e_A),\\
 \Omega_{A,\mu\nu}&=C^{(m)}(\partial_\mu,\partial_\nu,e_A)
  +V^{(m)}(\partial_\nu,\mathbf D_\mu e_A)
  -V^{(m)}(\partial_\mu,\mathbf D_\nu e_A).
 \end{aligned}                                                     \tag{3}
$$
Here $(f_A,\Omega_A)=(\mathbf D^\nu G_{A,\nu},dG_A)$. Torsion freedom cancels the connection in the free slot of the curl. In a moving frame the bracket in $dG_A$ performs that cancellation. The frame and inverse are bounded, so $|G|\simeq_m |V^{(m)}|$ and
$$
 |\mathfrak L G|\lesssim_m B^2|G|
    +\sum_{i_b\ge1,\ \sum i_b=m+1}|V^{(i_1)}|\,|V^{(i_2)}|\,|V^{(i_3)}|.
 \tag{4}
$$

## 2. All time rows and both spatial estimates

The exact equations are $\partial_tq_i^{\rm sp}=\partial_iq_{\rm t}$ and
$\partial_t q_{\rm t}=-(2H^{0i}\partial_i q_{\rm t}+H^{ij}\partial_i q_j^{\rm sp})/H^{00}$. Thus $\partial_t q=A^i(q)\partial_i q$ and $\mathbf\Gamma^\rho_{\mu\nu}=U_q^\rho\partial_\mu q_\nu$. Each component of $V^{(s)}$ is a finite sum of
$$
 A(q)\prod_{b=1}^d\partial_x^{a_b}q,\qquad a_b\ge1,\quad\sum_b a_b=s,       \tag{5}
$$
with uniformly smooth coefficients on the slope ball for each fixed order. To induct, replace $\partial_t\partial_x^a q$ by $\partial_x^a(A^i(q)\partial_i q)$ and expand. A derivative of a coefficient or a connection on any slot adds one spatial derivative in total. The leading term with the first $s$ slots spatial is $a_q\partial_x^s q_\nu$ for every final $\nu$. All substitutions precede spatial projection. In particular the time derivative of a truncated slope is never identified with its algebraically solved row.

Extend the annular multipliers to all integers by $\dot P_j=\chi(2^{-j}D_x)-\chi(2^{1-j}D_x)$. Set $d_j=\|\dot P_jq\|_\infty$, $x_j=2^{j/2}d_j$, $v_j=2^{mj}\|\dot P_jq\|_2$. Then
$$
 \|d\|_{\ell^1}\lesssim E,\qquad
 \|x\|_{\ell^2}\lesssim B,\qquad \|v\|_{\ell^2}\lesssim_m D_m .
$$
The positive levels use §2 and finite overlap. For $j\le0$ one has $d_j\lesssim 2^{3j/2}\|q\|_2$. Also $\dot P_j q=\dot P_j(P_0+P_1)q$ by support, so the kernel $L^1$ bound gives $d_j\lesssim\|P_0q\|_\infty+\|P_1q\|_\infty$. Summing with weight $2^j$ gives the low part of the second estimate. Plancherel gives the last estimate at every scale.

Keep $A(q)$ intact and sort the input annuli of (5) by $j_1\ge\cdots\ge j_d$, charging all permutations to the constant. At order $m$, a single derivative factor costs $C_mD_m$ directly. With $d\ge2$, apply spatial $L^2$ on the first input and $L^\infty$ on all others. At order $m+1$ in (4) there are $d\ge3$ factors. The two bounds for a fixed input list are
$$
 \begin{aligned}
 &C_m v_{j_1}\prod_{b=2}^d 2^{-a_b(j_1-j_b)}d_{j_b},\\
 &C_m v_{j_1}\prod_{b=2}^3
       2^{-(a_b-1/2)(j_1-j_b)}x_{j_b}
           \prod_{b=4}^d 2^{-a_b(j_1-j_b)}d_{j_b}.
 \end{aligned}
$$
Every gap has at least a half power. For fixed gaps pair the first two sequences by Cauchy–Schwarz and use supremum norms of the others. Sum the geometric gaps. The respective bounds are $C_m E^{d-1}D_m$ and $C_m E^{d-3} B^2D_m$. These are absolute sums of input contributions in spatial $L^2$ at a fixed time. Smoothness and the low frequency bounds justify truncation and passage to the limit. All signs, equal frequencies and returns to the ball are included without any output support premise. This proves
$$
 \|V^{(m)}\|_2\lesssim_m D_m,\qquad
 \|\mathfrak L G\|_2\lesssim_m B^2 D_m.                            \tag{6}
$$

## 3. Reverse comparison without order-dependent absorption

Fix $m\ge2$. The direct error bound in the spatial rows would ask for $C_m E<1$ at every order. Instead, on each slice,
$$
 \|q\|_\infty+\|q\|_{\dot H^{3/2}}+\|\partial_x q\|_3+
 \sup_x\int |x-y|^{-2}|\partial_x q(y)|\,dy\lesssim E .
 \tag{7}
$$
For the integral take $L^2$ outside the unit ball and $L^{10/3}$ inside, where $20/7<3$. Bernstein costs $\sum_{j\ge0}2^{8j/5}\|P_j q\|_2\lesssim E$ since $5/3-8/5=1/15$. All four terms in (7) are scale invariant.

If $D_m>0$ replace $q(x),V^{(i)}(x)$ on this slice by $q(\lambda x),\lambda^i V^{(i)}(\lambda x)$ with $\lambda=D_m^{-1/(m-3/2)}$. In these variables $D_m=1$. Equations (5), (7), the spatial connection and the homogeneous upper bounds persist by scaling. No inhomogeneous estimate is transferred to the dilate. For each $x$ at least half the directions satisfy $\int_0^\infty|\partial_x q(x+s\omega)|\,ds\lesssim E$ by polar integration. Along them
$$
 |\partial_\omega V^{(i)}|\le |V^{(i+1)}|+C_i|\partial_x q|\,|V^{(i)}|.
$$
Integrate backwards to $x$ by Gronwall, at cost $\exp(C_i E)$, then average the starting radius over $[R,2R]$ and the directions over this set, both with normalized measure. Enlarge the positive integrals to the whole sphere. For every $R>0$,
$$
 |V^{(i)}|\lesssim_m R^{-3}\mathbf1_{B_{2R}}*|V^{(i)}|
     +(\mathbf1_{B_{2R}}|x|^{-2})*|V^{(i+1)}| .                  \tag{8}
$$
Here $\partial_\omega=\omega^j\partial_j$ on coordinate entries. Each $x$ may use its own directions.

**Independent descent.** For $1\le i<m$, $\|V^{(i)}\|_3\lesssim_m1$, and for $i\le m-2$, $\|V^{(i)}\|_\infty\lesssim_m1$. Indeed the low spatial derivatives of order $j\ge1$ at frequencies $\le1$ use the $L^3$ bound of $\partial_x q$ and the smooth cutoff kernel. Above one the Bernstein exponents against $D_m=1$ are $j+1/2-m<0$ for $L^3$ through $j=m-1$ and $j+3/2-m<0$ for $L^\infty$ through $j=m-2$. Apply (5) with one factor in $L^3$ and the rest in $L^\infty$ for the first claim.

Write $Y_i=\|V^{(i)}\|_4$ for $i<m$ and $Y_m=\|V^{(m)}\|_2$. Young's inequality in (8) gives
$$
 Y_i\lesssim_m R^{-1/4}+
 \begin{cases}
 R^{1/4}Y_m,&i=m-1,\\
 RY_{i+1},&i<m-1 .
 \end{cases}                                                     \tag{9}
$$
The singular kernel is in $L^{4/3}$ at the first step and $L^1$ thereafter. If $Y_m$ tended to zero, each lower $Y_i$ would tend to zero by taking first the limit superior at fixed $R$, then $R\to\infty$. Differentiate $\partial_j q_\nu=a_q^{-1} V^{(1)}_{j\nu}$ spatially $m-1$ times. A derivative on $V^{(i)}$ gives $V^{(i+1)}$ and connection terms of type $A(q)V^{(1)}V^{(i)}$. A derivative of $A(q)$ adds $V^{(1)}$. Thus the resulting products have positive orders of sum $m$. The single factor costs $C_m Y_m$. In every longer product put two factors of highest orders in $L^4$, leaving only orders $\le m-2$ in $L^\infty$. All products tend to zero in $L^2$, contradicting $D_m=1$. Hence $Y_m\ge c_m>0$ uniformly. Undo dilation, treating $D_m=0$ by (6).

**Shorter version checked against L26 §3.** Use (8) with $p_i=2m/i$, $z_1=3$, $z_i=2$ for $2\le i<m$. The $L^{z_i}$ norms are bounded by (7) at $i=1$ and by (6) at order $i$ and interpolation between homogeneous orders $3/2$ and $m$ otherwise. For $Z_i=\|V^{(i)}\|_{p_i}$, Young gives
$$
 Z_i\lesssim_m R^{-d_i}+R^a Z_{i+1},\qquad
 d_i=3(1/z_i-1/p_i)>0,\qquad a=1-3/(2m)>0 .
$$
The singular kernel has reciprocal exponent $1-1/(2m)>2/3$. This also checks $m=2$, where both powers have size $1/4$. Optimize or take the zero limit to get $Z_i\lesssim_m Z_{i+1}^{d_i/(a+d_i)}$. Hölder on the same inverse expansion uses $\sum_b1/p_{i_b}=1/2$ exactly. This version suffices for integration and saves (9) and the auxiliary Bernstein bounds.

## 4. Energy and time orientation

Equations (3)–(9) give $\|G\|_2\simeq_m D_m$ and $\|\mathfrak L G\|_2\lesssim_m B^2\|G\|_2$. For each column $Z=G_A$ use §3 with $S=Z\otimes Z-\mathbf g H(Z,Z)/2$, $\mathfrak j^\alpha=-S^\alpha{}_\beta e_0^\beta$. With $\epsilon_c=\mathbf g(e_c,e_c)$ the two forms of the identity are
$$
 \begin{aligned}
 \varrho^{-1}\partial_\alpha(\varrho\mathfrak j^\alpha)
 &=-f_A Z(e_0)-Z^\alpha e_0^\beta\Omega_{A,\alpha\beta}
       -S^\alpha{}_\beta\mathbf D_\alpha e_0^\beta\\
 &=-f_A Z(e_0)-\sum_c\epsilon_c
    \big[ Z(e_c)\Omega_A(e_c,e_0)+S(e_c,\mathbf D_{e_c} e_0)\big].
 \end{aligned}
$$
The upper time face has positive orientation and the lower face negative. In a slice basis $e_0=\eta T+vE_1$, $\eta=\sqrt{1+v^2}$, $h=Z(T)$ and $h_i=Z(E_i)$,
$$
 2\varrho\mathfrak j^0 dx=
 \left[\tfrac{\eta+v}{2}(h+h_1)^2+\tfrac{\eta-v}{2}(h-h_1)^2+
        \eta(h_2^2+h_3^2)\right]d\mu_g .
$$
This controls every component. There is no optical boundary or phase defect cost. The spatial exhaustion in §3 uses the speed $|\beta_{\rm sh}|+n\|g^{-1}\|_{\rm op}^{1/2}$ and is justified already by (6) on a smooth graph. Sum the currents before estimating. Writing $S_A$ for the stress of $G_A$, put $\mathcal E=2\sum_A\int_{\Sigma_t}S_A(T,e_0)\,d\mu_g$. The integrated identity and Cauchy–Schwarz yield
$|\mathcal E'|\lesssim_m B^2\mathcal E$ almost everywhere. Use Gronwall forward and backward from $s_0$ and the two comparisons to obtain (1). Integrating the source estimate gives the same right hand side for $\|\mathfrak L G\|_{L^1_K L^2_x}$ after increasing $C_m$. Order one uses §3 eq:basic-energy with $|w|\simeq|\partial_xq|$. Order zero uses its conserved slope integral. Combining orders $0,m$ gives the inhomogeneous bound. A singleton interval is immediate.

## 5. Checks and scope

- For $q=0$ even on a tilted plane, $e_0=T=\partial_t$ in the normalized chart. The flat phase $u=x^1-t$ gives $L'=L=\partial_t+\partial_1$, $b=n=1$. The physical shift can be nonzero. All tensor currents here vanish.
- At $p=q=0$ use the pointwise null basis $L=\partial_t+\partial_1$, $\underline L=\partial_t-\partial_1$, $\partial_2,\partial_3$. Put $\ell_\pm=(dt\pm dx^1)/2$, $\Theta=\ell_+^2-\ell_-^2+\ell_+\otimes dx^2+dx^2\otimes\ell_+$, $V^{(2)}=\ell_+^3$. Both arrays are symmetric and trace free, hence compatible with the first two trace equations at this point since $\partial H=\mathbf\Gamma=0$. This tests jets only. In (2), $H^{L\underline L}=-1/2$ gives $\mathbf{Ric}_{LL}=-1$, $\Theta:\Theta=-1/2$, $P^{(2)}_{LL}=1/2$ and $C^{(3)}(L,\underline L,L,L,L)=3/2$. The first slot in the commutator for $P^{(3)}_{LLL}$ contributes $1/4$ and the terms differentiating curvature contribute $1/2$. For instance $\mathbf D^\alpha\mathbf R^\rho{}_{a\alpha\beta}=(\ell_-^\rho\ell_{+a}-\ell_+^\rho\ell_{-a})\ell_{+\beta}/2$. Exact rational contraction of (2) gave $P^{(3)}_{LLL}=11/4$.
- For the leading arrays in L26 §6.1, set $\Theta_{00}=\Theta_{11}=1$ and $V^{(2)}_{000}=V^{(2)}_{011}=1$ up to permutations, with other entries zero. Direct contraction gives $P^{(3)}_{000}=-6-1-4=-11$. Differentiation in direction zero differentiates the two $\Theta$ factors with $\mathbf D_0\Theta=\Theta$ at leading order. The remaining leading arrays $\mathbf D_0 V^{(2)},V^{(3)},V^{(4)}$ vanish there, and the new differentiated curvature term selects the repeated lowered pair $00$. Thus the order-four cubic coefficient is $-22$. This checks the mixed term algebraically without invoking existence of the test graphs.
- In (6) a fixed smooth annular spatial profile rescaled to slope amplitude $\delta$ and frequency $\lambda\gg1$ has $B^2\simeq\delta^2\lambda$, $D_m\simeq\delta\lambda^{m-3/2}$. The positive cubic product of spatial derivatives of total order $m+1$ has size $\delta^3\lambda^{m-1/2}$ for a profile with overlapping nonzero derivatives. This saturates the slice power. For $\lambda\ll1$ the same profile has $\|P_0q\|_2/D_m\simeq\lambda^{-m}$. An undifferentiated ball cannot be charged to $D_m$.

The first obligation outside this calculation is local existence for compatible $H^\infty$ slopes with lifespan $c_* /(1+\|q_*\|_{H^3})$. No step above applies the exact graph current to a regularized system. The extra mixed spacetime estimate of L26 and the weighted endpoint trace are unused. Fresh review of the integrated text remains separate.

## References checked

The first four files are integrated sections of the 27 December paper. L26 was checked after deriving (2), (6) and the reverse comparison. No external input is used.

| Local file | Locator | SHA-256 prefix |
|---|---|---|
| [Geometry](../publication/sections/geometry.tex) | eq:chart, eq:coefficients, eq:slices, eq:connection, eq:solved, eq:gauss, eq:smooth-class, prop:frame | 13622645D624 |
| [Traces](../publication/sections/traces.tex) | lem:trace, scope only | 651A0D6CA847 |
| [Energy](../publication/sections/energy.tex) | eq:stress, eq:divergence, eq:speed, lem:energy and prop:columns | 64824FCC7B06 |
| [Sources](../publication/sections/sources.tex) | eq:algebraic-row, distinction between time rows | F56409F9D2C0 |
| [Higher](../tex/higher.tex) | §§2–3, eq:hi-slot, eq:hi-descent, eq:hi-slice, §6.1 | A0BFF4CCCF0C |
| [Verdict](L26-04-result.md) | (1), argument 1–4 and tests | 8D54F0884F6D |
