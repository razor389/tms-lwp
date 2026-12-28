# L31-02 · Strong limits, time rows and comparison

26 December 2026 · [Card](L31.md) · [Conventions](../notes/notation.md)
· Independent derivation for review

**Conclusion.** (L31.1) and (L31.2) hold. On a fixed plane the
smooth map has a unique continuous extension to the stated traces.
The negative comparison uses cancellation of the **difference**
at low frequency. The physical ball inequalities pass with the
two planes held separately fixed. Uniqueness among arbitrary
distributional competitors is outside this calculation.

## 1. Data and uniform choices

Use $X=(\tau,z)$, $m=\operatorname{diag}(-1,1,1,1)$,
$Q(P)=1+m^{-1}(P,P)$ and $|p|\le A_1$, $Q_p=Q(p)\ge q_1>0$.
With $p'$ the spatial part, set
$$
 D_p=(I_3+p'p'^T)^{1/2},\quad n_p=\sqrt{Q_p}/\det D_p,\quad
 \beta_p=p_{\rm t}D_p^{-2}p',\quad
 y=C_pX=(n_p\tau,D_p(z+\beta_p\tau))=(t,x).
$$
Write $\phi=c_0+p\cdot X+F(y)$, $q=dF$, $P=p+C_p^Tq(y)$.
All estimates use positive component norms in $dx,dt$ on
$I=[-1,1]$ unless transferred to $dz,d\tau$. This chart preserves
the slices. Use the spatial multipliers
$\mathsf S_j=\chi(D_x/2^j)$, $D_x=-\mathrm i\partial_x$,
$\mathsf S_{-1}=0$, $P_j=\mathsf S_j-\mathsf S_{j-1}$,
$\mu_j=2^j$, with the fixed real even profile of L27.
Every sum starts at the ball $j=0$ unless restricted.

Fix finite $a\ge5/3$, $\gamma=\min(a-1,3/4)$, $r=1+\gamma$,
$\Delta=\gamma-2/3$, $\vartheta=2\gamma-1$.
Use $X_b,Z_I,\mathcal I,\mathcal M_\gamma$ exactly as on the card,
in particular separate time suprema before sequence norms. For
real $v=(F_1,\partial_x F_0)$ put $e=\|v\|_{H^r}$ and
$$
 \begin{aligned}
 Z(v)&=\|(\sqrt{1+j}\,\mu_j^{5/3}\|P_jv\|_2)_j\|_{\ell^6},\\
 A_\gamma(v)&=e+\mathbf1_{\Delta=0} Z(v),\qquad
 \varepsilon_\gamma=
 \begin{cases}\sqrt\Delta&\Delta>0,\\1&\Delta=0.\end{cases}
 \end{aligned}
$$
Require $A_\gamma(v)\le c\varepsilon_\gamma$, with convergence
in $H^a$ and additionally in $Z$ of the difference at equality.
Omit $Z,Z_I$ in the strict case. Take $c$ below the thresholds
of L25, L27 and all three lemmas of L29, reduced for L30 as in
§6. These choices use the plane bounds and fixed profiles only.
Constants have the same dependencies, with orders and gap losses
indicated separately. All final bounds are uniform in the smooth
approximants, higher norms, frequency cutoffs and time direction.

The trace space is complete on this closed set. A Cauchy sequence
has an $H^a$ limit with curl-free spatial row. At equality pass
each finite weighted sum for a difference against a fixed sequence
member, then increase the finite set. This gives convergence in
$Z$ and preserves the threshold. A curl-free $v_{\rm sp}$ has
the primitive with Fourier transform
$-\mathrm i\xi^T\widehat v_{\rm sp}/|\xi|^2$. This is in $L^1_\xi$
by Cauchy–Schwarz since $|\xi|^{-1}\langle\xi\rangle^{-a}\in L^2$
in three dimensions. The spatial derivative is $v_{\rm sp}$ by
the curl relation away from zero and equality a.e. Any other
distributional primitive differs by a constant. We obtain a
continuous choice in the uniform norm, also for the first spatial
derivatives by $H^a\subset L^\infty$.

For density use $J_m=\eta(D_x/2^m)$ with a separate real even
smooth compact profile, $0\le\eta\le1$, identically one on the
unit ball. Apply it to $F_0,F_1$ and hence to $v$. It preserves
constants, gradients and the closed thresholds by Plancherel on
each block. It gives $H^\infty$ slopes and converges by dominated
convergence in $H^a$, also in $Z$ when imposed, and on $P_0 F_0$
when finite in $L^2$. A bound $\|\chi\|_\infty\le1$ for the
given block definition was never assumed. We solve the exact
equation anew for smoothed data.

