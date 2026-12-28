# L40-01c · From scalar observation to the vertical equation

26 December 2026 · [Card](L40.md) · [Free problem](L40-01b-free.md)
· [Normal change of variable](../tex/stability.tex)

## 1. Claim for review

Take the same smooth graph, margin, fixed plane chart,
slabs $I,K$, norms, $r=7/4$, $\gamma=3/4$ and starting face
$u$ as in L40-01b §1. The metric is $\mathbf g_q$,
$H=H_q$, $a_q=Q(p+C_p^Tq)^{-1/2}$, $A=H/H^{00}$,
$D=D_q=A^{\alpha\beta}\partial_{\alpha\beta}$.
Use the fixed slices, density $a_0/a_q$ and positive
$dt,dx$ norms there. Define
$$
 \begin{aligned}
 L_qv&=\partial_\alpha(a_q H^{\alpha\beta}\partial_\beta v),\\
 F_d&=\|dv(u)\|_{H^d}+\|L_qv\|_{L^1_K H^d},\qquad
 Q_*=\|q(u)\|_{H^{b+1}},\quad b>\gamma .
 \end{aligned}
$$
For smooth Sobolev gradients the assertion conditional only on
the free scalar estimate L40-01b (1) and reviewed inputs is
$$
 \|dv\|_{X_b(K)}\lesssim_b F_b+Q_*F_\gamma .                         \tag{1}
$$
All fixed lower bounds and profiles in the free problem are
allowed in constants. Neither $K$ nor the lower threshold
depends on a high norm or on $b$.

