# D34 · Low spatial frequencies on a tilted graph

23 December 2026 · [Trace estimate](D34.md) · [Audit](D34-audit.md) · [Smooth construction](D33-tests.md)

## 1. Which constants can be uniform?

In §18 of the two-dimensional manuscript the scalar data
are chosen from the trace $H=G_*(s)$ of the identity
profile. Estimate (18.3) bounds the inverse powers of
$r|D_x|$ on the band $a_0\le r|\xi|\le A_0$. We show
that both losses $a_0^{-1}$ and $a_0^{-2}$ in the
geometric term are possible on smooth exact graphs,
even when $(dG)_{12}=0$. The same example tests the
quadratic power of the time tilt in (18.2). At one fixed
frequency the height datum can already grow like
$\sqrt{\log(1/a_0)}$ as $a_0$ decreases. These statements
hold at fixed positive graph smallness. Proposition 18.2
chooses the smallness thresholds after the band.

Use the positive half at $s=0$, $r=\lambda^{-1}=2^{-j}$
and $I=J=[0,Lr]$, where $L\ge 1/c_*$ is fixed. Choose a
real even smooth compactly supported test $\psi$ with
zero integral and
$$
 S_{ij}=\int z_i z_j\psi(z)\,dz,\qquad S_{11}\ne0.
 \tag{1}
$$
This is compatible with (17.13). To the test there one may
add a small multiple of $\partial_1^2$ of an even smooth
compactly supported unit bump. The second moment in the
first direction changes by twice that multiple and the
strict $L^1$ error bound persists. Fix all support
constants, $c_*$ and $L$ after this choice.

Put $K=K_{I_3}$ on this half, with variables $(\tau,z)$.
By (15.1), (15.12) and (15.15),
$$
\begin{aligned}
 &1\le\tau\le2\quad\text{on the support},\\
 &\int K(\tau,z)\,dz=\int z_i K(\tau,z)\,dz=0,\\
 &\int z_i z_j K(\tau,z)\,d\tau\,dz=S_{ij}.
\end{aligned}\tag{2}
$$
The second line holds at each $\tau$. The terms of
degree zero and one in the spatial variables will drop out
of the expansion in §3.

## 2. A fixed smooth solution

Use a plane with $\ell=(\kappa,0,0)$ and
$p=(\kappa/\sqrt{1+\kappa^2},0,0)$ for a fixed admissible
$\kappa>0$. Choose a real Schwartz function $F_0$ with
spatial Fourier support in $|\xi|<1$ and
$\partial_x F_0(0)=(1,0)$. For instance multiply $x^1$
by a real even Schwartz function with that support and
value one at zero. In the normalized coordinates take
$$
 (F,\partial_tF)(0)=(a F_0,0),\qquad 0<a\ll1 .
 \tag{3}
$$

Here is a construction on $[0,1]$ independent of $r$.
As in §2 of the supplement to §17, use the sum of Fourier
$L^1$ and $L^2$ norms, written $\|\cdot\|_{\mathcal A}$.
In (5.4) the linear evolution is unitary at each spatial
frequency. The analytic terms of degree $m\ge2$ have one
spatial derivative and combined coefficient and algebra cost
at most $C^m$. Starting with the linear evolution of
$(0,a\partial_x F_0)$, form the degree $n$ terms $v_n$
by the evolution integral of all lower products of total
degree $n$, with zero higher data. Each term has support in
$|\xi|\le n$. For $\eta=a\|\partial_x F_0\|_{\mathcal A}$,
$$
 \|v_n(t)\|_{\mathcal A}\le
       \eta^n C_*^{n-1} n^{-2}e^{nt}.
 \tag{4}
$$
Indeed $n\int_0^t e^{nl}\,dl\le e^{nt}$ absorbs the
derivative. The sum of $\prod_i n_i^{-2}$ over positive
indices of total $n$ is bounded by $C_1^{m-1}n^{-2}$ by
splitting the two-factor convolution at $n/2$ and iterating.
The induction closes for
$\sum_{m\ge2}C^m(C_1/C_*)^{m-1}\le1$.