## 2. Output tails and the time derivative

First work on a smooth solution of L27 Lemma 4. Put
$d_l(b)=\mu_l^b\|P_lv\|_2$. For $k=\lceil a\rceil+1$,
L29 eq:cmp-uniform gives
$$
 \sum_{j\ge L}\mu_j^{2a}\sup_I\|P_jq\|_2^2
 \lesssim_a \sum_{l\ge L}d_l(a)^2+
         \sum_{l<L}2^{-2(k-a)(L-l)}d_l(a)^2 .                   \tag{1}
$$
Thus $X_a(q)\lesssim_a\|v\|_{H^a}$ and splitting the second sum
at $L/2$ gives uniformly vanishing tails on any Cauchy family.
The comparison behind (1) gains $(\mu_j/\mu_l)^2$ in squared
cost on $l>j$ even for $j=0$. Initial Plancherel uses bounded
overlap and $\sum P_l=1$.

For $K$ in either closed half $J$, use L25 eq:cnt-sizes with
$\sigma=1/2$. Set
$$
 \begin{aligned}
 b_l(K)&=\mu_l\sup_K\|P_lq\|_2+
                   \sum_{\alpha=0}^3\sup_K\|P_l\partial_\alpha q\|_2,\\
 D_j(K)&=\sum_l\min(1,\mu_l/\mu_j)b_l(K),\qquad c_j(K)=\mu_j^\gamma D_j(K),\\
 C_j^2&=\sum_{l\ge0}2^{-|j-l|/4}d_l(r)^2,\qquad
 z_j=\sqrt{1+j}\,\mu_j^{-\Delta}C_j .
 \end{aligned}
$$
L27 gives the required small slope and mass at most one on $J$.
L25 eq:cnt-prop based at zero, with the $l=j$ summand retained,
gives in particular
$$
 \mu_j^\gamma b_j(K)\le c_j(K)\le c_j(J)\lesssim C_j .
                                                                    \tag{2}
$$
This includes the time row $\partial_t q$ before any limit.
Take the sum of the two half bounds for suprema on $I$. We have
$\|C\|_{\ell^2}\lesssim e$, with the tail estimate
$$
 \|\mathbf1_{j\ge L} C\|_{\ell^2}^2
 \lesssim\sum_{l\ge L/2}d_l(r)^2+2^{-L/8}e^2.
$$
For $\Delta>0$, $\|\mathbf1_{j\ge L} z\|_6\lesssim
\Delta^{-1/2}\|\mathbf1_{j\ge L} C\|_2$ by the supremum of
$\sqrt{1+j}\,2^{-j\Delta}$. Here and below subscripts on
sequences denote sequence norms. At equality set
$w_l=\sqrt{1+l}\,d_l(r)$. Then
$$
 z_j^2\le\sum_l(1+|j-l|)2^{-|j-l|/4}w_l^2,\qquad
 \|\mathbf1_{j\ge L}z\|_6^2\lesssim
 \|\mathbf1_{l\ge L/2}w\|_6^2+(1+L)2^{-L/8} Z(v)^2 .             \tag{3}
$$
Use convolution on $\ell^3$. This proves $Z_I(q)\lesssim Z(v)$
and its tail estimate, also with one less derivative of weight
for $\partial q$. All tails in (1)–(3) vanish uniformly for a
Cauchy family at fixed $a$ by approximation by finitely many
traces in the initial topology.

For any two smooth traces at this plane write $[q]=q^1-q^0$
and similarly for other fields. L29 eq:cmp-energy gives
$\sup_I\|[q]\|_2\lesssim\|[v]\|_2$. This controls any finite
set of blocks. Combining with (1)–(3) proves the Cauchy property
in $X_a$ and, at equality, in $Z_I$. By spatial Plancherel
$\sup_I\|q\|_{H^a}\lesssim_a X_a(q)$, so we have a limit in
$C(I,H^a)$ and uniform convergence in $(t,x)$.
To identify the derivative, use L27 eq:sm-solved with
$H_w=C_p(m+P_w\otimes P_w)^{-1}C_p^T$, $P_w=p+C_p^Tw$,
$$
 \partial_t q=\mathsf A^i(q)\partial_i q,\qquad
 \mathsf A^i(w)=
 \begin{pmatrix}
 -2H_w^{0i}/H_w^{00}&-H_w^{ij}/H_w^{00}\\
 \delta_l^i&0
 \end{pmatrix}.
                                                                    \tag{4}
$$
The full inverse and the factor two account for both mixed
rows. The coefficients are smooth on a fixed convex ball,
$-H^{00}\ge1/2$. At each time
$$
 \|\partial_t[q]\|_2\lesssim\|\partial_x[q]\|_2+
                 \|[q]\|_\infty\|\partial_x q^0\|_2 .
