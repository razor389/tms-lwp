# D17b · Canonical traces and the symplectic pairing

22 December 2026 · [Jacobi equation](D17-geometry.md) · [Multipliers](D16-completion.md) · [Weak traces](D16-trace.md)

## 1. Change of Cauchy data

Keep D17a §1. By D13a (1)–(2) the assumptions of D16a
hold on $J$ after choosing $c_*$ small. In particular
$$
 \sup_J\big(\|q\|_{H^{4/3}}+
          \|(\partial q,\Theta)\|_{H^{1/3}}\big)
       \lesssim\varepsilon,\qquad \mathcal I(J)\lesssim\varepsilon^2 .
 \tag{1}
$$
Indeed bounded spatial overlap controls the Sobolev norms
by the square sums with the time supremum inside. All
time components are included.

Let $g$ be the induced metric on $\Sigma_t$,
$\beta^i=g^{ij}\mathbf g_{0j}$, $n^{-2}=-H^{00}$ and
$c=n/\sqrt{\det g}$. Here $g^{ij}$ is the spatial inverse.
By D16a (3)–(4),
$$
 T=n^{-1}(\partial_t-\beta^i\partial_i),\qquad
 \pi_z=\sqrt{\det g}\,Tz=c^{-1}(\partial_t z-\beta^i\partial_i z).
$$
Use $Z_v^V=(v,\pi_v^V)$ for the vertical state, with
$\pi_v^V=-\varrho a^2 H^{0\beta}\partial_\beta v=a^2\pi_v$.
Since $w=av$, the exact change at each slice is
$$
\begin{aligned}
 \pi_w&=a^{-1}\pi_v^V+v\pi_a,&
 \pi_v^V&=a\pi_w-w\pi_a,\\
 \partial_t w&=a\partial_t v+v\partial_t a,&
 \partial_t v&=a^{-1}\partial_t w-a^{-2}w\partial_t a .
\end{aligned} \tag{2}
$$
In particular $\partial_t v=ca^{-2}\pi_v^V+\beta^i\partial_i v$.
On the normalized plane $\pi_w=a_0\partial_t v$ and
$\pi_v^V=a_0^2\partial_t v$, as required. In general
matching the normal data to a free scalar wave requires
the $v\pi_a$ term in (2).

We claim, uniformly for $b=0,1/2,1$,
$$
 \|v[t]\|_{\mathcal H^b}\simeq\|Z_v^V(t)\|_{\mathcal H^b}
   \simeq\|Z_w(t)\|_{\mathcal H^b}\simeq\|w[t]\|_{\mathcal H^b}.
 \tag{3}
$$

## 2. Uniform multipliers

For each of $a,c$, their reciprocals, $\beta^i$, $\varrho$,
$H^{\alpha\beta}$ and fixed products of them, write $A$ for
the chosen coefficient. These are smooth functions of $q$
on a uniform small ball, with $a,c$ uniformly positive.
By (1), D16b (1) and composition,
$$
 \|A\|_\infty\lesssim1,\qquad
 \sup_J\|\partial_x A\|_3\lesssim\varepsilon,\qquad
 \partial_\alpha(a^{-1})=-a^{-2}\partial_\alpha a .
$$
Multiplication by $A$ is bounded on $H^1$ using
$H^1\subset L^6$ in the product rule and on $L^2$
directly. For the half order one can sum the two bounds
as in D16d §1. The bound from $P_k$ to $P_j$ in $H^{1/2}$
is $C2^{-|j-k|/2}$, including either ball. Duality gives
the negative orders. These bounds hold at each time,
and continuity follows from the smooth graph hypothesis.

It remains to account for $\partial_t a$ and $\pi_a$.
For either of them, say $B_1$, use D17a (4), bounded
coefficients and (1) to get
$\sup_J(\|B_1\|_2+\|B_1\|_3)\lesssim\varepsilon$. Thus
$$
\begin{aligned}
 \|B_1 z\|_{H^{-1/2}}&\lesssim\|B_1\|_2\|z\|_4
                  \lesssim\varepsilon\|z\|_{H^{1/2}},\\
 \|B_1 z\|_2&\le\|B_1\|_3\|z\|_6
                  \lesssim\varepsilon\|z\|_{H^1},\\
 \|B_1 z\|_{H^{-1}}&\lesssim\|B_1\|_3\|z\|_2 .
\end{aligned} \tag{4}
$$
The first line uses $H^{1/2}\subset L^4$ also on the
test factor. The last follows from the second by duality.
Every shift term uses $\partial_i:H^b\to H^{b-1}$ before
multiplication. Applying these estimates in both directions
of (2) proves (3), preserving continuous traces.
Also $\|v\|_R\simeq\|w\|_R$ for $R=S,S_0$, just by the
upper and lower bounds on $a$.

## 3. Pairing, including the time orientation

For real states let
$\Omega((z,\pi),(r,\eta))=\int(z\eta-\pi r)\,dx$.
For two vertical variations $v,r$ on the same graph,
the two terms with $\pi_a$ in (2) cancel. Hence
$$
 \Omega(Z_{av},Z_{ar})=\Omega(Z_v^V,Z_r^V)
         =\int_{\Sigma_t}a^2(vTr-rTv)\,d\mu_g . \tag{5}
$$
The first equality extends from smooth Sobolev data to
complementary orders $b,1-b$ in (3). In that case read
the last member by duality. For smooth Sobolev solutions
D16a (5) and D17a (5) imply
$$
 \left.\Omega(Z_v^V,Z_r^V)\right|_s^t
       =\int_s^t\!\int(rP_Vv-vP_Vr)\,dx\,d\tau. \tag{6}
$$
Indeed the two signed potential terms cancel. The density
is already in $P_V$, since $dV_{\mathbf g}=
\varrho\,dt\,dx=n\,dt\,d\mu_g$. For $P_Vv=0$ and
$\square_{\mathbf g}y=0$ set $r=y/a$. Then (6) reads
$$
 \left.\Omega(Z_w,Z_y)\right|_s^t
     =-\int_s^t\!\int \varrho\mathcal V w y\,dx\,d\tau . \tag{7}
$$
Both identities are oriented, without reflecting the graph.
Complex estimates follow by separating real and imaginary
parts.

For clarity, even the weak formula changes under (2).
If only $v\in L^1_K L^2$ is known and $r$ is smooth
Sobolev, testing the left side of (5) as a function of
time against $\eta\in C_c^\infty(K^\circ)$ gives
$$
 \int_K\!\!\int v\big(2\eta\pi_r^V
   -\eta'\varrho a^2 H^{00}r+2\eta a\pi_a r\big)\,dx\,dt .
$$
Indeed $\partial_\beta(\varrho a^2H^{0\beta})=-2a\pi_a$
by harmonicity. This is also D16f (4) for $w=av$ and
the smooth test $ar$ with no divergence source. The
formula pairs only against a smooth state.