Take $a$ sufficiently small that $\eta C_*e<1/2$ and the
series stays in the analytic ball. The support bound gives
convergence with every fixed number of spatial derivatives,
and the equation gives smoothness in time. The lower rows
give $q=dF$ with $F=aF_0+\int_0^t q_0(l)\,dl$. The solution
is real, timelike and satisfies
$\sup_{[0,1]}(\|q(t)\|_{H^4}+B(t))\lesssim a$ by (4)
and Bernstein's inequality. Thus (11.1) holds with
$\varepsilon=C a$. For every fixed small $\delta>0$,
(2.6) holds on $[0,Lr]$ for all sufficiently small $r$
since $Lr+\mathcal I([0,Lr])\lesssim Lr$.

## 3. The limit of the averaged form

At $t=0$ every partial slope equals $q(0)$ since the
spatial frequencies lie in the unit ball. The first
projection in (11.5) gives $I_3-U_q\otimes q$. All
subsequent transitions are identities. Put $w=a\partial_xF_0$,
$D^2=1+(1+\kappa^2)|w|^2$, $D>0$. By (2.4),
$U_q=D^{-2}(-\kappa,(1+\kappa^2)w)$.
The Gram matrix before (11.9) is
$m-(1+\kappa^2)D^{-2}q\otimes q$. Thus the normalization
multiplies by $D$ in the spatial direction $w$ and leaves
the other two directions fixed. The common frame
$A(x)=e^{(j)}(0,x)=e(0,x)$ fixes the time column, has
spatial block with eigenvalue $1/D$ along $w$ and one
on its orthogonal complement, and satisfies
$$
 A^0{}_i=\kappa w_i/D,\qquad
 (A^{-1})^0{}_i=-\kappa w_i.
 \tag{5}
$$
These identities extend to $w=0$ by continuity. Hence
$\vartheta_j(0)\simeq a$ uniformly in $j$. Define
$$
 M(x)=S_{ij}A^0{}_i(x)A^0{}_j(x),\qquad
 M_0(x)=\kappa^2 S_{ij}\partial_iF_0(x)\partial_jF_0(x).
 \tag{6}
$$
Thus $M/a^2=M_0/D^2\to M_0$ in $C^1$ as $a\downarrow0$.
Since $M_0(0)\ne0$ and $M_0$ decays to zero, there is
an open ball on which $M_0$ and some $\partial_i M_0$
each have a fixed nonzero sign. Choose a nonnegative
nonzero $\zeta\in C_c^\infty$ in this ball.

Choose $h\in C_c^\infty((0,L))$ equal to $\sigma^2$ on
$1/2\le\sigma\le3$. Put
$$
 G_r(t,x)=h(t/r)(\zeta(x),\partial_x\zeta(x)),\qquad
 H_r=(G_r)_{K_*}(0).
 \tag{7}
$$
We have $(dG_r)_{12}=0$ and
$E_{G_r}+\mathcal F_{G_r}\lesssim1$. In fact the mixed
curl and divergence cost at most one time derivative of
$h(t/r)$ in $L^1_t$, and harmonicity gives the divergence
$H_q^{\alpha\beta}\partial_\alpha(G_r)_\beta$.
The full curl is allowed to be nonzero.

For this fixed graph, as $r\downarrow0$ along dyadic scales,
$$
 H_r\longrightarrow H_\infty=M(\zeta,\partial_x\zeta)
          \quad\text{in } L^1_x\cap L^2_x .
 \tag{8}
$$
Indeed $P=(0,x)$, $R=P+r(\sigma,y)$ in (18.4).
The smooth height gives $\epsilon_F/r\to0$, the two
frames cancel in the limit and the subtracted mass tends
to zero by (13.21). Changing variables
$(\sigma,y)=A(x)(\tau,z)$ in the limit cancels the
density since $\varrho(P)\det A(x)=1$. The scalar factor
left on the input is
$$
 \int K(\tau,z)\,
       h(A^0{}_0\tau+A^0{}_i z_i)\,d\tau\,dz
       =M(x).
 \tag{9}
$$
Smallness and the fixed compact support put the argument
of $h$ in $[1/2,3]$. Expand the square and use (2).
All integrands before the limit are bounded by a constant
times the indicator of a fixed compact set in $(x,\sigma,y)$
by (18.4), (7) and the support box. This gives (8).

## 4. The two powers at the lower band edge

