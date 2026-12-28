# L17.02 · Weighted reconstruction and tests on exact graphs

25 December 2026 · [Card](L17.md) · [Conventions](../notes/notation.md)

(L17.1)–(L17.3) hold through both weight equalities. The gain
$\delta$ is optimal uniformly over the weights on every plane, even
with the actual inputs. For arbitrary inputs it is optimal for
each weight individually. There is a distinction for actual inputs
at zero tilt. For instance, at $\omega_j=\mu_j^{-\gamma}$ the
optimal gain there is $2\delta$. The absolute bound (L17.4)
fails even at zero tilt when the frequency is allowed to vary.

This is an independent calculation for review. The two L1 notes
listed at the end supply claims to test. All estimates below use
the graph equation, the four listed modules and elementary analysis.

## 1. Setting and exact maps

Use $X=(\tau,z)$, $m=\operatorname{diag}(-1,1,1,1)$,
$Q(P)=1+m^{-1}(P,P)$ and $\phi=c_0+p\cdot X+f$, with
$|p|\le A_1$, $Q_p=Q(p)\ge q_1>0$. Keep the oriented slices
$y=C_pX=(t,x)$ of the frame module, $q=dF$, $F=f\circ C_p^{-1}$,
$\ell=C_p^{-T}p$. Take a given smooth exact solution on a closed
$0<|J|\le1$ with $q\in C(J,H^\infty)$,
$2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$, $r=1+\gamma$,
$E_t=\|q(t)\|_{H^r}$, $E=\sup_J E_t$ sufficiently small and
$\delta_p=E(|p|+E)$. Use positive component norms in $dx,dt$.
Constants are uniform in the planes, both time directions, interval,
cutoff levels, frequency, weights, $\gamma$ and higher graph norms.
They can use $A_1,q_1$, the cutoff profile, indicated smooth coefficient
bounds and fixed test profiles. In particular $Q(p+C_p^T q)\ge Q_p/2$.

Set $\mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v$,
$H_v=\mathbf g_v^{-1}$, $U_v=H_v(\ell+v)$,
$a_v=Q(p+C_p^Tv)^{-1/2}$, $a_*=Q_p^{-1/2}$ and
$\varrho_v=a_*/a_v$. On the exact graph
$\mathbf g=\mathbf g_q$, $T=-nH_q\,dt$, $n=(-H_q^{00})^{-1/2}$,
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$.
The physical divergence equation after multiplication by
$\sqrt Q$ contracts the Hessian with the inverse metric.
In this chart $H_q^{\alpha\beta}\partial_\alpha q_\beta=0$.
For the array $Z_{i\beta}=\partial_iq_\beta$, closure and the
trace therefore give $R=\partial q=\mathsf R(q)Z$ by
$$
 R_{i\beta}=Z_{i\beta},\qquad R_{0i}=Z_{i0},\qquad
 R_{00}=-(2H_q^{0i} Z_{i0}+H_q^{ih}Z_{ih})/H_q^{00}.
$$
Here $-H_q^{00}\ge1/2$. With $\vartheta=e^{-1}$ the actual maps are
$$
 \begin{aligned}
 w&=\mathsf F(q,e)Z=a_q e^T(\mathsf R(q)Z)e,\qquad
       w_{ab}=\Theta(e_a,e_b),\\
 \Theta&=\mathsf T(q,e)w=\vartheta^T w\vartheta,\qquad
 \partial q=\mathsf G(q,e)w=a_q^{-1}\vartheta^T w\vartheta .
 \end{aligned}                                                     \tag{1}
$$
These formulas include mixed rows and apply to all four columns.
In the connection $\partial_t s_l=\mathsf S_l\partial_t q$
for $s_l=\mathsf S_lq$. Substitution of $\mathsf R(s_l)$ in a
smooth coefficient does not give a solved equation for $s_l$.

Use the spatial multipliers $\mathsf S_j=\chi(D_x/\mu_j)$,
$P_j=\mathsf S_j-\mathsf S_{j-1}$, $\mu_j=2^j$, $j\ge0$,
$\mathsf S_{-1}=0$, $\chi$ smooth real even, one on the unit
ball and zero outside radius two. Write $q_j=P_jq$,
$d_j=\|q_j(t)\|_\infty$, $S(t)=\sum_j d_j$,
$B(t)^2=\sum_j\mu_j d_j^2$, $\mathcal I(I)=\int_I B^2 dt$.
Use
$$
 \begin{gathered}
 0<\omega_j\le1,\qquad
 \omega_j/\omega_k\le 2^{\nu_+(j-k)_++\nu_-(k-j)_+},\qquad
 0\le\nu_+\le1-\gamma,\quad 0\le\nu_-\le\gamma,\\
 X_{a,\omega}(v)=\|(\omega_j\mu_j^a\sup_J\|P_jv\|_2)_j\|_{\ell^2},
 \quad W_{\gamma,\omega}=X_{\gamma,\omega}(w),\\
 b_j=\mu_j\sup_J\|q_j\|_2+\sum_{\alpha=0}^3\sup_J\|\partial_\alpha q_j\|_2,
 \qquad H_{\gamma,\omega}=\|(\omega_j\mu_j^\gamma b_j)_j\|_{\ell^2}.
 \end{gathered}
$$
On a slice omit the suprema. The symbol $X_{a,\omega}(v)$ denotes
the norm $\|v\|_{X_{a,\omega}}$ in the card.

## 2. Actual projections, including the two tails

