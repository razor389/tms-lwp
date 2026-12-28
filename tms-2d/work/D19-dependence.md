# D19f · Dependence on the data

23 December 2026 · [Construction](D19-construction.md) · [Trace estimates](D18-endpoints.md) · [Exact examples](D18-limits.md)

## 1. Estimates for two limits

Let $D,\widetilde D\in\mathcal U_s$ in the same chart,
$D_*=D-\widetilde D$ and $f=F-\widetilde F$ for the
constructed solutions. For every interval of D19a §2,
$$
\begin{aligned}
 \sup_I\|f[t]\|_{\mathcal H^{1/2}}
   &+h^{-1/20}\|f\|_{L^{20/3}_K L^5_x}
     +h^{-3/56}\|f\|_{L^8_K L^{14/3}_x}\\
   &\lesssim\|D_*\|_{\mathcal H^{1/2}} .
\end{aligned} \tag{1}
$$
This follows from D18a (1) by trace convergence and
$H^s_x\subset L^5_x\cap L^{14/3}_x$. For $1/6<b<5/6$,
$$
                \|f\|_{\mathcal W^b}
                    \lesssim_b \|D_*\|_{\mathcal H^b}. \tag{2}
$$
Indeed weight D19d (5) by $\mu_k^{b-1/2}$ and use the
summable kernel with decay $1/3-|b-1/2|$. This includes
the ordinary velocity with the interval supremum inside
the square sum.