Both the time component and a spatial component of
$H_\infty$ have nonzero mean of size comparable to $a^2$.
For the latter use
$\int M\partial_i\zeta=-\int(\partial_i M)\zeta$.
The limit of $H_\infty/a^2$ as $a\downarrow0$ has the
same nonvanishing property, with $M_0$ in place of $M/a^2$.
By continuity of the spatial Fourier transform there is
a fixed small $b_1>0$ such that on the annulus
$b_1\le|\xi|\le2b_1$ each entry below has $L^2_\xi$
norm at least $c a^2$,
$$
 \widehat H_{r,0},\qquad
 \omega\cdot\widehat H_{r,{\rm sp}},\qquad
 \omega^\perp\cdot\widehat H_{r,{\rm sp}},
 \qquad \omega=\xi/|\xi| .
 \tag{10}
$$
Indeed for a constant vector $m$ the angular integrals of
the last two squared projections are both $\pi|m|^2$.
First choose the annulus for the limit with $M_0$.
Then take $a$ small and $r$ sufficiently small depending
on $a$, using (8). In particular the transverse norm in
(18.2) can be at least $c a^2$ while the spatial curl
vanishes and $L_p\mathfrak m_j(0)\to0$. Thus the square
of the tilt is necessary in general. The off-band term
in (18.2) also requires it. Take $a_0=3b_1r$ and
$A_0=r^{-1}$ to leave (10) below the band while both
band errors tend to zero.

Take $a_0=b_1 r$ and fix $A_0>1$. The annulus in (10)
lies inside the band for all small $r$. By (18.10),
$$
\begin{aligned}
 \|(r|D_x|)^{-m}\Pi H_r\|_2
       &\gtrsim a^2 a_0^{-m},\qquad m=1,2,\\
 \lambda\|w_0\|_2&\gtrsim a^2 a_0^{-1},\qquad
 \|(2D_0^2)^{-1}d_s\|_2\gtrsim a^2 a_0^{-2}.
\end{aligned}\tag{11}
$$
Here $s=0$. These orders agree with (18.3) and (18.11),
since $\gamma_j(0)\lesssim a^2$ for all sufficiently
small $r$ at fixed $a$. They concern the prescribed data,
before the optical comparison.

## 5. The cost of exact matching

Now keep $r$ fixed sufficiently small. By (8),
$m_r=\widehat H_{r,{\rm sp}}(0)\ne0$. The trace has
compact spatial support so its Fourier transform is
Lipschitz. Keeping $A_0$ fixed and letting $a_0\downarrow0$
at this one frequency gives
$$
\begin{aligned}
 \lambda^2\|w_0\|_2^2
 &=\lambda^2\int_{a_0\lambda}^{A_0\lambda}
   \int_{\mathbb S^1}
        |\omega\cdot\widehat H_{r,{\rm sp}}(\rho\omega)|^2
               \,d\omega\,\frac{d\rho}{\rho}\\
 &=\pi\lambda^2|m_r|^2\log(1/a_0)+O(1).
\end{aligned}\tag{12}
$$
The constant in the last line can depend on $r$, the
graph and the tests.

We show that this obstruction is attained for simultaneous
matching of the two rows. Use the phases on $[0,Lr]$
from §§6–7 of the manuscript, with the common time $t_*$
from its §5.2.
Let the smooth radial input cutoff in (4.2) have modulus
at most one, be one on $[a_0,A_0]$ and have support in
$(0,2A_0]$ in the rescaled radius. For $s=0$ put
$$
 \mathcal C_r(a_0)=\inf\{\|f\|_2:\Pi\mathcal A_s f=d_s\}.
 \tag{13}
$$
For fixed $L,A_0$, all sufficiently small $a>0$ and then
all sufficiently small dyadic $r>0$ depending on $a$,
we have
$$
 \mathcal C_r(a_0)\simeq
       \frac{a^2}{r}\left(1+\log\frac{b_1r}{a_0}\right)^{1/2},
          \qquad 0<a_0\le b_1r .
 \tag{14}
$$
In particular the cost at $a_0=b_1r$ is comparable to
$a^2/a_0$. At fixed graph and frequency the growth as
$a_0\downarrow0$ is of order $\sqrt{\log(1/a_0)}$.
The constants in (14) may depend on $L,A_0$ and
the fixed tests. They are uniform in $a,r,a_0$ in
the indicated order and independent of derivatives
of the input cutoff.