For each slice set $f_l=\mu_l^r\|q_l\|_2$. Plancherel and
bounded overlap give $\|f\|_{\ell^2}\simeq E_t$. For clarity
the $L^\infty$ bound follows from Cauchy–Schwarz in Fourier
inversion with $d\xi=\rho^2d\rho\,d\omega$. For a cap of
aperture $\theta\le1$ in $|\xi|\le2\mu_l$ the cost is at most
$C\theta\mu_l^{3/2}$ times the spatial $L^2$ norm. Summation
over $O(\theta^{-2})$ disjoint pieces by Cauchy–Schwarz costs
$C\theta^{-1}$ times the square sum. Thus
$d_l\lesssim\mu_l^{-\delta}f_l$, $S(t)\lesssim E_t$.
This is a slice product estimate. There is no sign restriction,
half-wave representation, characteristic flux input or interval count.

Use $s_{-1}=0$, $Y_{-1}=I_4$ and the actual recurrence
$$
 Y_l=(I_4-U_{s_l}\otimes q_l)Y_{l-1},\qquad
 e^{(l)}=\mathcal C(s_l,Y_l),\qquad
 \mathcal C(v,Y)=Y(m^{-1}Y^T\mathbf g_vY)^{-1/2}.
$$
The series about the identity is smooth on the common neighborhood.
For $A_*=A(0,I_4)$ define $A_l=A(s_l,e^{(l)})$ and
$$
 D_A(t)=
 \begin{cases}
 |p|+S(t)&\text{for }e,e^{-1},\varrho_q,\mathsf F,\mathsf T,\mathsf G,\\
 1&\text{for a general smooth }A(q,e).
 \end{cases}
$$
For $z=2,\infty$ put
$|V|_{l,z}=\sum_{|\beta|\le2}\mu_l^{-|\beta|}\|\partial_x^\beta V\|_z/\beta!$.
Leibniz and Hölder put one factor in the $z$ norm and the others
in the supremum norm. For $h\le l$, enlarged smooth cutoffs give
$|q_h|_{l,\infty}\lesssim d_h$ and $|s_h|_{l,\infty}\lesssim S(t)$.
The corresponding norm of $U_{s_h}$ is $O(|p|+S(t))$. Expanding
the matrix products bounds $|Y_h-I_4|_{l,\infty}$ by
$\exp(C(|p|+S(t))S(t))-1\lesssim (|p|+S(t))S(t)$.

In passing from $(s_{l-1},Y_{l-1})$ to $(s_l,Y_l)$ the increment
is $(q_l,-U_{s_l}\otimes(q_l\circ Y_{l-1}))$. Integrate the
differential of $(v,Y)\mapsto A(v,\mathcal C(v,Y))$ along this
segment. The $Y$ term retains a factor $U_{s_l}$. For the
specified geometric maps the $v$ derivative at fixed $Y$ passes
only through $\mathbf g_v,H_v,a_v$.
Indeed $d\mathbf g_v[h]=(\ell+v)\otimes h+h\otimes(\ell+v)$,
$dH_v=-H_v(d\mathbf g_v)H_v$ and $d\log a_v[h]=-h(U_v)$
by the determinant. Thus the derivative costs $O(|p|+S(t))$.
Either scaled spatial derivative on a smooth factor retains
at least one differentiated argument of scaled size $O(S(t))$.
Up to three bounded coefficient derivatives suffice. This proves
$$
 |A_l-A_{l-1}|_{l,z}\lesssim D_A(t)\|q_l\|_z,\qquad z=2,\infty .
                                                                    \tag{2}
$$
These estimates use the actual succession of graphs. There is
no frequency support assumption on the factors $A_l$.

At $j\le l$ use the value bound and at $j>l$ invert the
Laplacian on the output annulus. Uniformly for each partial sum
or for the limit, denoted $A$ here,
$$
 \mu_j^r\|P_j(A-A_*)\|_2\lesssim
 D_A(t)\sum_l
 \min\big(2^{r(j-l)},2^{-(2-r)(j-l)}\big)f_l .                      \tag{3}
$$
The first power includes the ball and arbitrary returns to it.
The second sums since $2-r\ge1/4$. The series converges absolutely
in $L^2$ and uniformly by (2), with the frame limit of Lemma 1.
Young on sequences, finite overlap and the partition identity
give
$$
 \|A-A_*\|_{H^r}+\|A-A_*\|_\infty+[A]_{C^\delta_x}
 \lesssim E_t D_A(t)\lesssim K_A,\qquad
 K_A=\begin{cases}\delta_p&\text{geometric},\\E&\text{general}.\end{cases} \tag{4}
$$
For the seminorm sum $\min(1,\mu_l|z|)d_l$ by (2), splitting
at $\mu_l|z|=1$. Both geometric sums are uniform since
$1/6\le\delta\le1/4$. This proves (L17.1). The same argument
with the $q$ input stopped independently of the frame works by
omitting the corresponding increment of one argument after its
stop, using the auxiliary $s_l$ in the frame recurrence.

## 3. The product and its commutator

Mixed Hölder first gives
$\|(A-A_*)v_k\|_{L^\infty_JL^2_x}\lesssim K_A\sup_J\|v_k\|_2$
for $v_k=P_kv$. This has no spatial gain. At fixed time use the
kernel of $P_j$ on $(A(y)-A(x))v_k(y)$ for $|j-k|\le3$.
Its absolute $\delta$ moment costs $C\mu_j^{-\delta}$ by scaling,
also at zero. For separated indices $P_jv_k=0$, and subtraction
of input from output frequency forces the coefficient into
$[3\mu_h/8,17\mu_h/8]$ in modulus, $h=\max(j,k)$. Only the
blocks $|m-h|\le2$ of $A-A_*$ occur. For $j>k$ use
$L^2_x L^\infty_x$ on the two factors by (4) and Bernstein.
For $k>j$ use $L^2_x L^2_x$ into $L^1_x$, then the output
kernel in $L^2_x$. Consequently
$$
 \|[P_j,A]v_k\|_2\lesssim E_tD_A(t)\|v_k\|_2
 \begin{cases}
 \mu_j^{-1-\gamma}\mu_k^{3/2}&j-k\ge4,\\
 \mu_j^{-\delta}&|j-k|\le3,\\
 \mu_j^{3/2}\mu_k^{-1-\gamma}&k-j\ge4.
 \end{cases}                                                       \tag{5}
