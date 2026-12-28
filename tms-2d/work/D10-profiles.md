# D10b · Fixed profiles and the output projection

22 December 2026 · [Statement](D10-oneforms.md) · [Recovery](D09-recovery.md) · [Commutation](D08-current.md)

## 1. A compact spatial test

Fix either $\mathcal N$ of D10a §2 and its finite supremum
$\mathfrak S$. Assume $Q_{\rm out}$ is nonzero since otherwise
the estimates are immediate. Choose a real even smooth annular
multiplier equal to one on the support of $Q_{\rm out}$.
Its unit-scale convolution kernel $\psi_0$ is even, Schwartz
and of integral zero. Use the convention
$$
 P_r^\psi G(t,x)=\int_{\mathbb R^2}\psi(z)G(t,x+rz)\,dz .
$$
Truncate $\psi_0$ with an even smooth cutoff and subtract
the integral of the truncation times an even smooth nonnegative
compactly supported unit bump. If the discarded $L^1$ mass
is less than $1/8$, the resulting compactly supported
$\psi$ has integral zero and $\|\psi-\psi_0\|_1<1/4$.
Since $P_r^{\psi_0}Q_\lambda=Q_\lambda$ and the convolutions
commute, at every time
$$
 \|Q_\lambda G(t)\|_\infty
     \le\tfrac43\|Q_\lambda P_r^\psi G(t)\|_\infty . \tag{1}
$$

Fix this $\psi$, the cutoff of D09a, the one-sided boxes
and unit bumps for both orientations, and $C_0,c_*$ of D09b.
Constants denoted $C$ below may depend on these choices, the
plane bounds and $Q_{\rm out}$. They are independent of the
forthcoming source partition, trace band and scalar cutoff
unless stated otherwise.

## 2. Partition by source mass

Given $K,G$ with $E_*=\mathcal E_K(G)>0$, take $0<\kappa<1$.
Partition $K$ into at most $1+\kappa^{-1}$ closed intervals
$J$ with disjoint interiors and
$$
 \eta_J=E_*^{-1}\int_J\|\mathcal LG(t)\|_2\,dt\le\kappa,\qquad
 \sum_J\eta_J\le1 . \tag{2}
$$
Cut at successive levels $\kappa E_*$ of the continuous
cumulative integral and retain the last remainder. For zero
source take one piece. Let $J'$ be either closed half of $J$.

