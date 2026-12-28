# L3.01 · Spatial smoothing and the three time derivatives

24 December 2026 · [Card, part A](L3.md) · [Conventions](../notes/notation.md)
· [L0 calculation](L0-02-energy.md) · [L0 review](L0-03-audit.md)

## Statement

Both bounds in (L3.1) hold, including at $M=1$. Only the pure
third time derivative needs the added term. At zero time tilt it
can be dropped. At nonzero time tilt it can be sharpened.

Work on a smooth exact graph in the slice-preserving chart
$y=C_pX$, renamed $(t,x)$, with $|p|\le A_1$, $Q_p\ge q_1>0$.
Use $\ell=C_p^{-T}p$,
$\kappa=\ell_0=p_0/(\sqrt{Q_p}\sqrt{1+|p_{\rm sp}|^2})$ and
$$
 q=dF\in C(J,H^\infty),\quad E_t=\|q(t)\|_{H^{1+\gamma}},
 \quad E=\sup_J E_t\le\varepsilon,\qquad
 2/3\le\gamma\le3/4,\quad \delta=\gamma-1/2.
$$
The interval $J$ is closed with $0<|J|\le1$. Use $dx,dt$, positive
component norms and inward derivatives on either face. The constants
and smallness threshold are uniform over the stated planes, exponents,
times, interval lengths, cutoff levels and higher norms. They allow
dependence on $A_1,q_1$, the fixed cutoff and the indicated derivative
orders. The estimate applies to smooth exact approximants under these
hypotheses. It requires no smallness of $\mathcal I(J)$.

Use the unitary spatial Fourier transform,
$\mathsf S_k=\chi(D_x/M)$, $D_x=-i\partial_x$, $M=\mu_k=2^k$,
$k\ge0$, $\mathsf S_{-1}=0$, $P_l=\mathsf S_l-\mathsf S_{l-1}$.
Here $\chi$ is real, even, smooth, one on $|\xi|\le1$ and zero on
$|\xi|\ge2$. Set $a=\mathsf S_k F$, $h=F-a$, $v=da=s_k=\mathsf S_k q$.
For fixed $t$ write
$$
 \begin{gathered}
 q_l=P_l q,\quad d_l=\|q_l\|_\infty,\quad
 c_l=\sqrt{\mu_l}d_l,\quad f_l=\mu_l^{1+\gamma}\|q_l\|_2,
 \quad B=\|c\|_{\ell^2},\\
 \Lambda_k=\sum_{l\ge0}\min(\mu_l,M)d_l,\qquad
 C_k=M^{-1/2}\Lambda_k=\sum_{l\ge0}2^{-|l-k|/2}c_l,\\
 \mathfrak b_M=C_k+E M^{-\delta}B,\qquad
 A_M=\min\{\sqrt M\,\mathfrak b_M,E M^{1-\delta}\}.
 \end{gathered}
$$
For $[G]_{j,M}=\sum_{|\alpha|\le j}M^{-|\alpha|}
\|\partial_x^\alpha G(t)\|_\infty$, all integers $j\ge0$ and
$\partial$ ranging over all four coordinate rows,
$$
 \begin{aligned}
 [v]_{j,M}&\lesssim_j E,\\
 [\partial^2 a]_{j,M}+ M^{-1}[\partial^3 a]_{j,M}
      +M\|dh\|_\infty+M^2\|h\|_\infty
   &\lesssim_j A_M .
 \end{aligned}                                                    \tag{J1}
$$
In (J1) one can also replace $\mathfrak b_M$ by
$$
 C_k+(|\kappa|E)^r M^{-r\delta}B,\qquad
 r=\frac1{2(1-\gamma)} .
                                                               \tag{J2}
$$
The exponent $r\delta$ runs from $1/4$ to $1/2$. Section 5 tests
the powers within this form of the estimate. These coefficient
bounds are common to both signs of the comparison waves and all
directions. There is no time Fourier cutoff, angular decomposition
or paraproduct evolution.

## 1. Height and spatial estimates

Finite overlap gives $\|f\|_{\ell^2}\lesssim E_t$. Fourier inversion
on balls of radius $2\mu_l$ and spatial Bernstein give
$$
 d_l+\|\partial_x q_l\|_3\lesssim\mu_l^{-\delta} f_l,\qquad
 \|\partial_x q_l\|_2\lesssim\mu_l^{-\gamma} f_l .
