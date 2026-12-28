# A12-01 · Tests of the spacetime sums on arbitrary arrays

21 December 2026 · [Block sums](A12-01-sums.md) · [Zero weight](A12-01-zero.md) · [Result](A12-01.md)

Use the notation and hypotheses of (B1)–(B3). Fix a nonzero
smooth compact real $\kappa$. We test what follows from the
**norm bounds alone**, keeping the sizes $e_i$ of real Taylor
data in the first two tests. These arrays have no imposed
equation, relation between $U_i$ and $V_i$, or consistency on
overlaps. They provide no lower bound for an actual graph flow.

## A projection lower bound

Fix $z_*$ with $\kappa(z_*)\ne0$ and a real Schwartz function
$\omega$ with Fourier support in small balls about
$\pm e_1^{\rm flat}$, chosen so $P_j^z\big(\omega(2^j\,\cdot)\big)$
has nonzero rescaled profile for $j\ge1$. This is possible
because the annular symbol is one at the unit directions
in normalized coordinates. For $\lambda=2^j$ put
$w_j(z)=\omega(\lambda(z-z_*))$. Then for $b_1=6,\infty$,
$$
 \|P_j^z(\kappa w_j)\|_{b_1}\gtrsim\lambda^{-3/b_1}
 \qquad (j\ \text{sufficiently large}). \tag{P1}
$$
Indeed $\|(\kappa-\kappa(z_*))w_j\|_{b_1}\lesssim
\lambda^{-1-3/b_1}$ and the multiplier has a uniform $L^1$
kernel. For a single active translated cell, the physical
output $k=J+j$ corresponds exactly to this projection. Its
spatial norm has the additional factor $R^{3/b_1}$.

## Many cells with separate time windows

Take $\phi_0=0$ and smooth compact $\phi_1$ equal to
$\epsilon x^1$ on a fixed cube, with fixed $\epsilon>0$ small
and $\|\phi_1\|_\infty\le1/2$. On a smaller cube there are
$K\simeq R^{-3}$ centers for all sufficiently small dyadic $R$.
There $F_i=(0,\epsilon R\chi(z)z^1)$ and
$e_i\simeq B R$ with $B=\|q[D]\|_{H^s}\simeq\epsilon$.
All spatial components of $p_i$ vanish, including outside the
cube. Assign these centers disjoint time windows in $(0,1)$,
each of length comparable to $K^{-1}$. Write $\zeta_i$ for
translated copies of one nonzero smooth bump rescaled to the
windows, with height one. Thus
$\|\zeta_i\|_{L^p_\tau}\simeq R^{3/p}$ and
$\|\sum_i\zeta_i\|_{L^p_\tau}\simeq1$ for $1\le p\le\infty$.
Use zero perturbation arrays on the other cells.

First test a spatial component of $U_i$ with $V_i=0$,
$$
 j=\left\lfloor(87J+29\log_2(1+J))/22\right\rfloor,\qquad
 U_i=e_i\lambda^{-1/4}\zeta_i w_j,\qquad \lambda=2^j .
$$
Only $j+O(1)$ input blocks occur. The $X_s$ norm costs
$C e_i$ since $s-1/4-3/2=0$. The time-integrated bound in
(B2) follows from
$$
 R^3\simeq(1+j)\lambda^{-22/29},\qquad
 \lambda^{-1/4}R^{3/2}\simeq(1+j)^{1/2}\lambda^{-73/116}.
$$
At every active time only one cell contributes to this component.
By (P1) at $k=J+j$ and the time change,
$$
 \mathcal U_\sigma\gtrsim
 B R^{3/2-\sigma}\lambda^{\sigma-1/4}
 \simeq B R^{E_U(\sigma)}(1+J)^{D_U(\sigma)} . \tag{P2}
$$

For the second test set $U_i=0$ and use one component
$$
 j=\lfloor87J/22\rfloor,\qquad
 V_i=e_i\lambda^{3/4}\zeta_i w_j,\qquad \lambda=2^j .