These conclusions are specific to this family and the
short interval of length $Lr$. We cannot invoke Proposition
18.2 uniformly as $a_0$ decreases at fixed graph size.
We give a direct inversion using the rescaled radius and
angle. All frequency restrictions below refer to the
trace at time zero.

## 6. Phase estimates on this family

Write $R=r|\xi|$, $\omega=\xi/|\xi|$. Since the initial
height and velocity are supported in the unit frequency
ball, $h_c(0)=dh_c(0)=0$. By (4.2) and homogeneity, for
each sign $\sigma=\pm1$,
$$
\begin{aligned}
 \Phi_\sigma(0,x,\xi)
   &=x\cdot\xi+\sigma t_*|\xi|+R c_\sigma(x,\omega),\\
 c_\sigma&=\frac{\sigma}{r}
          \int_{t_*}^{0}\big(Y_0(t,x,\sigma\omega)+1\big)\,dt,\\
 -\lambda^{-1}\partial_t\Phi_\sigma(0,x,\xi)
   &=R v_\sigma(x,\omega),\qquad
 v_\sigma=-\sigma Y_0(0,x,\sigma\omega).
\end{aligned}\tag{15}
$$
Here $Y=d\mathcal U$ is the coarse covector in (4.5).
Through order four in the angle,
$$
 \|c_\sigma\|_{L^\infty_x\cap L^2_x}
    +\|v_\sigma-\sigma\|_{L^\infty_x\cap L^2_x}\lesssim_L a
 \tag{16}
$$
uniformly on the circle. Use the sum of the two norms.

Indeed (4) bounds every fixed spatial derivative of the
smoothed slope $v$ in both norms by $C a$, uniformly
in $r$. At a unit label $\eta$ the Hamiltonian of (6.3)
is a smooth function of $v$ and the momentum away from
zero. The rays of (6.4) keep their momenta in a fixed
annulus. Derivatives in the starting point and label
through order four of the ray position and momentum
are bounded uniformly, by differentiating the ordinary
differential equations on an interval of length at most
one. At each order the equation is linear in the highest
derivative with bounded lower products. The position
map and its inverse have uniformly bounded Jacobians by
(6.7). Implicit differentiation also bounds all positive
order derivatives through four of the inverse.

To see the spatial integrability, follow the ray arriving
at $(t,x)$ with initial label $\eta$. Integrate the momentum
equation from $t_*$ to $t$. Each differentiated integrand
still contains a positive spatial derivative of $v$ at
the ray position, since $\partial_x\mathfrak h$ in (6.4)
is taken at fixed momentum. All other factors are bounded.
At fixed $t,\eta$ the map from $x$ to the intermediate
position is the composition of two uniformly invertible
position maps, one inverted. Thus the spatial $L^2$ cost
of this factor is $O(a)$ also after the change of variables.
This bounds $Y_{\rm sp}-\eta$ in both norms through four
angular derivatives. Subtract the flat root in (6.3)
to get the same bounds for $Y_0+1$. Since $t_*\le Lr$,
(16) follows.

## 7. Simultaneous matching

Denote the unitary spatial Fourier transform by $\mathcal F_x$.
For an amplitude $B(x,R,\omega)$ define
$$
 T[B]g(x)=\frac1{2\pi}\int e^{ix\cdot\xi}
            B(x,r|\xi|,\xi/|\xi|)g(\xi)\,d\xi .
$$
Suppose $g$ is supported in $0<R\le 2A_0$. If $B$ and
its derivatives in $R$ and the angle through total order
four are bounded in $L^\infty_x$ and $L^2_x$ by $M$ on
a fixed larger interval extending across zero, then
$$
 \|T[B]g\|_2+\|T[B]g\|_1\lesssim_{A_0} M\|g\|_2 .
 \tag{17}
$$
Multiply $B$ by a smooth cutoff in the real variable $R$
equal to one on $[0,2A_0]$. Extend periodically on the
larger interval and expand in this variable and the angle.
Applying the square of one minus the Laplacian on the
two-torus bounds the coefficients in both spatial norms
by $C M(1+|n|^2)^{-2}$, $n\in\mathbb Z^2$. Each term is
a coefficient times an inverse Fourier transform of $g$
multiplied in frequency by a unimodular factor. Absolute
summation and Plancherel give (17) by Hölder's inequality.