$$
The right side tends to zero uniformly on Cauchy pairs. Time
integration now identifies a $C^1(I,L^2)$ limit satisfying (4),
with one-sided derivatives at the faces. Finite derivative blocks
converge in $C(I,L^2)$. Their tails in (2) prove strong convergence
in $X_\gamma(\partial_{t,x}\,\cdot)$ with bound $Ce$, hence also
in $C(I,H^\gamma)$ for these derivatives. In particular
$\partial_t q(0)=\mathsf A^i(v)\partial_i v$.

## 3. Uniformity on short intervals

For $K\subset J$, $0<h=|K|\le1$, set $X=\mathcal I(q,K)$,
$X_j=\mu_j\|P_jq\|_{L^2_K L^\infty_x}^2$. L25 eq:cnt-opt and
eq:cnt-block, already including both signs and the observation
on each piece, give for $j\ge1$
$$
 N_j\lesssim1+\mu_j^{1/3}R_j,\quad
 \|R\|_{3/2}\lesssim h^{1/3}X^{2/3},\quad
 X_j\lesssim \mu_j^{-\vartheta} C_j^2 N_j
                      \log(1+\mu_jh/N_j).
$$
Each graph and interval uses its own count. With
$\mathcal W(y)=y^{-\vartheta}\log(1+y)$, the constant count gives
$h^\vartheta\mathcal W(\mu_j h)C_j^2$. The excess costs $R_j z_j^2$
since $1/3-\vartheta=-2\Delta$ and $\log(1+\mu_jh)\lesssim1+j$.
Write
$$
 D(v)=e^2+
 \begin{cases}
 \Delta^{-3}e^6&\Delta>0,\\
 Z(v)^6&\Delta=0.
 \end{cases}
$$
By L27 eq:sm-common $X\lesssim h^\vartheta D(v)$,
$D(v)\lesssim c^2+c^6$. Hölder on the restricted sum gives
for $L\ge1$
$$
 h^{-\vartheta}\sum_{j\ge L}X_j
 \lesssim\sum_{j\ge L}\mathcal W(\mu_jh) C_j^2+
 h^{(1-\vartheta)/3}D(v)^{2/3}
                  \|\mathbf1_{j\ge L}z\|_6^2 .                    \tag{5}
$$
The exponent $1/3+2\vartheta/3-\vartheta$ applies to the
**squared** norm. $\mathcal W$ is uniformly bounded. For a Cauchy family
the right side tends to zero uniformly in $K$, by (2)–(3).
For $0\le j<L$, Bernstein and L29 give
$$
 h^{-\vartheta}\sum_{j<L}\mu_j
       \|P_j[q]\|_{L^2_K L^\infty_x}^2
 \lesssim h^{1-\vartheta}2^{4L}\|[v]\|_2^2 .
$$
Take $L$ first. The two tails of a difference cost at most
twice their sum in squared norm. A crossing interval splits
at zero with $h_-^\vartheta+h_+^\vartheta\le
2^{1-\vartheta}h^\vartheta$ and $h_-^b+h_+^b\le h^b$ for
$b\ge1$. These arguments prove (L31.1) for all intervals.
For convergence to the limit pass finite blocks by Bernstein
against each fixed approximant, then take increasing sums and
the supremum. This proves strong convergence in $\mathcal M_\gamma$.
L27 and splitting give
$$
 \mathcal I(q,K)\lesssim h^\vartheta e^2+
 \begin{cases}
 \Delta^{-3}h^{1+6\Delta}e^6&\Delta>0,\\
 h Z(v)^6&\Delta=0 .
 \end{cases}                                                       \tag{6}
$$
There is no uniform replacement of the *displayed strict
majorant* by $C h^\vartheta e^2$ at $e=c\sqrt\Delta$ as
$\Delta\downarrow0$. The ratio of the second term to the first
at $h=1$ is $c^4/\Delta$. The bound suffices for (5).

Interleaving two smooth sequences with the same limiting trace
gives independence. The estimates (1)–(6) pass by finite sums
and limits. The low-block comparisons and the same tail argument
therefore work for converging constructed data. Equivalently,
approximate each datum and its already constructed output within
$1/m$ in their respective norms and apply the smooth Cauchy
result to this diagonal sequence. This proves continuity in all
the asserted norms, including the weighted time traces by finite
blocks. The triangle inequality gives continuity of
$h^{-\vartheta/2}\mathcal I(q,K)^{1/2}$ uniformly in $K$.