$$
Here $[P_j,A]=P_jA-A P_j$. The last line also applies to output
zero. Divide by $\mu_k^\gamma$ and multiply by $\mu_j^{\gamma+\delta}$.
At fixed $(j,k)$ take the supremum, then sum to obtain
$$
 \begin{aligned}
 \omega_j\mu_j^{\gamma+\delta}\sup_J\|[P_j,A]v\|_2
 &\lesssim K_A\sum_k \frac{\omega_j}{\omega_k}K_{j-k}
              \omega_k\mu_k^\gamma\sup_J\|v_k\|_2,\\
 K_d&=\begin{cases}
 2^{-(3/2-\gamma)d}&d\ge4,\\
 1&|d|\le3,\\
 2^{(1+2\gamma)d}&d\le-4 .
 \end{cases}
 \end{aligned}                                                      \tag{6}
$$
With the weight ratio the two decay powers are at least $1/2$
and $1+\gamma$ respectively. The middle ratios are bounded.
Thus the zero-extended sequence admits a uniform $\ell^1$
convolution majorant even at both equalities. For the stipulated
$v\in C(J,H^\infty)$ the unweighted series converges absolutely
in $C(J,L^2)$ by higher norms. Multiplication and projection
therefore pass to each output before applying the weighted estimate.
No inverse lower bound for the weights enters. The same
justification applies to $w$ by (1), smooth bounded frame
derivatives on this fixed graph and the solved row.

Young's inequality gives (L17.2) for the commutator. For the
product use $P_j((A-A_*)v)=[P_j,A]v+(A-A_*)P_jv$ and (4).
Both statements hold on a slice with $E_t D_A(t)$ in place
of $K_A$. The integrated translation kernel has different powers
and is never used here.

## 4. Inverse maps and the ball

Multiplication by the maps in (1) and by $a_q^{\pm1}$ is bounded
in $X_{\gamma,\omega}$ by (6) and the constant values at zero.
Use successively $\partial_x q\mapsto w\mapsto\Theta\mapsto
\partial q\mapsto\partial_xq$ to give the cycle of inequalities.
For $j\ge1$,
$\mu_j\|P_jq\|_2\le2\|P_j\partial_xq\|_2$. The separate suprema
of four components and the supremum of their Euclidean array
are equivalent with absolute constants. For any $s_0\in J$ use
$$
 \omega_0\sup_J\|P_0q\|_2\le\omega_0\|P_0q(s_0)\|_2+
                 |J|\omega_0\sup_J\|P_0\partial_tq\|_2 .
$$
The last term is bounded by $C W_{\gamma,\omega}$ through (1).
The reverse follows by retaining the ball and spatial derivatives
in $H_{\gamma,\omega}$. Including the direct Bernstein inequality
and the solved row gives
$$
 \begin{aligned}
 W_{\gamma,\omega}&\simeq X_{\gamma,\omega}(\Theta)
  \simeq X_{\gamma,\omega}(\partial q)\simeq X_{\gamma,\omega}(\partial_x q),\\
 X_{r,\omega}(q)&\simeq H_{\gamma,\omega}
       \simeq\omega_0\|P_0q(s_0)\|_2+W_{\gamma,\omega}.
 \end{aligned}                                                      \tag{7}
$$
The same assertions hold on each slice using that slice for
$s_0$. For weight one the slice statement is equivalent to the
corresponding inhomogeneous Sobolev comparisons by Plancherel.
In particular $\|w(t)\|_{H^\gamma}\lesssim E_t$.

For necessity on a common interval take $F(0)=0$,
$q_{\rm t}(0)=\alpha h^{3/2}\psi(hx)$, $0<h<1$, $\psi$ real
Schwartz with unit $L^2$ norm and Fourier support in the unit ball.
For fixed small $\alpha$ the frame series gives exact graphs
on either half of $|t|\le(\log 2)/2$. Its degree $d$ term has
support $|\xi|\le dh$ by addition of supports, and $H^r$ norm
at most $C\alpha\,2^{-d/2}d^{-2}$. Thus
$\sup_J\|\partial_xq\|_{H^{r+1}}\lesssim\alpha h$ by summing
$dh(1+dh)$ times these bounds. The extra spatial order gives
$X_{\gamma,\omega}(\partial_xq)\lesssim\omega_0\alpha h$ even
with the suprema inside, by $\omega_j\le\omega_0\mu_j^{1-\gamma}$.
But $H_{\gamma,\omega}\ge\omega_0\alpha$. This defeats deletion
of the trace for every weight, uniformly in the time direction.

As a norm test only, put real smooth height bursts
$\alpha\mu_j^{-1-\delta}\zeta(\mu_j(t-t_j))f(\mu_jx)$ in
disjoint windows of length $\mu_j^{-1}$ for $m$ distinct large
indices. Take $\zeta$ smooth supported in $(-1/2,1/2)$, equal to
one at zero, and $f$ Schwartz supported in Fourier space near
the unit sphere with $(\chi(D)-\chi(2D))\partial_x f\ne0$.
Their total differential has $\sup_J\|q(t)\|_{H^r}\lesssim\alpha$
and $\mathcal I(J)\lesssim\alpha^2\sum_j\mu_j^{-2\delta}$ by
scaling, but $X_{r,1}(q)\gtrsim\alpha\sqrt m$ at the centers.
These compatible differentials need not satisfy the trace equation.
This checks only that the order of the norms requires proof.

## 5. Sharp gain on actual maps