$$
The first $L^2$ to $L^\infty$ cost is $\mu_l^{3/2}$, and the $L^2$
to $L^3$ cost is $\mu_l^{1/2}$. Summing yields
$$
 \sum_l d_l+\|\partial_x q\|_3\lesssim E_t,\qquad
 \Lambda_k\lesssim E_t M^{1-\delta}.
                                                               \tag{J3}
$$
For the latter use $\sum_{l\le k}\mu_l^{1-\delta} f_l$
and $M\sum_{l>k}\mu_l^{-\delta} f_l$ separately. Both have strict
geometric decay after division by $M^{1-\delta}$. Thus $q,v$ lie in
a fixed small coefficient ball with $Q(p+C_p^Tv)\ge Q_p/2$,
$-H_v^{00}\simeq1$, $\mathbf g_v=m+O(E)$, and likewise for $q$.

The spatial gradient of $F$ is bounded, so a representative has at
most linear growth and defines a tempered distribution. The cutoff
preserves constants. For $l>k$ invert the spatial gradient on the
annulus by the multiplier $-i\xi\cdot/|\xi|^2$ applied to the spatial
components of $q_l$. Localize it smoothly to a slightly larger annulus
to get an $L^1$ kernel of size $O(\mu_l^{-1})$. This recovers $P_l F$
uniquely and $h=\sum_{l>k}P_l F$ independently of the constant.
The ball never needs inversion. Since $dh=\sum_{l>k}q_l$, including
the time component,
$$
 \|\partial_x v\|_\infty+M\|dh\|_\infty+M^2\|h\|_\infty
 \lesssim\sum_{l\le k}\mu_l d_l+M\sum_{l>k}d_l=\Lambda_k.
                                                               \tag{J4}
$$
The height and velocity satisfy the additional bounds
$$
 \begin{aligned}
 \||\xi|^{2+\gamma}\widehat h\|_2+
 \||\xi|^{1+\gamma}\widehat{\partial_t h}\|_2
 &\lesssim\|(f_l)_{l>k}\|_{\ell^2},\\
 M^\delta\left(\|(M+|\xi|)\widehat h\|_1+
                 \|\widehat{\partial_t h}\|_1\right)
 &\lesssim\sum_{l>k}2^{-\delta(l-k)}f_l .
 \end{aligned}                                                   \tag{J5}
$$
Indeed $|\xi|\gtrsim M$ on these annuli. Use Plancherel and finite
overlap for the first line. For the second, the $L^1(d\xi)$ cost of
each weighted height block or velocity block is at most
$C\mu_l^{3/2}\|q_l\|_2$. Both right sides are $O(E_t)$ and the
second has $\ell^2_k$ norm $O(E_t)$ by Young's inequality. For
comparison the square sum of the first majorant counts each
$f_l^2$ exactly $l$ times.

## 2. The exact time rows

In physical coordinates the equation is
$\partial_\alpha(Q(d\phi)^{-1/2}m^{\alpha\beta}\partial_\beta\phi)=0$.
In the normalized coordinates $H_q^{\alpha\beta}\partial_\alpha q_\beta=0$
and $d q=0$, with $dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$,
$\varrho_q=Q_p^{-1/2}/a_q$. Thus
$$
 \begin{aligned}
 \partial_t q&=\mathsf A^i(q)\partial_iq,\\
 \mathsf A^i_{00}&=-2H_q^{0i}/H_q^{00},&
 \mathsf A^i_{0j}&=-H_q^{ij}/H_q^{00},&
 \mathsf A^i_{j0}&=\delta_{ij},&
 \mathsf A^i_{jh}&=0 \quad(j,h\text{ spatial}).
 \end{aligned}                                                   \tag{J6}
$$
All time differentiations precede projection. The smooth solved
system on the small ball gives continuity of all time derivatives in
each spatial Sobolev order by iteration, justifying commutation with
$\mathsf S_k$ up to both faces. In particular
$\partial_t v=\mathsf S_k(\mathsf A^i(q)\partial_i q)$.
The coarse graph need not be minimal.

