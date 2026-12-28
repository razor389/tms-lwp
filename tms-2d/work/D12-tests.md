# D12f · Tests on short intervals of smooth existence

22 December 2026 · [Projection](D12-chord.md) · [Time comparison](D12-transfer.md) · [Smooth data](D11-tests.md)

## 1. A family at fixed spatial scale

We test the distinction between a pointwise kernel bound,
an averaged error and propagation of norms. Take the horizontal
plane $p=0$. Fix $j\ge1$, $r=2^{-j}$ once and for all.
Take a real Schwartz function $f$ with smooth compact Fourier
support in $|\xi|>2/r$. Use the data
$$
 F(0,x)=0,\qquad \partial_t F(0,x)=a f(x),\qquad
 a=c_0\eta,\qquad d=\eta r .
 \tag{1}
$$
The constant $c_0>0$ is fixed and small, and $\eta\downarrow0$.
We use both signs of time. For the pointwise test take
$J=[0,8d]$ or $[-8d,0]$. For the midpoint test use
$J=[-4d,4d]$.

These are data on the entire plane. D11d §1 constructs the
required smooth solution for a fixed time depending on
the support radius, for all sufficiently small $a$.
Indeed the linearization at $q=0$ has the same symmetric
constant matrices also for $p=0$. With the support fixed
the convergent series there bounds $q$ in each fixed
$C_tH^m$ by $C_{m,f}a$. This follows by multiplying the
degree $N$ estimate by $(1+NR)^m$, where $R$ is a fixed
frequency radius, and summing on a smaller interval.
Time derivatives obey the same type of bound by the solved
equation. This uses no propagation conclusion of D02.
For sufficiently small $\eta$ all the intervals above
are contained in this period of existence.
The timelike margin is at least $1/2$, $E\simeq_f a$,
$B(t)\lesssim_f a$, $\mathcal I(J)\lesssim_f d a^2$,
and $H_\sigma\lesssim_f a$ by the same bounds, summing
a geometric tail. Take $c_0$ small to meet even the
condition $E\le c_1\eta$.

The frame and density differ from their flat values by
$O_f(a^2)$, including any fixed number of derivatives.
For the frame, every transition difference in D11a (3)
contains $q_l$ and $U_{s_l}=H_{s_l}s_l$. Derivatives of
the first factor sum absolutely at each fixed order by
the smooth estimates. The other factor and its derivatives
are $O_f(a)$ uniformly in $l$. The product rule and Gram
normalization give the claim. Constants depending on $r,f$
are allowed in these tests and stay fixed as $\eta$ varies.

## 2. The window factor and the pointwise kernel loss

Set $P=(0,x)$, $R=(\iota d s,y)$ with $1<s<2$,
$z=y-x=rZ_1$ for a spatial vector $Z_1$ with $|Z_1|<1/4$.
On the initial slice $s_j=0$ and $\partial s_j=0$.
Indeed $S_j f=0$ by the upper frequency support, and
$F_{tt}=0$ by the equation with vanishing spatial slope
and Hessian. At every level the partial frame is diagonal
on this slice. Its time column in the limit is
$(1-a^2 f(x)^2)^{-1/2}\partial_t$.
At level $j$ the seed time vector can acquire a contribution
from the lower transitions only if there are lower blocks.
They all vanish by the support choice, and their derivatives
vanish as well.

Thus $\pi$ at $P$ is projection to the first three coordinates,
its derivative is zero, and $\vartheta=h/r$ exactly.
Equation (7) of D12a gives
$$
 \Xi_0^0(P,R)=
     \frac{a^2}{2r}\big(f(y)^2-f(x)^2\big)
     +O_{r,f}(a^4+a^2\eta). \tag{2}
$$
Here the change in the time component of the full frame
from $(0,y)$ to $R$ costs $O_f(a^2 d)$ before division
by $r$.