$$
Now $s-1+3/4-3/2=0$ gives (B3) and (B2) follows from
$$
 R^3\simeq\lambda^{-22/29},\qquad
 R\lambda^{3/4-3/6}\simeq\lambda^{-1/348}.
$$
By (P1), including the $R^{-1}$ factor in the synthesis of $V$,
$$
 \mathcal V_\nu\gtrsim
 B R^{5/6-\nu}\lambda^{\nu+1/4}
 \simeq B R^{E_V(\nu)}. \tag{P3}
$$
Thus both powers and the logarithmic factor of (B5) are sharp
for the displayed array hypotheses, even on finite smooth lists.
Any stronger estimate would have to use more information.

## Endpoint weights and the order of summation

Set $R=1$ and take data with some $e_i>0$. Use just this one
cell for the perturbations, constant in time. At frequencies
$j=j_n=10(n+n_0)$, $1\le n\le K$, take the sum of the following
terms in one component, testing the fields separately,
$$
 U_i^{(n)}=e_i\sqrt{1+j}\,2^{-73j/116} w_j,\qquad
 V_i^{(n)}=e_i 2^{j/2-j/348} w_j. \tag{P4}
$$
Take a spatial component for $U_i$ with all corresponding planes
zero, for example using the preceding velocity data with a cube
containing the support of the central cutoff. The input annuli
are separated. These lists obey (B2) and (B3) uniformly in $K$.
The costs in the two energy norms per term divided by $e_i$ are
$O(\sqrt{1+j}\,2^{-11j/29})$ and $O(2^{-j(1/4+1/348)})$.
At the matching output (P1) gives the corresponding lower bounds
of (B2) up to constants. All other terms contribute at most
$C_M e_i(1+n)2^{-Mj_n}$ in the relevant norm by (S1), using
the finitely many input blocks per term and summing higher
frequencies geometrically. Fix $M\ge2$, then $n_0$ large.
Thus the $\ell^1$ estimates at $\sigma=73/116$ and $\nu=1/348$
fail uniformly as $K\to\infty$, using just (B1)–(B3).

Finally test replacing the common block decay by the per-cell
unweighted sum for the second form. Keep $R=1$. For
$i_n=(20n,0,0)$ take real $\eta\in C_c^\infty(B_6)$ equal to
one on $B_5$ and
$$
 \phi_0=0,\qquad
 \phi_1=\epsilon\sum_{n=1}^K n^{-1}
                   \eta(x-i_n)(x^1-i_n^1).
$$
By (D1) with a cutoff equal to one on the support of $\eta$,
$B\lesssim\epsilon(\sum_n n^{-2})^{1/2}\lesssim\epsilon$.
The supports are disjoint and $\|\phi_1\|_\infty<1/2$ for
fixed small $\epsilon>0$. On the selected cells the cutoff
velocity data are exactly $\epsilon n^{-1}\chi(z)z^1$,
so $e_{i_n}\simeq\epsilon/n$. At all other cells take zero
arrays. Set $U_i=0$ and use
$$
 V_{i_n}=\epsilon n^{-1}2^{j_n/2}w_{j_n},\qquad 1\le n\le K . \tag{P5}
$$
The norm $\ell^2_i\ell^1_j L^3_\tau L^6_z$ of the input blocks
is $O(\epsilon)$, since each cell costs $O(e_i)$. Even (B3)
holds with cost $O(2^{-j_n/4}e_{i_n})$ on each active cell.
But the $j_n$th projected output has norm $\gtrsim\epsilon/n$
by (P1) and the error bound $C_M\epsilon(1+n)2^{-Mj_n}$.
Hence the output sum grows at least as $\epsilon\log(1+K)$.
This realizes the array
obstruction after [L3 (12)](L3-01.md) by actual Fourier blocks.
The unweighted estimate in (B4) retains the common input decay.