**Failed shortcut.** A whole-half tail $T_L=o(1)$ only gives
$h^{-\vartheta}T_L$ on a short interval. For one annulus the
slice estimate contributes at most $(\mu_j h)^{1-\vartheta}$
times its squared $X_r$ size. Both bounds can be insufficient.
For a numerical test fix $a=r$, $\lambda=2^j$, $d=j^2/\lambda$,
$\delta=j^{-(1-\vartheta)}$. Take a real annular Schwartz
profile $\Psi$ with nonzero projected gradient and a smooth
compact function $\zeta$ equal to one on $[0,1]$. Use the slope
of the height
$$
 \epsilon\delta\lambda^{1/2-r}\Psi(\lambda x)\zeta(t/d).
$$
Its $X_r$ and derivative $X_\gamma$ norms cost $O(\epsilon\delta)$
since $d^{-1}\le\lambda$. Even the weighted size at equality
is $O(\epsilon\sqrt{1+j}\,\delta)=o(1)$. Whole-half mass costs
$O(\epsilon^2\delta^2\lambda^{1-\vartheta}d)
=O(\epsilon^2 d^\vartheta)$, but the mass on $[0,d]$ divided
by $d^\vartheta$ is comparable to $\epsilon^2$. One can add
the same fixed nonzero low spatial profile of size $\epsilon$
to each height. The single-field bound $O(\epsilon^2 h^\vartheta)$
then holds with comparable initial norm since the pulse costs
$O(\epsilon^2d^\vartheta\min(1,h/d))$. This test preserves curl.
It only tests the two inequalities and does not solve the graph
equation. The restricted count leading to (5) supplies additional
information.

## 4. Equation, initial traces and height

For the physical equation and its expression in the same
foliation put
$$
 \begin{aligned}
 a_w&=Q(P_w)^{-1/2},&
 \mathcal P(w)&=C_p a_w m^{-1}P_w,&
 d_w\mathcal P(w)&=a_w H_w,\\
 \mathbf g&=H_q^{-1},&
 T&=-nH_qdt,\quad n=(-H_q^{00})^{-1/2},&
 dV_{\mathbf g}&=(a_0/a_q)\,dt\,dx=n\,dt\,d\mu_g .
 \end{aligned}
$$
Indeed the derivative of $Q^{-1/2}m^{-1}P$ is
$Q^{-1/2}(m^{-1}-Q^{-1}(m^{-1}P)^{\otimes2})$.
The constant coordinate change has determinant $\sqrt{Q_p}$.
There is no further volume factor in $\mathcal P$.
Uniform convergence preserves $Q(P)\ge3Q_p/4$ from L27.
The differences $\mathcal P(q)-\mathcal P(0)$ converge in
$C(I,L^2)$ along the approximants by the bounded derivative.
All space and time rows of $dq$ pass as well, yielding
$$
 dq=0,\qquad \partial_\alpha\mathcal P^\alpha(q)=0,\qquad
 \partial_{X^\alpha}\big(Q(P)^{-1/2}m^{\alpha\beta}P_\beta\big)=0
                                                                    \tag{7}
$$
in distributions in their respective coordinates. The chain
rule also passes in $C(I,L^2)$ for derivatives of the flux, by
(2), (4) and uniform coefficient convergence. Thus
$H_q^{\alpha\beta}\partial_\alpha q_\beta=0$ in $C(I,L^2)$.
No linearized or truncated evolution replaces (7).

Take $F(t)=F_0+\int_0^t q_{\rm t}(s)\,ds$. The integral belongs
to $C^1(I,H^a)$ and the mixed curl gives
$\partial_xF=q_{\rm sp}$ for all times, using $q(0)=v$.
The only ambiguity is one constant. In particular
$F(0)=F_0$, $\partial_t F(0)=F_1$. In physical coordinates
$f=\phi-c_0-p\cdot X$ has
$$
 f(0,z)=F_0(D_pz),\qquad
 \partial_\tau f(0,z)=n_p F_1(D_pz)+\beta_p\cdot\partial_z f(0,z).
$$
Add the affine term for the full height and velocity. If
$P_0F_0\in L^2$, then
$$
 \begin{aligned}
 \sup_I\|P_0F\|_2&\le\|P_0F_0\|_2+\sup_I\|P_0q_{\rm t}\|_2,\\
 \mu_j\|P_jF\|_2&\le2\|P_jq_{\rm sp}\|_2\quad(j\ge1),\\
 X_{a+1}(F)&\lesssim_a\|P_0F_0\|_2+\|v\|_{H^a}.
 \end{aligned}                                                      \tag{8}
$$
The first two bounds also apply to differences. Continuity of
each block and uniform tails give $F\in C(I,H^{a+1})\cap
C^1(I,H^a)$ and continuity of the map in these norms and
$X_{a+1}$ when the initial height ball converges.