For a smooth matrix $G$ on the ball with bounded first derivative
and value, the low differentiated inputs $l\le k$ in
$\mathsf S_k(G(q)\partial_iq)$ cost $C\sum_{l\le k}\mu_l d_l$.
For $l>k$ the full commutator is
$$
 [\mathsf S_k,G]\partial_i q_l
  =\partial_i\mathsf S_k(G q_l)-
    \mathsf S_k((\partial_i G)q_l)-G\partial_i\mathsf S_k q_l .
$$
The two outer terms cost $C M d_l$. The middle one costs
$C M E_t d_l$ by (J3) and the $L^{3/2}$ norm of the output kernel.
Consequently
$$
 \|\mathsf S_k(G(q)\partial_iq)\|_\infty\lesssim\Lambda_k,\qquad
 \|\partial v\|_\infty+M^{-1}\|\partial_x\partial v\|_\infty
 \lesssim\Lambda_k .                                            \tag{J7}
$$
Here spatial Bernstein acts on the output. This proves the required
bound on every third derivative of $a$ with at least one spatial
index, in particular $\partial_t^2 v_{\rm sp}=\partial_x\partial_t v_{\rm t}$.

Differentiate (J6) again and move one derivative to the output,
keeping the order of the matrices,
$$
 \begin{aligned}
 \partial_t^2 v
 &=\partial_i\mathsf S_k(\mathsf A^i\mathsf A^j\partial_j q)
    +\mathsf S_k R,\\
 R&=d\mathsf A^i(q)[\partial_tq]\partial_iq
       -d\mathsf A^i(q)[\partial_iq]\partial_tq .
 \end{aligned}                                                   \tag{J8}
$$
All matrices are evaluated at $q$. The divergence costs $C M\Lambda_k$
by (J7). The spatial components of $R$ vanish, and $R_{\rm t}$
is a sum of products of two spatial derivatives of $q$ times bounded
coefficients by (J6).

## 3. Two inputs returning to $|\xi|\le 2M$

The branch using $E M^{1-\delta}$ in (J1) follows directly.
Write $X=\partial_x v$, $Y=\partial_x(q-v)$. Then
$$
 \|X\|_\infty\lesssim\Lambda_k,\quad
 \|Y\|_2\lesssim E_t M^{-\gamma},\quad
 \|Y\|_3\lesssim E_t M^{-\delta}
$$
by the two block bounds of §1. Use the output kernel in $L^1,L^2,L^6$
respectively on $XX,XY$ in either order, and $YY$. The last product
is in $L^{6/5}$ before convolution. The costs including the
coefficients are at most
$$
 C\big(\Lambda_k^2+M^{3/2}\Lambda_k E_t M^{-\gamma}
               +M^{5/2}E_t^2 M^{-\gamma-\delta}\big)
 \lesssim E_t^2 M^{2-2\delta}\lesssim E M^{2-\delta}.
                                                               \tag{J9}
$$
This method needs no assumption on the spatial Fourier support of
the coefficients. At $\gamma<3/4$ the power $2-2\delta=3-2\gamma$
exceeds $3/2$. A separate calculation gives the branch using $B$.

The first two costs in (J9) are $O(E_t M\Lambda_k)$ by (J3).
For the two high inputs order their indices $k<n\le m$, allowing
either ordering of the factors. Put the lower derivative in
$L^\infty$, the upper in $L^2$. The sum at output $\mathsf S_k$ is at most
$$
 \begin{aligned}
 C M^{3/2}\sum_{m>k}\mu_m^{-\gamma}f_m
              \sum_{k<n\le m}\mu_n^{1/2}c_n
 &=C M^{3/2}\sum_{m>k}f_m\mu_m^{-\delta}
             \sum_{k<n\le m}2^{-(m-n)/2}c_n\\
 &\lesssim M^{3/2}\|(f_m)_{m>k}\|_{\ell^2}
             \|(\mu_n^{-\delta}c_n)_{n>k}\|_{\ell^2}.
 \end{aligned}                                                   \tag{J10}
$$
Use $\mu_m^{-\delta}\le\mu_n^{-\delta}$ and Young followed by
Cauchy–Schwarz. The sum includes comparable and separated inputs
even at zero output. It costs $O(M^{3/2-\delta}E B)$, proving
(J1) together with (J3)–(J9). All estimates use kernels at $M\ge1$.
Any fixed number of further $M^{-1}\partial_x$ derivatives on
the coarse outputs costs a constant by spatial Bernstein.

