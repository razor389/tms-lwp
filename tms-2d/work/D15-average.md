# D15c · Recovery by one fixed profile per time direction

22 December 2026 · [Differentiated profile](D15-chord.md) · [Earlier averaging argument](D13-profile.md)

## 1. A time average preserving affine functions

We give a second proof of D15a (4) from D15a §§2–4 and
D10a (3). It uses one scalar profile on each half and
avoids the disk test. The difficulty with averaging $z$
in time is that only $z$, with no control of its velocity,
is given in $L^2$. We use an average exact on affine
functions of time and apply the scalar equation in the
form
$$
 \partial_\alpha\partial_\beta(\mathfrak a^{\alpha\beta} z)
      =f_\circ+\partial_\alpha J^\alpha,\qquad
 \mathfrak a^{\alpha\beta}=\varrho H^{\alpha\beta}. \tag{1}
$$
Indeed $\partial_\alpha\mathfrak a^{\alpha\beta}=0$ by the
harmonic coordinate identities on the exact graph.

Keep D15a (1), (3) and the same grid. Treat only
$r\le c_*|I|$. Put $w=Q_\lambda z$,
$\mathcal X=\mathcal N_I(w)$ and $\mathcal Y=Z_I+\mathcal F_r(I)$.
Here $\mathcal X$ is finite by Bernstein and the finite
cell count. For $0<\eta<1/8$ set $\ell_*=\eta r$ and
$$
 \mathcal A_\iota w(t,x)
   =\int k(s)w(t+\iota\ell_* s,x)\,ds,\qquad
 k\in C_c^\infty((1,2)),\quad
 \int k=1,\quad \int s k(s)\,ds=0 .
$$
Take a signed combination of two smooth mass one bumps
with different first moments. Fix $k$ before choosing
$\eta$. We will show, on each half,
$$
\begin{aligned}
 \mathcal N_{I^\iota}(\mathcal A_\iota w)
     &\le C_\eta(\mathcal Y+E \mathcal X),\\
 \mathcal N_{I^\iota}(w-\mathcal A_\iota w)
     &\le C\big((\eta+E)\mathcal X+\mathcal Y\big).
\end{aligned} \tag{2}
$$
The second constant is independent of $\eta$. Throughout,
a time displacement bounded by $C_0r$ costs only a bounded
factor in the grid norm if the displaced times stay in $I$.
Indeed a cell reaches at most $2\lceil C_0\rceil+3$ nearby
cells, and each cell is reached from at most that many.
The same holds with a supremum over such displacements.

## 2. Comparing two averages at the spatial output

Take a nonnegative even spatial bump $\psi_0$ of mass
one in a ball small enough that its transform
$m_0(\zeta)=\int e^{iY'\cdot\zeta}\psi_0(Y')\,dY'$
is at least $1/2$ on an enlargement of the output annulus.
Use
$$
 K_\iota(\vartheta)=
    \eta^{-1} k(\iota\vartheta^0/\eta)\psi_0(\vartheta_{\rm sp}).
$$
This is a fixed profile for D15a. For $i=1,2$ compare
$g_i=G^{K_\iota}(e_i)$ with the flat averages
$$
 V_i(P)=\int (\partial_i K_\iota)(\upsilon)\,z(P+r\upsilon)\,d\upsilon,
               \qquad \upsilon=(\upsilon^0,\upsilon_{\rm sp})\in\mathbb R^3 .
$$
Here $\upsilon$ denotes an integration variable. Both supports in
this variable lie in $|\upsilon|\le C_0$, $\iota \upsilon^0\ge\eta/2$
by D15a §2, with $C_0$ fixed and $e_*$ small depending on
$\eta$. D15a (8), (11)–(13) and D08a §5 give
$$
 \mathcal N_{I^\iota}(Q_\lambda g_i)\le C_\eta \mathcal Y . \tag{3}
$$
This uses the commutator of $Q_\lambda$ with the full
frame vector components.

For $R=P+r\upsilon$ in this box write
$$
\begin{aligned}
 g_i(P)-V_i(P)&=\int A_i(P,\upsilon)z(P+r\upsilon)\,d\upsilon,\\
 A_i(P,\upsilon)&=\varrho(P+r\upsilon)(\partial_i K_\iota)(\vartheta)
                         -(\partial_i K_\iota)(\upsilon) .
\end{aligned}
$$
The integration is in coordinate displacements. In
particular $\varrho$ is retained. Uniformly at fixed $\upsilon$,
$$
 \|A_i\|_\infty+[A_i]_{C^{1/3}_x}\le C_\eta E . \tag{4}
$$
Indeed D15a (5) gives
$$
 \vartheta=M^{-1}\left(
 \upsilon+U_v\int_0^1\big(q(P+\theta r\upsilon)-v(P)\big)(\upsilon)\,d\theta
 \right).
$$
D08a §5 controls the spatial Hölder seminorms of $M,v,q$
and the density by $CE$, with $M-I_3,v,q,\varrho-1$
of size $CE$. This proves (4) by composition on the fixed
box.

