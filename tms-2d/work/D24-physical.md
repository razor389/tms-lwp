# D24f · General data and the two stability statements

23 December 2026 · [Assembly](D22-assembly.md) · [Pairs](D23-stability.md) · [Momentum](D23-momentum.md)

## 1. Uniform smallness and the square sum

Use $\tau=t/R$, $y=x/R$, $U=R^{-1}\phi(R\tau,Ry)$,
$(f,v)=U[0]$, $W=P(R\,\cdot)$. For $i\in\mathbb Z^2$ set
$p_i=W(i)$ and $h_i=\int\psi(z)f(i+z)\,dz$ with an even smooth
nonnegative unit mass in $B_1$. Cut off at $B_5$, unchanged on $B_4$,
$$
 D_i(z)=\chi(z)\big(f(i+z)-h_i-p_{i,{\rm sp}}\cdot z,
                                     v(i+z)-p_{i,0}\big).
$$
D21e (1)–(2) and D22a (3)–(5) give
$$
\begin{aligned}
 \sup_i(\|D_i\|_{\mathcal H^{7/3}}+
     \|W(i+\cdot)-p_i\|_{L^\infty(B_5)})&\lesssim R^{1/3}M,\\
 \sum_i\|D_i\|_{\mathcal H^s}^2&\lesssim_s
       \|\partial_xP\|_2^2+R^{2(s-2)}\|P\|_{\dot H^{s-1}}^2 .
\end{aligned} \tag{1}
$$
For the first line subtract the local average, use Poincaré
and apply the fractional difference formula to $\partial W$.
The local gradient in $L^2$ is bounded by the global $L^3$
norm. For the second sum local integrals by bounded overlap,
or split at unit frequency as in D22a §4 for all real $s$.
Localization and synthesis with translated smooth cutoffs
are bounded between $H^a$ and $\ell_i^2 H^a$ for every real
$a$, including $-1/2$, by D22a (5).

Take $A_1=A+1$, $q_1=3q_*/4$. Fix $\epsilon_*>0$ so
perturbations of size $2\epsilon_*$ are admissible as in
D22b §1. Take $c$ small for (1) with room as in §3.
D24e (2)–(3) give $|Q(dU_i)-Q_{p_i}|\le q_*/4$ for each local graph,
by $|Q(p+r)-Q(p)|\le(2|p|+|r|)|r|$.

## 2. A continuous solution on a common interval

Add $h_i+p_{i,0}\tau+p_{i,{\rm sp}}\cdot(y-i)$ to the
physical perturbation solution $f_i(\tau,y-i)$ of data $D_i$
on $p_i$. At an overlap point of $B(i,2)$ and $B(j,2)$ the
initial data agree on the ball of radius two about that
point. D24e §3 gives agreement through both faces. Patch
on these cylinders with a smooth partition $\lambda_i$.
The differentiated cutoff terms in the weak equation
cancel. Under the dilation the common factor in testing
is $R^3/R$. D24e §§4–5 on arbitrary balls now give uniqueness
with the constructed graph as first graph.

As in D22b (3)–(5) sum increments so that the affine
slopes cancel,
$$
 dU(\tau)-W=
 \sum_i\lambda_i\big(df_i(\tau,\cdot-i)-df_i(0,\cdot-i)\big).
 \tag{2}
$$
By (1) and D24e §2 the sum of squared $C_\tau H^{s-1}$ norms
of the perturbation slopes is finite. Synthesize (2),
integrate the velocity to recover the height ball, and
synthesize the accelerations at order $s-2$. The physical
acceleration carries $R^{-1}$. This proves D24a (1),
including the margin.

For convergence at a given datum keep $R$ and all the
$p_i$ of that datum fixed. Recompute the means.
By D22b (6) the localized perturbation data converge in
$\ell_i^2\mathcal H^s$. Eventually every perturbation is
admissible. On any finite set of cells use continuity at
each fixed plane. The complement is controlled by the
tail of the limiting localized data and the full norm of
their difference. This proves top continuity without a
uniform top modulus. Smooth persistence follows by using
the same $c$ for every order and differentiating the
solved equation.

## 3. Stability without a common plane

Use D23a §§2–4. Let $d_i$ be the $\mathcal H^{1/2}$ norm
of the translated difference $\Delta(f,v)$ times a smooth
cutoff supported in $B_6$ and one on $B_5$. Then
$$
 \sum_i d_i^2\lesssim\|\Delta(f,v)\|_{\mathcal H^{1/2}}^2,\quad
 |\Delta h_i|\lesssim d_i,\qquad
 |\Delta p_i|\le C d_i+2\epsilon ,
 \tag{3}
$$
where $\epsilon$ bounds the first line of (1) for both
data. Test against $\psi$ and its derivatives to compare
averages. The $2\epsilon$ allows for the point samples.

