# L32-03 · Independent review of the time flux and rough comparison

26 December 2026 · [Card](L32.md) · [Manuscript](../tex/uniqueness.tex)
· [Commutator](L32-01-commutator.md) · [Comparison](L32-02-comparison.md)

I started from the card and the reviewed graph estimates. Before
reading the drafts I derived a separate frequency decomposition
for both norms, checked the count with a barrier at low indices
and computed the fraction of frequencies recovered by each norm.
I found no obstruction to the comparison with an unweighted
competitor under the stated reference bound.

| Statement | Verdict under the inputs below |
|---|---|
| Lemma 1, Comparison §§2 and 9 | Supported, including large bounded slopes with a uniform positive margin and one-sided derivatives. |
| (L32.1), Lemma 2, Commutator §§1–2, Comparison §§3 and 5 | Supported, including the homogeneous output ball. A separate estimate for each summand in both norms is (A3). |
| Manuscript §4, Commutator §§3–4 | Supported with the separate lower-order bound from L31. The weighted compactness qualification is essential. |
| Lemma 3, Comparison §§6–7 | Supported for smooth Sobolev traces. The weight in the trace norm is used after propagation. The dual estimate survives the change of trace class. |
| (L32.2), Lemma 4, Comparison §4 | Supported. Both the uniform mesh proof and the pointwise right derivative proof work. |
| (L32.3), Lemma 5, Comparison §§8–9 | Supported. Small $L^\infty_t H^{5/3}$ suffices locally for a competitor against the specified reference. A continuous competitor may be large away from agreement. |

## 1. The signed variable and the time topology

Use the original slices $y=C_pX=(n_p\tau,D_p(z+\beta_p\tau))=(t,x)$
of L27, $|p|\le A_1$, $Q_p\ge q_1>0$. With
$m=\operatorname{diag}(-1,1,1,1)$ put $P_w=p+C_p^Tw$,
$Q(P)=1+m^{-1}(P,P)$, $a_w=Q(P_w)^{-1/2}$,
$\mathbf g_w=C_p^{-T}(m+P_w\otimes P_w)C_p^{-1}$,
$H_w=\mathbf g_w^{-1}$ and $\mathcal P(w)=C_p a_w m^{-1}P_w$.
Thus $n=(-H_w^{00})^{-1/2}$, $T=-nH_wdt$,
$\partial_t=nT+n^2H_w^{0i}\partial_i$ and
$dV_{\mathbf g_w}=n\,dt\,d\mu_g=(a_0/a_w)\,dt\,dx$.
Use $dx,dt$ and positive component lengths. The coordinate
divergence has no additional lapse factor.