The ball condition cannot be dropped. A small multiple of
$\widehat F_0=|\xi|^{-2}\eta(4\xi)$ has gradient in $H^\infty$
and zero velocity is allowed. No constant makes this primitive
$L^2$. Even for $L^2$ primitives take $F_0(x)=\rho^{3/2}\Psi(\rho x)$
for an annular real Schwartz profile of unit $L^2$ norm and
$\rho\downarrow0$. The slope tends to zero in the trace topology
while the ball norm of the height stays one.

## 5. One-plane comparisons and homogeneous cancellation

At a common $p$ the $L^2$ comparison of §2 passes directly.
Suppose $[v]\in\dot H^{-1}$, with norm
$\||\xi|^{-1}\widehat{[v]}\|_2$. Choose the **same** $J_m$
of §1 for both traces. The input differences converge in this
homogeneous norm by dominated convergence even if neither input
has finite individual norm. Apply L29 eq:cmp-dual, then pass
on $1/B<|\xi|<B$ by $C(I,L^2)$ convergence and send $B$ to
infinity at each time. This proves
$$
 \sup_I\|[q]\|_2\lesssim\|[v]\|_2,\qquad
 \sup_I\|[q]\|_{\dot H^{-1}}\lesssim\|[v]\|_{\dot H^{-1}}.
                                                                    \tag{9}
$$
For example, the trace increments $(J_m-J_l)v$ for a single
datum have $\dot H^{-1}$ norm at most
$2^{-\min(m,l)}\|v\|_2$ since both profiles equal one below
the smaller cutoff. This also provides strong uniform-in-time
approximation of the differences in (9) by this prescription.

Here is a separate check of time continuity and of other
approximations. Write
$$
 \mathcal B(w)=(\mathcal P^0(w)-\mathcal P^0(0),w_{\rm sp}),\qquad
 A(t)=\int_0^1 d\mathcal B_{q^0(t)+s[q](t)}\,ds .
$$
The time flux has the signed derivative $a_wH_w^{00}<0$
in the first column. The lower three rows are $(0,I_3)$.
The entire segment lies in the small ball. Therefore $A,A^{-1}$
are smooth functions of the two slopes there. Their entries
are continuous in $t$, and under convergence of the two slopes
in $C(I,H^a)$ converge uniformly in time, for the norm
$\|B\|_\infty+\|\partial_x B\|_3$. Indeed
$\|\partial_x q\|_3\lesssim\sum_j\mu_j^{3/2}\|P_jq\|_2
\lesssim\|q\|_{H^r}$, with $r-3/2\ge1/6$.
This coefficient norm bounds the operator norm on $\dot H^{-1}$
by L29 eq:cmp-mult, testing against functions with gradient in
$L^2$ and using the $L^6$ representative of L28 Lemma 1.

By (7) and the mixed curls, with $\mathbf e_i$ the spatial
coordinate vectors,
$$
 A(t)[q](t)=A(0)[v]+
 \sum_{i=1}^3\partial_i\int_0^t
        \big(-[\mathcal P^i(q)],\mathbf e_i[q_{\rm t}]\big)(s)\,ds .
                                                                    \tag{10}
$$
The integral before differentiation is continuous in $L^2$.
Spatial differentiation maps $L^2$ to $\dot H^{-1}$. Thus
$[q]\in C(I,\dot H^{-1})$, and arbitrary paired approximations
converge in that space if the two traces converge in the positive
topology and their differences converge also in $\dot H^{-1}$.
No common mollifier is necessary given this last property.
Using (10) alone to prove (9) would leave an extra
$C|t|\|[v]\|_2$. The sharp comparison above uses L29.

Positive convergence alone need not preserve cancellation.
Compare zero with a velocity $\rho^2\Psi(\rho x)$ and zero
height, $\rho\downarrow0$ as in §4. Both admissible inputs converge
to zero while the negative norm of their difference grows like
$\rho^{-1/2}$. Already at time zero this precludes the proposed
negative convergence for arbitrary independent approximations.

## 6. Physical balls

For each fixed plane the physical perturbation slope
$V=d_Xf=C_p^Tq(C_pX)$ satisfies
$V(0,z)=C_p^T v(D_pz)$. Here $0<c_1\le n_p\le1$ and
both $C_p,D_p$ and their inverses have uniform bounds.
The shift translates spatial arguments at fixed $\tau$.
On each slice $dx=(\det D_p)\,dz$ and
$\xi_z=D_p^T\xi_x$. Thus $A_\gamma(V(0))\simeq A_\gamma(v)$
uniformly since only bounded index offsets meet, including the
ball, and $1+j$ is comparable on overlaps. This transfers (9)
to physical slopes for the same plane on $|\tau|\le 1/n_p$,
using also $|\xi_z|\simeq|\xi_x|$. For the interval norm apply
the bounded $L^1$ kernels of physical blocks to the same finite
overlaps in $L^\infty_x$ and change $dt=n_p\,d\tau$. These
global perturbation comparisons never take a global norm of
a nonzero constant slope difference.