Use the $L^6$ representative as in L28. With signed ambient
product, let $\nu=\mathfrak n(q)$ be the upward unit normal,
$\nu_j=\mathfrak n(\mathsf S_jq)$, $f_j=\nu-\nu_j$ and
$c_j'=\nu\cdot\nu_j-1=-f_j\cdot f_j/2$. Write
$\mathcal P=1+\sum_j c'_jP_j$ and solve $\mathcal P y=a_qv$
on the smooth graph by L39 §4. Its exact identity is
$$
 \begin{aligned}
 \mathcal P Dy&=(H^{00})^{-1}L_qv-\mathcal R,\\
 \mathcal R&=\sum_j\big(c'_j[D,P_j]y+\mathcal B_j P_jy+
   2A^{\alpha\beta}\partial_\alpha c'_j P_j\partial_\beta y\big),\\
 \mathcal B_j&= f_j\cdot D\nu_j+
 A^{\alpha\beta}(2\partial_\alpha\nu-\partial_\alpha\nu_j)
                      \cdot\partial_\beta\nu_j .
 \end{aligned}                                                        \tag{2}
$$
Thus the time derivative in the momentum
$-a_qH^{0\beta}\partial_\beta v$ is accounted for before
estimating the terms. In particular no time derivative falls
on $L_qv$ or on a projected flux remainder.

Put $M_d(t)=\|dy(t)\|_{H^d}$ and use $Z_j,Z$ for $dy$
as in L40-01b (3). Let
$$
 E=\|q\|_{X_r(K)}+\|\partial q\|_{X_\gamma(K)},\qquad
 Q'=\|q\|_{X_{b+1}(K)}+\|\partial q\|_{X_b(K)}\lesssim_b Q_* .
$$
By L39 §§2–4, including eq:st-absorb before discarding
the auxiliary terms,
$$
 \|dy\|_{X_\gamma(K)}+\|Z\|_{L^2_K}+\|Dy\|_{L^1_K H^\gamma}
                 \lesssim F_\gamma .                              \tag{3}
$$
This proof applies on either traversal from $u$. We use the
lower threshold there without any further order-dependent
reduction.

## 2. Product and inversion bounds

For $\sigma=13/8$ and either slice norms or path norms
with separate suprema, write $|g|_a$ for the corresponding
$H^a$ or $X_a$ norm. In particular for the higher exponent
$$
 |Cg|_b\lesssim_b
   |C|_\sigma |g|_b+|C|_{b+7/8}|g|_\gamma .                         \tag{4}
$$
For constants add their absolute size only to the first
coefficient norm. To verify (4), telescope the two low
cutoffs. The lower $C$ costs $O(|C|_\sigma)$ in supremum.
A higher $C$ at index $l$ meets a lower $g$ costing
$C\mu_l^{3/4}|g|_\gamma$ in supremum. The output kernel
$2^{-b(l-k)}$ for $k\le l+C_0$ sums. The ordinary tame
product rule with two supremum factors in separate terms
has the same proof. Smooth matrix coefficients of $q$ and
$\mathsf S_j q$ after subtracting constants have size
$O(E)$ at $r$ and $O_b(Q')$ at $b+1$. Their first
derivatives cost $O(E)$ at $\gamma$ and $O_b(Q')$ at $b$.
For the composition use the telescoping proof in L39 §3 with
an integer number of spatial derivatives greater than $b+1$.
For the time derivative use (4) and the solved row in (2)
of L40-01b. In what follows constants can increase at each
fixed order.

Set $\lambda=\mu_j$. For $s=\sigma,b+7/8$ respectively,
$$
 |f_j|_s\lesssim_b \lambda^{-1/8}
              \begin{cases} E & (s=\sigma),\\ Q' &(s=b+7/8).
                \end{cases}                                       \tag{5}
$$
Indeed the high tail of $q$ gives this gain and
$\|(1-\mathsf S_j)q\|_\infty\lesssim E\lambda^{-1/4}$
by Bernstein. Multiply by the smooth averaged differential
of the normal using the tame rule. Also
$|df_j|_\gamma\lesssim E$, $|df_j|_b\lesssim_b Q'$.
For $c'_j$ use the tame rule once more, and
$|dc'_j|_b\lesssim_b E Q'$ by (4) applied to $-f_j\cdot df_j$.

We need the following estimates also for $g=Dy$ on slices,
$$
 \begin{aligned}
 |g|_b&\lesssim_b|\mathcal P g|_b+(1+Q')|g|_\gamma,\\
 |dy|_b&\lesssim_b|dv|_b+(1+Q')(|dv|_\gamma+|dy|_\gamma),\\
 |dv|_b&\lesssim_b|dy|_b+(1+Q')(|dv|_\gamma+|dy|_\gamma).
 \end{aligned}                                                       \tag{6}
$$
For the first line, (5) and (4) sum the high coefficient
term with cost $C_b Q'|g|_\gamma$. In the first term of
(4), the tail in $j$ is summable with arbitrarily small
norm by (5) for $c_j'$. Choose the split depending only on
$b$ and fixed bounds. The finitely many remaining $P_jg$
cost $C_b |g|_\gamma$ at order $b$. This also bounds
$\mathcal P$ in the forward direction.

For the differentiated identity, the extra term
$\sum_j dc'_j P_j y$ costs $C_b Q'|dy|_\gamma$
in its high coefficient part, by $|dc_j'|_b$ and
$\|P_jy\|_\infty\lesssim\mu_j^{-1/4}|dy|_\gamma$ on annuli.
Here and below the part of the coefficient above $j$ times
a factor supported through $j$ uses its order $b$ norm and
the factor supremum by the same output kernel. The low part
costs $C_b E^2\mu_j^{3/4}\mu_j^{-1}|P_jdy|_b$ per index
by Bernstein at order $\gamma$. Sum and split the tail as
before for an arbitrarily small multiple of $|dy|_b$ plus
$C_b|dy|_\gamma$. For the ball use the bounded supremum
of $P_0 y$ by convolution from $L^6$, treating the coefficient
through frequency four in $L^2$ and summing the rest as above.
For $d(a_q v)$ and the inverse change use (4) on $a_q dv$
and the very same split on $(da_q)P_jv$, summing all $j$.
This proves (6) by the product rule. All the bounds follow
with suprema taken inside each frequency before summing.

## 3. Slices with an integrated coefficient

Use $B_j=\sum_i 2^{-|i-j|/16}\sqrt{\mu_i}\|P_i q\|_\infty$,
$\widehat B_j=B_j+\mu_j^{-1/8}B$, so
$\|\widehat B\|_{\ell^2}\lesssim B$ pointwise.
Equation eq:st-coeff and the coefficient increment estimate
of L39 apply without changing the exponent. With $R'=P_j$
or $\mathsf S_j$ we have
$$
 \|[D,R']y\|_{H^b}
     \lesssim_b\sqrt\lambda (B M_b+Q'Z).                           \tag{7}
$$
Indeed $A^{00}=1$, so there is always a spatial derivative
in $[A,R']\partial_i dy$. Split $A$ after removing its
constant value.

* Through $j-6$ only $dy$ at comparable frequency survives
  the commutator, also for the low pass since its symbol is
  constant at low frequencies. The kernel first moment
  $C/\lambda$ meets the coefficient derivative
  $O(\sqrt\lambda B)$ and a derivative of size $C\lambda$
  on the input. The outputs are supported through $j+C_0$.
* At coefficient indices $j-5$ through $j+4$ only $dy$
  through $j+9$ enters. Use $C_b\lambda^{-1-b}Q'$ for
  the coefficient in $L^2$ and $C\lambda^{3/2}Z$ for
  the differentiated lower sum in supremum, then weight
  the outputs by at most $C_b\lambda^b$. This handles the
  ball also.
* For $l>j+4$ inside the projection the comparable returns
  cost $C_b\lambda^b B M_b \sum_{l>j+4}\mu_l^{1/2-b}$
  by the supremum $C\mu_l^{-1/2}B$ for $P_l A$.
  Outside the projection the other factor has supremum
  $C\lambda^{3/2}Z$ and the weighted coefficient sum
  costs $C_b\lambda^{-1}Q'$.

The lower order version is eq:st-commute. For $y=q_\alpha$
the bound for $Z$ is $CB$ by eq:st-coeff. The other estimates
we need are
$$
 \begin{aligned}
 \|\mathcal B_j\|_{H^b}&\lesssim_b Q'\sqrt\lambda\,\widehat B_j,&
 \|\mathsf S_j\mathcal B_j\|_\infty&\lesssim\lambda B^2,\\
 \|dc'_j\|_{H^b}&\lesssim_b Q'\lambda^{-1/2}\widehat B_j,&
 \|\mathsf S_jdc'_j\|_\infty&\lesssim B^2 .
 \end{aligned}                                                       \tag{8}
$$
The second column is unchanged from eq:st-split. To check
the first, start with $\|D\nu_j\|_{H^b}\lesssim_b\sqrt\lambda BQ'$.
Indeed $D q_\alpha=-(\partial_\alpha A^{\mu\nu})\partial_\mu q_\nu$.
In $\mathsf S_j Dq$ the two factors through $j+5$ have
$H^b$ cost $O_b(Q')$ and supremum $O(\sqrt\lambda B)$.
Higher inputs must be comparable, giving the high return
sum in (7) with $Q'$ in place of $M_b$. Commute by (7),
use the chain rule on $\nu_j$ and (4) on smooth coefficients.
The additional pair of truncated first derivatives has the
same cost by the tame rule. At order $\gamma$ this argument
gives $\sqrt\lambda BE$.

Combine with (4)–(5) for $f_j\cdot D\nu_j$. Each other term
in $\mathcal B_j$ is $H'\mathsf S_j\partial q$ with $H'$
of $H^b$ size $C_b Q'$ satisfying eq:st-coeff. Both factors
through $j+5$ have supremum $O(\sqrt\lambda B_j)$.
Above that range only $H'$ remains high, so use its $H^b$
norm and the other supremum. This proves the first bound.

For $dc'_j=-f_j\cdot df_j$ we have
$\|f_j\|_{H^b}\lesssim_b Q'/\lambda$ by the mean formula
and (4) applied to the high tail of $q$ (its $H^\gamma$ size
is $O(E/\lambda)$). Also
$\|f_j\|_\infty\lesssim\lambda^{-1/2} B_j$.
Through $j+5$ the $df_j$ supremum costs $C\sqrt\lambda B_j$.
Apply the tame rule. At $df_j$ indices $l>j+5$ pair first with
$f_j$ through $l-5$, using annular output and its uniform
supremum. For the remaining $f_j$ indices $k\ge l-4$ the
sum costs at most
$$
 C_b\sum_{k\ge j+2}\mu_k^b\|P_kf_j\|_2\sqrt{\mu_k} B_k
 \lesssim_b Q'\lambda^{-1/2}B_j
$$
by its $H^{b+1}$ bound. This completes (8).

## 4. Summation without an order-dependent smallness threshold

On a slice the tame rule, (5) and the supremum of $f_j$ give
$$
 \|c_j'\|_{H^\sigma}\lesssim E\lambda^{-1/2-1/8}B_j,\qquad
 \|c_j'\|_{H^{b+7/8}}\lesssim_b Q'\lambda^{-1/2-1/8}B_j.
$$
Using (4) and (7) at both orders, the commutator sum in (2)
therefore costs at most
$C_b(B^2 M_b+Q'(B^2 M_\gamma+BZ))$ in $H^b$.
In the other terms pull $A$ outside the sum. For $j\ge1$
the low coefficients in (8) cost $C B^2\|P_jdy\|_2$ in $L^2$,
supported through $j+C_0$. Sum by the kernel in (4).
For the higher coefficients use
$\|P_jy\|_\infty\lesssim\mu_j^{-1/2}Z_j$ and
$\|P_jdy\|_\infty=\mu_j^{1/2} Z_j$. The sum costs
$C_b Q'\sum_j\widehat B_j Z_j\lesssim_b Q'BZ$.
On the ball use (8) and $\|P_0y\|_\infty\lesssim M_\gamma$,
adding $C_b Q' B M_\gamma$.

Restoring $A$ costs (4) with the lower bounds of the same
sums at $\gamma$ from L39 §4. Thus on every prefix $K'$
of either traversal from $u$, by (2),(3),(6) and (4)
on $(H^{00})^{-1}$,
$$
 \|Dy\|_{L^1_{K'}H^b}
 \lesssim_b F_b+(1+Q')F_\gamma+
                       \int_{K'}B(t)^2 M_b(t)\,dt .                \tag{9}
$$
Here $\|B\|_{L^2_K}\le1$, $|K|\le1$ and the lower bound
on $Dy$ in (3) are used before estimating high order.
Apply L40-01b (1) on $K'$ with (3) for its lower term,
(6) at $u$ and (9) for the forcing. The resulting right
side bounds $M_b$ on every prefix. Gronwall costs at most
$\exp(C_b\mathcal I(K))$. Return to the full path estimate
and use (6), (3) and L39 for $dv$. Since $F_\gamma\lesssim_b F_b$
this proves (1), including suprema inside the block sum.
All computations can first be made on smooth solutions as
in the inversion in L39. The high constants depend only on
the fixed bounds and the order.

## 5. Finite differences on the same plane

For two compatible smooth data sets, take the segment between
their traces. Uniform high bounds for this fixed pair on the
entire segment follow by L27 with the lower threshold.
On an increment $v$ of parameter length $\eta$ the slope
difference is $O_{\rm pair}(\eta)$ in $C H^{m+1}$ with first
time derivative in $C H^m$ for any fixed integer $m>b+2$.
Indeed apply the symmetric system of L29 §1 through $m+1$
spatial derivatives as in L39 §5, retaining smooth bounded
coefficient derivatives and using the solved equation for
time. The Taylor remainder in the divergence flux then
costs $O_{\rm pair}(\eta^2)$ in $L^1 H^b$ after the derivative
by the integer product rule. Apply (1) at the initial graph
of each increment and sum. The terms with pair constants
vanish with the mesh. The high norm of the interpolated
slope trace is bounded by the sum of the two high norms.
Consequently
$$
 \|q^1-q^0\|_{X_b(I)}
 \lesssim_b\|q^1(0)-q^0(0)\|_{H^b}
  +\sum_{i=0}^1\|q^i(0)\|_{H^{b+1}}\,
                       \|q^1(0)-q^0(0)\|_{H^\gamma}.               \tag{10}
$$
Both directions use $u=0$. Approximate the two traces
compatibly with a common fixed lower reserve. L31 gives
convergence on every block and in the trace norms, so pass
on finite output sets first. The result includes the L31
solutions. The remaining step for (L40.1) is the physical
localization with high norms on the two factors separately.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Question](L40.md) | (L40.1) | 106394EE7625 |
| [Free problem](L40-01b-free.md) | (1)–(3) | 8D563F004A15 |
| [Normal proof](../tex/stability.tex) | eq:st-commute, eq:st-coeff, eq:st-source, eq:st-split, eq:st-absorb, §§4–5 | 8EB95FB7CF9D |
| [Construction](../tex/construction.tex) | Lemma 4 | CF0679C22C1B |
| [Smooth comparison](../tex/comparison.tex) | §§1–2 | 55FF8359763C |
| [Completion](../tex/completion.tex) | Lemma 1 | 7E3A111AEA50 |