Here and below for data in $|\xi|\le C\lambda$, $\lambda=2^j\gg1$,
of slope size $\simeq\alpha\ll1$ in $H^r$, use the frame series
on either half of $|t|\le c/\lambda$. The proof of that series
uses the common coefficient ball and the symmetric linearization
at zero for every admissible plane. The supports $\le C d\lambda$
and geometric decay in degree $d$ give $E\simeq\alpha$ and
$\sup_J\|q\|_{H^{r+1}}\lesssim\lambda\alpha$. The solved system
then gives $\sup_J\|\partial_tq\|_{H^r}\lesssim\lambda\alpha$
by its rational expansion and the algebra estimate from Fourier
convolution using $\|\widehat q\|_1\lesssim E_t$. Integrate each
block from zero, take its supremum, and use Minkowski in $\ell^2$
to obtain $X_{r,1}(q)\lesssim\alpha$. Thus $H_{\gamma,1}+
W_{\gamma,1}\lesssim\alpha$ by (7). Bernstein and (7) give
$\mathcal I(J)\lesssim\alpha^2\lambda^{-2\delta}$ by splitting
$B^2$ at $\lambda$ and using $H^{r+1}$ above it.

For data entirely in $|\xi|\simeq\lambda$ we also have
$$
 H_{\gamma,\omega}+W_{\gamma,\omega}\lesssim\omega_j\alpha .
                                                                    \tag{8}
$$
Indeed the conserved slope estimate in the current module gives
$\sup_J\|q\|_2\lesssim\alpha\lambda^{-r}$. In the slope norm
$X_{r,\omega}$ each term divided by $\omega_j\alpha$ is at most
$C(\mu_k/\lambda)^{r-\nu_-}$ for $k\le j$ and
$C(\lambda/\mu_k)^{1-\nu_+}$ for $k>j$, using $H^{r+1}$ for
the second. This proves (8) with all block suprema retained.

### A packet over a slowly varying slope

Set $R_p=|p|+\alpha$, $\eta=\alpha\lambda^{-\delta}$.
Use the low slope $q^L=\rho\,dt$, $\rho=\pm\alpha\psi(x)$
with sign chosen so $\rho(0)\ell_0\ge0$, $\psi(0)=1$, $\psi$
real Schwartz supported in frequency in $|\xi|<1/8$. At $x=0$,
$|U_L|\simeq R_p$ since $U_L=H_{q^L}(\ell+q^L)$ and
$|\ell|\simeq |p|$. Here subscript $L$ on a coefficient denotes
evaluation at $q^L$. The spatial rows of the defining system give
$U_L^{\rm sp}=(1-\rho U_L^0)\ell_{\rm sp}$. Choose a unit
$\Omega$ parallel to $\ell_{\rm sp}$ when nonzero, with sign
so $c=U_L^0+U_L^{\rm sp}\cdot\Omega$ satisfies $|c(0)|\gtrsim R_p$.
If $\ell_{\rm sp}=0$ any direction works. All the arguments below
also allow $\rho=0$ when $|p|\ge\alpha$.

Choose $f$ real Schwartz with two smooth nonnegative Fourier bumps
at $\pm b\Omega$, $b<1/2$ sufficiently close to $1/2$, supported
strictly inside $|\xi|<1/2$ and away from zero. Write
$\Pi=\chi(D)-\chi(2D)$. Its symbol equals one on $|\xi|=1$,
so it is uniformly positive on a collar. The bumps can be fixed
up to rotation so that
$$
 \mathcal B=\Pi((\partial_\Omega f)(\partial_\Omega^2 f)),\qquad
 \|\mathcal B\|_2\gtrsim1.
$$
Indeed use $\tfrac12\partial_\Omega((\partial_\Omega f)^2)$.
The two equal-sign interactions have fixed nonzero sign in the
convolution before the last derivative, in disjoint doubled bumps.
Opposite signs miss the output. Set at $t=0$
$$
 F=\eta\lambda^{-1} f(\lambda x),\qquad
 q_{\rm t}=\rho+V,\qquad V=\eta(\partial_\Omega f)(\lambda x),
 \quad h=q-q^L,\quad Z=(0,\Omega).
$$
These data meet the series hypotheses since
$\eta\lambda^{r-3/2}=\alpha$. They have $P_j\partial_xq=0$
and $h(Z)=V$, $h(U_L)=cV$ exactly, including transverse
derivatives of the profile.

For the low projection $Y_0Z=Z$. Its Gram increment is supported
in entry $00$, hence normalization fixes $Z$. All remaining
nonzero blocks are in a bounded number of annuli of size
$\simeq\lambda$. They are $O(\eta)$ in the algebra norm
$\|\,\cdot\,\|_\infty+\lambda^{3/2}\|\,\cdot\,\|_2$.
In each new $\Delta Y_l Z=-U_{s_l}q_l(Y_{l-1}Z)$, replacement
of $U_{s_l},Y_{l-1}Z$ by $U_L,Z$ leaves two high factors.
Each Gram change is $-a_{s_l}^2(q_l\circ Y_{l-1})^{\otimes2}$
by the tangent projection. Thus in this same norm,
$$
 eZ=Z-U_L V+O(\eta^2),\qquad a_q=a_L(1-cV)+O(\eta^2).
                                                                    \tag{9}
$$
The second expansion uses $d\log a_v[h]=-h(U_v)$.
Here $\|R\|_\infty\lesssim\alpha+\lambda\eta$ by the solved row,
$R(Z,Z)=\partial_\Omega V$ and
$R(Z,U_L)=c\partial_\Omega V+U_L^0\partial_\Omega\rho$.
Consequently $w_{ZZ}=a_L(1-3cV)\partial_\Omega V$ with
$L^2$ error $O(\eta^3\lambda^{-1/2}
 +R_p\alpha\eta\lambda^{-3/2})$. One $cV$ comes from $a_q$
