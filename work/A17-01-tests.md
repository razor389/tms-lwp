# A17-01 · Exact tests for the data topology

22 December 2026 · [Tilted solutions](A13-01-tests.md) · [Differentials](A17-01-flow.md) · [Result](A17-01.md)

Let $A>0$, $0<q_*\le1$, $s=7/4$, $r=3/4$ and
$0<|t_*|\le R$. Fix the real cutoffs $\eta,\chi$ of
[A13 (T2)](A13-01-tests.md), with $\chi=1$ near $\overline B_4$
and $\eta=1$ near $\operatorname{supp}\chi$.
Use the compact data
$$
 D^d(F)=\big(\eta(x)(d x^1+F(x^1)),-c_d\chi(x)F'(x^1)\big),
 \qquad c_d=(1+d^2)^{-1/2}.
$$
The height cutoff on the oscillation here is $\eta$.
By [A13 (S4)](A13-01-stability.md), in $B_{4-|t|}$ the
height equals $d x^1+F(u_d)$, $u_d=x^1-c_d t$.
This uses the exact tilted solution (T1), with $L'=\mathbf g^{-1}du_d$
future affine, $b=\sqrt{1+(d+F')^2}$ and $L=bL'=T+N$.
All tests use positive $dx$ norms, in particular this fixed
physical ball. For $d$ in a small interval about some small
$a>0$ choose $\|F'\|_\infty\ll a$. On the velocity support
the spatial slope then dominates the velocity. For $d=0$
the same dominance holds by $|\chi|\le1$. Elsewhere the
velocity vanishes, so $Q\ge1$ initially in these cases.
The solution agrees in this cone also for the convergent
series below by A13 convergence of partial sums.

## Bounded sets and shrinking segments

Take $F_\lambda=\kappa\lambda^{-s-1}\sin(\lambda u)$ as a
function of one variable $u$, $\lambda$ dyadic tending to
infinity. Choose fixed $a,\kappa>0$ small for the original
data bound. This is possible by the shifted Fourier estimate
$\|\zeta e^{\mathrm i\lambda x^1}\|_{H^l}\lesssim_{\zeta,l}
\lambda^l$ for every fixed real $l$ and smooth compact
$\zeta$ in A13 (T2). Write $D_\lambda^d=D^d(F_\lambda)$.
Differentiate the data curve in $d$ using (D2). For
$E_\lambda^d=(\eta x^1,-c'_d\chi F'_\lambda)$,
$$
  (\mathcal T_{D_\lambda^d}E_\lambda^d)_1
     =1-t c'_d F''_\lambda(u_d)
     =1+\kappa t c'_d\lambda^{-r}\sin(\lambda u_d)
             \quad\text{in } B_{4-|t|}. \tag{Q1}
$$
The fixed smooth direction $E=(\eta x^1,0)$ changes the
output by $O(\kappa/\lambda)$ in $X_r$ by (R1) since the
velocity change is that small in $H^r$.
At $t_*$ pair with $\zeta\sin(\lambda u_a)$ for nonzero
nonnegative $\zeta\in C_c^\infty(B_2)$. After multiplication
by $\lambda^r$ the limit at $d=a$ is
$\kappa t_*c'_a\int\zeta/2\ne0$. Removing $S_K$ of the output
for fixed $K$ preserves the limit by rapid Fourier decay of
the test near that ball and the uniform energy. Finite overlap
bounds the $H^r$ norm of the remainder by $C T_r(K,\cdot)$.
After constant normalization of $E$, this disproves (A17)
on the bounded family.

Now put $h_\lambda=\pi/(|t_*||c'_a|\lambda)$.
The data change at $d=a+h_\lambda$ has $\mathcal H^s$
norm comparable to $h_\lambda$, by the nonzero height tilt
and the velocity formula. The carrier shifts by
$\operatorname{sgn}(t_*)\pi+O(\lambda^{-1})$, so the
weighted pairing changes sign in the limit. This disproves
uniform continuity even on the fixed direction. Moreover
the same weighted sine pairing of the slope secant divided
by $h_\lambda$ tends to zero. Indeed the oscillatory term
is a difference of cosines with phase shift tending to
a half period and prefactor $\kappa/(\lambda h_\lambda)$.
The data secant differs from $E_\lambda^a$ by $O(h_\lambda)$
in $\mathcal H^s$. Thus the remainder divided by the data
distance in (D2) cannot tend to zero uniformly on this ball.

## One rough datum

Use one fixed function and one fixed tangent
$$
 F(u)=\kappa\sum_{j\ge1} j^{-2}\lambda_j^{-s-1}
              \sin(\lambda_j u),\qquad \lambda_j=2^j,\qquad
 D=D^a(F),\quad E_a=(\eta x^1,-c'_a\chi F').
$$
The series converges in $C^2$ and gives absolutely summable
cutoff data in $\mathcal H^s$ by the shifted Fourier estimate.
Choose $\kappa$ small relative to $a$ and $A$.
The curve is smooth into $\mathcal H^s$. At $t_*$ its
first two slope derivatives in slot 1 on $B_2$ are
$$
 1-t_*c'_a F''(u_a),\qquad
 -t_*c''_a F''(u_a)+t_*^2(c'_a)^2 F'''(u_a) . \tag{Q2}
$$
These identities follow in distributions by translation,
or by (D2) and (D5) and the chain rule. Sine testing the
first at $\lambda_j$ gives the leading value
$\kappa t_* c'_a j^{-2}\lambda_j^{-r}\int\zeta/2$.
Cosine testing the second gives
$-\kappa t_*^2(c'_a)^2 j^{-2}\lambda_j^{1-r}\int\zeta/2$.
All other terms cost $O_N(\lambda_j^{-N})$ for every $N$.
Indeed distinct dyadic carriers differ by at least half the
larger frequency, so rapid decay beats even the growing
coefficients of the third derivative after summation.
Test norms in $H^{-b}$ cost $C_b\lambda_j^{-b}$. Hence
the first derivative fails local $H^b$ for every $b>r$.
For the second, subtract the first differential on the
second data tangent $(0,-c''_a\chi F')$, which lies after
propagation in $X_r$ and thus cannot affect the leading term.
We obtain at this one datum
$$
 (\mathcal T_D E_a)(t_*)\notin H^b_{\rm loc}\quad(b>r),\qquad
 \big(D^2\Phi(D)[E_a,E_a]\big)(t_*)\notin H^b_{\rm loc}\quad(b>r-1).
 \tag{Q3}
$$
Thus even straight first quotients or straight central
second quotients in this direction cannot stay bounded
at the respective stronger orders through $s$. They converge
in distributions by (D2), (D5), and boundedness would put
the limit in the stronger space by weak compactness.

There is no positive Hölder exponent for the first differential
into $X_r$ at this $D$. Use $h_{\lambda_j}$ in (Q1) for
the full series. The two derivative pairings with the same
sine test, weighted by $\lambda_j^r$, differ by a nonzero
constant times $j^{-2}+o(j^{-2})$ by the same separation.
The change of tangent costs $O(h_{\lambda_j})$ by (R1).
Thus even evaluation on $E_a$ has this lower bound at
data distance $O(2^{-j})$. Partial sums through $j$ also
give a convergent background sequence with no uniform
exponential decay in the index $K$ in (A17). Take $K=j-4$
and the corresponding bounded curve tangents. The removed
output frequencies are a fixed fraction away from the
carrier so their pairing is rapidly decreasing.

## Which tails are needed

The sufficient condition of uniformly small $X_s$ tails
on the backgrounds is not necessary. Take $D_\lambda^0$
of (Q1) at zero tilt. The spatial slope at zero has no such
tail by the cosine test. Yet $q_\lambda\to0$ in $C_I H^\gamma$
for $3/2<\gamma<s$ by A13 (3) against zero, the initial
$L^2$ slope bound $O(\lambda^{-s})$, and interpolation.
Since $D_q A(0)=0$, (P1)–(P2) and A13 (2) give
$$
 \|A(q_\lambda)-A(0)\|_{C_I H^\gamma}
  +\|\partial A(q_\lambda)\|_{C_I H^r}=o(1).
$$
Here (P1) can use $\gamma=25/16$ or the same proof at
any such $\gamma$. For the derivative multiply the small
$D_q A(q_\lambda)$ by the bounded full $\partial q_\lambda$.
For the flat wave $Z_0[E]$ with unit $\mathcal H^s$ input,
$dZ_0$ and $\partial^2 Z_0$ are bounded in $C_I H^s$ and
$C_I H^r$ respectively by the flat equation and Fourier
propagation. Thus the difference on graph $\lambda$ has
zero data and ordinary source
$-\partial_b((A(q_\lambda)-A(0))^{bc}\partial_c Z_0)$
of size $o(1)$ in $L^1_I H^r$. Apply A16 (1) from each
time with height zero and velocity equal to the source
divided by $A^{00}(q_\lambda)$, a uniform multiplier after
inversion. The oriented integral solves the equation by
the jump in the velocity, with no moving height term.
Minkowski as in (C6) gives operator convergence to flat
in $\mathcal L(\mathcal H^s,X_r)$. The flat output tail
is $O(2^{-K})$, and each fixed earlier graph satisfies
(H1). Thus (A17) holds on this nonconvergent family.

## Stronger operator topology and the top order

One cannot set $\delta=0$ in the operator continuity of
(R1), even at zero. In fact the failure occurs at every
$D\in\mathcal U$. Put
$$
 d_\lambda=\left(2\pi/(|t_*|\lambda)\right)^{1/2},\qquad
 G_\lambda(u)=\lambda^{-r-1}\sin(\lambda u).
$$
First take the two tilt bases $D^d(0)$ at $d=0,d_\lambda$.
For fixed $\lambda$ differentiate $D^d(b G_\lambda)$ in
$b$ at zero. The tangent is $V_d=(\eta G_\lambda,-c_d\chi G'_\lambda)$,
bounded in $\mathcal H^r$, with
$\|V_{d_\lambda}-V_0\|_{\mathcal H^r}=O(d_\lambda^2)$.
The output in slot 1 is $\lambda^{-r}\cos(\lambda u_d)$
on $B_2$. Since $c_d=1-d^2/2+O(d^4)$ the phase difference
tends to $\operatorname{sgn}(t_*)\pi$. Cosine testing and
(R1) give a positive lower bound on the derivative difference
on the common input $V_0$ in $X_r$.
For any $D$ take compact smooth approximants $\widetilde D_\lambda$
within $d_\lambda^2$ in $\mathcal H^s$ and add both bases
and their respective varying data in a common translated
ball disjoint from the approximant support. The two new
bases converge to $D$. All sufficiently small $b$ for
each fixed $\lambda$ are allowed by openness. The translated
cone and test work unchanged by (S4), contradicting
continuity at $D$ in $\mathcal L(\mathcal H^r,X_r)$.

Finally the slope map to $H^s$ at $t_*$ is nowhere Fréchet
differentiable on $\mathcal U$. To see this use the same
approximants with four translated additions
$$
 W_{ij}=D^{i d_\lambda}(j F),\qquad
 F(u)=d_\lambda\lambda^{-s-1}\sin(\lambda u),\qquad i,j=0,1 .
$$
All four data are within $O(d_\lambda)$ of $D$ in
$\mathcal H^s$. Their alternating difference in the order
$11-10-01+00$ is $O(d_\lambda^3)$ by the velocity formula.
On the translated ball the same combination of spatial
slopes equals
$d_\lambda\lambda^{-s}(\cos(\lambda u_{d_\lambda})-\cos(\lambda u_0))$.
Its $H^s$ cost is at least $c d_\lambda$ by cosine testing.
A Fréchet expansion at $D$ would give $o(d_\lambda)$.
These tests use either time sign and real carriers containing
both spatial signs. They impose no global plane background.
