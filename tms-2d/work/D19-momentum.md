# D19b · The ordinary velocity from the conserved momentum

23 December 2026 · [Norms](D19-construction.md) · [Vertical current](D17-geometry.md) · [Height estimates](D18-endpoints.md)

## 1. The difference equation

Let $F,\widetilde F$ be two smooth D14a solutions with
data in $\mathcal U_{7/3}$ on the same chart. Write
$f=F-\widetilde F$, $R=df=q-\widetilde q$,
$D_*=D-\widetilde D$ and
$\varepsilon=\max(E_{1/3}(D),E_{1/3}(\widetilde D))$.
For $a_l=\|P_lD_*\|_{\mathcal H^{1/2}}$ we claim
$$
 \mathcal W_{k,1/2}(f)\lesssim
              H_k,\qquad H_k=\sum_{l\ge0}2^{-|k-l|/3}a_l .
 \tag{1}
$$
The height term and ordinary trace follow from D18f (4)
with the weight of D19a §2. We need the time derivative
in the fourth norm. The error in using a first difference
of the height at scale $\mu_k^{-1}$ involves $f_{tt}$.
Instead take a first difference of the momentum.

For the coefficient calculation set $\mathcal J(v)=\varrho_v U_v$.
By D17a (2), $D\mathcal J(v)=\varrho_v a_v^2 H_v$,
and $Q_pD\mathcal J(0)=m^{-1}$. Hence
$$
\begin{aligned}
 Q_p(\mathcal J(q)-\mathcal J(\widetilde q))&=m^{-1}R+E,\quad E=A R,\\
 A&=Q_p\int_0^1 D\mathcal J(\widetilde q+\theta R)\,d\theta-m^{-1},\\
 \partial_t(f_t-E^0)&=\partial_i(\partial_i f+E^i).
\end{aligned} \tag{2}
$$
Here $i=1,2$ is summed in the last line. The minus sign
comes from $m^{00}=-1$. All interpolated slopes stay in
the coefficient ball by D14a (2). The composition argument
of D18c (4) gives
$$
       \sup_I\|A\|_{H^{4/3}}\lesssim\varepsilon .
$$
It only uses spatial derivatives. No solution is assigned
to the interpolated slope.

## 2. The two separated frequency ranges

We give the calculation at $0\le b\le1$. Write
$$
\begin{aligned}
 C_j&=\mu_j^{b-1}\sup_I\|P_j R\|_2,\qquad
 D_j(K)=\frac{\mu_j^{b-5/6}}{M_j(h)}\|P_jf\|_{L^4_K L^\infty},\\
 T_j(U;K)&=\frac{\mu_j^{b-11/6}}{M_j(h)}
                               \|P_j U\|_{L^4_K L^\infty}.
\end{aligned}
$$
In this part $D_j(K)$ denotes a height norm. For
$|j-k|\le4$ the uniform kernel and weight ratios give
$$
 T_k(A P_j R;K)\lesssim \varepsilon T_j(R;K).
$$
If $|j-k|\ge5$ let $n=\max(j,k)$. The contribution
of $S_{n-4}A$ is zero as in D18c §2. Its complement
has $L^\infty_I L^2_x$ norm at most
$C\varepsilon\mu_n^{-4/3}$. Use $L^2_x$ on both factors
and the $L^1_x$ to $L^\infty_x$ kernel bound $\mu_k^2$
at the output. Since $h^{1/4}/M_k(h)\le1$,
$$
\begin{aligned}
 T_k(A P_j R;K)
  &\lesssim\varepsilon\mu_k^{b+1/6}\mu_n^{-4/3}\mu_j^{1-b} C_j\\
  &=\varepsilon\mu_{\min(k,j)}^{-1/6} C_j
     \begin{cases}
        2^{-(7/6-b)(k-j)}, & k>j,\\
        2^{-(b+1/3)(j-k)}, & j>k .
     \end{cases}
