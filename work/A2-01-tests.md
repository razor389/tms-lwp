# A2-01 · Sharpness of the translated source estimate

21 December 2026 · [Estimate (1)](A2-01.md) · [Connection formula (R6)](A2-01-frame.md)

For every fixed $C_0>0$, (1) cannot hold uniformly with $3/4$
replaced by any larger translation exponent, or with $\ell^2$
replaced by $\ell^r$, $1\le r<2$, keeping the same right side.
The examples below are on exact smooth Sobolev graphs. The first
uses a time translation alone and the second uses spatial translations
alone. Their time intervals can be short. The affine plane is fixed
throughout each test.

## Exact realization and expansion

Use the normalized coordinates of (R1). For smooth data with compact
Fourier support take slope data $q(0)=a w(0)$, $a>0$, with
$w(0)\in L^2$ and spatial part a gradient. Let $w$ solve the linearized slope
system at zero, hence the spacetime differential of the free wave
with the prescribed linear data. Take a frequency parameter
$\mu\ge1$ comparable to the largest data frequency, at least one.
For fixed data profiles and $\mu$, sufficiently small $a$ gives a
smooth exact solution on $0\le t\le1/(2\mu)$ with
$$
 q=a w+O_\mu(a^2) \tag{T1}
$$
in every fixed finite number of space and time derivatives in
$L^\infty_t L^2_x$ and $L^\infty_{t,x}$. Constants in such errors
can also depend on the fixed profiles.

Here are the details to avoid using the endpoint flow. Use
[the short analytic construction](A0-01-tests.md) with radius
$R_t=\mu^{-1}-t$ and norm
$$
 \sup_t\|e^{R_t|\xi|}\widehat q(t)\|_{L^1_\xi\cap L^2_\xi}
 +\int\||\xi|e^{R_t|\xi|}\widehat q(t)\|_1\,dt .
$$
The constant system at zero is symmetric in these coordinates at
every plane. Its unitary group and
$\int_l^{1/(2\mu)}|\xi|e^{-(t-l)|\xi|}\,dt\le1$ bound the free
and Duhamel norms by twice the weighted initial and integrated
forcing norms. In $(H^i(q)-H^i(0))\partial_i q$ put one
undifferentiated factor in weighted $L^1\cap L^2$ in frequency,
the differentiated factor in integrated weighted $L^1$ and the
rest in uniform weighted $L^1$. Convolution sums the analytic
series on a small ball, with quadratic cost and Lipschitz constant
bounded by a constant times its radius. Thus for weighted data
size $b\ll1$ the solution has norm $O(b)$ and the difference
from the free solution costs $O(b^2)$. The positive radius gives
all fixed spatial derivatives with constants allowed to depend
on $\mu$. The solved system recovers the time derivatives and
(T1) by differentiation. Integration of $\partial_t F$ recovers
the height because $\partial_t q_i=\partial_i\partial_t F$.
The timelike bound follows from small slope. In the examples we
decrease $a$ as needed for the hypotheses of (1).

