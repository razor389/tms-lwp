# A5-01 · Square sums at the limiting exponents

21 December 2026 · [Card](A5.md) · [Slab count](A5-01-slabs.md) · [Result](A5-01.md)

This refinement is independent of the use of (S6) in L2. Assume
the normalized graph of [A5-01-slabs](A5-01-slabs.md) and use
[the initial-energy bound (R9)](A5-01-return.md).
Let $Q_j=\|P_j q\|_{L^2_J L^\infty_x}$ and
$H_j=\|P_j\Theta\|_{L^3_J L^6_x}$. In this note $Q_j$ denotes
a block norm, with $Q(p)$ reserved for the timelike margin.
For $1/2\le\sigma\le2/3$ write
$$
 X_{\sigma,J}=\sum_{k\ge0}2^{2\sigma k}Q_k^2,\quad
 \alpha=\frac{1-\sigma}{1+\sigma},\quad
 \chi(\sigma)=\frac34-\frac{\alpha}2,\quad
 \tau(\sigma)=\frac23\chi(\sigma)-\frac5{12}.
$$

## A single sequence for all the partitions

There exists one nonnegative sequence $(c_j)_{j\ge0}$ with
$\|c\|_{\ell^2}\lesssim e_0$ such that simultaneously for all
these $\sigma$ and $j\ge0$,
$$
 \begin{aligned}
 Q_j&\lesssim c_j(1+j)^{1/2}2^{-\chi(\sigma)j}(1+X_{\sigma,J})^{1/2},\\
 H_j&\lesssim c_j 2^{-\tau(\sigma)j}(1+X_{\sigma,J})^{1/3}.
 \end{aligned} \tag{E1}
$$
In particular this does not require taking a supremum of
independently chosen $\ell^2$ sequences over $\sigma$.

Use $\Omega_j(J)$ of (R2), and with the fixed radius of
[A3-01-chord (C8)](A3-01-chord.md) set
$$
 b_j^*(I)=2^{3j/4}\!\!\sup_{|h|+|z|\le C_0 2^{-j}}\!
     \int_{I\cap(I-h)}
     \|\mathcal S(t+h,\cdot+z)-\mathcal S(t,\cdot)\|_2\,dt ,
 \qquad \mathcal S=\mathcal P_{\mathcal Z}\mathsf f .
$$
The constant $C_0$ can be enlarged once to cover the [graph
transfer (G2)](A4-01-graph.md). Take
$$
 c_j=\Omega_j(J)+b_j^*(J)+e\,2^{-j/10}.
$$
By [A2-01 (9)](A2-01.md) applied on $J$ and (R2), (R9),
$$
 \|c\|_{\ell^2}\lesssim D_f+e^2+eX_J+e\lesssim e_0 .
$$
The full frame and $\mathcal S$ restrict to the same fields on every
subinterval $I$. They are built using spatial cutoffs on each slice.
Thus $\Omega_j(I)\le\Omega_j(J)$ by positive summation of the block
suprema, and $b_j^*(I)\le b_j^*(J)$ by inclusion for each displacement.
The observation interval, choice of sign and optical cutoff have
no effect on these comparisons.

For $j\ge1$, $\lambda=2^j$, take the partition in (S2).
In (G2) the bracket $(1+X_I)\Omega_j(I)+b_j^*(I)$ is bounded by
$2c_j$ since $X_J\le1$. Sum the respective second and third powers
over its $m_j\lesssim\lambda^\alpha(1+X_{\sigma,J})$ intervals. With
$W_2(d)=\lambda\sqrt{\log(1+\lambda d)}$,
$W_3(d)=\lambda^{2/3}\min(1,(\lambda d)^{1/3})$, this yields
$$
 \|P_j\mathsf f\|_{L^2_J L^\infty_x}
 \lesssim c_j\lambda^{1/4}\sqrt{(1+j)m_j},\qquad
 \|P_j\mathsf f\|_{L^3_J L^6_x}
 \lesssim c_j\lambda^{-1/12}m_j^{1/3}.
$$
Reconstruct $P_j(A\mathsf f)=A P_j\mathsf f+[P_j,A]\mathsf f$ for
$\partial_iq,\Theta$ as in (G5), now over **all** of $J$. The errors
are bounded in the two norms by $Ce\lambda^{1/4}\sqrt{X_J}$ and
$Ce^{4/3}\lambda^{-1/6}X_J^{1/3}$ respectively. Apply the spatial
inverse in (S2) to the sum for $P_j\partial_iq$, gaining
$\lambda^{-1}$ even for the time component of $q$. The errors fit
(E1) since
$$
 \frac34-\chi(\sigma)=\frac\alpha2\ge\frac1{10},\qquad
 \frac16-\tau(\sigma)=\frac1{12}+\frac\alpha3\ge\frac3{20}.
$$
The unit block costs $Ce$ by Bernstein on $|J|\le1$ and the solved
time slots. This proves (E1).

## A weight for the fixed point

The positive fixed point of $\chi$ solves $4\sigma^2-\sigma-1=0$.
Define
$$
 \sigma_*=\frac{1+\sqrt{17}}8,\qquad
 \tau_*=\tau(\sigma_*)=\frac{\sqrt{17}-4}{12},\qquad
 R=(1+\sigma_*)^2,\qquad
 \nu=\frac1{4\log R},\qquad w(x)=\nu\log^2(3+x)