First take $C_\chi\delta\le\epsilon_*$, then
$\epsilon\le\min(\epsilon_*,\delta/4)$, then $c$.
Transfer to the first plane when $|\Delta p_i|\le\delta$
at total cost $\epsilon+C_\chi\delta\le2\epsilon_*$.
On such cells subtract the two remainders
on that plane, with their own means removed. The initial
difference is $\chi(\Delta f(i+\cdot)-\Delta h_i,\Delta v(i+\cdot))$.
D24e §§2–3 apply, including the shift on the cutoff.
For $|\Delta p_i|>\delta$, (3) gives
$\epsilon+|\Delta p_i|\lesssim d_i$. Use each perturbation
on its own plane and add the cutoff affine difference.
Restore the constant difference in both cases. On $B_2$
the resulting height agrees with $\Delta U$ by finite speed.

The unit trace costs $C d_i$. Each unit mixed norm costs
$C h^\alpha d_i$ with $\alpha=1/20,3/56$ respectively.
In $L^p L^q$ the chart factor is
$n_{p_i}^{\alpha-1/p}(\det D_{p_i})^{-1/q}$.
Use synthesis for the traces and bounded overlap followed
by the triangle inequality in $L^{p/2}L^{q/2}$ for heights.
Since $W_R=R^2\|\Delta U[\tau]\|_{\mathcal H^{1/2}}$ on
the physical difference and mixed norms scale by
$R^{1+1/p+2/q}$, this proves D24a (2).

## 4. A separate strengthening in the ordinary norms

For $J\subset I_R$ closed with $0<|J|\le R\le1$, under
D24a §1 one also obtains
$$
\begin{aligned}
 &\sup_{I_R}\|\Delta\phi[t]\|_{\mathcal H^{1/2}}
       +|J|^{-1/20}\|\Delta\phi\|_{S(J)}\\
 &\qquad+|J|^{-3/56}\|\Delta\phi\|_{S_0(J)}
       \lesssim_{A,q_*}\|\Delta D\|_{\mathcal H^{1/2}} .
\end{aligned} \tag{4}
$$
For this statement keep $R^{1/3}M$ small and use D22e (1)
for each graph at $s=7/3$. In unit variables $V=dU$,
$Z=(V,\widetilde V)$ this gives
$$
 \|Z\|_\infty+\sup_{[-1,1]}
   \big(\|Z\|_{\dot H^{4/3}}+
               \|\partial_\tau Z\|_{\dot H^{1/3}}\big)\lesssim1 .
 \tag{5}
$$
For clarity D22d §§1–4 select maximal admissible cubes of
sides $l_i\ge R$ and prove
$\sum l_i^{-2/3}\|D^{[i]}\|_{\mathcal H^{7/3}}^2\lesssim M^2$
for data localized at those scales. Use disjoint enlarged
balls for the failed parent tests and geometric counting.
D22e §§1–2 use D24e (2) and the acceleration bound there,
grouping each unit block $k$ at physical frequency
$2^n\simeq 2^k/l_i$. At order $b=4/3,1/3$ the low return to
$j\le n$ gains $2^{-b(n-j)}$. Two spatial derivatives give
$2^{-(2-b)(j-n)}$ above $n$. Both sum. The two homogeneous
norms in (5) acquire $R^{1/3}$ on dilation.

The scaled trace bound alone would lose $R^{-1/2}$ on
low velocities. The next step uses conservation to avoid
that loss.

## 5. The low velocity and the height means

Set $w=\Delta V$, $Y=\Delta(V_0/\sqrt Q,V_{\rm sp})$.
Removing the means in §3 and synthesizing differentials
gives $\sup_\tau\|w\|_{H^{-1/2}}\lesssim\|w(0)\|_{H^{-1/2}}$
by D23g §2. Use Poincaré on the low height and invert
the gradient above the ball. D23g (7) gives
$Y=A w$, $w=B Y$, $\partial_\tau Y=\partial_i(F^i w)$
by divided differences, extending coefficients before
interpolating. With $L=S_0 B(\tau)$ the low spatial cutoff,
$$
\begin{aligned}
 w(\tau)-w(0)
  &=(B(\tau)-B(0))A(0)w(0)\\
  &\quad+(B(\tau)-L)(Y(\tau)-Y(0))\\
  &\quad+L\partial_i\int_0^\tau F^i w\,ds .
\end{aligned} \tag{6}
$$
Apply the low cutoff in the norm
$E(\tau)=\|(R^2+|D_y|^2)^{-1/4}w(\tau)\|_2$.
D23g §§3–6 use (5) for the first coefficient and
$(\partial_iL)F^i$, bounded with gradient in $L^2$.
They multiply this norm uniformly by D23g (6).
Test the middle term by moving $B(\tau)-L$ onto the
low test and estimating their product in $H^1$. Move the last derivative outside the
product, paying the indicated commutator. Thus
$E(\tau)\lesssim E(0)+|\int_0^\tau E(s)\,ds|$.
Since $E(\tau)=R^{-3/2}\|d\Delta\phi(R\tau)\|_{H^{-1/2}}$,
Gronwall and integration of the velocity give (4) for traces.

For the centered mixed norms §3 costs
$C h^\alpha\|w(0)\|_{H^{-1/2}}$. Restore the means by
$\dot H^{1/2}\subset L^4$ and $\ell^4\subset\ell^q$.
D23g §7 now uses $1+1/p+2/q-3/2=\alpha$.
This proves (4) with the same two mixed pairs, without
any other regularity result for the solution map.