For clarity, the geometric consequences concern the full coordinate
connection $\mathbf\Gamma_v=U_v\partial^2 a$ and
$\Theta_v=a_v\partial^2 a$. Their $[\cdot]_{j,M}$ norms are
$O_j(A_M)$ and those of their coordinate derivatives are $O_j(M A_M)$
by the product rule and $A_M/M\le E M^{-\delta}$. The same reasoning
gives $[\mathbf R_v]_{j,M}\lesssim_j A_M^2$ by Gauss, with the
trace term retained in $\mathbf{Ric}_v$. In particular for a vector $Z$,
$$
 \varrho_v^{-1}\mathbf D^v_\alpha(\varrho_v Z)
  =\partial_\alpha Z+U_v(\partial_\alpha v)(Z)
                +(\partial_\alpha v)(U_v) Z
$$
by $\partial_\alpha\log\varrho_v=(\partial_\alpha v)(U_v)$.
A multiplier estimate on the symmetric part after lowering the vector
index would give no bound on its skew part. The entries here come
directly from the graph, without invoking a multiplier estimate.

## 4. Isolating the time tilt and optimizing the sum

Use component names $q_{\rm t},q_{{\rm sp},j}$ and put
$z_i=\partial_i q_{\rm t}$, $W_{ij}=\partial_i q_{{\rm sp},j}$,
$w=\partial_t q_{\rm t}$. At zero slope
$dH_0[h]=-h^\sharp\otimes\ell^\sharp-\ell^\sharp\otimes h^\sharp$
with $\sharp=m^{-1}$. Differentiating the first row of (J6) gives
$$
 d\mathsf A^i_{00}(0)[h]=2\ell_i h_0+2\kappa h_i,\qquad
 d\mathsf A^i_{0j}(0)[h]=-\ell_i h_j-\ell_j h_i-2\kappa h_0\delta_{ij}.
$$
The $00$ coefficient in (J8) contributes $2\kappa(|z|^2-w\operatorname{tr}W)$
at this order. The $0j$ coefficients contribute a second copy and
the spatial tilt term. Since $W$ is a Hessian,
$$
 R_{\rm t}=4\kappa(|z|^2-w\operatorname{tr}W)
    +\ell_j\partial_i\!\left(q_{\rm t}
              (\delta_{ij}\operatorname{tr}W-W_{ij})\right)
    +O(|q|\,|\partial_xq|^2).
                                                               \tag{J11}
$$
The spatial divergence costs $O(M\Lambda_k)$ after projection by
(J7). We check the cubic remainder, including equality at $2/3$.
Majorize the absolute convolution kernel by
$W_M(y)=C M^3(1+M|y|)^{-6}$. In the norm
$\sup_x\|\,\cdot\,\|_{L^2(W_M(x-y)\,dy)}$, the low derivatives cost
$C\Lambda_k$. The high derivatives together cost at most
$$
 C\sum_{m>k}\min(\mu_m\Lambda_k/M,M^{3/2}E\mu_m^{-\gamma})
 \lesssim (\Lambda_k/M)^{\gamma/(1+\gamma)}
             (M^{3/2}E)^{1/(1+\gamma)} .
$$
Use $\|W_M\|_1$ or $\|W_M\|_\infty$, then split the geometric sums
at $\mu_m^{1+\gamma}=M^{5/2}E/\Lambda_k$ when $\Lambda_k>0$.
Zero $\Lambda_k$ gives $q=0$ on the slice. Multiply the squared bound
by $\|q\|_\infty\lesssim\min(E,\Lambda_k)
\le E^{2\gamma/(1+\gamma)}\Lambda_k^{(1-\gamma)/(1+\gamma)}$.
Including the low part, the cubic cost is at most
$$
 C\left(E\Lambda_k^2+E^2\Lambda_k M^{(3-2\gamma)/(1+\gamma)}\right)
 \lesssim E^2 M\Lambda_k .
$$
The last exponent is at most one precisely for $\gamma\ge2/3$.

Apply (J9) for the low and mixed terms and (J10) for the two high
inputs of the remaining $\kappa$ term, using (J6) for $w$. With
$a_* = |\kappa| E$ this gives
$$
 \|\partial_t^2 v\|_\infty\lesssim M\Lambda_k+
     M^{3/2} a_* \|(\mu_n^{-\delta}c_n)_{n>k}\|_{\ell^2}.
                                                               \tag{J12}