Choose $s,Z_1$ with $k'(s)\psi(Z_1)\ne0$, $Z_1\ne0$.
Such points exist by the mass, smoothness and nonzero
Laplacian of the spatial bump. For any nonzero $f$ as above
some $x$ has $f(x+rZ_1)^2\ne f(x)^2$ since $f$ decays
at infinity. The chosen difference is independent of $\eta$.
For the unnormalized window in D08b put
$D=r^{-1}\int_{J\cap[-C_0r,C_0r]}B$. Then $D\lesssim_f\eta a$,
so a bound on $|\Xi_0^0|$ by
$C D(D+B_P+B_R)$ would cost only $C_f\eta a^2$.
This contradicts (2) as $\eta\downarrow0$. The lower
bound on the length of the window in D08b was essential
for that stronger estimate. D12a (6) retains the endpoint
squares.

For the raw commutator of D12b (6), the term with $k'$ has
magnitude comparable to $a^2\eta^{-2}r^{-4}$ at these
points. The spatial terms and divergence cost at most
$C_{r,f}a^2/\eta$. Even the normalized commutator has
the same leading term. In fact for this fixed smooth family
$\partial_R\Xi_c=O_{r,f}(a^2)$ by D12a (7).
When computing either mass derivative, freeze $\Xi_c^0$
at $R_0=(0,y)$ in the time derivative term. Its variation
is $O_{r,f}(\eta a^2)$ and the frozen term uses
D12b (5) with $\delta_p=O_f(a^2)$. Thus both mass
derivatives are $O_{r,f}(a^2)$, as is $e_c\alpha$.
By D12b (4), (7) the normalization changes the kernel
by at most $C_{r,f}(a^2/\eta+a^4/\eta^2)$.
Consequently the extra factor $\eta^{-1}$ in the absolute
pointwise bound relative to $D_{d,r}\mathcal W$ cannot be
removed uniformly. This leaves room for D12e after integration.

## 3. The size of the midpoint error

In (1) choose the Fourier support in $2<r|\xi|<3$
away from $\xi_1=0$ and take $f\ne0$. The cosine bound of
D12c §1 is still positive with $\cos(3/4)$ in place of
$\cos(1/2)$. Hence $P_r^\psi\partial_{11}f\ne0$.
At the midpoint $t_m=0$, $w_{11}=0$ and
$$
 \partial_t w_{11}(0)=a\partial_{11}f+O_{L^2_x}(a^3),
 \qquad \sup_J\|\partial_t^2 w_{11}\|_2\lesssim_f a .
$$
Indeed the two spatial frame columns are unaltered on
that slice and differentiating them costs $O_f(a^2)$
times a second form of size $O_{L^2}(a)$. The height
factor $a_q=1+O_f(a^2)$ has the same derivative bound.
The second estimate uses the fixed smooth norms of §1.

Put $m_1=\int s k(s)\,ds>0$. Since $U_{j,11}(0)=0$,
Taylor expansion of the flat average in D12d §2 gives
$$
 (U_j^\iota)_{11}(0)=
       \iota d\,m_1 a\, P_r^\psi\partial_{11}f
                  +O_{L^2_x}(d a^3+d^2 a).
$$
The error in replacing $U_j^\iota$ by $F_j^\iota$ costs
$C_{r,f}a^3$ by D12d (4) since $\delta_p=E^2$ and
$\mathfrak d_j\lesssim_f a$. As $a=c_0\eta$, both errors
are $o(\eta a)$ for fixed $r$. Therefore
$$
 \|(F_j^\iota-U_j)(0)\|_2\gtrsim_{r,f,k}\eta a,\qquad
 \|F_j^+(0)-F_j^-(0)\|_2\gtrsim_{r,f,k}\eta a .
 \tag{3}
$$
This proves sharpness of the factor $\eta$ in D12d (1)
for the vector comparison on actual smooth graphs.
The equality of the two flat evolution norms in D12d (7)
allows transfer without estimating their vector difference.
Neither test gives a lower regularity bound for well-posedness.
