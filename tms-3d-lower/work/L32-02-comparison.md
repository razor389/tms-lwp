# L32-02 · Time flux, fixed targets and the competing trace

26 December 2026 · Independent derivation for [L32](L32.md) · Review pending

## 1. Conclusions and conventions

The fixed-target test (L32.2) holds. It implies (L32.3) under
the small uniform trace hypotheses of the card, even for an
essentially bounded slope. At equality there is a stronger
comparison. **Only the launch trace for the constructed
solution needs the L31 weight.** The competitor may have just
a small essential $H^{5/3}$ bound on the comparison interval.
Thus for equal initial slopes on $[-1,1]$ one can take any
timelike competitor continuous in $H^{5/3}$ there. Sections
5–8 prove this extra assertion using a negative norm on
intervals of length $(1+j)^{-1}$ at spatial cutoff $2^j$.
This does not construct a solution from arbitrary unweighted
endpoint data.

Use [the fixed plane and notation](../notes/notation.md) of
[L31 §1](../tex/completion.tex). All constants may use the
plane bounds $|p|\le A_1$, $Q_p\ge q_1>0$ and fixed profiles.
Write $y=C_p X=(t,x)$, $P_v=p+C_p^Tv$, $a_v=Q(P_v)^{-1/2}$,
$H_v=C_p(m+P_v\otimes P_v)^{-1}C_p^T$,
$\mathcal P(v)=C_p a_v m^{-1}P_v$. This constant chart preserves
the graph time slices and their orientation. For the metric
$\mathbf g=H_w^{-1}$,
$$
 n=(-H_w^{00})^{-1/2},\qquad T=-nH_wdt,\qquad
 \partial_t=nT+n^2 H_w^{0i}\partial_i,\qquad
 dV_{\mathbf g}=(a_0/a_w)\,dt\,dx=n\,dt\,d\mu_g .
$$
Use $dx,dt$ and positive component lengths in estimates. Set
$r=1+\gamma$, $2/3\le\gamma\le3/4$, $\Delta=\gamma-2/3$.
Use the unitary spatial Fourier transform, $D_x=-\mathrm i\partial_x$,
$\mu_j=2^j$, $\mathsf S_j=\chi(D_x/\mu_j)$ for $j\ge0$,
$\mathsf S_{-1}=0$, $P_j=\mathsf S_j-\mathsf S_{j-1}$.
Here $\chi$ is real, even and smooth, one on the unit ball
and zero outside radius two. For a trace put
$$
 d_l^b(v)=\mu_l^b\|P_lv\|_2,\qquad
 Z(v)=\|(\sqrt{1+l}\,d_l^{5/3}(v))_l\|_{\ell^6}.
$$
Products are pointwise. Smoothing is in space alone.
No paraproduct equation, change of foliation or optical
regularity of the competing graph is assumed.

## 2. Flux and choice of representative

Let $J$ be closed, $0<|J|\le1$. Assume a real slope
$w\in L^\infty(J,H^r)$, $E=\operatorname*{ess\,sup}_J\|w\|_{H^r}$
small, with $dw=0$ and $\partial_\alpha\mathcal P^\alpha(w)=0$
in distributions on the interior. By spatial Fourier
Cauchy–Schwarz, the values of $w$ and its spatial truncations,
including segments between them, lie in a common small convex
ball with $Q(P_v)\ge3Q_p/4$, $-H_v^{00}\ge1/2$ and smooth bounded
coefficients. Use a slightly larger ball for coefficient
extensions. Differentiating the physical flux gives
$a_v(m^{-1}-a_v^2(m^{-1}P_v)^{\otimes2})$. Consequently
$$
 d_v\mathcal P=a_v H_v,\quad
 M(v)=(\mathcal P^0(v)-\mathcal P^0(0),v_{\rm sp}),\quad
 d_v M=\begin{pmatrix}
 a_v H_v^{00}&a_v H_v^{0l}\\0&I_3
 \end{pmatrix}.                                                   \tag{1}
$$
The time entry is negative. Coordinate divergence acquires no
variable volume factor. The inverse of every segment average
of this triangular matrix is uniformly bounded.

Spatial smoothing at almost every time, with convergence in
$H^1\cap L^\infty$, gives
$\partial_i\mathcal P^\alpha(w)=a_w H_w^{\alpha\beta}\partial_iw_\beta$.
Thus $M(w)\in L^\infty_t L^2_x$ and
$$
 \partial_t M(w)=(-\partial_i\mathcal P^i(w),\partial_x w_{\rm t})
                       \in L^\infty_t L^2_x .