\end{aligned} \tag{3}
$$
Both exponents are positive even at the two energy
orders. The second line includes high products returning
to the ball. Thus for $\mathcal A_k=\sum_{|j-k|\le4}T_j(R;K)$,
$$
 T_k(E;K)\lesssim \varepsilon\left(
              \mathcal A_k+\sum_j2^{-\omega_b|k-j|} C_j\right),
 \qquad \omega_b=\min(7/6-b,b+1/3).
 \tag{4}
$$
These inequalities are first applied on smooth solutions.
Finite spatial sums converge at every fixed output.

## 3. Taking a difference over one wavelength

For each $k,K$ take $|r|=(2\mu_k)^{-1}$, with the sign
of D19a §3. Integrating (2) and averaging gives
$$
\begin{aligned}
 f_t(t)&=\frac{f(t+r)-f(t)}r+E^0(t)
                       -\frac1r\int_0^r E^0(t+z)\,dz\\
 &\quad-\int_0^r(1-z/r)
         \partial_i(\partial_i f+E^i)(t+z)\,dz .
\end{aligned} \tag{5}
$$
For $r<0$ both integrals are oriented. Project with $P_k$.
Spatial derivatives on the projected field cost $C\mu_k$.
The factor $|r|\mu_k$ is bounded, as is its reciprocal.
The spatial components of $R$ are immediate by Bernstein.
Consequently with a star denoting $\sup_K$ at each output,
$$
 T_k^*(R)\lesssim D_k^*+T_k^*(E) . \tag{6}
$$
This uses intervals of exactly the original length for
all translated terms.

At $b=1/2$, D18f (4) gives $D_k^*+C_k\lesssim H_k$.
Here $\omega_b=2/3$ and $H_j\le2^{|k-j|/3}H_k$.
Thus (4) and (6) give
$$
 T_k^*(R)\le C H_k+C\varepsilon\sum_{|j-k|\le4}T_j^*(R).
$$
If $D_*=0$ use smooth uniqueness. Otherwise
$H_k\gtrsim_{D_*}2^{-k/3}$ and
$\sup_k T_k^*(R)/H_k$ is finite by smoothness, (2)
of D19a and Bernstein. Divide by $H_k$ and take the
supremum. Choose $c$ so $9C c\,2^{4/3}\le1/2$ and
absorb, proving (1). The temporary upper bound used
for finiteness does not enter the estimate.

## 4. Preserving the endpoint sequence norms

For $1\le p'\le\infty$ let $p'$ denote a sequence
exponent here. At $0\le b\le1$ we also have
$$
 \sup_K\|(T_k(R;K))_k\|_{\ell^{p'}}
 \lesssim \|(C_k)_k\|_{\ell^{p'}}
                   +\sup_K\|(D_k(K))_k\|_{\ell^{p'}} . \tag{7}
$$
We justify the order of the suprema. In (5) the shift
depends on $k$. For $h\mu_k\le1$ use spatial Bernstein
on the trace and $M_k(h)=h^{1/4}\mu_k^{1/6}$. This
gives $T_k(R;K)\lesssim C_k$ directly.

For $h\mu_k>1$ every translate in (5) lies in the
intersection of $I$ with the enlargement of $K$ by $h/2$
on each side. Split that interval if necessary into at
most two closed intervals $K_\nu$ of positive length
at most one. They are independent of $k$ and have lengths
at most $2h$. By D19a (2) and the subsequent comparison
of weights, (5) now gives
$$
 T_k(R;K)\lesssim
              \sum_\nu\big(D_k(K_\nu)+T_k(E;K_\nu)\big).
$$
Take the sequence norm, then the supremum in $K$. Apply
(4) with $\omega_b\ge1/6$ and absorb the near part as
before, decreasing $c$ by a fixed factor if necessary.
This proves (7) with constants uniform in $b,p'$.

In particular one may add the ordinary velocity in this
weighted fourth norm to all the estimates in D18f (1)–(2).
At $b=0,1$ with $E_{5/12}$ bounded use D18f (5) with
$p'=\infty$ and $C_k$ bounded by the full trace.
The difference between (1) and (7) matters at the original
two sequence endpoints. A triangular kernel obtained by
reweighting (1) alone would not supply those sums.