and two from the slots. For $\Theta_{ZZ}$ the factor is
$1-cV$. Replacing $a_L,a_Lc$ by their values at zero costs
$C(R_p\alpha\eta+\alpha\eta^2)\lambda^{-3/2}$ by the profiles'
first moments and $|\partial_x a_L|\lesssim R_p\alpha$,
$|\partial_x c|\lesssim\alpha$.

Let $\mathcal V=\eta^2\lambda\mathcal B(\lambda x)$ and
$d_\lambda=R_p\eta^2\lambda^{-1/2}=R_p\alpha^2\lambda^{-\gamma-\delta}$.
The ratio of these errors to $d_\lambda$ is
$O(\eta/R_p+\alpha/(\lambda\eta)+\alpha/(R_p\lambda))
=O(\lambda^{-\delta})$. The constant linear term misses $P_j$.
The commutators below, contracted on $ZZ$, have the indicated
leading coefficients times $\mathcal V$ with error
$O_{L^2}(\lambda^{-\delta}d_\lambda)$.

| $A$ | actual $v$ | leading coefficient |
|---|---|---|
| $\mathsf F$ | $\partial_x q$ | $-3a_L(0)c(0)$ |
| $\mathsf T$ | $w$ | $2a_L(0)c(0)$ |
| $\mathsf G$ | $w$ | $3c(0)$ |

Indeed $\|P_jw\|_2\lesssim d_\lambda$ in every entry by (5)–(6)
on the forward map and $P_j\partial_xq=0$. Also
$\vartheta Z=Z+O(R_p\eta)$ by (9), and $P_jR_{ZZ}=0$.
Thus subtract $(P_jw)_{ZZ}$ from $(P_j\Theta)_{ZZ}$ for the
second row and subtract $a_L^{-1}(P_jw)_{ZZ}$ from zero for the
third, with errors $O_{L^2}(R_p\eta d_\lambda)$. Freezing $a_L^{-1}$
on the leading output costs $O(R_p\alpha d_\lambda/\lambda)$.
This proves simultaneous lower bounds $c_*d_\lambda$ with
$c_*>0$ uniform over planes. In particular no gain larger than
$\delta$ works for the actual maps uniformly in the weights,
already when $\omega=1$. On any fixed nonzero tilt use
$\alpha\le|p|$, omit $\rho$, and apply (8) to see sharpness
for each weight individually.

Single-slot tests follow as well. With $\vartheta=I_4+D$,
$\mathsf T w=w+D^Tw+wD+D^TwD$. The commutator of the last map
costs $O_{L^2}(\delta_p^2\alpha\lambda^{-\gamma-\delta})$ by
the $H^r$ algebra bound, (4) and the proof of (5).
The two linear terms agree on $ZZ$ by symmetry. Thus the
right-slot action of $\vartheta$ contributes $a_L(0)c(0)\mathcal V$
to this accuracy plus the previous error. The right-slot action
of $e$ has the opposite leading sign by inversion. Since
$a_*\mathsf G=\varrho_q\mathsf T$, subtraction gives for
$\varrho_q w$ the leading coefficient $(3a_*-2a_L(0))c(0)$
by the same product remainder bound. These survive for small
$\alpha$, including at zero tilt.

### Arbitrary input versus actual input at zero tilt

For arbitrary test fields all these lower bounds hold with
$X_{\gamma,\omega}(v)\lesssim\omega_j\alpha$ for every weight and
every plane. Retain $\rho$, but take $v=\partial_x h$ for
$\mathsf F$, and $v=\mathsf F(0,I_4)\partial_xh$ for the other
maps, fixed at their face values throughout $J$. Their support
is at $\lambda$. The removed low input or its constant image
is in the ball and costs $O(K_A\alpha\lambda^{-1-\gamma})$
in (5). The other removed part of $w$ is
$(\mathsf F-\mathsf F(0,I_4))\partial_xq$ of $H^\gamma$ size
$O(\delta_p\alpha)$ by the slice product estimate. Its cost
in (6) is $O(\delta_p d_\lambda)$. Thus the lower bounds persist.

For actual inputs a stronger result holds at $p=0$ and
$\omega_j=\mu_j^{-\gamma}$. Set
$D=X_{0,1}(\partial_xq)\simeq X_{0,1}(w)$ by (7) and
$\theta=\delta/\gamma$. Then
$$
 \sup_J S(t)\lesssim E^{1-\theta}D^\theta,\qquad
 \|(\mu_j^{2\delta}\sup_J\|[P_j,A]v\|_2)_j\|_{\ell^2}
       \lesssim E^2 D .                                           \tag{10}
$$
Here $A$ is any specified geometric map with the actual input
as above. On a slice $d_k\lesssim\min(\mu_k^{1/2}D,\mu_k^{-\delta}E)$,
including $d_0\lesssim D$ by Fourier Cauchy–Schwarz with
$|\xi|^{-1}\in L^2(|\xi|\le2)$. Sum at $\mu_k^\gamma=E/D$
to get the first inequality. For $D\ge E$ use $S\lesssim E$.
By (4)–(6) with $D_A(t)=S(t)$, the individual commutator
at index $j$ costs
$$
 C E\sup_J S(t)\min(\mu_j^{-\delta}D,\mu_j^{-\gamma-\delta}E).
$$
The first estimate uses the weighted norm and the second the
unweighted **slice** bound $\|v(t)\|_{H^\gamma}\lesssim E$.
After multiplication by $\mu_j^{2\delta}$ the geometric square
sum of the minimum is $\lesssim E^\theta D^{1-\theta}$ by the
same split, proving (10). Vanishing $D$ is immediate.

