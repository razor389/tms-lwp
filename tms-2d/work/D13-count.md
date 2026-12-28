# D13c · The count and the moving time face

22 December 2026 · [Statement](D13-dispersion.md) · [Short intervals](D13-recovery.md) · [Energy](D12-propagation.md)

## 1. The last interval

Keep D13a (3). For a closed interval $K\subset J$ put
$h=|K|>0$ and $m_K=\mathcal I(K)$. Fix $\lambda=2^j\ge2$.
Cut $K$ at successive masses $\delta\lambda^{-1/3}$ of
$(1+B^2)dt$, retaining a last positive remainder if needed.
This gives closed intervals with disjoint interiors. Each
is allowed in D13a (6). Their number satisfies
$$
 N_K\le1+\delta^{-1}\lambda^{1/3}(h+m_K).
$$
In particular $N_J\lesssim_\delta\lambda^{1/3}$. The
sequence in (4) of D13a is computed once on $J$ for
every interval in the partition.

For $U_j=(P_j V,\lambda q_j)$ use the fourth powers in
D13a (7), first with the upper bound one for the minimum
and then with the factor $(\lambda |I|)^{1/4}$. We obtain
$$
 \lambda^{\sigma-5/6}\|U_j\|_{L^4_KL^\infty_x}
 \lesssim_\delta
 \min\big(h^{1/4}\lambda^{1/6},
         (\lambda^{-1/3}+h+m_K)^{1/4}\big)\Omega_j . \tag{1}
$$
Indeed $3/4+1/12=5/6$. The term $\lambda^{-1/3}$ in the
fourth power allows one interval even for very small $h$.
For $K=J$ the second bound gives D02 (14) with $\Omega_j$.
The slope weight is $\lambda^{\sigma+1/6}$ because $U_j$
contains $\lambda q_j$.

For $\lambda\le h^{-1}$ the first bound in (1) is at most
$h^{1/12}\Omega_j$ up to a fixed constant. For
$\lambda>h^{-1}$ the second costs at most
$C_\delta(h^{1/3}+m_K)^{1/4}\Omega_j$. For the ball,
Bernstein and the first line of D13a (1) under the
temporary assumptions give
$$
 \|P_0(q,V)\|_{L^4_KL^\infty_x}
       \lesssim h^{1/4} E_{\sigma,0}.
$$
Sum the squares using D13a (5). For the sum of norms
on the second line of D13a (1), denoted by $\mathcal Y_\sigma(K)$
in this part, it follows that
$$
 \mathcal Y_\sigma(K)\lesssim E_{\sigma,0}(h^{1/3}+m_K)^{1/4}. \tag{2}
$$

## 2. The lowest order controls the time integral

Let $a=E_{1/3,0}\le1$. At $\sigma=1/3$ the slope weight in
(1) is exactly $\lambda^{1/2}$. By the triangle inequality
in $L^2(K)$,
$$
 \|B\|_{L^4(K)}^2
 =\left\|\sum_{j\ge0}\mu_j\|q_j(t)\|_\infty^2\right\|_{L^2(K)}
 \le\|q\|_{Y_{1/2}(K)}^2 .
$$
First use (2) with $m_K\le m_*\le1$. This gives
$\|B\|_{L^4(K)}\lesssim a$ and
$m_K\le h^{1/2}\|B\|_{L^4(K)}^2\lesssim h^{1/2}a^2$.
Thus $h^{1/3}+m_K\lesssim h^{1/3}$ uniformly.
Use (2) again at every $\sigma$ to get the second
line of D13a (1). Its lowest order yields D13a (2).
This proof places the time norm of each individual block
inside the square sum.

## 3. Strict improvement

Fix the tests and the small constants in D13b and D10
before choosing the data threshold. Decrease $e_*,m_*$
to meet D12 and all the short interval hypotheses on the
slope. The budget $\delta$ is fixed independently of $J$
and the data. By D12c (4), finite overlap and Plancherel,
$E\le C_1 a$ under the two temporary bounds. By §2,
$\mathcal I(J)\le C_2 |J|^{2/3}a^2$. Choose $c>0$ so
$$
 c\le1,\qquad C_1 c<e_*/2,\qquad C_2 c^2<m_*/2
$$
with $C_1\ge1$. These choices involve no higher initial norm.

Move the opposite face from $t_0$ in the chosen direction.
For each resulting positive interval use the entire
argument with that interval as $J$, recomputing (4) of D13a
there. Both quantities in (3) of D13a are continuous in
the moving face. Indeed $q$ is continuous in $H^{4/3}$,
and the tail of $B^2$ above $l$ is bounded by
$C2^{-l}\sup_J\|q\|_{H^2}^2$ by spatial Bernstein.
This last norm is used only for qualitative continuity.
At length zero the quantities are $a$ and zero. A first
contact with either threshold contradicts the strict
improvement. The same proof works from the later face.
This establishes D13a (1)–(2) on the given interval and
reproduces D02 (1) with no temporary bounds left.

## 4. Absolute sums above the lowest order

For $\sigma<\alpha<\sigma+1/6$ we can improve the time
factor for the unweighted sum of block norms. In fact
$$
 \sum_{j\ge0}
 \big(\mu_j^\alpha\|q_j\|_{L^4_K L^\infty_x}
 +\mu_j^{\alpha-1}\|P_jV\|_{L^4_K L^\infty_x}\big)
 \lesssim_{\alpha,\sigma} h^{1/4+\sigma-\alpha} E_{\sigma,0}.
 \tag{3}
$$
For $2\le\lambda\le h^{-1}$ use the first term in (1).
The coefficient on $\Omega_j$ is
$h^{1/4}\lambda^{\alpha-\sigma}$. For $\lambda>h^{-1}$
use the second term and §2. The coefficient is at most
$C h^{1/12}\lambda^{\alpha-\sigma-1/6}$.
Their $\ell^2$ norms are bounded by geometric sums at
$\lambda=h^{-1}$, of size $O_{\alpha,\sigma}(h^{1/4+\sigma-\alpha})$.
Apply Cauchy–Schwarz and D13a (5), then add the ball.

At $\sigma=3/8$ and $\alpha=1/2+\beta$ for
$0\le\beta<1/24$, (3) gives the time factor $h^{1/8-\beta}$
in the slope sum of D02 §8. At $\sigma=1/3$, $\alpha=1/2$
the high frequency coefficient would have no decay in
$\lambda$. Section 2 needs only the square sum.

At $\sigma=7/8$ take $\alpha=1$ and use Hölder in time.
This strengthens D02 (15) to
$$
 \|\partial q\|_{L^1_KL^\infty_x}
      \lesssim h^{7/8}\|q(t_0)\|_{H^{15/8}} . \tag{4}
$$
This higher norm is allowed to grow along smooth approximations.
A local construction and a continuation argument are still
needed to turn (4) into a common smooth lifespan.