$$
If $a_*=0$, the first term suffices. Otherwise assume $a_*\le1$
by the uniform plane bound and take $\lambda_*=(\sqrt M/a_*)^{1/(1-\gamma)}
\ge M$. For $\mu_n\le\lambda_*$ one has
$$
 a_* \mu_n^{-\delta}c_n=a_*\mu_n^{1-\gamma}d_n\le\sqrt M\,d_n.
$$
The $\ell^1$ sum of these terms over $M<\mu_n\le\lambda_*$ is at most $C_k$.
The remaining $\ell^2$ sum is bounded by
$a_* \lambda_*^{-\delta}B=a_*^r M^{-r\delta}B$. This proves (J2).

## 5. Exact high frequency test

Use the smooth solutions of [L0 energy, (E15)–(E17)](L0-02-energy.md),
with its cutoff frequency now $M$ and its carrier denoted by $\lambda$.
For any fixed admissible plane with $\kappa\ne0$, set on one face
$$
 F(0)=0,\qquad q_{\rm t}(0)=V=d\,\psi(Mx)\cos(\lambda x^1),
 \qquad d=\tau M^{3/2}\lambda^{-1-\gamma},\qquad\lambda\ge8 M .
$$
Here $\tau>0$ is sufficiently small and $\widehat\psi$ is smooth,
even, nonnegative, supported on $|\xi|<1/8$, with $\psi(0)=1$.
The two bumps have $H^{1+\gamma}$ size comparable to $\tau$ and
support inside $|\xi|\le2\lambda$. Thus (E15) applies on either
half interval $0\le\pm t\le c_*/\lambda$ with $2c_*<\log2$,
$E\simeq\tau$, uniformly in both frequencies. Reconstruction on a
bounded number of annuli gives $\Lambda_k(0)\simeq M d$ and
$B(0)\simeq\sqrt\lambda\,d$.

To check the returning term, write $r_{\rm sp}=\ell_{\rm sp}$,
$c_{\rm sp}=1-|r_{\rm sp}|^2$, $D_{\rm f}=1-2\kappa V-c_{\rm sp}V^2$.
The time row in (J6) on the face is
$(2Vr_{\rm sp},D_{\rm f} I_3-V^2r_{\rm sp}\otimes r_{\rm sp})$.
The variation of the first coefficient is
$2(r_{\rm sp}h_0+(\kappa+c_{\rm sp}V)h_{\rm sp}
     -Vr_{\rm sp}(r_{\rm sp}\cdot h_{\rm sp}))$
by differentiating $\mathsf A^i_{00}=2(g^{-1})^{ij}\mathbf g_{0j}$.
Inserting
$\partial_tq=(2V r_{\rm sp}\cdot\partial_x V,\partial_x V)$
in the differentiated time equation gives, before projection,
$$
 \partial_t^2 q_{\rm t}
 = D_{\rm f}\Delta_x V+3V^2(r_{\rm sp}\cdot\partial_x)^2 V
    +2(\kappa+c_{\rm sp} V)|\partial_x V|^2
    +6V(r_{\rm sp}\cdot\partial_x V)^2 .
$$
All linear, cubic and doubled harmonics miss the output ball.
The mean of $2\kappa(|\partial_x V|^2-V\Delta_x V)$ passes unchanged,
so
$$
 \partial_t^3 a(0,x)
 =\kappa d^2\left[2\lambda^2\psi^2+
      M^2(|\partial_x\psi|^2-\psi\Delta_x\psi)\right]\!(Mx).
                                                               \tag{J13}
$$
At the origin $\Delta_x\psi(0)\le0$. Thus the first false
strengthening is
$$
 \|\partial_t^2 v\|_\infty\lesssim M\Lambda_k .
$$
The ratio is at least a constant times
$a_* M^{-1/2}\lambda^{1-\gamma}$, unbounded even with $M=1$.

More precisely, replace the correction in (J2) by
$a_*^\beta M^{-\alpha} B$. The ratio of (J13) to its contribution
$M^{3/2}a_*^\beta M^{-\alpha}B$ in the third derivative estimate is
comparable to
$$
 a_*^{1-\beta} M^\alpha\lambda^{-\delta}.