If $|J|<r/c_*$, use
$\mathcal N_{J'}(Q_\lambda G)\le C E_*$
by the same spatial bound as D10a (6). This includes a
singleton. For the first norm, on any $D'\subset J'$ with
$\lambda|D'|\le1$ the cost before normalization is
$C W_\lambda(|D'|)E_*$ on long pieces too. On the remaining
intervals $r\le c_*|J|$ use $\iota=1$ on the first half
and $\iota=-1$ on the second. If using the original selected
time proof, the short interval test can also cover
$\lambda|J|<2/a_0$ at a cost depending on the fixed lower
band edge $a_0$. D10c will give a version requiring no such
extra restriction.

## 3. Two time bounds

For either norm and $J'\subset J$ we have
$$
\begin{aligned}
 \mathcal N_{J'}(U)
   &\le\lambda^{-1}(2+\lambda|J'|)^{1/4}
                         \sup_{t\in J'}\|U(t)\|_\infty,\\
 \mathcal N_{J'}(r\mathcal A_r f)
   &\lesssim\lambda^{-1}\|f\|_{L^1_J},\qquad
 r\mathcal A_r f(t)=\int_{J\cap[t-C_0r,t+C_0r]} f(l)\,dl .
\end{aligned} \tag{3}
$$
Use the same time norm for scalar functions without the
spatial supremum. The first line follows by the definition
of $W_\lambda$ and the interval count. For the second line
each indicator $\mathbf1_{|t-l|\le C_0r}$ meets at most
$2C_0+3$ grid intervals. Its $L^4$ norm on $D'$ is at
most $\min(|D'|,2C_0r)^{1/4}$. Either normalized cost is
$O(\lambda^{-1})$. Integrate against $|f(l)|$ by Minkowski.
In particular this recovers D01b (14) with $L^4$ cost
$C r^{1/4}$ on a long half.

On a long $J$ use D09b (1) with $w_a=G(e_a)$,
$A=e^{(j)}(P)$, $P=(t,x)$,
$$
 P_r^\psi G=\varrho^{-1}G_{K_A}[w]+\mathcal R_G .
$$
The $L^2_x$ to $L^\infty_x$ norm of $Q_\lambda$ is bounded
by $C\lambda$. Applying (3) to the pointwise-in-time remainder
bound gives
$$
 \mathcal N_{J'}(Q_\lambda\mathcal R_G)
 \lesssim \big(\varepsilon r^{1/3}(2+\lambda|J'|)^{1/4}
                         +\eta_J+\mathcal I(J)\big)E_* .
 \tag{4}
$$
This is $O(E_*)$ since $r^{1/3}(2+\lambda|I|)^{1/4}
\lesssim1$ even using just $|I|\le1$. All source norms
use Lebesgue time measure.

## 4. Expansion in the matrix entries

The map $A\mapsto K_A$ of D09a (8) is smooth on a fixed
neighborhood of $I_3$, with common compact support in the
prescribed box for each sign. Multiply by a smooth function
of $A-I_3$ equal to one near zero and supported inside a
fixed cube in that neighborhood. Extend periodically in the
nine real matrix entries. For $\varepsilon$ small, D08a puts
all $A(P)$ in the region of equality. With $c$ the frequency
factor for the period, write
$$
 K_A(\theta)=\sum_{\nu\in\mathbb Z^9}
       z_\nu(A)K_\nu(\theta),\qquad
 z_\nu(A)=\exp\big(ic\,\nu\cdot(A-I_3)\big).
$$
Each $K_\nu$ is a fixed smooth profile in the same box.
For $\nu\ne0$ integrate eleven times in the coordinate of
largest $|\nu_i|$, also after one $\theta$ derivative.
Then $\|K_\nu\|_{C^1}\le C\langle\nu\rangle^{-11}$
with $\langle\nu\rangle=(1+|\nu|^2)^{1/2}$. Thus
$$
 \sum_\nu\langle\nu\rangle\|K_\nu\|_{C^1}\le C \tag{5}
$$
since a dyadic shell of radius $R\ge1$ has $O(R^9)$ points
and contributes $O(R^{-1})$. This also verifies the count
of twelve parameter derivatives allowed in D01b §5.
Absolute convergence and uniqueness of Fourier coefficients
give the expansion in $C^1$ in the profile variables.

Write $K_*=K_{I_3}=\sum_\nu K_\nu$, $G_*=G_{K_*}[w]$
and $G_\nu=G_{K_\nu}[w]$. All these forms use the true chord,
frame and volume of D08b–c. For each fixed profile $K_1$,
D08c (9) gives on this half
$$
\begin{aligned}
 \sup_{J'}\|G_{K_1}[w] (t)\|_2
       &\le C\|K_1\|_{C^1}E_*,\\
 \|\mathcal L G_{K_1}[w]\|_{L^1_{J'}L^2_x}
       &\le C\|K_1\|_{C^1}(\eta_J+\mathcal I(J))E_* .
\end{aligned} \tag{6}
$$
The averaging formula is linear in the profile, since
$m_{K_1}$ is linear and the denominator $m_{\kappa_0}$ is
fixed. The exact decomposition is
$$
 \varrho^{-1}G_{K_A}[w]
      =G_*+\sum_\nu b_\nu G_\nu,\qquad
 b_\nu(P)=\varrho(P)^{-1}z_\nu(A(P))-1 .
 \tag{7}
$$
The series converges pointwise by compact kernel support
and in $\sup_{t\in J'}\|\cdot\|_2$ by (5)–(6).
There is no derivative of the variable choice of profile in
(6). For each fixed $\lambda$ the projection is continuous
from this last space into bounded spatial functions with
the same time norm, so it passes through the series.

## 5. Commuting the output

D08a (1), §5 and the density formula imply
$$
 \sup_{J'}\big(\|b_\nu(t)\|_\infty+
           [b_\nu(t)]_{C^{1/3}_x}\big)
                  \le C\varepsilon\langle\nu\rangle .
$$
Use $|e^{i\alpha}-e^{i\beta}|\le|\alpha-\beta|$,
$|\varrho-1|+|A-I_3|\lesssim\varepsilon$ and the uniform
partial frame Hölder bound. For any coefficient $b_1$ and
column $U$ on a slice,
$$
 \|[Q_\lambda,b_1]U\|_\infty
      \le C_Q\lambda^{2/3}[b_1]_{C^{1/3}_x}\|U\|_2 . \tag{8}
$$
Indeed integrate the spatial kernel $\lambda^2 k(\lambda y)$
against $(b_1(x-y)-b_1(x))U(x-y)$ and take the $L^2_y$ norm of
the kernel times $|y|^{1/3}$. This estimate sees every input,
including the unit ball and arbitrarily high inputs returning
to the annulus. Equivalently a coefficient block at $\mu$
costs $C\min(\mu,\lambda)\|P_{\log_2\mu}b_1\|_\infty$
multiplying $\|U\|_2$, by Bernstein and the two kernel moments.
With block decay $\mu^{-1/3}$ the two geometric sums meet at
$\lambda^{2/3}$. For this latter argument include the unit ball
using $\|b_1\|_\infty$.

By (3), (5), (6) and (8) the sum of the commutators in (7)
costs at most $C\varepsilon r^{1/3}(2+\lambda|J'|)^{1/4} E_*$
in $\mathcal N_{J'}$. The other terms $b_\nu Q_\lambda G_\nu$
cost in total at most $C\varepsilon\mathfrak S E_*$, by
the definition on the same graph and the same frequency,
now with time interval $J'$ and the fixed forms in (6).
These forms are locally $C^1$ up to the faces by D08c §2.
Together with (4) this gives
$$
 \mathcal N_{J'}(Q_\lambda P_r^\psi G)
 \le C(1+\varepsilon\mathfrak S)E_*+
                              \mathcal N_{J'}(Q_\lambda G_*).
 \tag{9}
$$
For the first norm the identical calculation at fixed
$D'\subset J'$ keeps $\|Q_\lambda G_*\|_{L^4_{D'}L^\infty_x}$
on the right and multiplies the first term by $W_\lambda(|D'|)$.
For $\lambda|D'|>1$ this is D01b (15) and D10 (2).