For the closed orders put
$\mathcal W_{k,b}(f;K)=Z_{k,b}(f;K)+Z_{k,b-1}(df;K)$.
For $(b,p')=(5/6,1),(1/6,\infty)$ we have
$$
 \sup_K \|(\mathcal W_{k,b}(f;K))_k\|_{\ell^{p'}}
      \lesssim \|(\|P_kD_*\|_{\mathcal H^b})_k\|_{\ell^{p'}} .
 \tag{3}
$$
D18f (1) and D19b (7) give (3) before passage to the limit.
At fixed $K$ and each finite list of blocks pass by
D19d §3, then increase the lists and take the supremum.
The input sequences converge in these norms since $s>b$
and the initial convergence is strong in $\mathcal H^s$.
We have used smooth approximations of the actual data.
No density assertion on an entire Besov space is needed.

## 2. Higher slope bounds and lower output orders

Suppose additionally that both $E_\sigma(D)$ and
$E_\sigma(\widetilde D)$ are bounded by $L$, where
$1/3<\sigma\le5/12$. The constants in this paragraph
may depend on $\sigma,L$. Set $d_\sigma=2\sigma-1/3$.
For $|b-1/2|<d_\sigma$, (2) still holds. Indeed
D18f §§3–4 supply the kernel $2^{-d_\sigma|k-j|}$
for the height and trace. In D19b §3 its use is allowed
since $d_\sigma\le1/2<\omega_{1/2}=2/3$. For $\sigma<5/12$,
(3) holds throughout $|b-1/2|\le d_\sigma$ with
$1\le p'\le\infty$ by D18f (2) and D19b (7). For
$\sigma=5/12$ at $b=0,1$, D18f (5) and D19b (7) give
$$
 \sup_I\|f[t]\|_{\mathcal H^b}+\sup_k\mathcal W_{k,b}(f)
           \lesssim_L \|D_*\|_{\mathcal H^b} . \tag{4}
$$
The simultaneous spatial truncations have the required
slope bounds up to $C_S$, so the same limiting argument
applies. At $s=19/8$ one can take $\sigma=3/8$ on bounded
sets. The two endpoints $1/12,11/12$ in (3) then allow
$p'=2$ with the interval supremum outside the sum.

There is also a uniform modulus below top order.
For $5/6<b<s$ and $\|D\|_{\mathcal H^s}+
\|\widetilde D\|_{\mathcal H^s}\le R$, set
$\theta=(s-b)/(s-5/6)$. Then
$$
 \|f\|_{\mathcal W^b}
       \lesssim_{s,b} R^{1-\theta}
                 \|D_*\|_{\mathcal H^s}^\theta . \tag{5}
$$
Indeed D19d §4 bounds each output at $b$ by
$C_s2^{(b-5/6)k}\|D_*\|_{\mathcal H^s}$.
Above $N$ the square sum costs $C_s 2^{-(s-b)N}R$
by D19d (4). For nonzero difference choose $2^N$
within a factor two of $(R/\|D_*\|_{\mathcal H^s})^{1/(s-5/6)}$.
Both estimates concern vertical heights and ordinary
velocities in the fixed chart.

## 3. A modulus at smoother data

Let $\rho>0$. If the base datum $D$ belongs to
$\mathcal H^{s+\rho}$ and $D,\widetilde D\in\mathcal U_s$,
then, with $\eta=\rho/(\rho+s-5/6)$,
$$
 \|f\|_{\mathcal W^s}\lesssim_{s,\rho}
 \big(\|D\|_{\mathcal H^{s+\rho}}+\|D_*\|_{\mathcal H^s}\big)^{1-\eta}
                   \|D_*\|_{\mathcal H^s}^\eta . \tag{6}
$$
Only the base datum needs extra derivatives. In D19d (6)
choose $m+1-s=d>\rho$. Then
$$
 T_N(D)\lesssim_{s,\rho}2^{-\rho N}\|D\|_{\mathcal H^{s+\rho}} .
$$
Indeed for $u_N$ apply Cauchy–Schwarz to the decay
$2^{-(d-\rho)(N-j)}$ and $2^{\rho j}c_j$. The actual
tail has the same estimate by Plancherel. For nonzero
$\|D_*\|_{\mathcal H^s}$ take $2^N$ comparable to
$$
       \left(1+\frac{\|D\|_{\mathcal H^{s+\rho}}}
                         {\|D_*\|_{\mathcal H^s}}\right)^{1/(\rho+s-5/6)}
$$
to prove (6). The case of identical data follows from
the construction. In particular every smooth Sobolev
datum admits all pointwise Hölder exponents strictly
between zero and one, with constants depending on that
datum and exponent. At the plane itself (3) of D19a
gives a linear bound for the distance to its solution.

The exponents in (5)–(6) are sufficient bounds. We have
no matching necessity argument for them. In particular
a pointwise estimate of the form (6) involves differences
from a fixed base point. The behavior of pairs moving
near that point can be different.

## 4. The top norm over the horizontal plane

Take $p=0$ and let $\Phi(D)=F(1/2)$. The exact tests of
D18g §§2–3, 6–7 apply for every fixed $s\ge7/3$ here.
We detail the dependence on $s$, since D18g stated the
corollaries in a shorter range.

For $v(c)=\sqrt{1-c^2}$ the local height
$$
     ct+\frac{a}{\lambda}\sin(\lambda(x^1-v(c)t))
$$
solves the equation, with $Q=(v(c)+cF_{x^1})^2$.
Use a fixed smooth compact spatial cutoff on its two
data, equal to one on the ball of D18g §2. There the
symmetric cone argument identifies the profile on
$B_1$ at $1/2$. The added data cost
$O_s(|c|+a\lambda^{s-1})$ in $\mathcal H^s$ and
$O(|c|+a\lambda^{4/3})$ in initial slope $H^{4/3}$.
Place the cutoff outside the support of a smooth compact
background in any prescribed open subset of $\mathcal U_s$.
Such backgrounds are dense, as in D18g §6.

With $a=\epsilon\lambda^{1-s}$ and fixed small $c_0>0$,
compare $c_0$ with $c_0+\lambda^{-1}$. Choose $c_0,\epsilon$
to stay in the subset. The slope cost of the oscillation
is $O(\epsilon\lambda^{7/3-s})$. The input distance tends
to zero as $O_s(\lambda^{-1})$. The height distance
is bounded below by $c(s,c_0)\epsilon$ since the relative
phase tends up to sign to $v'(c_0)/2$. Test on the
translated ball against a smooth mean-one cutoff times
$e^{-i\lambda x^1}$ in the translated coordinates. Its
$H^{-s}$ norm is $O_s(\lambda^{-s})$, and the reflected
mode and spatially constant difference give rapid decay.
This excludes uniform continuity on that subset.

For differentiability put $\delta=\lambda^{-1/2}$, take
a smooth compact background within $\delta^2$ of any
fixed $D$, and combine $c=0,\delta$ with $a=0,\delta\lambda^{1-s}$
in all four ways. At the same translated location the
data are within $O_s(\delta)$ of $D$. Their alternating
sum has norm $O_s(\delta(1-v(\delta)))=O_s(\delta^3)$.
The height sum has norm at least $c_s\delta$ by the same
test since $\lambda(1-v(\delta))/2\to1/4$. Four Fréchet
expansions at $D$ would make this $o(\delta)$. All
comparisons here concern smooth solutions.

## 5. At a dense set of rough data

Fix any nondecreasing function $\omega(t)>0$ for $t>0$
with $\omega(t)\to0$ as $t\downarrow0$. In the domain of
§4 there is a countable intersection of open dense sets
on which
$$
 \limsup_{\widetilde D\to D,\ \widetilde D\ne D}
 \frac{\|\Phi(\widetilde D)-\Phi(D)\|_{H^s}}
      {\omega(\|\widetilde D-D\|_{\mathcal H^s})}=\infty .
 \tag{7}
$$
The set can depend on the prescribed $\omega$.

For each integer $n\ge1$ take the set of $D$ admitting
some $\widetilde D\in\mathcal U_s$ and $0<t<1/n$ with
$$
 0<\|\widetilde D-D\|_{\mathcal H^s}<t,\qquad
 \|\Phi(\widetilde D)-\Phi(D)\|_{H^s}>n\omega(t).
$$
It is open by continuity with the witness and $t$ fixed.
It is dense since §4 supplies within any open subset a
sequence of pairs with input distances tending to zero
and a fixed positive lower bound for the output distances.
Take $t$ sufficiently small first, then a pair with input
distance below $t$.

The intersection is dense. Indeed within any open ball
in the domain choose successively closed balls of positive
radii at most $2^{-n}$ in the $n$th open dense set and
the interior of the preceding ball. Completeness in
$\mathcal H^s$ gives a common point. Monotonicity of
$\omega$ and the witnesses at this point prove (7),
and the same conclusion holds at every point of the
intersection.

In particular use this countable argument simultaneously
for $\omega(t)=t^{1/j}$, $j=1,2,\ldots$. On a residual
set of data the height map is continuous and admits
no positive pointwise Hölder exponent. These data cannot
belong to any $\mathcal H^{s+\rho}$ with $\rho>0$, by
(6). This statement concerns dependence in a fixed gauge.
It gives no obstruction to existence or uniqueness at
the indicated regularity.

## 6. What a loss of derivatives can buy

Still take $p=0$. Fix $s-1<b<s$ and keep the input
topology $\mathcal H^s$. The same examples show that
on a residual subset of $\mathcal U_s$ the pointwise
Hölder exponent of the height map into $H^b$ is at most
$s-b$. Define the pointwise exponent as the supremum of
the positive exponents allowed for differences from the
fixed datum, taking zero for an empty set.

Indeed the test of §4 has $H^{-b}$ norm $O_b(\lambda^{-b})$.
In every open subset the pairs there satisfy
$$
 \|D_* \|_{\mathcal H^s}\lesssim_s\lambda^{-1},\qquad
 \|\Phi(D)-\Phi(\widetilde D)\|_{H^b}
                \gtrsim_{b,c_0}\epsilon\lambda^{b-s}.
$$
For each $\alpha>s-b$ the ratio to the input distance
to power $\alpha$ tends to infinity. For every $n$ take
the open set of base data having some witness within
distance $1/n$, of positive distance and with this ratio
greater than $n$. These sets are dense by the displayed
bounds. Intersect over $n$ and $\alpha=s-b+1/j$ as in
§5. Together with (5) this brackets the exponent on a
residual set by
$$
            \frac{s-b}{s-5/6}\ \le\
            \text{pointwise exponent}\ \le\ s-b .
$$

In particular fix $0<\rho<1$. Use the result just proved
with input order $s+\rho$ and output order $s$. On a
residual set in $\mathcal U_{s+\rho}$, with its stronger
topology, the pointwise exponent in the original top
norm problem is between
$$
                       \frac{\rho}{\rho+s-5/6}
                          \quad\text{and}\quad \rho .
$$
For the lower bound (6) allows all perturbations in
$\mathcal U_s$. For the upper bound the witnesses converge
even in $\mathcal H^{s+\rho}$, so using their smaller
$\mathcal H^s$ distances preserves the divergence.
The solution maps agree there by D19d. Neither range
identifies an optimal exponent.