$$
If $\alpha>r\delta$, fix $\tau$ and take $\lambda\simeq M^\rho$
with $r<\rho<\alpha/\delta$. Both ratios diverge as $M\to\infty$.
If $\beta>r$, fix $M=1$ and let $\tau\to0$ with
$\lambda\simeq\tau^{-\rho}$ for
$1/(1-\gamma)<\rho<(\beta-1)/\delta$. Again both ratios diverge.
These tests show sharpness for this class of corrections only.
For the affine limit $q=0$ all jets vanish. A parallel profile
$F=f(x\cdot\omega\mp t)$ with small bounded slope has rank-one
Hessian, and the two terms of $R$ in (J8) cancel because the rows
of $\partial q$ are proportional. This last check is pointwise,
outside the global Sobolev class for a nonconstant profile.

## 6. Square sums and scope

Extend sequences by zero to negative indices. The kernel
$2^{-|l-k|/2}$ belongs to $\ell^1$, and
$\sum_{k\ge0}M^{-2\delta}=(1-2^{-2\delta})^{-1}$ is uniformly bounded.
Thus $\|\mathfrak b_M(t)\|_{\ell^2_k}\lesssim B(t)$, also with (J2).
Writing $\mathcal J_M(I)=\int_I\mathfrak b_M^2\,dt$, Tonelli gives
for every subinterval $I\subset J$
$$
 \sum_{k\ge0}\int_I M^{-1} A_M(t)^2\,dt
 \le\sum_{k\ge0}\mathcal J_M(I)\lesssim\int_I B(t)^2\,dt .
                                                               \tag{J14}
$$
By (J1) the same bound holds with $A_M$ replaced by the second
left side in (J1), up to a constant depending on $j$. The spatial
supremum is taken first. There is no time supremum in the sum.
The same estimate adds over disjoint time pieces for each $M$,
without a factor for the number of pieces.

There is a weighted variant using the full sum in (J12). Suppose
$w_k>0$ and $w_k/w_n\le C_w2^{\nu_+(k-n)_++\nu_-(n-k)_+}$,
$0\le\nu_+<1/2$, $0\le\nu_-\le\delta$. Then
$$
 \left\|\left(w_k\left[C_k+
     a_*\|(\mu_n^{-\delta}c_n)_{n>k}\|_{\ell^2}\right]\right)_k
                 \right\|_{\ell^2}
 \lesssim_{C_w,\nu_+} \|(w_n c_n)_n\|_{\ell^2}.
                                                               \tag{J15}
$$
The first kernel has decay exponents $1/2-\nu_\pm$.
For the second, interchange the nonnegative sums and use
$\sum_{k<n}w_k^2\lesssim C_w^2 w_n^2\mu_n^{2\delta}$.
The endpoint $\nu_-=\delta$ is included. This variant keeps
the input weight on the returning pair. It makes no assertion
for arbitrary decreasing weights on the coarser $E M^{-\delta} B$.

These are bounds on given smooth exact graphs. No ray estimate,
fixed-time operator bound, scalar dispersion, comparison theorem
or improvement of $\mathcal I$ follows here. The next issue in the
card is the full Hessian transport in (L3.2). M0 remains separate.

## Version locators

The only solution construction used for a test is the audited
local (E15). For comparison, the $H^{7/4}$ slope power in the
parent gives $\delta=1/4$ in (J5) and $2-2\delta=3/2$ in (J9).
The two-dimensional absolute kernel would have height $M^2$.
Here it has height $M^3$, and (J10) replaces the fixed global
$B$ bound for the time row.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [L3 card](L3.md) | A, (L3.1) | 58AE306DDD2A |
| [Local conventions](../notes/notation.md) | Plane chart and spatial blocks | F19C3033D2F3 |
| [L0 result](L0-04-result.md) | (2)–(5) | D3AA92EC7352 |
| [L0 energy](L0-02-energy.md) | (E3)–(E6), (E14)–(E17) | 69B891CCC577 |
| [L0 review](L0-03-audit.md) | Returning high inputs, (8)–(9) | E27559661998 |
| [Parent energy](../../notes/energy.md) | F0, weighted connection | A666B27E3CDD |
| [Parent optics](../../tex/optics.tex) | opt:graph, opt:budget, opt:cutoffs | E42C6EC3A7F5 |
| [Two-dimensional coarse graph](../../tms-2d/tex/coarse.tex) | eq:rates, eq:coarse, eq:slopesplit, eq:twicetime | E9FAC15607F0 |