Define $v\wedge_m v'=v^\sharp\otimes v'-(v')^\sharp\otimes v$,
where $\sharp$ uses $m^{-1}$. With $w_j=P_j w$, let
$$
 \Omega_c(w)=
  \sum_{l<j} w_j\wedge_m\partial_c w_l
       +\tfrac12\sum_j w_j\wedge_m\partial_c w_j,\qquad
 K_{ab}=\partial_a w_b .
$$
For this calculation $c,a,b$ on arrays are indices, and $a$
in powers denotes the amplitude. At first order the normalized
and unnormalized frames both vary by $-\ell^\sharp\otimes w$.
The full connection has no linear term. More precisely,
$$
 \mathbf D_{\mathcal Z_c}\mathcal Z
       =a^2\gamma_p^2\Omega_c(w)+O_\mu(a^3),\qquad
 \Theta=a\gamma_p K+O_\mu(a^2). \tag{T2}
$$
Indeed divide the increment (R6) by $a^2\gamma_p^2$. The
quadratic coefficient is
$w_j\wedge_m\partial_c S_{j-1}w
 -(\partial_c w_j)^\sharp\otimes w_j$.
The Gram difference before (R5) and its derivative in (R7) give
the normalization contribution
$\tfrac12\partial_c(w_j^\sharp\otimes w_j)$, proving (T2).
For fixed $\mu$ the products and their expansions converge in the
required norms. In detail, (T1) in higher spatial Sobolev norms
gives absolutely summable block bounds for each finite jet
including the remainder after division by $a^2$. Apply (R6) with
one block factor in $L^2$ or $L^\infty$ and the other factors
bounded, and sum the Gram differences the same way. This also
justifies one additional time derivative of (T2).

Let $\mathbf e_i$ be the coordinate basis vectors. Write
$$
 \begin{aligned}
 B_{cab}(w)&=K(\Omega_c(w)\mathbf e_a,\mathbf e_b)
        +K(\mathbf e_a,\Omega_c(w)\mathbf e_b),\\
 \mathfrak C_{cab}(w)&=B_{cab}(w)-B_{acb}(w).
 \end{aligned}
$$
By [the two-slot identity (2)](A2-01.md),
$a^{-3}\mathcal S_{C,cab}\to\gamma_p^3\mathfrak C_{cab}(w)$
in $C^1_t L^2_x$ as $a\downarrow0$ for fixed frequencies.

## Time oscillation at unit spatial output

Take $\mu=2^J$ large. Let $\eta$ be nonzero real Schwartz with
Fourier support $|\xi|\le1/16$, and take
$$
 \omega_1=(1,0,0),\quad
 \omega_2=(-1/2,\sqrt3/2,0),\quad
 \omega_3=(-1/2,-\sqrt3/2,0),\qquad
 \xi_r=(-1,\omega_r).
$$
These are unit spatial directions and future null covectors.
Choose $\theta_1+\theta_2+\theta_3=\pi/2$ and prescribe
$$
 \begin{aligned}
 F(0,x)&=a\mu^{-1}\eta(x)\sum_{r=1}^3
                   \sin(\mu\omega_r\cdot x+\theta_r),\\
 \partial_t F(0,x)&=-a\eta(x)\sum_{r=1}^3
                   \cos(\mu\omega_r\cdot x+\theta_r).
 \end{aligned}
$$
The weighted data size in (T1) is $O(a)$ uniformly in $\mu$.
From the radius at least $1/(2\mu)$,
$$
 e\lesssim a\mu^{7/4},\qquad B\lesssim a\mu^{1/2},\qquad
 X_I\lesssim a^2\quad\text{on } I\subset[0,1/(2\mu)] . \tag{T3}
$$
For $B$ sum the squared dyadic bounds
$Ca^2 2^j\exp(-c2^j/\mu)$, including the unit block separately.

Set $A_r=\eta(x)\exp(i\mu\xi_r\cdot(t,x)+i\theta_r)/2$.
On the indicated time interval $w$ is
$\sum_r A_r\xi_r$ plus the complex conjugate, up to errors
$O(\mu^{k-1})$ after $k=0,1,2$ derivatives in $L^2\cap L^\infty$.
Indeed the initial gradient error is $O(\mu^{-1})$ and the
approximate linear system has $O(1)$ residual from derivatives
of $\eta$. Apply the linear group on the six fixed-width
frequency balls in Fourier $L^1\cap L^2$ and integrate for time
$O(\mu^{-1})$. Derivatives recover the stated powers by support
and the linear equations. On each ball the $P_J$ multiplier is
$1+O(\mu^{-1})$ and neighboring multipliers are $O(\mu^{-1})$
by smoothness at radii one and two. Other blocks vanish. Thus
the leading calculation uses just one block, with
$\Omega_c=\tfrac12 w\wedge_m\partial_c w$.

At output $P_0$ only triples with three distinct labels and all
three signs equal survive in the cubic expression. Their spatial
centers sum to zero, the product bandwidth is at most $3/16$,
and every other center has size at least $\mu$. For the positive
phases of a pair $r<l$ write $\Delta=\xi_l-\xi_r$ and let $d$
be the remaining label. The pair contributes to $\Omega_c$
$$
 \tfrac{i\mu}{2} A_r A_l\Delta_c(\xi_r\wedge_m\xi_l).
$$
For the third factor use $K=i\mu A_d\,\xi_d\otimes\xi_d$.
Both signed contractions $m^{-1}(\xi_d,\xi_r)$ and
$m^{-1}(\xi_d,\xi_l)$ equal $-3/2$. Hence on the pair
$$
 B_{cab}=\tfrac34\mu^2 A_1A_2A_3
           \Delta_c(\Delta_a\xi_{d,b}+\xi_{d,a}\Delta_b).
$$
In $\mathfrak C_{011}=B_{011}-B_{101}$ this leaves the factor
$\Delta_1^2$ since $\Delta_0=0$, $\xi_{d,0}=-1$.
Sum $\sum_{r<l}\Delta_1^2=9/2$ and add the conjugate. Since
$A_1A_2A_3=\eta^3 e^{i(\pi/2-3\mu t)}/8$ we obtain
$$
 \begin{aligned}
 P_0\mathfrak C_{011}(w)(t)
    &=\tfrac{27}{32}\mu^2\eta^3\sin(3\mu t)+O_{L^2}(\mu),\\
 P_0\partial_t\mathfrak C_{011}(w)(0)
    &=\tfrac{81}{32}\mu^3\eta^3+O_{L^2}(\mu^2).
 \end{aligned} \tag{T4}
$$
For the error put one factor in $L^2$ and two in $L^\infty$.
Each neglected term gains $\mu^{-1}$ in the jet estimates above.

Choose $0<c<\min(C_0,1/4,\pi/24)$, $I=[0,2c/\mu]$, and
$\tau=c/\mu$, $z=0$. The sine increases by at least a positive
constant depending on $c$ on $I\cap(I-\tau)$. First fix $\mu$
large, then take $a$ sufficiently small at that $\mu$ in (T1)–(T2),
so that the scaled cubic errors are smaller than half the lower
bounds in (T4) for the difference and the derivative. The bounded
$L^2$ projection $P_0$ detects the difference, giving
$$
 b_J^*\gtrsim \mu^{3/4}\mu^{-1}a^3\mu^2
       =a^3\mu^{7/4}\gtrsim e X_I .
$$
Increasing the weight exponent by any $\varepsilon>0$ would cost
an unbounded $\mu^\varepsilon$. The same example precludes lowering
the index of $B$ in $X_I$ while retaining the estimate, since any
fixed smaller positive index $\sigma$ gives $B_\sigma\lesssim a\mu^\sigma$.
Also $\|\partial_t\mathcal S(0)\|_{H^{-1/4}}\gtrsim a^3\mu^3$,
whereas $eB(0)^2\lesssim a^3\mu^{11/4}$. Thus a bound of this
derivative by $CeB^2$ fails. It would place the negative weight
on the low spatial output. [Estimate (8)](A2-01.md) places it on
the partial cutoff instead.

## Why the square exponent cannot decrease

Suppose (1) held with $\ell^r$, $1\le r<2$. Take initial
$F(0)=a g$, $\partial_tF(0)=0$ for real Schwartz $g$ of compact
Fourier support. For any finite set of $j$ and fixed spatial
displacements $|z_j|\le C_0 2^{-j}$, use only $(0,z_j)$ in the
suprema. Divide by $|I|$ and shrink $I$ to the initial slice for
each such graph. The relevant norms are continuous by smooth
Sobolev regularity, including $B$ by higher Bernstein bounds.
Divide next by $a^3$ and let $a\downarrow0$ with these frequencies
fixed. By (T2) the resulting necessary inequality is
$$
 \left\|\left(2^{3j/4}\|\delta_{0,z_j}
        \mathfrak C_{122}(w)(0)\|_2\right)_{j\in\mathcal J}\right\|_{\ell^r}
 \lesssim \|\nabla_x g\|_{H^{7/4}}
              \sum_l2^l\|P_l\nabla_x g\|_\infty^2 . \tag{T5}
$$
The plane factor $\gamma_p^3$ is harmless. Only spatial entries
of $w=(0,\nabla_x g)$ and $K$ are involved here because all
indices in this curl are spatial and the initial time slope vanishes.

Choose $\eta$ real radial Schwartz with nonnegative smooth Fourier
transform supported in $|\xi|\le1/16$ and $\eta(0)=1$.
Let $\mathcal J$ consist of $N_*$ distinct integers above a
sufficiently large fixed threshold and separated by at least four.
Use $g=g_L+\theta g_H$ where
$$
 g_L=\eta(x)(\sin(x^1/2)-\cos(x^2/2)),\qquad
 g_H=N_*^{-1/2}\sum_{j\in\mathcal J}
          \mu_j^{-11/4}\eta(x)\cos(\mu_j x^2).
$$
For $|\theta|\le2$ the right side of (T5) is bounded independently
of $N_*$ and $\mathcal J$. Indeed the high frequency pairs of balls
are disjoint, each slope has $L^2$ and $L^\infty$ cost at most
$CN_*^{-1/2}\mu_j^{-7/4}$, and the low slope occupies the unit
block. Since $\mathfrak C$ is cubic, its coefficient linear in
$\theta$ is a fixed linear combination of its values at
$\theta=-1,0,1,2$. Thus (T5) gives a uniform bound on the same
left side for this coefficient by the triangle inequality.

Write $w_L,w_H$ for the corresponding initial slopes and $K_L,K_H$
for their spatial derivatives. The constant term of $\Omega_i$ is
$\Omega_{L,i}=\tfrac12 w_L\wedge_m\partial_i w_L$. Its linear
coefficient is $w_H\wedge_m\partial_i w_L$ by strict separation
in (T2). In particular no high derivative occurs in this coefficient.
The spatial curl is
$$
 \mathfrak C_{122}=2K(\Omega_1\mathbf e_2,\mathbf e_2)
       -K(\Omega_2\mathbf e_1,\mathbf e_2)
       -K(\mathbf e_1,\Omega_2\mathbf e_2).
$$
At the two frequency balls centered at $\pm\mu_j\mathbf e_2$ in
space, of radius three, the only contribution of order
$N_*^{-1/2}\mu_j^{-3/4}$ to the linear coefficient is from
$-(K_H)_{22}(\Omega_{L,2}\mathbf e_1)_2$.
Indeed the first term has $(\Omega_{L,1}\mathbf e_2)_2=0$ by
skew symmetry. The last term cannot use $(K_H)_{22}$.
All other high Hessian entries take at most one derivative
on the oscillation. Products involving $K_L$ have only the high
slope. Thus the linear coefficient on this pair of balls equals
$$
 N_*^{-1/2}\mu_j^{-3/4}
   \left(A(x)\cos(\mu_j x^2)+O_{L^2}(\mu_j^{-1})\right),\qquad
 A=\eta(\Omega_{L,2}\mathbf e_1)_2 . \tag{T6}
$$
All such pairs of balls are disjoint and exhaust the linear
coefficient by Fourier support. The fixed profile $A$ is nonzero.
At zero the spatial low slope is $\mathbf e_1/2$ and
$(K_L)_{22}=1/4-\partial_{22}\eta(0)>0$, giving $A(0)=-(K_L)_{22}(0)/4$.

Take $z_j=c\mu_j^{-1}\mathbf e_2$ in space with
$0<c<\min(C_0,\pi)$. On both balls $|e^{iz_j\cdot\xi}-1|$
is bounded below by a positive constant for large $j$.
The two translates of $\widehat A$ in (T6) have disjoint support,
so the norm of $A\cos(\mu_j x^2)$ equals $\|A\|_2/\sqrt2$.
By Plancherel we may retain just these balls in the corresponding
difference. Its weighted norm is at least $c' N_*^{-1/2}$.
Summing in $\ell^r$ forces $N_*^{1/r-1/2}\lesssim1$, a contradiction.
This uses finite data families, with the limiting operations in
(T5) performed before increasing their size.

## Time and directional checks

**Time derivative at the unit block.** Take an admissible purely
temporal tilt $\ell^\sharp=(c,0,0,0)$ with $c\ne0$. At $t=0$ set
$F=a\mu^{-1}\eta(x)\cos(\mu x^1)$, $\partial_t F=\mu F$.
Then $S_0 q=0$. The inverse metric to first order is
$m^{-1}-\ell^\sharp\otimes q^\sharp-q^\sharp\otimes\ell^\sharp$.
Solving the equation gives
$$
 F_{tt}=\Delta_x F+
  2c\big(F_t\Delta_x F-\nabla_x F\cdot\nabla_x F_t\big)
   +O(|q|^2|\partial_x q|).
$$
The mixed terms with one envelope derivative cancel and the
sine and cosine squares add. Thus
$S_0 F_{tt}=-2c a^2\mu\eta^2+
O_{L^2\cap L^\infty}(a^2\mu^{-1}+a^3\mu)$ is nonzero for
large $\mu$ and small $a$, even though the unit slope block
vanishes. This tests why $h_j$ in (R9) includes $\partial_t q_j$.

**Skew connection.** At the other extreme take initial $F=0$,
$F_t=a\eta$ with the same low envelope. The linearized data have
$w=\eta\,dt$ and $\partial_t w=(0,\nabla_x\eta)$. The leading
time connection from (T2) is
$\tfrac12 a^2\gamma_p^2 w\wedge_m\partial_t w$.
After lowering the vector index the frame entries are skew and
nonzero wherever $\eta\nabla_x\eta\ne0$. Both data tests admit
the short exact realization (T1).

**Nearly parallel high inputs.** For a local two-wave symbol
test let $\xi,\xi'$ be signed unit null covectors
$\epsilon(-1,\omega),\epsilon'(-1,\omega')$ at one spatial shell
where the unit rescaled cutoff is one and its neighbors vanish.
For $w=A\xi+B'\xi'$ take $A,B'$ to be real sinusoids of dyadic
frequency $\mu$ in the respective phases $\xi\cdot y,\xi'\cdot y$.
Dots differentiate in these unscaled phases. The single-block
connection in (T2) uses
$$
 \Omega_c=\tfrac12(A\,\dot B'\xi'_c-B'\dot A\xi_c)
                  (\xi\wedge_m\xi').
$$
Contracting either covector with this wedge introduces
$m^{-1}(\xi,\xi')=-\epsilon\epsilon'(1-\omega\cdot\omega')$
since both self-pairings vanish. This is regular up to the
parallel direction for both signs. The proof of (1) did not
require any angular gain.

For an exact local parallel check set $z=x^1-t$, $l=dz$,
$F=f(z)$ for a small trigonometric polynomial $f$,
$q=h l$, $h=f'(z)$, $c=l(\ell^\sharp)$,
$d=1+ch>0$, $v=h/d$, with small slope. Every cutoff remains
collinear. Then $\mathbf g_q^{-1}l=l^\sharp/d$, so the equation
holds. From (R1),
$U_q=(\ell^\sharp+\gamma_p^2 v l^\sharp)/d$.
The frame recurrence gives $l Y_j=l/(1+c S_jh)$ and
$Y_j=I_4+R_j\otimes l$ for some vector $R_j$.
The Gram increments are multiples of $l\otimes l$ and
$(l^\sharp\otimes l)^2=0$, so $\mathcal Z=I_4+R\otimes l$
also, with $l\mathcal Z=l/d$. Orthogonality of
$H_q\mathcal Z=E+(ER+Zv)\otimes l$ first implies
$R+v\ell^\sharp$ is proportional to $l^\sharp$. Its squared
ambient correction is then $\gamma_p^2 v^2$, giving
$$
 \mathcal Z=I_4-\left(v\ell^\sharp+
                 \tfrac12\gamma_p^2 v^2 l^\sharp\right)\otimes l .
$$
Since $\partial v=d^{-2}\partial h$, the two terms of
$\partial\mathcal Z+(U_q\otimes\partial q)\mathcal Z$ cancel.
Here $\mathcal S=0$ even if $\Theta\ne0$.
The infinite plane profiles are local tests outside the global
Sobolev class. The sharpness examples (T4)–(T6) use global
Sobolev data.