For two constructed solutions with possibly different fixed
planes, take a common $\gamma$ and impose L30 §1 on both
physical perturbation traces $w^i=d_X f^i(0)$,
$A_\gamma(w^i)\le c_{30}\varepsilon_\gamma$. It suffices
to reduce the normalized $c$ once by the preceding equivalence.
Conversely one can start with a sufficiently small physical
threshold for the normalized constructions. The contraction
$J_m$ in each chart is a scalar multiplier of modulus at most
one in physical variables at zero as well. Both thresholds
are preserved. The two planes are held fixed individually.
For $W=\phi^1-\phi^0$, $\tau,\tau_0\in[-1,1]$ and
$d_*=|\tau-\tau_0|<R$, L30 eq:ball-target passes as
$$
 \begin{aligned}
 \|d_XW(\tau)\|_{L^2(B_{R-d_*})}
   &\lesssim\|d_XW(\tau_0)\|_{L^2(B_R)},\\
 \|W(\tau)-W(\tau_0)\|_{L^2(B_{R-d_*})}
   &\lesssim d_*\|d_XW(\tau_0)\|_{L^2(B_R)} .
 \end{aligned}                                                      \tag{11}
$$
Indeed the full slopes converge locally in $C_\tau L^2_z$ at
both times by §2, retaining $p^1-p^0$. Integrate the time
components at fixed $z$ for the second line. No convergence of
height constants or agreement of approximants on a base ball
is needed. Every center and radius is allowed with the same
constant, in both time directions.

## 7. Short time tests and the upper orders

For $h=2^{-m}\le1$ with real $m\ge0$,
$\mathcal W(\mu_jh)\lesssim (1+|j-m|)2^{-|j-m|/3}$. At equality
$C_j^2=z_j^2/(1+j)$ and $(1+m)/(1+j)\le1+|j-m|$. In (5)
use $L=1$, $\|z\|_\infty\le\|z\|_6\lesssim Z(v)$ and the
excess factor $h^{2/9}$. The ball costs $O(h e^2)$, with
$e\lesssim Z(v)$ here by Hölder using
$\sum_l(1+l)^{-3/2}<\infty$. Hence
$$
 \mathcal I(q,K)\lesssim
  h^{1/3}(1+|\log h|)^{-1} Z(v)^2\qquad(\Delta=0,\ 0<h\le1).
                                                                    \tag{12}
$$
For a compact trace family the normalized ratio
$(1+|\log h|)h^{-1/3}\mathcal I(q,K)$ tends to zero uniformly.
First discard the uniformly small $z$ tails, then use exponential
decay for fixed $j$. For fixed $\Delta>0$, (5) similarly gives
$h^{-\vartheta}\mathcal I(q,K)=o(1)$ uniformly on compact trace
families. Splitting at zero preserves both assertions.

When $a>7/4$, the lower threshold alone controls no higher norm.
With a bound on the **full** trace there is the refinement
$$
 \mathcal I(q,K)\lesssim_a h^{\min(2a-3,1)}\|v\|_{H^a}^2 .
                                                                    \tag{13}
$$
For $a\ge2$ apply Bernstein and $X_2$ directly. For
$7/4<a<2$, the following time commutator yields the extra
regularity needed in L25. Here $\gamma=3/4$.
Since $[\partial_t,P_j]=0$, the only nonlinear error in
$P_j\partial_t q-\mathsf A^i(q)\partial_i P_jq$ is
$$
 \int K_j(y)\big(\mathsf A^i(q(x-y))-\mathsf A^i(q(x))\big)
                    \partial_i q(x-y)\,dy ,
$$
where $K_j$ is the spatial kernel of $P_j$. This is the
ordinary product with the output projected after multiplication.
The coefficient derivative costs $C(|p|+E)$ by L27 eq:sm-size,
$E=\sup_I\|q(t)\|_{H^r}\lesssim e$. At each time put
$a_k^*=\mu_k^r\|P_k q(t)\|_2$. Decompose the difference of
slopes at index $k$ and the differentiated slope at index $l$.
The translation costs $\min(1,\mu_k|y|)$ up to constants by
Bernstein. Use the lower frequency in $L^\infty$, the higher
in $L^2$ and the first absolute kernel moment. After removing
$C(|p|+E)$ the full $L^2$ bound is
$$
 \begin{aligned}
 &\sum_{k,l}\min(1,2^{k-j})
      \frac{\mu_{\min(k,l)}^{3/2}\mu_l}{\mu_k^r\mu_l^r}
                a_k^* a_l^*\\
 &\qquad=\sum_{k,l}\min(1,2^{k-j})\mu_k^{-1}
                       2^{-3|k-l|/4} a_k^* a_l^*
 \lesssim \mu_j^{-1}E^2 .
 \end{aligned}                                                      \tag{14}