For sharpness of (10) take $p=0$, $F(0)=0$ and
$q_{\rm t}(0)=V=\eta f(\lambda x)$ with the two bumps now near
$\pm\Omega/3$. Then $P_jV=0$ and
$\|P_j(V^2\partial_\Omega V)\|_2\gtrsim\eta^3\lambda^{-1/2}$
by the isolated triple bump of $\tfrac13\partial_\Omega(V^3)$.
All spatial columns are fixed by every projection on this face.
The future column is $(1-V^2)^{-1/2}\partial_t$, and
$$
 w_{0\Omega}=(1-V^2)^{-1}\partial_\Omega V,\qquad
 \Theta_{0\Omega}=(1-V^2)^{-1/2}\partial_\Omega V .
$$
Thus the leading coefficients of the three commutators in the
table on $0\Omega$ are $1,-1/2,-1$, respectively, with errors
$O_{L^2}(\eta^5\lambda^{-1/2})$. For a single right slot use
$\Omega0$ and expand $e_0^0$, its reciprocal and $\varrho_q$,
whose quadratic coefficients are $1/2,-1/2,-1/2$.
By (8), $D\lesssim\alpha\lambda^{-\gamma}$, and
$\lambda^{2\delta}\eta^3\lambda^{-1/2}=\alpha^3\lambda^{-\gamma}$.
This proves optimality. Uniform sharpness over weights cannot
by itself assert sharpness for every fixed weight on actual data.

## 6. The absolute commuted source

Write $H=H_{\gamma,1}$ in this section,
$D_j=\sum_l\min(1,\mu_l/\mu_j)b_l$ and
$C_{j,b}=m^{ca}[P_j,e_c^\alpha]\partial_\alpha w_{ab}$.
Summing the diagonals with decays $1-\gamma$ and $\gamma$ gives
$\|(\mu_j^\gamma D_j)_j\|_{\ell^2}\lesssim H$.
We obtain the two bounds
$$
 \|[P_j,e_c^\alpha]\partial_\alpha w\|_2
 \lesssim \min\big(\delta_p\mu_j^{1-\delta}D_j,\,
          (|p|+B)B\mu_j^{1/2-\gamma}H\big)                       \tag{11}
$$
even with a fixed derivative index. The second bound implies
a loss of at most $\mu_j^{1/2}$ in (L17.4) on the horizontal
plane. We test that loss below.

First $\|\partial q\|_3\lesssim E_t$ by summing
$\|\partial_xq_l\|_3\lesssim\mu_l^{-\delta} f_l$ and using the
solved row. The same bound holds for the actual derivatives of
$s_l$ by uniform $L^3$ boundedness. In the frame recurrence
for $\mathbf D^{s_l}_\alpha Y_l$ the inhomogeneous terms have
$L^3$ norm $\lesssim d_l E_t$, by the two products in the frame
module, eq:frame-recurrence. Bounded transition products and
normalization give $\|\mathbf D e\|_3\lesssim E_t S(t)$ by
eq:frame-normalization. Subtracting the Christoffel term gives
$\|\partial e\|_3+\|\partial\mathsf F\|_3\lesssim\delta_p$ for
all four derivatives.

At fixed time let $M=\mu_j$ and $K(x,y)$ satisfy
$$
 |K|\le A H_M(x-y),\quad
 |\partial_y K|\le A H_M(x-y)(M+\beta(y)),\quad
 H_M(z)=M^3(1+M|z|)^{-6},\quad\|\beta\|_3\le1 .
$$
Then $\|K\partial_\alpha w\|_2\lesssim A M D_j$ for integration
in $dy$. Indeed write $w=\mathsf F\partial_xq$.
For $l\le j$ use $L^3L^6$ on $(\partial_\alpha\mathsf F)\partial_iq_l$
and $\|\partial_i\partial_\alpha q_l\|_2\lesssim\mu_l b_l$.
For $l>j$ integrate just $\partial_i$ by parts in
$K\mathsf F\partial_i\partial_\alpha q_l$. A derivative on
$\mathsf F$ or the $\beta$ term costs $A M b_l$ by
$L^3L^2\subset L^{6/5}$ and $\|H_M\|_{3/2}\lesssim M$.
The remaining term costs the same by $\|H_M\|_1\lesssim1$.
An auxiliary spatial cutoff of radius $R$ incurs $O(A b_l/R)$,
which vanishes. This calculation includes $\partial_t q_l$ with
no transfer of a time derivative to the kernel.

Take the kernel of $P_j$ times $e_c^\alpha(y)-e_c^\alpha(x)$.
Its size and derivative on the convolution factor admit
$A=C\delta_p M^{-\delta}$ by (4) and Schwartz decay.
For the derivative on the frame, (3)–(4) and Bernstein give
$$
 \|\partial_x\mathsf S_j e\|_\infty\lesssim\delta_p M^{1-\delta},
 \qquad \|\partial_x(e-\mathsf S_j e)\|_3\lesssim\delta_p M^{-\delta}
$$
by summing $\mu_l^{1-\delta}$ below $M$ and $\mu_l^{-\delta}$
above. Normalize the last absolute derivative by $A$ for $\beta$.
This proves the first bound of (11), including zero by triviality
when $\delta_p=0$.

For the second, use $S(t)\lesssim B(t)$ and (2) to sum
$\min(1,\mu_l|z|)d_l\lesssim B |z|^{1/2}$ by Cauchy–Schwarz
with the weights $\mu_l^{1/2}$. Thus
$[e]_{C^{1/2}}\lesssim (|p|+B)B$. The preceding kernel bound
with $A=O(1)$ applied to the plain projection gives
$\|P_k\partial_\alpha w\|_2\lesssim\mu_k D_k
\lesssim\mu_k^{1-\gamma}H$. For $k\le j+3$ use the commutator
moment of order $1/2$ and sum this bound. For $k\ge j+4$
only frame blocks near $k$ enter, with supremum at most
$C(|p|+B)B\mu_k^{-1/2}$ by their mean zero. Sum
$\mu_k^{1/2-\gamma}$ over these $k$. Both sums give the
second bound of (11).