Put $P_\sigma=\exp(iR c_\sigma)$ and
$$
 B_\sigma=(P_\sigma-1)/R,\qquad
 C_\sigma=v_\sigma P_\sigma-\sigma .
$$
By (16), both symbols satisfy (17) with $M\lesssim_{L,A_0}a$.
Use $B_\sigma=i c_\sigma\int_0^1 e^{itR c_\sigma}\,dt$
at and across zero. For $P_\sigma=1+R B_\sigma$ the
constant part gives the ordinary inverse transform.
Thus (4.2) and (15) imply
$$
 \|\lambda\psi_f(0)\|_2\lesssim_{L,A_0}\|f\|_2
 \tag{18}
$$
with the cutoff left on the input, even outside the band.
For the lower bound in (14), take $r$ small enough in
(8) that $\|H_r\|_1+\|H_r\|_2\lesssim a^2$ and
$|m_r|\gtrsim a^2$. The fixed compact support also gives
$\|\partial_\xi\widehat H_r\|_\infty\lesssim a^2$.
Hence, taking $b_1$ small enough in (10), the squared
angular integral in (12) is at least $c a^4$ throughout
$0<\rho\le2b_1$. This choice uses only the fixed bounds
after division by $a^2$. Integrate from $a_0/r$ to
$2b_1$ in (12) and apply (18) to any matching input.

For the upper bounds restrict $f$ to the band where
the cutoff is one and write
$g_\sigma=R e^{i\sigma t_*|\xi|} f_\sigma$.
The Fourier transforms of the projected rows
$(|D_x|\psi_f,i\partial_t\psi_f)$ at zero on this band
are
$$
\begin{aligned}
 \mathsf U g+\mathsf E g
   &=\sum_{\sigma=\pm1}
       \begin{pmatrix}1\\\sigma\end{pmatrix} g_\sigma
    +\sum_{\sigma=\pm1}
       \begin{pmatrix}
          R\,\mathcal F_x T[B_\sigma]g_\sigma\\
          \mathcal F_x T[C_\sigma]g_\sigma
       \end{pmatrix}.
\end{aligned}\tag{19}
$$
In the first error row $R$ multiplies the output. Indeed
the input factor $R^{-1}$ cancels against $P_\sigma-1$
there. The second row uses the time derivative in (15).

## 8. The norm of a matching input

The matrix $\mathsf U$ in (19) has orthogonal columns
of length $\sqrt2$. By (17), the Fourier $L^\infty$
bound by the spatial $L^1$ norm and $R\le A_0$ on the
output,
$$
 \|\mathsf E g\|_{L^2_\xi}+
 \|\mathsf E g\|_{L^\infty_\xi}\lesssim_{L,A_0}a\|g\|_2 .
 \tag{20}
$$
For small $a$ the sum is invertible on the band in $L^2$
by the Neumann series, uniformly in $a_0$ and $r$.
Take the right side data
$$
 d'=(|\xi|\widehat w_0,i\widehat w_1).
$$
Since $|\xi|>0$ throughout the band, solving for these
rows gives the desired matching in (13) after undoing
the input change. We have
$$
 \|g\|_2\lesssim\|d'\|_2\le\|H_r\|_2,\qquad
 \|g\|_\infty\lesssim
       \|\widehat H_r\|_\infty+C_{L,A_0}a\|g\|_2 .
 \tag{21}
$$
For the second estimate apply the constant matrix inverse
to $d'-\mathsf E g$ and use (20).

By (8) and (21), $\|g\|_\infty+\|g\|_2\lesssim a^2$
for sufficiently small $r$ depending on $a$. On
$R\ge b_1r$ use the $L^2$ estimate. On $a_0\le R\le b_1r$
use the supremum and polar integration. Since
$|f_\sigma|=|g_\sigma|/R$, this gives
$$
\begin{aligned}
 \|f\|_2^2
 &\lesssim(b_1r)^{-2}\|g\|_2^2
     +r^{-2}\|g\|_\infty^2\int_{a_0}^{b_1r}\frac{dR}{R}\\
 &\lesssim a^4 r^{-2}\left(1+\log\frac{b_1r}{a_0}\right).
\end{aligned}
$$
This proves (14). The construction controls matching at
one trace. It asserts no uniform spacetime or wave error
bound as the band changes. These tests of the scalar
comparison give no sharpness conclusion for the Cauchy
problem.