$$
This covers both signs, the ball and comparable high inputs
returning to low output. Multiply by $\mu_j^{a-1}$ and sum in
$\ell^2$ after taking time suprema. The error series is bounded
by $C(|p|+E)E^2(1-2^{-2(2-a)})^{-1/2}$. The leading term
costs $C X_a(q)$. Thus $X_{a-1}(\partial q)\lesssim_a
\|v\|_{H^a}$, with vanishing tails on compact trace families.
No commutator estimate was necessary for (2).

Put $c'_j=\mu_j^{a-1}D_j(K)$. The kernel on $\mu_l^{a-1} b_l(K)$
decays as $2^{-(2-a)(j-l)}$ for $l\le j$ and
$2^{-(a-1)(l-j)}$ for $l>j$. Hence $\|c'\|_2\lesssim_a
\|v\|_{H^a}$. In L25 eq:cnt-block the original product
$\mu_j^{-\vartheta}c_j(K)^2$ equals
$\mu_j^{-(2a-3)}(c'_j)^2$. Keep the original count
$N_j\lesssim1+(\mu_j h)^{1/3}$. The function
$y^{-(2a-3)}(1+y^{1/3})\log(1+y)$ is bounded and vanishes
at zero for $7/4<a<2$. Sum, including the ball at cost
$O(h e^2)$, to prove (13). These estimates pass from smooth
approximants on every fixed block by §2. The geometric kernel for
$c'_j$ transfers uniform tails by splitting at half the output
index, so for compact trace families in this range the quotient
by $h^{2a-3}$ tends to zero. No extension of the range of
$\gamma$ in L25 is used.

**Exact solutions attaining the powers.** Fix a real Schwartz
profile $\Psi$ supported in frequency on an annulus where
$(\chi(\xi)-\chi(2\xi))\widehat\Psi$ is nonzero somewhere.
For $\lambda=2^j$ take
$$
 F_0=0,\qquad F_1=\epsilon_j\lambda^{3/2-a_0}\Psi(\lambda x).
$$
Use $a_0=r$ for just the lower threshold or $a_0=a<2$ for a bounded
$H^a$ ball. Take $\epsilon_j=\epsilon$ in the strict case and
$\epsilon_j=\epsilon/\sqrt{1+j}$ at equality.
The $H^r$ norm is comparable to $\epsilon_j\lambda^{r-a_0}$
and $Z(v)\simeq\epsilon$ at equality by finite overlap.
Choose $\epsilon$ sufficiently small for the fixed gap or
weighted threshold. L27 gives exact smooth timelike solutions.
Its order-one estimate and (4) give
$\sup_I\|\partial_tq\|_2\lesssim\epsilon_j\lambda^{1-a_0}$.
Initially $\|P_j q(0)\|_\infty\gtrsim\epsilon_j\lambda^{3/2-a_0}$,
so by Bernstein the change costs at most
$C\kappa\epsilon_j\lambda^{3/2-a_0}$ for $|t|\le\kappa/\lambda$.
For fixed small $\kappa$ and $h=\kappa/\lambda$ it follows that
$$
 \mathcal I(q,[0,h])\gtrsim_\kappa
                     \epsilon_j^2 h^{2a_0-3}.
$$
This attains the strict lower-norm power, the logarithmic
improvement (12) and the sublinear powers in (13) on the
indicated balls. If $a>r$ and $a_0=r$ the $H^a$ norms grow.
For $a_0=a<2$ multiplying $\epsilon_j$ by $1/\log(2+j)$
gives a sequence converging to zero in the trace topology
and still rules out any fixed power gain. For $a\ge2$ any
fixed nonzero smooth trace gives a
positive linear lower bound on sufficiently short intervals
at zero. At equality the original sequence tends to zero in
$H^{5/3}$ yet $Z_I(q)\ge Z(v)\simeq\epsilon$. A uniform
weighted bound alone cannot give weighted convergence.

## 8. Which connection passes to the limit

In the chart put $\ell=C_p^{-T}p$, $U_q=H_q(\ell+q)$.
Along the smooth approximations, $\Theta=a_q\partial q$ and
$\mathbf\Gamma^\sigma_{\alpha\beta}=U_q^\sigma\partial_\alpha q_\beta$
converge in $C(I,L^2)$. A stronger estimate belongs to the
**frame** connection. The multiplier tensor
$$
 {}^{(e_0)}\pi_{\alpha\beta}
 =\mathbf g_{\beta\sigma}\mathbf D_\alpha e_0^\sigma+
  \mathbf g_{\alpha\sigma}\mathbf D_\beta e_0^\sigma
$$
sees only a symmetrization for one column. At the origin of
flat space the field $\partial_t+x^1\partial_2-x^2\partial_1$
already has zero deformation and nonzero derivative.

To check the stronger bound directly use the actual L13
eq:frame-definition columns $e^{(l)}$ and
$K_l=\mathbf D^{\mathsf S_l q}e^{(l)}$, including time.
For a fixed $l$ these finite formulas and their derivatives
converge uniformly by §2 and Bernstein. Consecutive frame
differences cost $C\|P_lq\|_\infty$ by the update for $Y_l$
and smooth Gram normalization near the identity. This gives
uniform frame tails $O(e\,2^{-(\gamma-1/2)l})$ by Cauchy–Schwarz.
On each smooth graph L13 eq:frame-tail gives, with the tail
restricted to $j>l$ in the second mass,
$$
 \|\mathbf D e-K_l\|_{L^1_KL^\infty_x}
 \lesssim \mathcal I(q,K)^{1/2}\mathcal I_{>l}(q,K)^{1/2}.
$$
Here $e$ in $\mathbf D e$ denotes the frame. The mixed term
uses the full first mass. By (5)–(6) this tends to zero after
division by $h^\vartheta$, uniformly on a Cauchy family.
Finite formulas converge also in this interval norm since
$h^{1-\vartheta}$ is bounded. Thus the full connections converge
in it. The uniform frame limit and $C(I,L^2)$ convergence of
the Christoffel symbols identify the distributional limit as
$\mathbf D e$ for the limiting graph. This check uses only
smooth L13 plus strong completion.

## 9. Boundary and versions

The first comparison still needed for an arbitrary uniformly
timelike distributional competitor $\psi$ with continuous
perturbation slope in $H^r$ and the same small initial trace
as the constructed limit is, for smooth approximants $\phi_m$,
$$
 \sup_{0\le s\le d}
 \|d_X(\psi-\phi_m)(\tau_0\pm s)\|_{L^2(B_{R-s})}
                         \stackrel{?}{\longrightarrow}0
 \qquad(0<d<R)
$$
on common times. At equality any required weighted control on
nearby competing traces must be specified. Formula (11) applies
to two constructed limits. It supplies no approximation theorem
for $\psi$. Localized residuals, global continuity with a moving
plane and the covering argument remain separate. The checks here
are internal to this derivation pending independent review.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L31.md) | (L31.1)–(L31.2) | A8BC6C82F8AD |
| [Conventions](../notes/notation.md) | Physical and normalized slopes, spatial blocks | F19C3033D2F3 |
| [L13](../tex/frame.tex) | eq:frame-symbols, eq:frame-definition, eq:frame-main, eq:frame-tail | B24472725A08 |
| [L25](../tex/counting.tex) | eq:cnt-sizes, eq:cnt-opt, eq:cnt-block, eq:cnt-envelope, eq:cnt-prop | 4B6C648D4DDB |
| [L27](../tex/construction.tex) | eq:sm-chart, eq:sm-data, eq:sm-solved, eq:sm-size, Lemma 4 eq:sm-common | CF0679C22C1B |
| [L28](../tex/jacobi.tex) | Lemma 1 proof, the representative | 6EC8BB96984C |
| [L29](../tex/comparison.tex) | eq:cmp-flux, eq:cmp-energy, eq:cmp-dual, eq:cmp-mult, eq:cmp-tail, eq:cmp-uniform | 55FF8359763C |
| [L30](../tex/balls.tex) | §1 eq:ball-norm and eq:ball-target, §4 Lemma 3 | 349BA2C1F077 |
| [L10 flow](L10-01-flow.md) | Lead only, (F1)–(F10) | 03AA9362976A |
| [L10 audit](L10-03-audit.md) | Lead only, strong completion and time suprema | 19CF8F691D66 |
| [L10 result](L10-04-result.md) | Lead only, (1) | C771BAF60631 |
| [Orders](L29-02-orders.md) | Lead only, §3 whole-half estimate | FFE5C92D2806 |
| [L30 review](L30-03-audit.md) | Lead only, §5 (A7) | 6B8EE44DBD1B |
| [L30 result](L30-04-result.md) | Lead only, (1) and (3) | D05260490BD9 |