$$
with natural logarithms. On decreasing the permitted size of $e$
by a fixed factor if necessary,
$$
 \boxed{\displaystyle
 \left\|\left(\mathrm e^{-w(j)}2^{\sigma_*j} Q_j\right)_j\right\|_{\ell^2}
 +\left\|\left((1+j)^{1/3}\mathrm e^{-2w(j)/3}2^{\tau_*j} H_j\right)_j\right\|_{\ell^2}
 \lesssim e_0 .} \tag{E2}
$$

Call the first norm $Y$. It is finite by Bernstein and smooth
Sobolev regularity, without a quantitative bound from the higher
norms. Since $w'(x)=2\nu\log(3+x)/(3+x)$, $w$ is increasing and
concave for $x\ge0$. For large $j$ set
$$
 y=j/R,\qquad t=w'(y),\qquad \sigma_j=\sigma_*-t/\log 2,\qquad
 a_y=w(y)-ty .
$$
Then $\sigma_j\in[1/2,\sigma_*)$ and $w(k)-tk\le a_y$ for every $k$,
including $k=0$, so $a_y\ge0$ and
$X_{\sigma_j,J}^{1/2}\le\mathrm e^{a_y} Y$.
The exact identity
$$
 \sigma_*-\chi(\sigma)=
 \frac{\sigma_*-\sigma}{(1+\sigma_*)(1+\sigma)}
$$
gives
$$
 (\sigma_*-\chi(\sigma_j))j\log 2
   =ty+O(jt^2)=ty+O(1).
$$
In fact $t=O(\log(3+j)/(3+j))$. Also
$$
 w(j)-w(j/R)=2\nu(\log R)\log(1+j)+O(1)
             =\tfrac12\log(1+j)+O(1)
$$
by expanding $\log(3+j/R)=\log(3+j)-\log R+O(1/j)$.
It follows that
$$
 (1+j)^{1/2}2^{(\sigma_*-\chi(\sigma_j))j}\mathrm e^{a_y-w(j)}
 \lesssim 1 . \tag{E3}
$$
Multiply the first line of (E1) at $\sigma_j$ by the weight in
(E2). By (E3) the resulting right side is at most $C c_j(1+Y)$.
For the finitely many smaller $j$ use $\sigma=1/2$ and $X_J\le1$.
The square sum gives $Y\le C e_0(1+Y)$, which absorbs for
$C e\le1/2$. Since $\tau_*-\tau(\sigma)=
\frac23(\sigma_*-\chi(\sigma))$, the second line of (E1)
uses exactly the $2/3$ power of (E3) and gives the second bound.
As $w(j)=o(j)$, every fixed $\sigma'<\sigma_*$ and $\tau'<\tau_*$
satisfy
$$
 \left(\sum_{j\ge0}2^{2\sigma'j}Q_j^2\right)^{1/2}
      +\sum_{j\ge0}2^{\tau'j}H_j\lesssim_{\sigma',\tau'} e_0
$$
by Cauchy–Schwarz. The slope threshold is independent of both gaps.

## Limit of the scalar inequalities

Here we test (E1) alone with arbitrary nonnegative block sizes.
Fix small $\varepsilon>0$, $j_0$ large, $j_n=\lceil Rj_{n-1}\rceil$
for $1\le n\le n_{\max}$ and let
$$
 c_{j_n}=\varepsilon/(n+1),\qquad
 V_{j_0}=\varepsilon,\qquad
 V_{j_n}=c_{j_n}\sqrt{1+j_n}\,V_{j_{n-1}}\quad(n\ge1).
$$
Take $j_0$ so large that $c_{j_n}\sqrt{1+j_n}\ge1$ for every $n$,
possible since $j_n\ge R^n j_0$. Set
$$
 Q_j=2^{-\sigma_*j}V_j,\qquad
 H_j=2^{-\tau_*j}(1+j)^{-1/3}c_j^{1/3} V_j^{2/3}
$$
on the sequence and all variables zero elsewhere. The mass
$X_{\sigma,J}$ is defined by the sum of the $Q_j$ above.
Then $\|c\|_{\ell^2}\le2\varepsilon$ uniformly in $n_{\max}$.

For $\sigma\le\sigma_*$ and $n\ge1$ the preceding block of the mass
suffices in (E1), because
$$
 (\sigma_*-\chi(\sigma))j_n\ge(\sigma_*-\sigma)j_{n-1}.
$$
At $j_0$ the constant one suffices. For $\sigma\ge\sigma_*$ use
the block itself since $\sigma\ge\chi(\sigma)$ and
$c_j\sqrt{1+j}\ge1$ on the support. This proves the first line
with constant one. Raising it to power $2/3$ and using
$\tau_*-\tau(\sigma)=\frac23(\sigma_*-\chi(\sigma))$ proves
the second line as well.

As $R^n j_0\le j_n\le R^n(j_0+1/(R-1))$, summing the logarithms
of the recurrence gives
$$
 \log j_n=n\log R+O_{j_0}(1),\qquad
 \log V_{j_n}=\tfrac14 n^2\log R+
      O_{\varepsilon,j_0}(n\log(n+2)).
$$
Thus any replacement of $\nu$ in (E2) by a smaller coefficient
fails uniformly as $n_{\max}\to\infty$, even with an extra fixed power
of $(1+j)^{-1}$ in either norm. This tests the leading coefficient
under (E1) and a small $\ell^2$ bound only. These sequences have
no asserted realization by minimal graphs. The unweighted estimates
at $\sigma_*,\tau_*$ for the equation remain undecided here.