$$
The time primitive of this right side differs from $M(w)$ by
one constant in $L^2_x$ almost everywhere, by testing scalar
components against a countable dense family. This yields a
Lipschitz representative. Between any two good times, (1)
gives $\|w(t)-w(s)\|_2\lesssim E|t-s|$. Extend from that dense
set to both faces by completeness. Bounded Fourier restrictions
and passage to the limit give $\|w(t)\|_{H^r}\le E$ everywhere,
and any essential bound on $Z$ passes by finite partial sums.
This representative is weakly continuous in $H^r$ by density
and strongly continuous in every $H^{r'}$, $0\le r'<r$, by
interpolation. In particular it is continuous into $H^1\cap
L^\infty$, using $3/2<r'<r$. It realizes the continuous
representative of $M(w)$ and all spatial curl rows.

The right side above is now continuous into $L^2$. Divide the
identity for increments of $M$ by the time step. The inverses
of the segment averages in (1) converge in $L^\infty_x$ to
$(d_w M)^{-1}$. This proves $w\in C^1(J,L^2)$, one-sided at
the faces, and gives
$$
 \partial_t w=\mathcal F(w)=\mathsf A^i(w)\partial_iw,\qquad
 \mathsf A^i(v)=
 \begin{pmatrix}
 -2H_v^{0i}/H_v^{00}&-H_v^{il}/H_v^{00}\\
 \delta_k^i&0
 \end{pmatrix}.                                                   \tag{2}
$$
Indeed the term $H_w^{0l}\partial_t w_l$ equals
$H_w^{0l}\partial_l w_{\rm t}$ by mixed curl, adding to the
spatial flux term. Conversely, even if (2) is given initially
in distributions, its bounded right side first gives the
Lipschitz representative of $w$ directly. The same interpolation
and integration give $C^1_tL^2_x$. Apply (1) to its difference
quotients, then the spatial chain rule. This recovers divergence
and mixed curl. Spatial curl is constant in time by the bottom
three rows and must vanish at one face for full compatibility.

For the stronger time assertions, put $s_l=\mathsf S_lw$.
The product rule on $\mathcal F(s_l)-\mathcal F(s_{l-1})$
puts $P_lw$ with its derivatives in $L^2$, the other factors
in $L^\infty$. Each spatial derivative of the latter costs at
most $C\mu_l$ per derivative by the kernels. As in
[L31, eq:lim-telescope and eq:lim-time](../tex/completion.tex),
the order $m=0,2$ norms cost $C\mu_l^{1+m}\|P_lw\|_2$.
Project, using $m=2$ above $l$ and $m=0$ below or at $l$.
This gives on a single slice
$$
 d_k^\gamma(\partial_t w)\lesssim
 \sum_{l<k}2^{-(2-\gamma)(k-l)}d_l^r(w)
 +\sum_{l\ge k}2^{-\gamma(l-k)}d_l^r(w).                          \tag{3}
$$
The series identifies (2) in $L^2$ by $H^1\cap L^\infty$
convergence. Thus $\partial_t w$ is bounded and weakly
continuous in $H^\gamma$, continuous in each lower order, and
$w$ is Lipschitz in $H^\gamma$ by integrating on bounded
Fourier regions and passing to the limit. If $w\in C_tH^r$
then its compact trace range gives uniform tails in (3),
hence $\partial_t w\in C_tH^\gamma$. The essential bound alone
has not supplied uniform top tails by this argument. After
identification with an L31 solution the full L31 regularity
holds on the interval of agreement.

## 3. The spatial cutoff error

For fixed $j$, $z_j=\mathsf S_j w\in C^1(J,H^\infty)$ by (2).
It has zero spacetime curl. Its defect has zero spatial rows
and is exactly
$$
 f_j(w)=\partial_t z_j-\mathcal F(z_j)
  =[\mathsf S_j,\mathsf A^i(w)]\partial_i w+
    (\mathsf A^i(w)-\mathsf A^i(z_j))\partial_i z_j .              \tag{4}
$$
The cutoff commutes with $\partial_t$. The truncated graph
need not solve the divergence equation. Differentiating the
inverse in (2) gives $|d\mathsf A^i|\lesssim |p|+E$ on the
range. The first term uses the integral of
$$
 K_j(y)\big(\mathsf A^i(w(x-y))-\mathsf A^i(w(x))\big)
                     \partial_i w(x-y)
$$
with $K_j(y)=\mu_j^3 K(\mu_j y)$ the convolution kernel.
Use the same increment for $w-z_j$ in the second term since
$\int K=1$. For increment block $k$ and derivative block $l$
put the lower in $L^\infty$ by Bernstein. The absolute
kernel moment on the increment gives $\min(1,2^{k-j})$.
Writing $\nu=2\gamma-1/2$ and $d_k=d_k^r(w(t))$,
the bound on each term after removing $C(|p|+E)$ is
$$
 \begin{aligned}
 &\sum_{k,l\ge0}\min(1,2^{k-j})
     \frac{\mu_{\min(k,l)}^{3/2}\mu_l}{\mu_k^r\mu_l^r}d_kd_l\\
 &=\sum_{k,l\ge0}\min(1,2^{k-j})\,2^{-\nu k}
     2^{-\gamma(l-k)_+-(3/2-\gamma)(k-l)_+}d_kd_l
 \lesssim \mu_j^{-\nu} E^2 .                                     \tag{5}
 \end{aligned}
$$
For $\nu\le1$ take the supremum of the first two factors
together, then use Young on the difference index and finite
Fourier overlap on the same slice. This includes $\nu=1$
without a log, the ball, both spatial signs and all high
returns to low output. Only now take $\sup_J$. The defect is
continuous in $L^2$ by (2). This proves (L32.1) uniformly
without block suprema of the competitor.

## 4. A fixed target

For $r>5/3$ put $D(v)=\|v\|_{H^r}/\sqrt\Delta$. At equality
put $D(v)=\|v\|_{H^{5/3}}+Z(v)$. The smooth slope map
$\mathcal U$ on this plane, on either unit half from any
launch, has for sufficiently small $D$ the bounds
$$
 D(\mathcal U(s)v)\le C_*D(v),\qquad
 \|\mathcal U(s)v-\mathcal U(s)v'\|_{\mathcal B}
      \le C_0\|v-v'\|_{\mathcal B}.                                \tag{6}
$$
Here $\mathcal B=L^2$ by L27 and L29 Lemma 1, with the
weighted bound by L29 eq:cmp-weight. Also
$\mathcal B=\dot H^{-1}$ for differences finite there by
L29 Lemma 2. The constants and reduced threshold are uniform
in the gap. For a fixed path $z\in C^1(J,H^\infty)$ assume
spatial curl zero at every slice and $D(z(s))$ below that
threshold divided by $\max(1,C_*)$. The time component can be
arbitrary. A spatial primitive modulo one constant exists by
integration along lines. In the negative norm case additionally
assume $f=\partial_s z-\mathcal F(z)\in C(J,\dot H^{-1})$.
The increments of $z$ then belong to this norm since
$$
 \mathcal F(v)=\partial_i(\mathsf A^i(0)v)
                   +(\mathsf A^i(v)-\mathsf A^i(0))\partial_i v .
$$
The second term is continuous into $L^1\cap L^2$ along an
$H^1\cap L^\infty$ continuous path. This embeds into
$\dot H^{-1}$ by integrating $|\xi|^{-2}$ on the unit ball.
The same decomposition holds for solution increments.

Fix $t_0,t\in J$. For $s$ between them let
$Y(s)=\mathcal U(t-s)z(s)$. For any signed step $d$ staying
on the segment, the two traces $z(s+d)$ and
$\mathcal U(d)z(s)$ are admissible in (6). Smooth uniqueness
from L27 Lemma 3 and translation give
$$
 Y(s)=\mathcal U(t-s-d)\mathcal U(d)z(s),\qquad
 \|Y(s+d)-Y(s)\|_{\mathcal B}
       \le C_0\|z(s+d)-\mathcal U(d)z(s)\|_{\mathcal B}.             \tag{7}
$$
Every duration is at most one, also for a backward step.
In the norm on the right the vector is
$d f(s)+o_z(|d|)$ uniformly in $s$. Indeed integrate the
evolution and path equations. The defect is uniformly
continuous. For the solution branches the initial $H^4$
norms are bounded for this fixed path and stay bounded by
L27. Equation (2) bounds their time derivatives in $H^2$.
Thus the branches approach their respective launches uniformly
in $H^2\subset H^1\cap L^\infty$ as $d\to0$. Both norms of
the difference of $\mathcal F$ follow by the displayed
decomposition. No derivative in the data has been used.

Partition from $t_0$ toward $t$ with step sign
$\operatorname{sgn}(t-t_0)$. Sum (7) and send the maximum
step to zero. Endpoints use just the available side. This
proves
$$
 \|z(t)-\mathcal U(t-t_0)z(t_0)\|_{\mathcal B}
       \le C_0\int_{[t_0,t]_*}\|f(s)\|_{\mathcal B}\,ds,             \tag{8}
$$
including $t=t_0$. The integration uses positive length.
There is one comparison constant for the entire segment.
The same proof works for a different trace norm and shorter
launch length if (6), smooth uniqueness and the $H^4$ bound
hold on that length.

Suppose $\operatorname*{ess\,sup}_J D(w)$ is small, allowing
the fixed factor $\max(1,\|\chi\|_\infty)$ on truncation and
one restart. Section 2 transfers the bound to all slices.
Apply (8) in $L^2$ to $z_j$ with the mesh limit at fixed $j$.
The error is bounded by $C|t-t_0|(|p|+E)E^2\mu_j^{-\nu}$.
Then let $j\to\infty$. At the initial face convergence holds
also in $Z$ when used, by dominated convergence on the sixth
powers. L31 or its $L^2$ comparison and density give
$$
                   w(t)=\mathcal U(t-t_0)w(t_0).                  \tag{9}
$$
This direct proof at equality requires the uniform weighted
bound on the launches. Strong continuity in the weight was
unnecessary. Sections 5–8 remove the uniform weighted bound
on the competing path.

## 5. The negative norm of the same defect

For every $r$ in the card, with $\nu=2r-5/2$ as above,
$$
 \|f_j(w)\|_{C(J,\dot H^{-1})}
    \lesssim (|p|+E)E^2\,\mu_j^{-(2r-3/2)} .                      \tag{10}
$$
Continuity follows from the decomposition before (7) and
commutation of the constant linear part with $\mathsf S_j$.
At $|\xi|\ge\lambda/4$, $\lambda=\mu_j$, use $4/\lambda$
times (5). Bounding the remaining output by the same factor
would be false for a general $L^2$ field.

Write $z=\mathsf S_j w$, $b_*=w-z$ and briefly use $A=\mathsf A^i$
for one spatial index. Since $\mathsf S_j$ is exactly one on
the remaining output, there we have the Fourier transform of
$$
 A(w)\partial_i b_*+B[b_*]\,\partial_i z,\qquad
 B=\int_0^1 dA_{z+\tau b_*}\,d\tau .                               \tag{11}
$$
In particular $\widehat b_*$ vanishes for $|\xi|<\lambda$.
Split other factors by the smooth low cutoff
$\chi(16D_x/\lambda)$ and its complement, denoted by a subscript
$\mathrm{hi}$ for the latter. No low factor alone with
$\partial_i b_*$ in the first term can contribute. In the
second term at least one of $B,\partial_i z$ must be high.
Indeed the sum of the two low support radii is at most
$\lambda/4$. This support assertion also applies to the
constant parts of coefficients.

The following bounds are on one slice, with the same constants
for $\lambda=1$. Write $D_*=|p|+E$.
$$
 \begin{aligned}
 \|b_*\|_2+\lambda^{-1}\|\partial_x b_*\|_2
      &\lesssim E\lambda^{-r},\\
 \|\partial_x z\|_3&\lesssim E,\qquad
 \|(\partial_x z)_{\rm hi}\|_3\lesssim E\lambda^{3/2-r},\\
 \|A(w)_{\rm hi}\|_3&\lesssim D_* E\lambda^{1/2-r},\\
 \|B\|_\infty&\lesssim D_*,\qquad
 \|B_{\rm hi}\|_\infty\lesssim E\lambda^{3/2-r}.
 \end{aligned}                                                     \tag{12}
$$
The first two lines follow by Plancherel and summing Bernstein
on input annuli, including $P_0$. For the last two, take
$G=A$ or $dA$ and $v=w$ or $z+\tau b_*$ respectively. Telescope
$G(v)-G(0)$ on $\mathsf S_l v$. The increment is
$\int_0^1 dG_{\mathsf S_{l-1}v+\rho P_lv}[P_lv]\,d\rho$.
Its spatial derivative norms of orders $m=0,2$ in $L^2$
are bounded by
$C M_G\mu_l^m\|P_l v\|_2$ with $M_A=D_*$ and $M_{dA}=1$.
For $A$, any derivative landing on $dA$ brings a derivative
of a truncated slope whose $L^\infty$ cost includes $E$.
On output $k$, multiply by $\mu_k^r$ and use the two orders
to obtain the summable kernel
$2^{-r(l-k)_+-(2-r)(k-l)_+}$ on $M_G d_l^r(v)$.
It follows that $\|G(v)-G(0)\|_{H^r}\lesssim M_G E$.
Bernstein above the cutoff now gives (12), including the
bounded range of small $j$. The constants survive averaging.

Estimate each surviving product in $L^{6/5}$ before taking
the low Fourier restriction. Its $\dot H^{-1}$ norm is
controlled by this norm via the spatial $L^6$ inequality
and duality, and the restriction contracts $\dot H^{-1}$.
The three costs for (11), using $1/3+1/2=5/6$, are
$$
 \begin{aligned}
 &D_*E\lambda^{1/2-r}\, E\lambda^{1-r},\\
 &D_*E\lambda^{-r}\,E\lambda^{3/2-r},\\
 &E\lambda^{3/2-r}\,E\lambda^{-r}\,E .
 \end{aligned}
$$
Since $E\le D_*$, all meet (10). This includes the singular
weight at the origin and opposite-sign pairs. At $r=5/3$
the exponent in (10) is $11/6$.

## 6. A smooth comparison interval depending on the cutoff

Now fix $r=5/3$ and absolute numbers
$$
 \frac{16}{9}<\theta<\frac{11}{6},\qquad
 \frac23<\alpha_0<\alpha_1<\frac{3\theta}{8},\qquad
 \delta>0,\qquad \frac23(1+\delta)<\alpha_0 .
$$
For example one can use $\theta=65/36$, $\alpha_0=0.670$,
$\alpha_1=0.675$ and $\delta=0.002$. For each integer $j\ge1$
define
$$
 \begin{aligned}
 h_j&=(1+j)^{-1},\\
 W_{jl}&=\max\{1,\ \sqrt{1+l}\,2^{-(l-\alpha_0j)_+/32},\,
                              2^{(l-j)_+/32}\},\\
 R_j(v)&=\|v\|_{H^{5/3}}+\sup_{l\ge0} W_{jl} d_l^{5/3}(v).
 \end{aligned}                                                     \tag{13}
$$
This is a convex trace norm finite on smooth Sobolev slopes.
We claim that (6) holds with $R_j$ on $|s|\le h_j$ for
smooth compatible traces with $R_j$ below one fixed constant.
All constants are independent of $j$. We first prove the
smooth existence and bounds needed for the claim. The
negative comparison requires a separate argument in §7.

Let $v$ be the launch slope and $q$ a smooth exact solution
from that face. On an existing interval $K$ in either direction
of length $0<h\le h_j$ assume temporarily $E_q=\sup_K
\|q\|_{H^{5/3}}\le\varepsilon$ and $\mathcal I(K)\le1$.
Use [L25, eq:cnt-sizes and eq:cnt-prop](../tex/counting.tex)
at $\sigma=1/2$, $\gamma=2/3$,
$$
 \begin{aligned}
 b_l&=\mu_l\sup_K\|P_lq\|_2+
                 \sum_{a=0}^3\sup_K\|P_l\partial_a q\|_2,\qquad
 c_l=\mu_l^{2/3}\sum_m\min(1,\mu_m/\mu_l)b_m,\\
 X_l&=\mu_l\|P_l q\|_{L^2_K L^\infty_x}^2,\qquad
 \mathcal I(K)=\sum_l X_l,\\
 E_q+\|c\|_{\ell^2}&\lesssim\|v\|_{H^{5/3}},\qquad
 c_l^2\lesssim\sum_m2^{-|l-m|/4}d_m^{5/3}(v)^2 .
 \end{aligned}                                                     \tag{14}
$$
Only the propagation step under the temporary hypotheses is
used. It has no $Z$ assumption. As
$W_{jl}/W_{jm}\le\sqrt{1+|l-m|}2^{|l-m|/32}$,
$$
 \sup_l W_{jl}c_l\lesssim R_j(v),\qquad
 \sup_K R_j(q(t))\lesssim R_j(v).                                  \tag{15}
$$
Here $c_l$ dominates the actual weighted Sobolev block
$\sup_K d_l^{5/3}(q)$ by retaining $m=l$. The derivative
blocks in (14) include the time row.

For each $l\ge1$ use the fixed cut $k=\lfloor2l/3\rfloor$,
$M=\mu_k$, $\lambda=\mu_l$. Put
$$
 A_k=\int_K M^{-1}
  \left(\sum_m\min(M,\mu_m)\|P_m q\|_\infty\right)^2dt
 \lesssim\sum_m2^{-|k-m|/2}X_m .
$$
This is Cauchy–Schwarz on the kernel
$2^{-|k-m|/2}$ after taking out $\sqrt{\mu_m}$.
The count in L25 eq:cnt-fixed on this graph is
$N_{l,k}\lesssim1+\lambda^{1/3}(h+A_k)$, since the total
mass is at most one. Divide the last row of eq:cnt-fields
by $\lambda$ in eq:cnt-times, valid for **any** such count.
Both signs and the angular summation have already been taken
in this estimate. Add only the squared observations of the
actual slope across pieces. Then
$$
 X_l\lesssim \lambda^{-1/3}c_l^2N_{l,k}
                 \log(1+\lambda h/N_{l,k})
 \lesssim c_l^2(1+l)(2^{-l/3}+h+A_k),\qquad
 X_0\lesssim h c_0^2 .                                             \tag{16}
$$
This keeps the logarithmic loss.

Set $Y=\sup_{0\le m\le\alpha_0j}(1+m)X_m$. For
$l\le(1+\delta)j$, the cut satisfies
$k\le\alpha_0j-c'j$ with fixed $c'>0$. Hence
$$
 A_k\lesssim \frac{Y}{1+l}+2^{-c'j/2}.
$$
Indeed on the lower range use
$(1+k)/(1+m)\le1+|k-m|$ and $1+k\simeq1+l$. The rest
costs the exponential times the total mass. Inserting this
into (16) gives
$$
 X_l\lesssim c_l^2(1+Y)\quad(l\le(1+\delta)j),\qquad
 Y\lesssim R_j(v)^2(1+Y).                                         \tag{17}
$$
The first bound used $(1+l)h\lesssim1$ there. The second
uses $W_{jl}\ge\sqrt{1+l}$ for $l\le\alpha_0 j$.
Absorb $Y$ for small $R_j(v)$ and sum the first bound by (14).
For $l>(1+\delta)j$ use $A_k\lesssim1$ and (15). The remaining
sum is bounded by
$$
 C R_j(v)^2\sum_{l>(1+\delta)j}(1+l)2^{-(l-j)/16}
 \lesssim_\delta R_j(v)^2 .
$$
Thus $\mathcal I(K)\le C R_j(v)^2$. Small data improve the two
temporary bounds to $1/2$ and $\varepsilon/2$ respectively
for the mass and $E_q$. Both are continuous with the moving
face for smooth solutions. At the initial singleton the
mass is zero. No first exit is possible.

Start by [L27 Lemma 3](../tex/construction.tex). The margin
$Q\ge3Q_p/4$ follows from small $E_q$. The integer bounds
of [L26 eq:hi-goal](../tex/higher.tex) apply on each such
$K$, giving $\sup_K\|q\|_{H^m}\lesssim_m\|v\|_{H^m}$.
In particular the $H^3$ bound and the small uniform slope
give, from every existing slice, a positive restart length
depending on the initial $H^3$ norm. Restart within half this
length of any putative end at distance at most $h_j$ and use
smooth uniqueness on the overlap, as in L27 Lemma 4. This
gives both closed halves and (15), uniformly for all $j$.
The high norms enter the restart length at the construction
stage alone. The resulting interval $[-h_j,h_j]$ and low
estimates are independent of those norms.

## 7. Two comparisons for the shorter flow

Write $\mathcal U_j$ for the exact smooth slope evolution on
$[-h_j,h_j]$ from §6. Only the trace class and length have
changed. The old theorem of [L29](../tex/comparison.tex)
does not directly apply to this class. Here is the argument
for (6), checking the hypotheses in its proof.

For two compatible smooth launches $v^0,v^1$ with small $R_j$,
all linear interpolants have the same bound. The corresponding
graphs satisfy (14)–(15), the margin, the integer estimates
and $\mathcal I\le1$ on each half. On these smooth graphs
[L13 eq:frame-main](../tex/frame.tex) gives the full
$\|\mathbf D e\|_\infty\lesssim B^2$ for all columns,
including time. The graph symbols are
$\Theta=a_q\partial q$ and
$\mathbf\Gamma^\sigma_{\alpha\beta}
=(H_q(\ell+q))^\sigma\partial_\alpha q_\beta$, $\ell=C_p^{-T}p$.
The stress multiplier uses only the symmetric part of
$\mathbf D e_0$ by contraction with symmetric stress.
That contraction alone would miss the curl entries
$\Theta_{\nu\beta}\mathbf D_\mu e_a^\beta-
 \Theta_{\mu\beta}\mathbf D_\nu e_a^\beta$ in the underlying
estimates. No such frame bound is applied to $w$.

Let $q,\widetilde q$ correspond to consecutive interpolation
parameters separated by $\rho>0$, with difference
$h_*=\widetilde q-q=dV$ (height increment). Put
$A_q=a_q H_q$ and $L_q V=\partial_\alpha(A_q^{\alpha\beta}
\partial_\beta V)$. By subtraction
$$
 L_q V=-\partial_\alpha
  (\mathcal P^\alpha(q+h_*)-\mathcal P^\alpha(q)
                    -A_q^{\alpha\beta}h_{*,\beta}).
$$
For the fixed endpoints the $H^5$ bounds of §6 are uniform
along the interpolation. L29 eq:cmp-solved through
eq:cmp-pre use only these bounds and positivity of
$\operatorname{diag}(-H_q^{00},(H_q^{il}))$ on the small ball.
In detail, commute at most two spatial derivatives in (2)
for the difference. Its zero order matrix is an averaged
$d\mathsf A^i$ contracted with $\partial_i\widetilde q$.
This and its first two spatial derivatives are bounded by
the $H^5$ bounds, as are the spatial coefficient derivatives
and the time derivative of the symmetrizer by (2).
Symmetric integration by parts and Grönwall give
$\sup(\|h_*\|_{H^2}+\|\partial_t h_*\|_2)\le C_{\rm pair}\rho$.
Differentiating the Taylor remainder in all coordinates
costs $C(|h_*||\partial h_*|+
|h_*|^2(|\partial q|+|\partial h_*|))$. Thus on each half
$$
 \|L_q V\|_{L^1 L^2}+\|L_q V\|_{L^1 L^{6/5}}
                   \le C_{\rm pair}\rho^2 .                       \tag{18}
$$
Use $L^\infty_x,L^3_x$ on an undifferentiated factor and
$L^2_x$ on the derivative. Choose one height constant so
$V$ has the $L^6_x$ representative. This persists by
$\partial_t V\in C_t H^1_x$.

The vertical equation has the density $a_qH_q$ above.
[L28 eq:jac-vertical and eq:jac-increment](../tex/jacobi.tex)
give
$$
 (\square_{\mathbf g}
     +H_q^{\alpha\mu}H_q^{\beta\nu}
          \Theta_{\alpha\beta}\Theta_{\mu\nu})(a_q V)=L_q V,
 \qquad
 \sup\|dV\|_2\le C\rho\|v^1-v^0\|_2+C_{\rm pair}\rho^2 .
$$
The sign is Lorentzian and $\varrho=a_0/a_q$ has already
entered the wave identity. L28 assumes small $E_q$ and mass
at most one, with no separate $Z$ hypothesis. Sum over
$1/\rho$ increments and let $\rho\downarrow0$ reciprocally
at fixed endpoints. This proves (6) in $L^2$ for $\mathcal U_j$.

For the dual assertion assume $v^1-v^0\in\dot H^{-1}$.
At a fixed increment define the canonical momentum
$\pi_q(V)=-A_q^{0\beta}\partial_\beta V$. By (14) and Bernstein,
$\|\partial_x q\|_3\lesssim E_q$. The entries of $A_q$ and
$1/A_q^{00}$ have bounded $L^\infty$ and spatial gradient
in $L^3$, hence act on $\dot H^1$ by the product rule and
the $L^6$ inequality, and on $\dot H^{-1}$ by duality. The
primitive $V$ initially belongs to $L^2$ by inverse gradient
and stays there by time integration. As in L29 eq:cmp-momentum,
$$
 \|dV\|_{\dot H^{-1}}\simeq
             \|V\|_2+\|\pi_q(V)\|_{\dot H^{-1}} .
$$
At any terminal $s_0$ on the chosen half, (15) gives room for
one more launch by a fixed reduction of the initial threshold.
For arbitrary real compact smooth tests $f_*,g_*$ add to the
height and velocity there $\eta$ times
$$
 \left(f_*, -\frac{g_*+A_q^{0i}\partial_i f_*}{A_q^{00}}\right).
$$
These test slopes belong to $H^\infty$ and have finite $R_j$.
Choose $\eta$ small depending on the tests, graph and $j$.
Evolve back to zero, using the same length $h_j$. For the
height difference divided by $\eta$, denoted $W$, smooth
uniqueness gives terminal $W=f_*$, $\pi_q(W)=g_*$. By the
just proved energy comparison and (18) on a fixed test segment,
$$
 \sup\|dW\|_2\le C(\|\partial_x f_*\|_2+\|g_*\|_2)=C N_*,
 \qquad \|L_q W\|_{L^1L^{6/5}}=O_{q,j,f_*,g_*}(\eta).
$$
Symmetry of $A_q$ gives the oriented identity
$$
 \left[\int(V\pi_q(W)-W\pi_q(V))\,dx\right]_0^{s_0}
      =\int_0^{s_0}\int(W L_q V-V L_q W)\,dx\,dt .
$$
Both heights are in $C_t H^1_x$, so spatial exhaustion is
valid. The initial term is bounded by
$C N_*\|dV(0)\|_{\dot H^{-1}}$. The first bulk term costs
$C_{\rm pair}\rho^2 N_*$, the second vanishes as
$\eta\to0$ with the tests and increment fixed. Taking the
two terminal test suprema separately and converting momentum
back yields
$$
 \|dV(s_0)\|_{\dot H^{-1}}
   \le C\rho\|v^1-v^0\|_{\dot H^{-1}}+C_{\rm pair}\rho^2 .
$$
Sum the increments before passing to the mesh limit as above.
This proves the claim (6) in both directions with constants
independent of $j$. Finally reduce the allowed $R_j$ radius
once for (7) using (15). Denote this positive path radius by
$c_{\rm path}$. The test restarts and the path restart cost
fixed reductions, independent of the number of steps.

## 8. Removal of the competing weight

Consider two distributional slopes $q,w$ as in §2 at $r=5/3$
on $J$ with $q(t_*)=w(t_*)$ at one time. It suffices to assume
$$
 \sup_J\big(\|w\|_{H^{5/3}}+\|q\|_{H^{5/3}}\big)
 +\sup_{t\in J,l\ge0}\sqrt{1+l}\,d_l^{5/3}(q(t))
       \le\varepsilon_*                                            \tag{19}
$$
for one fixed small constant. Essential bounds transfer by §2.
Only $q$ has a weighted block hypothesis. In particular L31
supplies it for the constructed solution if the data satisfy
the L31 condition at a sufficiently reduced threshold.

Let $y_j=\mathsf S_j q$, $z_j=\mathsf S_j w$ and
$D_j(t)=\|z_j(t)-y_j(t)\|_{\dot H^{-1}}$. This quantity is
finite and continuous. Indeed (2) and the decomposition
before (7) give continuous derivatives into $\dot H^{-1}$
and the difference vanishes at $t_*$. Neither slope separately
needs a finite negative norm. The supports of both truncations
give $P_l y_j=P_l z_j=0$ for $l>j+2$, so the last weight in
(13) is harmless. By (19), $R_j(y_j)\lesssim\varepsilon_*$.
Temporarily suppose on a segment starting at $t_*$ that
$$
                         D_j(t)\le2^{-\theta j}.                  \tag{20}
$$
Then for $l\le\alpha_1j$, including the ball,
$$
 \sqrt{1+l}\,d_l^{5/3}(z_j-y_j)
 \lesssim\sqrt{1+j}\,2^{(8/3)l}D_j(t)
 \lesssim \sqrt{1+j}\,2^{-(\theta-8\alpha_1/3)j} .
$$
Here the projection costs $C\mu_l$ from $\dot H^{-1}$ to
$L^2$. For $l>\alpha_1j$ the middle weight in (13) is
bounded uniformly on the support by
$C\sqrt{1+j}\,2^{-(\alpha_1-\alpha_0)j/32}$. Thus
$R_j(z_j)\le C\varepsilon_*+o(1)$ uniformly under (20).
Choose $\varepsilon_*$ small and then $j$ sufficiently large.
Both paths satisfy the $c_{\rm path}$ condition throughout
this segment. Their defects satisfy (10).

For any two consecutive times $a,b$ toward the target with
$|a-b|\le h_j$ apply (8) to both paths on that segment in
$\dot H^{-1}$ and compare their exact launches by (6) for
$\mathcal U_j$. The two errors and the initial difference give
$$
 D_j(b)\le C_1D_j(a)+C_1|a-b|\,2^{-11j/6},
                         \qquad C_1\ge2 .                         \tag{21}
$$
In particular, the path mesh limits defining (8) are taken
at fixed $j$ on each short interval. The constants in (21)
are independent of the subinterval and $j$. Choose $\tau>0$
so $\tau\le1$ and $\tau\log_2 C_1<11/6-\theta$. On any such
bootstrap segment of length at most $\tau$, use at most
$1+(1+j)\tau$ pieces. By iteration from $D_j(t_*)=0$,
$$
 D_j(t)\le \tau C_1^{1+(1+j)\tau}\,2^{-11j/6}
                         <\tfrac12\,2^{-\theta j}
$$
for all sufficiently large $j$. There is a product of constants
across these short intervals. It fits the strict exponent gap.
Within each interval (8) incurred only one constant. Continuity
rules out a first exit from (20) in either direction through
both closed ends of $J\cap[t_*-\tau,t_*+\tau]$.

Let $j\to\infty$. On every fixed spatial block the difference
converges to zero in $L^2$ by (20) and the projection bound.
This gives $q=w$ on the indicated interval. Restart the
argument from actual equality a finite number of times to
cover $J$. This proves (19) suffices
for agreement. In particular (9) holds at equality for small
$\sup_J\|w\|_{H^{5/3}}$ if just the chosen launch
$w(t_0)$ also has sufficiently small $Z$. It then follows
at all other admissible launches by (9) and the L31 bounds,
reducing the initial constant uniformly if needed.

## 9. Continuation, tests and boundary

Let $q$ be an L31 solution on $[-1,1]$ with a sufficiently
small fixed reduction of its initial threshold. For every
positive gap the lower order estimate of L31 gives
$$
 \sup_{t,l}\sqrt{1+l}\,d_l^{5/3}(q(t))
 \lesssim \Delta^{-1/2}\sup_t\|q(t)\|_{H^r}
 \lesssim \Delta^{-1/2}\|q(0)\|_{H^r}.
$$
This is small uniformly, since the initial size is at most
$c\sqrt\Delta$. At equality use $Z_I(q)\lesssim Z(q(0))$.
Thus in **both** regimes the $q$ part of (19) holds.
Suppose a timelike compatible distributional competitor has
the same slope at one time, for example at zero. For
$w\in C([-1,1],H^{5/3})$, the set of agreement is closed and
nonempty, and at each of its points the $w$ part of (19)
holds on a relative neighborhood by continuity, even if the
norm is large away from agreement. Section 8 makes this set
open. Thus it is the whole interval. The proof uses just
continuous $L^2$ traces for closedness and a sufficiently
small essential $H^{5/3}$ bound near each agreement point.
No weight, mass, mixed norm or separate block suprema of $w$
are needed there. This is a sufficient comparison class. No
necessity for its regularity threshold is asserted.

For example an arbitrary essentially bounded $H^{r'}$
competitor with $r'>5/3$ and uniform positive timelike margin
has the required continuity. For this observation alone allow
large slopes. The physical spatial slope
$P_{\rm sp}=p'+D_p w_{\rm sp}$ is determined by the last
three entries of $M$, and
$$
 \pi=-\mathcal P^0(w)/n_p=P_{\rm t}/\sqrt{Q(P)},\qquad
 P_{\rm t}=\pi\,\frac{\sqrt{1+|P_{\rm sp}|^2}}{\sqrt{1+\pi^2}},
 \qquad w=C_p^{-T}(P-p).
$$
Here $P=P_w$ and $P_{\rm t}$ is physical. The bounded slope
range and margin allow smooth extensions of the flux near
that range, by cutting off away from $Q=0$. The spatial
chain rule still bounds $\partial_t M$ in $L^\infty L^2$.
The displayed inverse is Lipschitz on bounded boxes in
$(\pi,P_{\rm sp})$. Compare to the affine constant to obtain
the $L^2$ bound, and compare two times for Lipschitz continuity.
Interpolation gives $C H^{5/3}$. At $r'=5/3$ this argument
gives only lower strong orders before a comparison. For a
competitor small in $L^\infty H^{5/3}$ throughout, §2
supplies the $L^2$ traces and §8 suffices directly.

If $w=dF$ then
$F(t)=F(t_*)+\int_{t_*}^{t} w_{\rm t}(s)\,ds$. This also
recovers a primitive from a compatible slope, since the
mixed curl identifies its spatial gradient with $w_{\rm sp}$.
Slope agreement fixes the height up to one spacetime constant.
Fix a common initial height including that constant for
literal equality of the original heights
$\phi=c_0+p\cdot X+F(C_pX)$.

**Why simpler cutoff tests fall short.** Shifting the trial
exponent alone costs a logarithm. For every $\Delta>0$ in
the allowed range,
$$
 Z(v)\lesssim \Delta^{-1/2}\|v\|_{H^{5/3+\Delta}}.
$$
Indeed $\sup_l\sqrt{1+l}\,2^{-\Delta l}
\lesssim\Delta^{-1/2}$ and $\ell^2\subset\ell^6$.
Thus the strict full-interval threshold at any shifted exponent
still implies a uniform weighted bound. Weakening the mode
of convergence of admissible approximations preserves this
restriction. Even convergence in tempered distributions
gives lower semicontinuity of finite collections of block
$L^2$ norms by testing Schwartz functions, and then of $Z$.
For an explicit test take a real Schwartz profile $\psi$ with
Fourier support near two opposite unit vectors and
$P_l(\psi(\mu_l\cdot))$ nonzero for $l\ge1$. At $l=j-2$
set the trace to
$$
 v_j=(a_l\,\mu_l^{-1/6}\psi(\mu_l x),0,0,0),\qquad
 a_l=\epsilon(1+l)^{-1/4}.
$$
The prescribed velocity and zero perturbation height are
compatible and small in the timelike ball. Then $\mathsf S_jv_j=v_j$,
$\|v_j\|_{H^{5/3}}\simeq a_l\to0$ but
$Z(v_j)\simeq\sqrt{1+l}\,a_l\to\infty$ and
$$
 \inf_{0<\Delta\le1/12}
 \frac{\|v_j\|_{H^{5/3+\Delta}}}{\sqrt\Delta}
 \simeq a_l\sqrt{1+l}
$$
by minimizing $2^{l\Delta}/\sqrt\Delta$ for large $l$.
These are trace tests. They give no nonuniqueness of solutions.
The direct residual comparison in $L^2$ alone would give at
best the low range $l<j/2$ by $2^{5l/3}2^{-5j/6}$,
short of $2j/3$. The change of comparison norm works here
because (10) controls frequencies up to a fraction strictly
below $(11/6)/(8/3)=11/16$ of $j$, and $11/16>2/3$.
The shorter launches (13) allow the rest of the competitor's
weighted norm to be large.

**First unsupported estimate for unweighted construction.**
For arbitrary small smooth compatible $v$ in $H^{5/3}$, the
passage to a uniform time from the given-graph estimates still
lacks, for instance,
$$
 \sum_l \mu_l\|P_l q\|_{L^2_K L^\infty_x}^2
      \stackrel{?}{\lesssim} H_{2/3}(K)^2,\qquad
 H_{2/3}(K)=\|(\mu_l^{2/3}b_l)_l\|_{\ell^2},
 \quad E_q\le\varepsilon,\quad \mathcal I(K)\le1,
 \quad |K|\le1 .                                                   \tag{22}
$$
In (17) both the weighted low range and the length restriction
were used. They are unavailable in (22). The competitor
argument requires an already given reference $q$ in (19).
Comparing arbitrary rough solutions on physical cones, changing
planes and covering are also outside this calculation.

## Local versions

All mathematical inputs above are elementary or reviewed
manuscript modules. The last four work notes served as leads.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L32.md) | (L32.1)–(L32.3) | 053DA8156A17 |
| [Conventions](../notes/notation.md) | Fixed plane, frames and spatial blocks | F19C3033D2F3 |
| [L13](../tex/frame.tex) | eq:frame-chart, eq:frame-symbols, eq:frame-main | B24472725A08 |
| [L25](../tex/counting.tex) | eq:cnt-sizes, eq:cnt-fixed, eq:cnt-convolution, eq:cnt-times, eq:cnt-envelope, eq:cnt-prop under temporary bounds | 4B6C648D4DDB |
| [L26](../tex/higher.tex) | §1 eq:hi-goal and Lemma 3 | A0BFF4CCCF0C |
| [L27](../tex/construction.tex) | eq:sm-solved, eq:sm-size, Lemma 3, restart in Lemma 4 | CF0679C22C1B |
| [L28](../tex/jacobi.tex) | §§1–4, eq:jac-prop, eq:jac-vertical, eq:jac-increment and the slice inequality in Lemma 1 | 6EC8BB96984C |
| [L29](../tex/comparison.tex) | §§1–3, Lemmas 1–2, eq:cmp-pre through eq:cmp-dualstep | 55FF8359763C |
| [L31](../tex/completion.tex) | §§1–4, eq:lim-chart, eq:lim-regularity, eq:lim-time, eq:lim-comparison, eq:lim-neg | 7E3A111AEA50 |
| [L10 flow](L10-01-flow.md) | (F5)–(F7), (F11)–(F12) | 03AA9362976A |
| [L10 review](L10-03-audit.md) | Time flux, weighted traces | 19CF8F691D66 |
| [L10 result](L10-04-result.md) | (5), fixed target | C771BAF60631 |
| [L31 review](L31-03-audit.md) | (A9)–(A10) | 514855179EC9 |