Commute $Q_\lambda$ past $A_i$ at fixed displacement.
By D15a (12)–(13) the commutator costs at most
$C_\eta E r^{1/6} Z_I$ after integration. The other term
contains $w(P+r\upsilon)$, hence costs $C_\eta E \mathcal X$ by (4) and
the cell count in §1. This is where it is important to
project the difference of the two averages. Estimating
it directly from $Z_I$ would leave
$C_\eta E(2+|I|/r)^{1/4}Z_I$.

In space $Q_\lambda V_i$ is the multiplier
$-i\zeta_i m_0(\zeta)$ applied to $\mathcal A_\iota w$,
where $\zeta=r\xi$. Multiply by
$i\zeta_i/(|\zeta|^2m_0(\zeta))$ with an auxiliary annular
cutoff equal to one on the output support, and sum in $i$.
These two kernels have bounded $L^1$ norm. Together with
(3)–(4) this proves the first line of (2).

## 3. Eliminating the time derivative

Put $U^{\alpha\beta}=Q_\lambda(\mathfrak a^{\alpha\beta}z)$.
Since $\mathfrak a-m^{-1}$ is $O(E)$ in spatial $C^{1/3}$,
D15a (12)–(13) give
$$
 \mathcal N_I(U)\lesssim \mathcal X+E r^{1/6}Z_I,\qquad
 \mathcal N_I(U^{00}+w)\lesssim E(\mathcal X+r^{1/6}Z_I).
 \tag{5}
$$
On every slice spatial derivatives of $U$ cost $C_Q\lambda$
each in $L^\infty$ by the output support. Apply $Q_\lambda$
to (1) to obtain
$$
 \partial_t^2 U^{00}=
 -2\partial_t\partial_i U^{0i}-\partial_i\partial_j U^{ij}
       +Q_\lambda(f_\circ+\partial_\alpha J^\alpha).
 \tag{6}
$$

Set $L(s)=s_+-\int k(y)(s-y)_+\,dy$ with
$s_+=\max(s,0)$. The two moments give support in $[0,2]$,
$L(0)=0$, $L'(0+)=1$, $L''=\delta_0-k$.
For a smooth function $v_1$ of time,
$$
 v_1(t)-\mathcal A_\iota v_1(t)
  =\ell_*^2\int_0^2 L(s)\partial_t^2 v_1(t+\iota\ell_* s)\,ds .
 \tag{7}
$$
One-sided integration by parts proves (7) including the
faces. The derivative trace of $v_1$ drops out.

Use (7) on the $00$ component of (6). Integrate the
mixed term and the $J^0$ term once in $s$ using
$\partial_t=(\iota/\ell_*)\partial_s$. There is no
boundary term because $L$ vanishes at both ends. The
mixed term now has kernel $2\iota\ell_* L'$, applied to
$\partial_i U^{0i}$. It costs $C\eta\mathcal N_I(U)$.
The spatial second derivatives cost $C\eta^2\mathcal N_I(U)$.
Both use only the cell enlargement of §1.

For the sources use the norms of $Q_\lambda$ and
$\partial_i Q_\lambda$ from $L^\kappa$ to $L^\infty$,
bounded by $C_Q r^{-2/\kappa}$ and $C_Q r^{-1-2/\kappa}$.
Changing variables from $s$ to time costs $\ell_*^{-1}$.
After multiplication by the normalizing $r$ in the grid
norm, the three factors on the local integrals of
$f_\circ,J^i,J^0$ are at most
$$
 C_Q r\ell_* r^{-2/\kappa},\qquad
 C_Q r\ell_* r^{-1-2/\kappa},\qquad
 C_Q r\,r^{-2/\kappa},
$$
respectively. They are bounded by the weights in D15a (3).
Use D15a (14) to sum.

For clarity, (7) with (6) requires no global time derivative
of the solution. At a fixed output point first multiply the
spatial convolution kernel by a compact cutoff of radius
$R_0$. Apply (1) and (7) with that test, integrating the
mixed term and the time divergence by parts before passing
to the limit. Spatial derivatives land on the test. Its
derivatives through order two converge to those of the
kernel in $L^2$ and $L^{\kappa'}$, including uniform
convergence for $\kappa=1$. This gives the asserted identity
by $Z_I$ and (3) of D15a. This procedure also works at a
face.

It follows that
$$
 \mathcal N_{I^\iota}(U^{00}-\mathcal A_\iota U^{00})
 \le C\big((\eta+\eta^2)\mathcal N_I(U)+\mathcal F_r(I)\big).
$$
Now use (5) and the boundedness of $\mathcal A_\iota$
from the full grid norm to either half to obtain the
second line of (2). Adding the bounds over the halves,
$$
 \mathcal X\le C_\eta \mathcal Y+(C\eta+C_\eta E)\mathcal X .
$$
Choose $\eta$ so that $C\eta\le1/4$, then take $e_*$ so
that $C_\eta e_*\le1/4$ and the support conditions hold.
Since $\mathcal X$ is finite the absorption proves D15a (4).
