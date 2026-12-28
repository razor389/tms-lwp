# A3-01 · Square sums before propagation from the initial slice

21 December 2026 · [Chord estimates](A3-01-chord.md) · [Transfer](A3-01-transfer.md) · [Main result](A3-01.md)

In the setting of (C8) and (T8) one can bound the **differentiated**
averages and the array transfer errors in square sum without a bound on
$D_f=\|(2^{sj}\sup_I\|P_j\mathsf f\|_2)_j\|_{\ell^2}$, $s=3/4$.
For either closed half $I'$, $r_j=2^{-j}\le c_*|I|$, and any fixed
profiles $K_j$ with the common support bounds and $\|K_j\|_{C^1}\le1$,
$$
 \boxed{\begin{aligned}
 \left\|\left(r_j^{-s}\|\mathcal L G_{K_j,b}\|_{L^1_{I'}L^2_x}
           \right)_j\right\|_{\ell^2}&\lesssim eX_I,\\
 \left\|\left(r_j^{-5/4}\|\mathcal R_{f,j}\|_{L^2_{I'}L^2_x}
           \right)_j\right\|_{\ell^2}&\lesssim e\sqrt{X_I}.
 \end{aligned}} \tag{S1}
$$
The first also holds with constant $C/\eta$ for the specific thin
profiles of (C9) over $8\eta r_j\le|I|$. The proof uses a local
energy calculation for the frame array. It does not use [L1-01 (7)–(8)](L1-01.md)
or any estimate by the initial data.

## A cutoff current

At each slice [A2-01 (4)–(5)](A2-01.md) gives
$\|\mathcal Z-I_4\|_{H^{7/4}}+\|\partial\mathsf f\|_{H^{-1/4}}\lesssim e$
and $\|\mathcal P_{\mathcal Z}\mathsf f\|_2\lesssim e^3$.
For $D=S_k,P_k$ or $1-S_k$, including $k=0$, we claim
$$
 \|\mathcal P_{\mathcal Z} D\mathsf f\|_2\lesssim e^2 . \tag{S2}
$$
It suffices to estimate $[S_k,A]v$ for $A$ an entry of $\mathcal Z$
and $v$ an entry of $\partial\mathsf f$, including the time derivative.
On $S_{k+4}v$ the kernel moment $C2^{-k/4}$ multiplies
$[A]_{C^{1/4}_x}\lesssim e$ and $\|S_{k+4}v\|_2\lesssim 2^{k/4}e$.
The Hölder bound follows by summing
$\min(1,2^l|z|)2^{-l/4}$ on the blocks of $A-A(0)$, where $A(0)$
here means the constant entry of $I_4$.
For $l>k+4$, $S_k P_l v=0$ and
$S_k((S_{l-3}A)P_l v)=0$ by support. Bound the sum of what remains by
$$
 C\sum_{l>k+4}
 \big(2^{l/4}\|(1-S_{l-3})A\|_\infty\big)
 \big(2^{-l/4}\|P_l v\|_2\big)\lesssim e^2 .
$$
The first sequence is square summable by the summable weights
$2^{(l-i)/4}$ on $2^{7i/4}\|P_i A\|_2$, $i\ge l-2$,
using Bernstein. The second uses the given negative Sobolev bound.
This includes cancellation to the unit ball.

Let $w_a$ be a real column of $D\mathsf f$, $w^a=m^{ab}w_b$, and set
$$
 J^c=-w^c w_0+\tfrac12\delta_0^c w^a w_a,\qquad
 \mathcal J=J^c\mathcal Z_c.
$$
Here $J^0=|w|^2/2$ in the positive component norm,
$\mathcal J^0\simeq |w|^2$ since $\mathcal Z=I_4+O(e)$, and
$$
 \operatorname{div}_{\mathbf g}\mathcal J
 =-w_0\mathcal Z_c w^c-w^c(\mathcal Z_c w_0-\mathcal Z_0w_c)
       +(\operatorname{div}_{\mathbf g}\mathcal Z_c)J^c .
$$
The last coefficient costs $CB^2$ by (R10). Integrate with
$\varrho\,dt\,dx$, so the time flux is $\int\varrho\mathcal J^0 dx$.
A spatial cutoff at radius $R$ costs at most
$C|I|R^{-1}\sup_I\|w\|_2^2$ and can be exhausted. For the square
root of the flux plus a positive regularizer inside the root the
absolute derivative is bounded by $Ce^2$ plus $CB^2$ times that
root, by (S2). Integrating in either direction and removing the
regularizer yields, since $X_I\le1$,
$$
 \|D\mathsf f(a)\|_2\lesssim
          \|D\mathsf f(l)\|_2+|a-l|e^2 \qquad (a,l\in I). \tag{S3}
$$
The argument applies to real and imaginary parts separately.

## Comparison with a nearby slice

Let $r=r_j$, $d_k(l)=2^{sk}\|P_k\mathsf f(l)\|_2$ and put
$$
 \begin{aligned}
 M_j(t)&=r^{-s}\sup_{|\tau|+|z|\le C_0r,\ t+\tau\in I}
                     \|\delta_{\tau,z}\mathsf f(t)\|_2,\\
 \omega_j(l)&=\sum_{k\ge0}2^{-|k-j|/4}d_k(l)+r^{1/4}e^2 .
 \end{aligned}
$$
We claim
$$
 M_j(t)\lesssim\omega_j(l)\quad (t,l\in I,\ |t-l|\le C_0r),
 \qquad \sup_{l\in I}\|(\omega_j(l))_j\|_{\ell^2}\lesssim e . \tag{S4}
$$
The second follows from the slice $H^s$ norm and summable convolution.
For the first apply (S3) to $1-S_j$ at both endpoints. This costs,
before multiplication by $r^{-s}$, at most
$C(\sum_{k>j}2^{-sk}d_k(l)+r e^2)$.
On the low part use (S2) for $S_j$ **once**. For a column $w$ of
$S_j\mathsf f$, the combination
$\lambda^c(\mathcal Z_c w_a-\mathcal Z_a w_c)+
 \lambda_a m^{cd}\mathcal Z_c w_d$ with
$\lambda_a=\mathcal Z_a^0$, $\lambda^c=m^{cd}\lambda_d$ has
time term $\mathbf g^{00}\partial_t w_a$. All spatial coefficients
are bounded and $|\mathbf g^{00}|\simeq1$. Hence at each time $a'$ on
the segment, $|a'-l|\le2C_0r$,
$$
 \|\partial S_j\mathsf f(a')\|_2
 \lesssim e^2+\sum_{k\le j}2^k\|P_k\mathsf f(a')\|_2
 \lesssim e^2+\sum_{k\le j}2^{k/4}d_k(l).
$$
The propagation errors in (S3) sum by $r\sum_{k\le j}2^k\lesssim1$.
Translate along the segment at cost $C_0r$. This proves (S4).

## Summation with the time weights

Use $\mathfrak b_j=\mathcal A_{r_j}(B^2)$ from (C3).
By (S4), for $p=1,2$,
$$
 \int_I (B(t)^2+\mathfrak b_j(t))M_j(t)^p\,dt
 \lesssim\int_I B(l)^2\omega_j(l)^p\,dl . \tag{S5}
$$
Indeed one uses $l=t$ in the first term and every $l$ inside the
average in the second, integrating in $t$ over length at most
$2C_0r$. This works also with the additional thin average of
radius $3\eta r$, normalized by $\eta r$.

In (C7) the $B(t+\tau)^2$ term integrates in $h$ to at most
$C\mathfrak b_j(t)$ after using $r^s M_j(t)$. The reconstruction term
costs $Cr^s B(t)^2 M_j(t)$ on a slice. Thus the differentiated
bound in (C8), weighted by $r^{-s}$, costs at most
$C(b_j^*+\int_I B(l)^2\omega_j(l)\,dl)$ by (S5).
Use [A2-01 (9)](A2-01.md) for $b^*$ and Minkowski for the integral.
The same proof with the restricted box after (C8) gives the claimed
thin-profile bound.

For the array in (T7) we may use $D_*=r^s M_j(t)$, since each input
difference is from the same center time $t$. After weighting by
$r^{-5/4}$ and squaring, the resulting time integral is bounded by
$C\int_I(B^2+\mathfrak b_j)M_j^2$, as $r\mathfrak b_j\le X_I$.
Sum by (S5) and (S4). The additional source from (T8) costs
$Cr^{1/4} e^2\sqrt{X_I}$ after weighting and is square summable.
This proves (S1). The gain relies on the time weights in the errors.
It gives no interchange of the time supremum with the square sum
in the size estimate of (C8).
