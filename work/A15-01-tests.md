# A15-01 · Exact graph tests at low output

21 December 2026 · [Card](A15.md) · [Fields](A15-01-fields.md) · [Result](A15-01.md)

The negative examples use nontrivial families $A>0$,
$0<q_*\le1$. A13 supplies the exact graphs on the same $I$.
The sharp threshold for the differentiated estimates concerns
the stated tuple and its indicated components. It does not
follow from failure of an absolute dyadic sum.

## Signs, zero frequency and timelike segments

For the local null wave $\phi=f(u)$, $u=x^1-t$, put $r=f'(u)$.
Direct graph calculation gives
$$
 Q=1,\quad \Theta=f''du\otimes du,\quad
 L'=\mathbf g^{-1}du=\partial_t+\partial_1,\quad
 b=\sqrt{1+r^2},\quad n=1/b,\qquad
 \beta^1=-r^2/(1+r^2),\quad L=bL'=T+N .
$$
Here $du(L')=0$, the null gradient is affine, and
$\operatorname{tr}_{\mathbf g}\Theta=0$. With $z=F(u)$,
$w=t$ the scalar and vertical homogeneous equations coincide
and both tests solve them. Then $\pi_z=-F'$, $\pi_w=1+r^2$
and (N3) gives $J^0=(1+r^2)F+tF'$,
$J^1=r^2F+tF'$. Their coordinate divergence is zero, even
where $\partial_t$ is spacelike. This is a local sign test
only.

A smooth Sobolev velocity with Fourier transform
$|\xi|^{-1}\chi(\xi)$, for a real even smooth compact cutoff
equal to one near zero, lies in every inhomogeneous Sobolev
space and has infinite $\dot H^{-1}$ norm. Scaling it down with
zero height fits any $0<q_*<1$ and $A>0$. The pure velocity
example requires this strict inequality. Thus the homogeneous comparison
requires finiteness of the input difference. No such restriction
belongs in the $X_0$ estimate. Also a segment between arbitrary
admissible endpoints need not stay timelike. Use compact heights
equal to $\pm 2 x^1$ on $B_2$ and a common velocity $2\chi_0$
with $0\le\chi_0\le1$ smooth supported in $B_1$, equal to one
near zero. Both endpoints have $Q\ge1$ and bounded data for
some $A$, but the midpoint has $Q=-3$ near zero. This checks
the need to separate the distant pairs in [P2](A15-01-pairs.md).

## A concentrated increment on a nonzero background

Let $s=7/4$. Fix a real Schwartz function $b_0$ with Fourier
support in $B_{1/4}$ such that $d=\partial_1 b_0$ has
$d(0)=d_*>0$. For instance take its Fourier transform
$-\mathrm i\xi_1$ times a nonnegative even bump there.
Fix real nonzero Schwartz $\Psi$ with smooth Fourier transform
supported in $3/4<|\xi|<5/4$, and set $V=\partial_{11}\Psi$.
Use $c=1/2$, $\lambda=2^{J+2}$, $n=J+3$ for large $J$, and
$\alpha=\varepsilon\lambda^{-1/4}$. The data are
$$
 \begin{aligned}
 D_{\rm low}&=(b_0,c d),\\
 D_\lambda&=\big(b_0+\alpha\lambda^{-1}d^2\Psi(\lambda x),
                        c d+\alpha d\,V(\lambda x)\big).
 \end{aligned} \tag{E1}
$$
The added data have Fourier support in $\lambda/2<|\xi|<2\lambda$
for all sufficiently large $\lambda$ by convolution with fixed
compactly supported Fourier profiles. Thus $S_JD_\lambda=D_{\rm low}$
and $S_nD_\lambda=D_\lambda$ exactly. Also
$$
 \partial_1\phi_0=d\big(1+\alpha d(\partial_1\Psi)(\lambda x)
             +2\alpha\lambda^{-1}(\partial_1d)\Psi(\lambda x)\big),
 \quad \phi_1=d(c+\alpha V(\lambda x)).
$$
For large $\lambda$ the former has modulus at least that of
the latter everywhere, including at zeros of $d$, so $Q\ge1$.
With $u_\lambda=q[D_\lambda]-q[D_{\rm low}]$ and
$h=\|u_\lambda\|_2$,
$$
 h\asymp\alpha\lambda^{-3/2},\qquad
 \|u_\lambda\|_{H^a}\asymp_a \lambda^a h
 \quad(a\ \text{fixed}). \tag{E2}
$$
Change variables $y=\lambda x$. The rescaled slope divided by
$\alpha$ tends in $L^2_y$ to
$(d_*V(y),d_*^2\partial_y\Psi(y))$, which is nonzero. The
term with a derivative on $d^2$ has a factor $\lambda^{-1}$.
Bounded coefficients times Schwartz profiles dominate uniformly.
This proves (E2) by annular support. The low profile can first
be chosen small and nonzero, then $\varepsilon>0$ fixed small,
to fit any positive $A$ since $\lambda^s h\asymp\varepsilon$
and the high height is measured by its gradient on this annulus.

## A nonzero output in the unit ball

Take a real Schwartz test $\zeta$ with Fourier support in
$B_{1/2}$ and $\zeta(0)=1$. It tests $P_0$ exactly. Write
$p=q[D_{\rm low}]\big(0\big)$ for the low initial covector at the
spatial origin, with $p_0=cd_*>0$. Below, $\Delta$ is the
difference of the physical graphs at the two cutoff labels,
and all evaluations in (E3) are at initial time. For
$$
 F=C_{ij}(v,W)\partial_i W_j+D_i(v,W)\partial_i v
$$
with smooth coefficients near the compact range, one has
$$
 \boxed{\displaystyle
 \langle\Delta F(0),\zeta\rangle
   =\alpha^2\lambda^{-2}d_*^3
     \sum_{i,j}(\partial_v C_{ij}-\partial_{W_j}D_i)(p)
                 \int V\,\partial_{ij}\Psi\,dy
       +o(\alpha^2\lambda^{-2}).} \tag{E3}
$$

Indeed the terms linear in $u_\lambda$ or $\partial_xu_\lambda$
pair to rapid decay by Fourier support, after integrating the
derivative onto fixed smooth coefficients times $\zeta$.
Quadratic terms with a derivative on the low background cost
$O(h^2)$. The nonlinear remainder with a derivative on the
increment costs at most
$C\|u_\lambda\|_\infty h\|\partial_xu_\lambda\|_2
\lesssim\alpha\lambda h^2=o(\lambda h^2)$.
In the remaining first coefficient variation times one
differentiated increment, change variables as in (E2).
Here $\partial_x u_\lambda(y/\lambda)/(\alpha\lambda)$
has the differentiated limiting profile, with the same
Schwartz domination. The measure contributes $\lambda^{-3}$.
The terms $\int V\partial_i V$ and
$\int\partial_k\Psi\,\partial_{ij}\Psi$ vanish by integration
by parts and odd derivative order. The remaining cross terms
are exactly (E3), with the minus sign from integrating
$\partial_i V$ by parts.

For $F=\partial_t v$ the solved graph equation in
[G1–G2](A15-01-fields.md) gives
$$
 \partial_v C_{ij}-\partial_{W_j}D_i
   =-4v\left(\frac{\delta_{ij}}{1+|W|^2}
          -\frac{W_i W_j}{(1+|W|^2)^2}\right).
$$
This matrix is negative definite at $p$. The matrix of
integrals is positive semidefinite and nonzero by Plancherel,
with entries $\int\xi_1^2\xi_i\xi_j|\widehat\Psi|^2\,d\xi$.
For $\Theta_{11},\mathbf\Gamma^0_{11},k_{11}$ only
$\partial_v C_{11}$ occurs. The values are respectively
$$
 v Q^{-3/2},\qquad -Q^{-1}-2v^2 Q^{-2},\qquad
                  \sqrt{1+|W|^2}\,Q^{-3/2}.
$$
All are nonzero at $p$ and $\int V\partial_{11}\Psi>0$.
Thus for each of these four fields and every fixed $a$,
$$
 \frac{\|\Delta F\|_{X_{a-1}}}{\|u_\lambda\|_{H^a}}
    \gtrsim_a\frac{\lambda h^2}{\lambda^a h}
    \asymp_a\varepsilon\lambda^{-3/4-a}. \tag{E4}
$$
This disproves the upper bound for **every $a<-3/4$**, even
for a finite cutoff tail. It also excludes [G1](A15-01-fields.md)
with the solution norm on its right. Indeed take
$r=\max(a,-7/8)$, so $-1<r<-3/4$. By [T2](A15-01-tail.md)
we have $\|\Delta q\|_{X_a}\le\|\Delta q\|_{X_r}\lesssim_r
\lambda^r h$, so the ratio with this denominator grows at
least like $c_r\varepsilon\lambda^{-3/4-r}$.
The ordinary spatial derivatives $\partial_x q$ alone retain the direct slope bound
by projection. The reverse estimate for $(\mathbf\Gamma,k)$
fails even above this index by the fixed-band small-amplitude
example [A14 (E3)](A14-01-tests.md), valid at every fixed
weight by raising the auxiliary integer order there.

## What the test implies for the slope

Let $U=\Delta q$. In particular (E3) gives
$|\langle\partial_t U_0(0),\zeta\rangle|\gtrsim\lambda h^2$,
whereas $\langle U_0(0),\zeta\rangle=0$.
The fixed low graph is smooth. By [A14 (D2)](A14-01-data.md)
on at most three increments,
$\|\partial_x^j U\|_{C_I L^2}\lesssim\lambda^j h$ for $j\le2$,
using (T1) of A14 at weight zero for the data. We claim
$$
 \sup_I|\langle\partial_t^2 U_0,\zeta\rangle|
            \lesssim h+\lambda^2 h^2\lesssim\lambda^2 h^2
 \quad\text{for large }\lambda. \tag{E5}
$$
Apply the solved equation twice. The only types are
$C(q)\partial_x^2q$ and $D(q)(\partial_x q)^2$ with smooth
coefficients. Expand around the fixed lower graph.
All linear terms cost $O(h)$ by moving spatial derivatives
to the smooth tested coefficients, uniformly in time. For
the remainder, coefficient differences cost $C|U|$ and
second remainders cost $C|U|^2$. Use $L^2\cdot L^2$ on
$U\partial_x^2U$, $(\partial_x U)^2$, $U\partial_x U$ or
$U^2$, with the remaining coefficients bounded. This proves
the first inequality. For the last, $\lambda^2h\to\infty$
at fixed $\varepsilon$.

At $t=\delta/\lambda$ with $\delta>0$ fixed sufficiently small,
Taylor's formula and (E5) yield
$|\langle U_0(t),\zeta\rangle|\gtrsim\delta h^2$.
The same holds at $-\delta/\lambda$. Consequently
$$
 \frac{\|U\|_{X_a}}{\|u_\lambda\|_{H^a}}
       \gtrsim_a\varepsilon\lambda^{-7/4-a}. \tag{E6}
$$
This excludes slope upper bounds for $a<-7/4$.
For **arbitrary pairs** use the high-order obstruction
in [A13 (T2)–(T3)](A13-01-tests.md) with $l=s$.
The initial slope difference costs $O_a(\lambda^{-1})$ in
$H^a$ for $a\le s$, but the oscillatory test at fixed nonzero
time gives at least $c_a\lambda^{a-s}$. This excludes
arbitrary-pair Lipschitz control for $3/4<a\le s$. It puts
no such restriction on a single datum's cutoff tail. These
tests do not decide the intervening open ranges at the edges
of [P1](A15-01-pairs.md).