### Fixed nonzero tilt, including the output ball

On the initial face take $F=0$, $q_{\rm t}=V_0$.
Write $\kappa=\ell_0$,
$r'=\ell_{\rm sp}$, $c_0'=1-|r'|^2=1/(1+|p_{\rm sp}|^2)$,
$D(V_0)=1-2\kappa V_0-c_0' V_0^2$. Every spatial column is fixed by
projection and normalization since every block is parallel to
$dt$ and Gram increments have only a $00$ entry. Therefore
$$
 e_i=\partial_i,\quad e_0=E_0(V_0)=D(V_0)^{-1/2}(1,-V_0 r'),\qquad
 E_0'(V_0)=D(V_0)^{-3/2}(\kappa+c_0' V_0,-(1-\kappa V_0)r').
                                                                    \tag{12}
$$
Here $D=\varrho_q^2=n^2$ on the face,
$w_{00}=w_{ih}=0$ by the spatial Hessian and trace, and
$w_{0h}=a_*D^{-1}\partial_h V_0$. Only the term $- [P_j,e_0^\alpha]
\partial_\alpha w_{0b}$ survives. At $\lambda=\mu_j$ assume
$\|V_0\|_{H^r}\lesssim\alpha$ and Fourier support in $|\xi|\le C\lambda$.
Then
$$
 \begin{aligned}
 \partial_t w_{00}&=a_*\Delta V_0+O_2(\alpha^2\lambda^{1-\gamma}),
 &\partial_x w_{00}&=0,\\
 \partial_t w_{0h}&=O_2(\alpha^2\lambda^{1-\gamma}),
 &\partial_i w_{0h}&=a_*\partial_i\partial_h V_0
                         +O_2(\alpha^2\lambda^{1-\gamma}).
 \end{aligned}                                                      \tag{13}
$$
The errors are in $L^2(dx)$. Differentiate (1). Derivatives
on $\mathsf F$ cost $O(\alpha)$ in $L^3$ and
$\|\partial_xq\|_6+\|\partial_x^2q\|_2\lesssim\alpha\lambda^{1-\gamma}$
by summing the input blocks. In the other factor replace
$\partial_tq$ by its flat solved row before differentiating
spatially, with error bounded by the same products and
$O(\alpha)\|\partial_x^2q\|_2$. Freeze $\mathsf F$ at zero
with the same cost. The flat rows are exactly those displayed.
This retains the time derivatives of the changing columns.

First take $V_0=d f(\lambda x)$, $d=\alpha\lambda^{-\delta}$,
$f(y)=\psi(y)\cos(Ry^i)$ where $\widehat\psi$ is smooth real
even supported in the unit ball and positive in its interior.
Take $|r'_i|$ maximal, $R>8$ fixed large. The series argument
above works also for $\lambda=1$. Since $P_j V_0=0$, (12)–(13)
give
$$
 C_{j,0}=-a_*\kappa P_j(V_0\Delta V_0)+O_2(d^3\lambda^{1/2}),\quad
 C_{j,i}=a_*P_j(V_0\,r'\cdot\partial_x\partial_i V_0)
                         +O_2(d^3\lambda^{1/2}).                 \tag{14}
$$
For this error replace $\alpha$ by $d$ in the coefficient and
$L^3$ estimates used for (13), using the scaling bounds
$\|\partial_xq\|_3+\sum_l d_l\lesssim d$,
$\|\partial e\|_3\lesssim d$ by the same recurrence, and
$\|\partial_x^2q\|_2+\|\partial_xq\|_6\lesssim d\lambda^{1/2}$.
In scaled variables the multiplier is $\Pi$, or $\chi(D)$
for $j=0$. Both pass a nonzero part of $\psi^2$ near the unit
sphere. The doubled carrier misses the output. The surviving
products are the projections of
$(\psi\Delta\psi-R^2\psi^2)/2$ and
$(\psi\,r'\cdot\partial\partial_i\psi-R^2r'_i\psi^2)/2$.
The $R^2$ terms dominate for large fixed $R$, since
$|r'_i|\ge|r'|/\sqrt3$. Thus for each $p\ne0$ and sufficiently
small $\alpha$ depending on $p$,
$$
 \lambda^\gamma\|C_j(0)\|_2\gtrsim_p\alpha^2\lambda^{1-\delta},
 \qquad B(0)^2 H\lesssim \alpha^3\lambda^{1-2\delta}.
$$
This diverges in ratio at each fixed output as $\alpha\to0$
and at fixed small $\alpha$ as $j\to\infty$.

### A test including zero tilt

Now set $V_0=\rho+V$ with the signed low profile of Section 5,
$M=\lambda^{(1+2\gamma)/3}$ and
$$
 V=d\psi_1(Mx)\cos(b\lambda x^i),\qquad
 d=\alpha\lambda^{-1/2},
$$
where $\psi_1$ is nonzero real Schwartz with Fourier support in
the unit ball. Fix $b<1/2$ with $2b$ in the positive collar of
the symbol of $\Pi$, and choose $i$ as above. Thus $M/\lambda\to0$
uniformly, $P_j V_0=0$ for large $\lambda$ and
$d M^{-3/2}=\alpha\lambda^{-1-\gamma}$.
The exact graphs have $H\lesssim\alpha$ on the series interval.
At the face $B^2\lesssim\alpha^2+\lambda d^2\lesssim\alpha^2$.

Put $R_p=|p|+\alpha$. The commutator with $E_0(\rho)$ has
$L^2$ operator norm $O(R_p\alpha/\lambda)$ by the first kernel
moment. In $E_0(V_0)-E_0(\rho)$ the linear term is $E_0'(\rho)V$
of size $O(R_p d)$ with $O(d^2)$ error in supremum.
Thus (13) gives the leading terms
$$
 -a_* (E_0^0)'(\rho(0))P_j(V\Delta V),\qquad
 -a_* (E_0^{\rm sp})'(\rho(0))\cdot P_j(V\partial_x\partial_iV).
                                                                    \tag{15}
$$
The errors in $L^2$ divided by $R_p d\alpha\lambda^{1-\gamma}$
are bounded by
$$
 C\left(\alpha+\frac{\alpha}{\lambda d}+
            \frac d{R_p}+\lambda^{\gamma-1}+\frac{\alpha}{R_p M}\right).
$$
These terms come respectively from (13), the low commutator,
the quadratic Taylor remainder, the low Hessian, and freezing
$E_0'(\rho)$ on the high product by its first moment.
The $A P_j$ part on the linear Hessians is zero by support.
The products in (15) pass their doubled modulations and lose
the mean. In $L^2$ the leading term for $\Delta$ or
$\partial_i^2$ has size $\gtrsim b^2\lambda^2 d^2 M^{-3/2}$,
since the two doubled bumps are disjoint inside the collar.
Derivatives on the envelope, including the mixed derivatives,
cost a relative $O(M/\lambda)$. By (12), the sign choice and
$c_0'\gtrsim1$, the larger of the time and selected spatial
derivative coefficients is $\gtrsim R_p$. Consequently for
uniformly small $\alpha$ and large $\lambda$,
$$
 \lambda^\gamma\|C_j(0)\|_2\gtrsim R_p\alpha^2\lambda^{1/2},
 \qquad B(0)^2 H\lesssim\alpha^3 .                                 \tag{16}
$$
For both tests continuity preserves the lower bound and the
upper bound on $B^2$ up to fixed factors on a sufficiently
short subinterval with zero as either face. Restriction can
only decrease $H$. Integrating there disproves (L17.4).
At $p=0$ the factor $\lambda^{1/2}$ in (11) relative to
$B^2 H$ is therefore sharp. At each fixed output it still
gives a finite horizontal bound.

## 7. Mass changes and boundary

For $G_b=(P_jw_{ab})\vartheta^a$ in the dual coframe,
$\widehat G=P_jw$. The source and field increments in the
translations module give $\|P_jw\|_2\lesssim D_j$ and
$\|P_j\mathcal S\|_2\lesssim B^2D_j$ by using the smaller
of the value and one derivative divided by $\mu_j$ on annuli,
and the value for the ball. The scalar equation has projected
trace $P_j(m^{ca}e_c w_{ab})-C_{j,b}$ and the analogous
difference of two commutators in the curl. The one-form trace
subtracts $m^{ca}G_b(\mathbf D_{e_c}e_a)$ and the curl subtracts
$G_b([e_c,e_a])$. These cost $\lesssim B^2D_j$ by the full
frame bound. In particular the projected scalar source cannot
cancel the large absolute norm on the tests. Yet its scalar
commutator enters a signed stress identity paired with the
projected fields. A lower bound for its norm gives no lower
bound for a mass change.

Apply eq:cur-one to the array in both directions. The mass
uses $2\sum_b\int S[G_b](T,e_0)d\mu_g$ with the actual shift
and $n\,d\mu_g=\varrho_q\,dx$. By (11), for $s,t$ bounding $I$,
$$
 \left|\|P_jw(t)\|_2-\|P_jw(s)\|_2\right|
 \lesssim\big(\delta_p+\mathcal I(I)+
                  \delta_p|I|\mu_j^{1-\delta}\big)D_j .
$$
For $|J|\mu_j^{1-\delta}\le1$ take the supremum separately
and square sum with $\mu_j^\gamma$. This gives the bound
$C(E_{s_0}+(\delta_p+\mathcal I(J))H)$ by (7) and the diagonal
sum before (11). For longer intervals that absolute majorant
contains $\mu_j^{\gamma+1-\delta}D_j\ge\mu_j^{1/2}\mu_l b_l$
for any fixed $l\le j$. Subdivision at this scale costs
$\lceil|J|\mu_j^{1-\delta}\rceil$ pieces per index. The first
remaining step for later modules, under $\mathcal I(J)\le1$, is
$$
 \left(\sum_{|J|\mu_j^{1-\delta}>1}
      \mu_j^{2\gamma}\sup_J\|P_j w(t)\|_2^2\right)^{1/2}
 \stackrel{?}{\lesssim} E_{s_0}+(\delta_p+\mathcal I(J))H .
$$
No chord propagation, construction for rough data, stability,
uniqueness or unweighted endpoint theorem follows from this module.

## Versions and review status

SHA-256 prefixes identify the local files used. This note awaits
independent review, including (10) and the horizontal test (16).

| File | Locators | Version |
|---|---|---|
| [Card](L17.md) | (L17.1)–(L17.4) | EA4E58DC4F42 |
| [Notation](../notes/notation.md) | Chart and spatial blocks | F19C3033D2F3 |
| [Frame](../tex/frame.tex) | eq:frame-chart, eq:frame-solved, eq:frame-definition, eq:frame-recurrence, eq:frame-normalization, Lemma 1, sec:frame-series | B24472725A08 |
| [Source](../tex/source.tex) | eq:src-solved, eq:src-slots, eq:src-form | 002E316EA05A |
| [Translations](../tex/translations.tex) | eq:tr-source, eq:tr-increment, eq:tr-weighted | 1738BD775796 |
| [Current](../tex/current.tex) | eq:cur-one, eq:cur-div, eq:cur-slope, sec:cur-ball | 726E074326D3 |
| [Earlier spatial argument](L1-02-reconstruction.md) | (B1)–(B15) tested | 3A8E1E07937E |
| [Earlier result](L1-04-result.md) | (2), (4)–(11) tested | C6F2E0B6C6CA |