Let $J$ be a nondegenerate compact interval,
$2/3\le\gamma\le3/4$, $r=1+\gamma$, $\Delta=\gamma-2/3$.
Start with $E=\operatorname{ess\,sup}_J\|w\|_{H^r}<\infty$,
$Q(P_w)\ge q_*>0$ a.e., $dw=0$ and
$\partial_\alpha\mathcal P^\alpha(w)=0$ in distributions.
The subtracted flux is in $L^\infty_J H^1_x$. Indeed
$\langle\xi\rangle^{-5/3}\in L^2$ bounds the range and one
can extend the coefficients smoothly from a neighborhood of
the range and zero, with bounds depending on $E,q_*$ and
the plane bounds. Approximation in $H^1\cap L^\infty$
justifies the spatial chain rule with $d\mathcal P_w=a_w H_w$.
Writing $P'=p'+D_p^Tw_{\rm sp}$ gives
$$
 \begin{aligned}
 G&=(\mathcal P^0(w)-\mathcal P^0(0),w_{\rm sp}),&
 \partial_tG&=(-\partial_i\mathcal P^i(w),\partial_xw_{\rm t}),\\
 \pi&=-\mathcal P^0(w)/n_p,&
 P_{w,0}&=\pi\sqrt{1+|P'|^2}/\sqrt{1+\pi^2},\\
 a_w H_w^{00}&=-n_p^2(1+|P'|^2)Q(P_w)^{-3/2},&
 w_{\rm t}&=(P_{w,0}-p_0-\beta_p\cdot D_p^Tw_{\rm sp})/n_p .
 \end{aligned}                                                     \tag{A1}
$$
Restore the affine constant before calculating $\pi$.
Integrate $\partial_tG$ in $L^2$. The distributional integration
constant is a single $L^2$ vector, as one sees by testing against
a countable dense family. The explicit inverse is Lipschitz on
the entire bounded box of $(\pi,P')$. This avoids assuming a
timelike segment between two remote times. Comparing good times
and taking the $L^2$ closure gives the unique continuous slope
on both closed faces. Fourier restriction and exhaustion retain
$E$, and finite sums retain any essential $Z$ or weighted block
bound. Approximation of tests gives weak $H^r$ continuity and
interpolation gives strong continuity below $r$. In particular
the margin and spatial curl persist at every time.

Nearby times are uniformly close in space. On their segment
$Q\ge q_*/2$ and the triangular mean of $dG$ has invertible
time entry by (A1), uniformly for fixed $E,q_*$. Its inverse
converges uniformly to the inverse at the base time. Applying
it to difference quotients gives $C^1_J L^2_x$ including
one-sided derivatives. Mixed curl supplies the second copy
of $H_w^{0i}\partial_iw_{\rm t}$ in the equation
$$
 \partial_t w=\mathcal F(w)=\mathsf A^i(w)\partial_i w,\qquad
 \mathsf A^i(w)=
 \begin{pmatrix}
 -2H_w^{0i}/H_w^{00}&-H_w^{il}/H_w^{00}\\
 \delta_k^i&0
 \end{pmatrix}.
$$
Conversely this system gives an $L^\infty_J L^2_x$ time
derivative even when initially given in distributions. Repeat
the continuity argument directly for $w$, then apply the time
chain rule to (A1). Spatial curl is constant in time, so zero
at one trace suffices.

Use the real even spatial cutoffs of the card including
$P_0=\mathsf S_0$. Write $\mu_l=2^l$,
$d_l^b(v)=\mu_l^b\|P_l v\|_2$ and
$Z(v)=\|(\sqrt{1+l}\,d_l^{5/3}(v))_l\|_{\ell^6}$.
For $s_l=\mathsf S_lw$, $s_{-1}=0$, differentiate the increment
$\mathcal F(s_l)-\mathcal F(s_{l-1})$ zero or two times.
Putting the designated $P_lw$ in $L^2$ and the differentiated
truncations in $L^\infty$ costs $C(E,q_*)\mu_l^{1+i}\|P_lw\|_2$
at order $i$. For large $E$, extend the coefficients also on
intermediate states. The telescoping limit agrees with
$\mathcal F(w)$ in $L^2$. Projection gives
$$
 d_k^{b-1}(\partial_t w)
 \lesssim_{E,q_*}\sum_l
   2^{-(3-b)(k-l)_+-(b-1)(l-k)_+}d_l^b(w),\quad 3/2<b\le r.        \tag{A2}
$$
This includes the ball. At $b=r$ it gives bounded and weakly
continuous $H^{r-1}$ derivatives and Lipschitz $H^{r-1}$
slopes by integration on finite Fourier regions. Whenever
$w\in C_J H^b$, the input tails in (A2) are uniformly small
in $\ell^2$ and the finite output blocks are continuous.
This proves $C^1_JH^{b-1}$, in particular for every $b<r$
in the displayed range. Top strong continuity requires a
further argument for essentially bounded slopes.

## 2. Independent estimate for the two residuals

Henceforth take $E$ sufficiently small for the convolution
kernels and all state segments under use. This gives
$Q\ge3Q_p/4$, $-H^{00}\ge1/2$ and a positive spatial inverse
block as in L27. Constants are uniform in the plane, $\gamma$,
frequency, face and higher norms, with the fixed profiles and
the later numerical gaps allowed. At one time write
$\lambda=\mu_j$, $z=\mathsf S_jw$, $D_j=\sum_l2^{-|j-l|/8}d_l^r(w)$,
$M_*=|p|+E$, $\sigma=2r-5/2$. For each of
$$
 C_j=[\mathsf S_j,\mathsf A^i(w)]\partial_i w,\qquad
 R_j^{\rm err}=(\mathsf A^i(w)-\mathsf A^i(z))\partial_i z
$$
I obtain the bound
$$
 \|V_j\|_2+\lambda\|V_j\|_{\dot H^{-1}}
     \lesssim M_*\lambda^{-\sigma}D_j^2,\qquad
 V_j=C_j,\ R_j^{\rm err}.                                         \tag{A3}
$$
The residual is their sum, with zero spatial rows. In particular
$\sigma+1=2r-3/2\ge11/6$.

For one spatial index write $A=\mathsf A^i$,
$a_k=P_k(A(w)-A(0))$, $b_k=\mu_k^r\|a_k\|_2$ and $d_l=d_l^r(w)$.
The increment of $A$ on $s_l$ has derivative norms of orders
$i'=0,2$ at most $CM_*\mu_l^{i'}\|P_lw\|_2$. The first state
derivative costs $CM_*$ by L27. Any spatial derivative landing
on it supplies a factor $E$ through a truncated slope. Thus
$$
 b_k\lesssim M_*\sum_l 2^{-(2-r)(k-l)_+-r(l-k)_+}d_l,\qquad
 \sum_k2^{-|j-k|/8}b_k\lesssim M_*D_j .
$$
Here $2-r\ge1/4$. The affine coefficient commutes exactly.
For the pair $a_k,\partial_i P_lw$, the following costs for
the commutator omit $b_kd_l$ and fixed constants.

| Inputs | Necessary range | $L^2$ cost | Extra factor for $\dot H^{-1}$ |
|---|---|---|---|
| $k\le l-4$ | $\mu_l\simeq\lambda$ | $\lambda^{-1}\mu_k^{5/2-r}\mu_l^{1-r}$ | $\mu_l^{-1}$ |
| $l\le k-4$ | $\mu_k\gtrsim\lambda$ | $\mu_k^{-r}\mu_l^{5/2-r}$ | $\mu_k^{-1}$ |
| $\lvert k-l\rvert\le3$ | $\mu_k\gtrsim\lambda$ | $\mu_k^{5/2-2r}$ | $\mu_k^{-1}$ |

The first line uses the first absolute kernel moment on
$\partial_xa_k$ in $L^\infty$. Both terms cancel for $l$
well below $j$ by the plateau, or vanish well above $j$
by the output gap. The second line uses $L^2$ on $a_k$.
Both separated lines have annular output. In the last line
the homogeneous cost follows instead from
$\|a_k\|_2\|\partial_i P_lw\|_3$ and the $L^{6/5}$ dual
bound of L28–L29. The smooth truncation is bounded on
these spaces. This proof allows every low return including
opposite inputs and $j=0$. After division by
$\lambda^{-\sigma}$ each cost, including the homogeneous
one multiplied by $\lambda$, is bounded by
$C2^{-(|k-j|+|l-j|)/8}$ since $5/2-r\ge3/4$ and
$\sigma\ge5/6$.

For the second residual factor off
$\int_0^1 dA_{z+\rho(w-z)}\,d\rho$. Its $L^\infty$ norm
plus its spatial gradient $L^3$ norm costs $CM_*$ by
$\sum_l\mu_l^{3/2-r}d_l\lesssim E$. It is a multiplier on
$\dot H^{-1}$ by the product rule on $\dot H^1$ and duality.
The remaining product has inputs $(1-\mathsf S_j)P_k w$
and $\partial_i\mathsf S_jP_lw$, with $k\ge j-1$,
$l\le j+1$. The last two rows of the table with $d_kd_l$
suffice. This proves (A3) without a sign restriction.

**Checks of the other proofs.** In manuscript
eq:path-covariance expand at $z$ and use
$\langle w_y-z\rangle=0$. This cancels the undifferentiated
low part in the linear term, even for a signed kernel.
The differences in $L^\infty,L^6$ and the gradient difference
in $L^2$ decay with powers $\gamma-1/2,\gamma,\gamma$.
Each translation sum leaves at least $1/6$ of decay on both
sides of $j$, enough for $D_j$. The quadratic remainder with
exponents $\infty,6,3$ costs $CE\lambda^{-\sigma}D_j^2$.
For the negative estimate use $4,4,3$. The two $L^4$
differences each yield $\lambda^{-11/12}E$ times the kernel
moment, with $1/12$ decay below $j$. This last argument uses
$E$ directly. For the principal covariance at output
$|\xi|\le\lambda/4$, the multiplier
$1-\chi(\eta/\lambda)\chi((\xi-\eta)/\lambda)$ requires both
input radii above $\lambda/2$. Bernstein after a sharp cut in
$L^2$ gives $L^3$ cost $E\lambda^{-7/6}$ and derivative
$L^2$ cost $E\lambda^{-2/3}$. Sharp output restriction is
contractive in the negative norm. No sharp $L^3$ multiplier
claim is required.

Commutator (4)–(5) instead expands at $w(x)$. The two
inputs from $\mathsf S_{j-3}$ give zero in the linear term
because their product is inside the plateau. The remainder
powers $1-3\gamma=-2(\gamma-1/2)-\gamma$ agree. Comparison (5)
can discard that cancellation for the unrefined bound since
$\min(1,2^{k-j})2^{-\sigma k}\le2^{-\sigma j}$ even at
$\sigma=1$, with geometric summation in $k-l$.
In Comparison (11) the two low radii at most $\lambda/8$
cannot compensate a tail input above $\lambda$ on output
below $\lambda/4$. Its three remaining products have powers
$(1/2-r)+(1-r)$, $-r+(3/2-r)$ and $(3/2-r)-r$.
All equal $3/2-2r$. This checks (10) also for $r>5/3$.

Each fixed $z_j$ belongs to $C^1(J,H^\infty)$ by the time
row. The product
$(\mathsf A^i(w)-\mathsf A^i(0))\partial_iw$ is continuous
in $L^1\cap L^2$, which embeds in $\dot H^{-1}$ by integrating
$|\xi|^{-2}$ on the unit ball. The remaining term of
$\mathcal F(w)$ is the derivative of a continuous $L^2$ field.
This proves continuity in both residual norms. Only after
the slice estimates use $D_j\lesssim E$ and, at equality,
$\sqrt{1+j}D_j\lesssim Z(w)$, then take the time supremum.
Interchanging the supremum with the sum would already fail
for unit coordinates activated on disjoint time intervals.

## 3. Sharpness on exact solutions

For initial $e=\|v\|_{H^r}\le e_*$ take $e_*\le c\sqrt\Delta$
in the strict case. At equality take $e_*\le z_*\le c/2$
and $Z(v)\le z_*$. Write $b_j=e_*$ or
$b_j=\min(e_*,z_*/\sqrt{1+j})$, respectively.
Use L31's separate $\sup_I e(q)\lesssim e(v)$ and
$Z_I(q)\lesssim Z(v)$ at equality. The former is necessary
when $z_*/e_*$ is large. The bound on the sum $e+Z$ alone in
the first draft would lose uniformity there. The revised
eq:path-input gives both required controls using also
$Z(q)\lesssim e(v)+Z(v)\lesssim z_*$ for the second one.

For $\ell=C_p^{-T}p$ and $v=(a_1,W)$ with a spatial gradient
$W$, the linearization of $H$ is
$-m^{-1}(\ell\otimes v+v\otimes\ell)m^{-1}$. Contracting
the derivative of the solved row gives
$$
 \mathcal B_\ell(v)=
 2\ell_0(W\cdot\partial_xa_1-a_1\operatorname{div}_x W)
 +\ell_{\rm sp}\cdot\partial_x(a_1^2-|W|^2).                      \tag{A4}
$$
The denominator derivative supplies the divergence term.
The gradient symmetry supplies the full derivative of $|W|^2$.
For the horizontal plane the two entries before contraction
are $2a_1W_i/(1+|W|^2)$ and
$\delta_{il}-(a_1^2\delta_{il}+W_iW_l)/(1+|W|^2)$.
At $(a_0,0)$ their differential gives $\mathcal B_{(a_0,0)}$.
Bounded mixed derivatives in $\ell$ and $a_0$ justify
eq:path-tilt including the $O(|\ell||a_0|)$ tensor error.

As a sign test an affine graph has zero residual. A single
plane wave with slope $w=\rho(\zeta\cdot y)\zeta$ and
$\zeta=(\pm1,\omega)$, $|\omega|=1$, gives
$H_w\zeta=m^{-1}\zeta/(1+\rho\,m^{-1}(\ell,\zeta))$ by
multiplication. Small $\rho$ keeps the graph timelike.
Smoothing preserves the form and the contraction still vanishes.
Such waves are a symbol test outside the nonzero $L^2$ class.

For the actual lower bounds let $G$ be as in Commutator §3
and $V=(G,\partial_xG)$. The zero mode of $\mathcal B_d(V)$
tests $4d_0\|\partial_xG\|_2^2$ up to normalization. For
$d_0=0$ its transform contains $i(d'\cdot\xi)$ times a
function nonzero near zero since $\|\partial_x G\|_2>3\|G\|_2$.
Thus the $L^2$ lower bound for $\mathsf S_0\mathcal B_d(V)$
is uniform on the unit sphere. With
$v^0=(a_0\eta(\rho x),0)$, $|a_0|=c'_0e_*$ and
$a_0\ell_0\ge0$, put $h=A V(\lambda x)$,
$A=c_1 b_j\lambda^{-(\gamma-1/2)}$.
The height increment is $A G(\lambda x)/\lambda$. The three
compatible traces $v^0,v^0\pm h$ have the same truncation.
The high trace costs $O(c_1 b_j)$ and at equality
$O(c_1\sqrt{1+j}\,b_j)$ in $Z$. The low trace costs
$O_\rho(c'_0 e_*)$ in either norm. L27 and L31 give exact
solutions on both halves with the required small bounds
by a fixed reduction, including for Commutator's suprema
over all times.

In the central difference the evaluated term cancels. After
division by $A^2\lambda^{-1/2}$ the projected main term costs
at least $c(|p|+|a_0|)$. The errors cost at most
$C(|a_0||\ell|+|a_0|\rho/\lambda+A)$, since
$|v^0-(a_0,0)|\lesssim |a_0|\rho|x|$ and the profile has
finite moments. Choose $\rho$ first, then $c'_0$ for the
mixed error and low trace, then $c_1\ll c'_0$.
The resulting lower bound for one residual is
$c(|p|+e_*)b_j^2\lambda^{-\sigma}$, including $j=0$.
The central difference is supported below $2\lambda$, so
the same test gives the matching extra $\lambda^{-1}$ in
the negative norm. In $R_j^{\rm err}$ the differentiated
factor here is just $\partial_x v^0$. Its central difference
therefore costs only the freezing error, which verifies the
separate claim for $C_j$.

For the other separate test use the mixed signed average
of the four traces in Commutator §3 with the added low
profile $(g_0,0)$. The leading time row after rescaling is
$2((\ell_0+a_0)\partial_xG+G\ell_{\rm sp})\cdot\partial_x g_0$.
The even part sees $\ell_0+a_0$ through the two nonzero radial
Hessians at zero and the odd part sees $\ell_{\rm sp}$ through
$G(0)\partial_x^2g_0(0)$. The same errors apply. At $p=0$
without the low trace the first possible term is cubic. Its
integral for $(b_*G,\partial_x G)$ has coefficient
$4\int G|\partial_xG|^2$ on $b_*^2$. This is positive since
$-\int G^2\Delta_xG$ has positive Fourier integrand on an
open set of triples summing to zero in the radial annulus.
Hence a fixed $b_*$ yields the sharper single-annulus order
$b_j^3\lambda^{-\sigma-(\gamma-1/2)}$. It cannot hold on
the full ball. Testing the unweighted bound at equality
with $b_j=e_*$ and no $Z$ constraint uses only a possibly
shrinking interval from L27 Lemma 3.

On compact trace families in the stated topology, L31
continuity and compactness of $I$ give compact sets of
all slices. Split $D_j$ at $j/2$ to obtain $o(1)$ and,
with weighted compactness, $\sqrt{1+j}D_j=o(1)$.
Weighted boundedness and ordinary compactness at equality
do not give the latter conclusion. For fixed $e_*=z_*>0$
the high perturbations tend to zero in $H^{5/3}$ while
attaining the lower bound. The corresponding graphs converge
also in $C_IH^{5/3}$ by L31 eq:lim-envelope on their uniform
tails and $L^2$ comparison on finite blocks. Multiplying
$A$ by any sequence decreasing to zero gives compactness
even in the stronger topology and retains the lower bound
times the square of that sequence. This rules out a universal
additional rate.

## 4. Uniform time intervals for the smooth comparison

Fix $16/9<\theta<11/6$, $2/3<a<a'<3\theta/8$ and
$1<b<3a/2$. Comparison's numerical choices give gaps
$a-2b/3=1/500$ and $\theta-8a'/3=1/180$.
At $r=5/3$, integer $j\ge1$, put $h_j=(1+j)^{-1}$ and
$$
 \omega_{jl}=\max(1,\sqrt{1+l}\,2^{-(l-aj)_+/32},2^{(l-j)_+/32}),
 \qquad R_j(v)=\|v\|_{H^{5/3}}+\sup_l\omega_{jl}d_l^{5/3}(v).
$$
All smooth launches have slopes in $H^\infty$, finite $R_j$
and spatial curl zero. For a smooth solution from $v$ on
either segment $K$ of length $0<h\le h_j$ assume temporarily
$\sup_K e(q)\le\varepsilon$, $X=\sum_l X_l\le1$ where
$X_l=\mu_l\|P_lq\|_{L^2_KL^\infty_x}^2$. Write
$$
 B_n=\mu_n\sup_K\|P_nq\|_2+\sum_\alpha\sup_K\|P_n\partial_\alpha q\|_2,
 \quad c_l=\mu_l^{2/3}\sum_n\min(1,\mu_n/\mu_l)B_n .
$$
In L19 only the weights $1$ and $2^{-|n-l|/8}$ are needed.
Their margins at $\gamma=2/3$ are $1/3$ and $5/24$.
The time suprema in $B_n$ are justified by L25's temporary
propagation step. In particular
$$
 \sup_K e(q)+\|c\|_{\ell^2}\lesssim e(v),\quad
 \sup_K d_l^{5/3}(q)\le c_l,\qquad
 c_l^2\lesssim\sum_n2^{-|l-n|/4}d_n^{5/3}(v)^2 .                  \tag{A5}
$$
Direct use of $\omega_{jl}$ in L19 would violate its size
condition. Apply it only now. The squared ratio on the
right costs at most $(1+|l-n|)2^{|l-n|/16}$, leaving
summable decay $2^{-3|l-n|/16}$. Thus
$\sup_l\omega_{jl}c_l\lesssim R_j(v)$ uniformly.

For $k=\lfloor2l/3\rfloor$ and $\lambda_l=\mu_l$ write
$\mathcal J_k$ as in eq:path-mass. Cauchy–Schwarz after
factoring out $\sqrt{\mu_n}$ gives
$\mathcal J_k\lesssim\sum_n2^{-|k-n|/2}X_n$.
Both $\mu_k^2/\lambda_l$ and $\lambda_l/\mu_k$ are
$O(\lambda_l^{1/3})$. L25's fixed count is therefore at
most $C(1+\lambda_l^{1/3}(h+\mathcal J_k))$. With $N_l$
pieces and $l\ge1$, L25 eq:cnt-times on the $\lambda_l q$
row gives
$$
 X_l\lesssim \lambda_l^{-1/3}c_l^2
       N_l\log(1+\lambda_l h/N_l)
 \lesssim (1+l)c_l^2(2^{-l/3}+h+\mathcal J_k).                    \tag{A6}
$$
The squared observation of that row is divided by $\lambda_l$.
Both half-wave signs and the angular sum are in the cited
estimate. Only observations of the actual slope on consecutive
pieces are added. This permits multiple bursts in time.
Bernstein gives $X_0\lesssim h c_0^2$.

For $Y=\max_{n\le aj}(1+n)X_n$ and $l\le bj$, split the
convolution at $aj$. The first part costs $CY/(1+l)$
by $1+l\lesssim(1+n)(1+|k-n|)$. The second costs at most
$C2^{-(a-2b/3)j/2}X$. Thus $(1+l)(h+\mathcal J_k)\lesssim1+Y$
there. By (A6),
$$
 X_l\lesssim c_l^2(1+Y)\quad(l\le bj),\qquad
 Y\lesssim R_j(v)^2(1+Y).
$$
Absorb $Y$ and sum with (A5). Beyond $bj$ use $X\le1$
and the last weight to pay at most
$C R_j(v)^2\sum_{l>bj}(1+l)2^{-(l-j)/16}\lesssim_b R_j(v)^2$.
The strict gap $b>1$ is used here. Small $R_j(v)$ improves
both temporary bounds by a factor of two. Continuity from
the initial face follows on each compact smooth branch by
high Sobolev control of the tails. L26 eq:hi-goal now
bounds all integer norms on that segment. This uses only the
small slope and mass just proved. An invocation of L26 §7
with its original weighted hypothesis would not suffice.
L27 Lemma 3 supplies local existence and a positive restart
length from the resulting $H^3$ bound and the uniform small
slope. Restart inside that length of a putative end and use
smooth uniqueness on the overlap to obtain both closed
halves. This proves the first part of Lemma 3.

## 5. The two Lipschitz estimates and the fixed target

The line between two launches lies in the same $R_j$ ball.
For every intermediate solution $\Theta=a_q\partial q$,
the full L13 frame derivative is bounded by
$C\sum_l\mu_l\|P_lq\|_\infty^2$ including the time slot, and
(A5) supplies the first derivative sums. In particular the
small slope and mass hypotheses of L28 hold on either half
without a separate weighted trace. For a parameter step
$\delta>0$ set $h'=dv'$ equal to the slope increment and
$A_q=a_qH_q$. The L29 preliminary estimate uses the positive
symmetrizer $\operatorname{diag}(-H_q^{00},(H_q^{il}))$ and
a uniform $H^5$ bound along this fixed segment. The latter
controls two coefficient derivatives even on
$d\mathsf A\,\partial_x\widetilde q$. Thus
$\sup_K(\|h'\|_{H^2}+\|\partial_t h'\|_2)\lesssim_{\rm pair}\delta$.
Subtracting the fluxes gives
$$
 L_qv'=\partial_\alpha(A_q^{\alpha\beta}\partial_\beta v')
 =-\partial_\alpha(\mathcal P^\alpha(q+h')-\mathcal P^\alpha(q)
                                      -A_q^{\alpha\beta}h'_\beta).
$$
The divergence costs
$C(|h'||\partial h'|+|h'|^2|\partial q|)$ on the small ball.
Use $L^\infty$ or $L^3$ on one factor and $L^2$ on the
derivative. The resulting $L^1_K(L^2\cap L^{6/5})$ cost
is $O_{\rm pair}(\delta^2)$. Fix the $L^6$ height
representative. The vertical identity of L28 has signed
potential $\Theta_{\alpha\beta}\Theta^{\alpha\beta}$ and
source $L_qv'$ for $a_qv'$ since $(a_0/a_q)a_q$ is constant.
Its energy estimate gives
$\sup_K\|h'\|_2\le C\|h'(0)\|_2+C_{\rm pair}\delta^2$.
A mesh of $1/\delta$ increments removes the second term.

For an initial difference in $\dot H^{-1}$ choose the
initial primitive in $L^2$ by the Fourier gradient inverse.
It stays in $H^1$ by time integration. Put
$\pi_q(V)=-A_q^{0\beta}\partial_\beta V$. By (A5),
$A_q$ and $1/A_q^{00}$ have bounded $L^\infty$ and gradient
$L^3$ norms, so multiplication preserves $\dot H^{\pm1}$.
Hence $\|dv'\|_{\dot H^{-1}}\simeq
\|v'\|_2+\|\pi_q(v')\|_{\dot H^{-1}}$.
At terminal $s_0$ prescribe compact smooth tests $f,g_*$
for height and momentum. The velocity is
$-(g_*+A_q^{0i}\partial_i f)/A_q^{00}$. The propagated $R_j$
bound permits a restart after a fixed decrease of the trace
radius. The added test slope has finite $R_j$, so its
multiple $\eta$ can be chosen small at fixed $j$, background
and tests. For the height increment $W$ divided by $\eta$
the $L^2$ comparison gives
$\sup\|dW\|_2\lesssim\|\partial_x f\|_2+\|g_*\|_2$,
and on a fixed test segment the remainder divided by
$\eta$ tends to zero in $L^1 L^{6/5}$.
The current $W A_qdv'-v'A_qdW$ has integrable spatial
components and time component $v'\pi_q(W)-W\pi_q(v')$.
Its oriented divergence is $W L_qv'-v'L_qW$, also for
$s_0<0$ with integration from zero. Send $\eta$ to zero
first. The initial pairing costs the test size times
$C\|h'(0)\|_{\dot H^{-1}}$, the bulk at most the test
size times $C_{\rm pair}\delta^2$ by the $L^6$ inequality.
Taking the two suprema separately recovers the terminal
slope bound. Now sum the increments and shrink the mesh.
This verifies uniformity of both constants in $j$. Neither
solution needs an individual negative norm.

Let $(R,H)$ be either $(B_\gamma,1)$ from eq:path-data or
$(R_j,h_j)$, with the latter at $r=5/3$. Use the L31
comparisons for the former. Reduce the path radius once
more for one restart. On any segment of length $\le H$
take $z\in C^1(K,H^\infty)$ with compatible spatial rows
and $\sup_K R(z)$ below this radius. The time component
is free. Any mixed curl defect enters $f_z$ in full.
For $\mathcal H=L^2$ or $\dot H^{-1}$, requiring
$f_z\in C(K,\dot H^{-1})$ in the latter case, fix a
target $t$ and write $Y(s)=\mathcal U(t-s)z(s)$. Then
$$
 \|Y(s+d)-Y(s)\|_{\mathcal H}
 \le C\|z(s+d)-\mathcal U(d)z(s)\|_{\mathcal H}
 \le C|d|\|f_z(s)\|_{\mathcal H}+o_s(|d|).                        \tag{A7}
$$
The common continuation exists by smooth uniqueness
even for a step pointing away from the target. All three
durations are at most $H$. Integrate the two derivatives
from their common value, using eq:path-negative for
negative increments. This justifies (A7) at the faces too.

For a fixed path the remainder is uniform by the $H^4$
solution bound, giving bounded time derivatives in $H^2$
and uniform approach to the launches there. Thus Comparison's
mesh proof works. Alternatively subtract the positively
oriented accumulated defect times $C$ and a strictly
increasing linear function of elapsed length from
$\|Y(s)-Y(t_0)\|_{\mathcal H}$. The upper right derivative
is strictly negative before the last point, so a positive
final value would give an impossible earlier minimum.
This proves the manuscript version of (L32.2) with just
one comparison constant. For the direct application take
$|J|\le1$ and $\operatorname{ess\,sup}_J B_\gamma(w)$ small
enough also for $\|\chi\|_\infty$. Apply (A7) and integrate
at fixed $j$. The cost for $z=\mathsf S_jw$ is
$O(|t-t_0|M_*E^2\mu_j^{-\sigma})$ in $L^2$ by (A3).
Let $j$ tend to infinity afterward. Truncations converge
at the launch in $H^r$ and, when needed, in $Z$ by dominated
convergence. This proves (L32.3) at every launch with either
direction of time and gives the L31 time topology.

## 6. Recovery from a single weighted reference

For two distributional slopes on a compact $J$ use the
representatives in §1 at $r=5/3$. Impose
$$
 \sup_J(\|w\|_{H^{5/3}}+\|q\|_{H^{5/3}})
 +\sup_{t\in J,l\ge0}\sqrt{1+l}\,d_l^{5/3}(q(t))\le\epsilon_* .
$$
One can use essential bounds. Suppose $w(t_0)=q(t_0)$.
By eq:path-negative the distance
$D(t)=\|w(t)-q(t)\|_{\dot H^{-1}}$ is finite and continuous.
The same holds for the truncated distance in Comparison §8.
On a segment from equality with $D\le2^{-\theta j}$,
$$
 \sqrt{1+l}\,d_l^{5/3}(w-q)
 \lesssim\sqrt{1+j}\,2^{(8a'/3-\theta)j},\qquad l\le a'j.            \tag{A8}
$$
Indeed projection has norm $C\mu_l$ from $\dot H^{-1}$ to
$L^2$, including $l=0$. At $l>a'j$ the middle weight in
$R_j$ is bounded by exponential decay past $aj$.
The last weight is bounded on both truncated paths since
$l\le j+2$. This proves admissibility with $\epsilon_*$
chosen small and then $j$ large. The truncated argument uses
(A8) on $\mathsf S_j(w-q)$ instead. Both require only the
one reference bound.

From $s$ to $t$ with $|t-s|\le h_j$, apply (A7) on the two
paths, integrate and compare the two exact launches. The
discarded tails have negative norm at most
$C\epsilon_*2^{-8j/3}$ since their Fourier supports lie above
$\mu_j$. Thus
$$
 D(t)\le C_0D(s)+C_0(2^{-8j/3}+|t-s|2^{-11j/6}),\qquad C_0\ge2 .
$$
The first error disappears with the truncated distance.
Take $0<\tau_*\le1$ with $\tau_*\log_2C_0<11/6-\theta$.
At most $1+(1+j)\tau_*$ steps give
$$
 D(t)\le4 C_0^{1+(1+j)\tau_*}2^{-11j/6}=o(2^{-\theta j}),
$$
by the geometric sum from zero. This pays the product
across intervals, and strictly improves the temporary bound
for every sufficiently large $j$. Continuity precludes a
first exit on either side. Pass to the limit on this fixed
time segment. In the truncated version pass on each fixed
output block. Repeat from actual equality finitely often
on $J$. No convergence theorem for a sequence of flows
depending on $j$ is required.

An L31 reference from a sufficiently small $B_\gamma$ ball
satisfies the required bound on $[-1,1]$. At equality use
$Z_I(q)$, and for $\Delta>0$ use
$\sup_l\sqrt{1+l}\,2^{-\Delta l}\lesssim\Delta^{-1/2}$
and $\sup_I e(q)\lesssim c\sqrt\Delta$.
Thus (L32.3) at equality also follows for a small
$L^\infty_JH^{5/3}$ slope with just the chosen launch
sufficiently small in $Z$, by taking that L31 reference.
For a continuous timelike competitor in $H^{5/3}$ the
agreement set is closed by $L^2$ continuity. A relative
neighborhood of each agreement time satisfies the smallness
conditions, so the set is open, including at the outer faces.
A uniform margin and bounded essential norm at a strictly
higher order supply this continuity by Lemma 1. With only
the essential top bound, local smallness at agreement times
suffices. Weak continuity alone gives no upper bound nearby.
Slope agreement leaves a single constant in
$F(t)=F(t_0)+\int_{t_0}^t w_{\rm t}(s)\,ds$. Equal initial
height fixes it.

**Failed alternatives.** The $L^2$ analogue of (A8) using
only the defect power would control fractions below
$(5/6)/(5/3)=1/2$, short of $2/3$. The homogeneous gain
gives $(11/6)/(8/3)=11/16>2/3$. To test unweighted data,
take the compatible velocity
$a_l\mu_l^{-1/6}\psi(\mu_l x)$ with zero height,
$a_l=\epsilon(1+l)^{-1/4}$, Fourier support near opposite
unit vectors before dilation and $P_l$ capturing a fixed
fraction. Its $H^{5/3}$ size tends to zero and its weighted
block grows as $\epsilon(1+l)^{1/4}$. Minimizing
$2^{l\Delta}/\sqrt{\Delta}$ gives size comparable to
$\sqrt{1+l}$ for large $l$. A shifted strict exponent cannot
remove this cost. Uniform weighted bounds also pass under
distributional convergence by testing finite blocks against
Schwartz functions before exhaustion. These trace tests
do not give nonuniqueness.

## 7. Boundary and the spatial cutoff

The scalar cutoff test in manuscript §8 has a direct proof.
For $V\in H^r$, $0<R\le1$, a fixed smooth compact cutoff
$\chi_*$ and every $z_*$,
$$
 \|\chi_*(y)(V(z_*+Ry)-V(z_*))\|_{H^r_y}
 \lesssim R^{r-3/2}\|V\|_{\dot H^r}.                              \tag{A9}
$$
Split at $|\xi|=1/R$. Below the cut,
$\|\chi_*(y)(e^{iR y\cdot\xi}-1)\|_{H^r_y}\lesssim R|\xi|$
by differentiating up to order two. Cauchy–Schwarz costs
$R(\int_0^{1/R}\rho^{4-2r}\,d\rho)^{1/2}\lesssim R^{r-3/2}$.
Above the cut the constant costs
$(\int_{1/R}^\infty\rho^{2-2r}\,d\rho)^{1/2}\lesssim R^{r-3/2}$.
The remaining rescaled field has Fourier support above one
and the same factor by homogeneous scaling. Multiplication by
$\chi_*$ is bounded by weighted Fourier convolution. Both
integrals are uniform in the stated range of $r$.

This scalar check leaves compatible extension, change of
plane and comparison on physical cones separate. In particular
the first unavailable local comparison here would give, for
a rough competitor and a constructed graph with equal full
physical slopes on $B_R$ at $\tau_0$,
$$
 \|d_X(\phi^1-\phi^0)(\tau)\|_{L^2(B_{R-|\tau-\tau_0|})}
       \stackrel{?}{=}0,\qquad |\tau-\tau_0|<R .
$$
L30 and L31 compare constructed graphs on such balls. The
global negative distance above cannot start from agreement on
just a ball. Separately, Comparison (22) still lacks
$\mathcal I(K)\lesssim H_{2/3}(K)^2$ on general small smooth
graphs with $\mathcal I(K)\le1$, $0<|K|\le1$. The proof of
(A6) used a short length and a low weighted trace for its
absorption. This review gives no unrestricted endpoint
construction.

## Reviewed local versions

I checked the clarification of smooth $H^\infty$ traces,
the separate Sobolev estimate in eq:path-input and the direct
L26 reference in the revised manuscript. All imports are
local reviewed modules.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L32.md) | (L32.1)–(L32.3), requested tests | 053DA8156A17 |
| [Conventions](../notes/notation.md) | Physical and normalized slopes, spatial blocks | F19C3033D2F3 |
| [Manuscript](../tex/uniqueness.tex) | §§1–8, Lemmas 1–5, eq:path-chart through eq:path-close and sec:path-next | 6963A4D21C4D |
| [Commutator](L32-01-commutator.md) | §§1–4, (1)–(12), separate lower tests | B78E08E80328 |
| [Comparison](L32-02-comparison.md) | §§1–9, (1)–(22), tests and boundary | 8026692AE7E5 |
| [L13](../tex/frame.tex) | eq:frame-symbols, eq:frame-main | B24472725A08 |
| [L19](../tex/propagation.tex) | eq:pr-weights and Lemma 3 | 38C7D1A39BB5 |
| [L25](../tex/counting.tex) | eq:cnt-sizes, eq:cnt-fixed, eq:cnt-convolution, eq:cnt-fields, eq:cnt-times, eq:cnt-prop under temporary bounds | 4B6C648D4DDB |
| [L26](../tex/higher.tex) | §1 eq:hi-goal, Lemma 3, §7 continuation | A0BFF4CCCF0C |
| [L27](../tex/construction.tex) | §1 eq:sm-chart, eq:sm-slice, eq:sm-solved, eq:sm-size, Lemmas 3–4 | CF0679C22C1B |
| [L28](../tex/jacobi.tex) | §1 eq:jac-sizes, Lemma 1, eq:jac-vertical and eq:jac-increment | 6EC8BB96984C |
| [L29](../tex/comparison.tex) | §§1–3, eq:cmp-flux, eq:cmp-pre through eq:cmp-dualstep, eq:cmp-weight | 55FF8359763C |
| [L30](../tex/balls.tex) | eq:ball-target, smooth comparison scope | 349BA2C1F077 |
| [L31](../tex/completion.tex) | §§1–4, eq:lim-regularity, eq:lim-envelope, eq:lim-time, eq:lim-comparison, eq:lim-balls, eq:lim-neg | 7E3A111AEA50 |
