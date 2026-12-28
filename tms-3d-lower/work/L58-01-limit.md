# L58-01 · Strong dependence on a common physical slab

27 December 2026 · [L58](L58.md) · Independent derivation for §19

**Claim.** Fix $8/3<s<\infty$, $a=s-1$, $r=\min(a,7/4)$,
$\Delta=r-5/3$, $\rho=2r-3$ and the bounds $M,q_0$ in (1.4).
Suppose real data satisfying (1.4) converge in $H^s\times H^a$
to data satisfying the same bounds. For any one dyadic $0<R\le R_*$
of §18, including $R=R_*$, let $J=[-R/2,R/2]$. Use the solutions
of Proposition 47, $X=(\tau,z)$, $P=d_X\phi$, and brackets for
the $n$th term minus the limit. Then for $b=r,a$,
$$
 \|[P]\|_{X_b(J)}+\|\partial_X[P]\|_{X_{b-1}(J)}
 +\mathcal I([P],J)^{1/2}+\|[\phi]\|_{X_s(J)}\longrightarrow0 .
 \tag{1}
$$
All the $C$ and $C^1$ path convergences in Theorem 1 follow.
We use positive component norms and Lebesgue measures in each chart.
The parameters and profiles are fixed before the sequence. The rate
of convergence can depend on the sequence.

## Why retain the observation

Mixed Hölder and spatial Bernstein alone give
$$
 \mu_j^{1/2}\|P_j W\|_{L^2_JL^\infty_z}
 \lesssim |J|^{1/2}\mu_j^{2-a}
                \mu_j^a\sup_J\|P_jW\|_2 .
$$
For a check on the power, at frequency $\lambda=\mu_j$, a cap
of aperture $\theta\le1$ has volume $O(\lambda^3\theta^2)$
in $d\xi=\varrho^2d\varrho\,d\omega$. Unitary Fourier inversion
and Cauchy–Schwarz cost $C\lambda^{3/2}\theta$ times the cap
$L^2$ norm on one slice, also for a flat multiplier
$e^{\pm\mathrm i\tau\varrho}$. Summing $O(\theta^{-2})$ caps in
absolute value costs another $O(\theta^{-1})$ against the square
sum, which is controlled by bounded Fourier overlap. This leaves
the displayed power. For $a<2$ a compatible test is the stationary
height $\lambda^{-3/2}\psi(\lambda z)$ with real Schwartz $\psi$
supported in Fourier space near $|\xi|=1$ where
$\chi(\xi)-\chi(2\xi)$ is nonzero. For its slope $W$,
$\|W\|_{X_a}+\|\partial_X W\|_{X_{a-1}}\lesssim\lambda^{a-2}$
while $\mathcal I(W,J)^{1/2}\gtrsim_\psi |J|^{1/2}$ for nonzero
$\psi$. This tests the norm implication only. The proof for
solutions uses the observation in Proposition 41 directly. It
requires no wave representation or further characteristic flux.

## Fixing the planes and the traces

Take $z_i=Ri$, $p_i=G(z_i)$, $p_i^{(n)}=G^{(n)}(z_i)$ and
$\delta p_i=p_i^{(n)}-p_i$. The continuous traces exist since
$r>3/2$. Use $A_1=C(M+1)$, $q_1=q_0$ as in §18.
In $(\sigma,y)=(\tau/R,(z-z_i)/R)$ let $E_i^{(n)}$ be (18.2)
using its own plane. With $\chi_*$ from (17.8) put
$$
 \bar E_i^{(n)}
 = E_i^{(n)}+
 \big(\chi_*\,\delta p_{i,0},\ \partial_y(\chi_*\,\delta p_i'\cdot y)\big)
 =(\bar f_{i,1}^{(n)},\partial_y\bar f_{i,0}^{(n)}).
 \tag{2}
$$
Indeed the new perturbation height at zero is
$$
 \bar f_{i,0}^{(n)}
 =\chi_*(y)\left(
 R^{-1}(\phi_0^{(n)}(z_i+Ry)-\phi_0^{(n)}(z_i))-p_i'\cdot y
 \right).
$$
Changing the subtracted plane gives the plus sign in both rows.
The gradient includes $(\delta p_i'\cdot y)\partial_y\chi_*$.
On $B_2$, $p_i+\bar E_i^{(n)}=G^{(n)}(z_i+Ry)$.
The limit uses $\bar E_i=E_i$. By (18.3) on differences and the
fixed smooth profiles, for $b=r,a$,
$$
 \|(\delta p_i)_i\|_{\ell^2}
 +\|(\bar E_i^{(n)}-E_i)_i\|_{\ell^2_i H^b}
 \lesssim_b R^{b-3/2}
 \left(\|[G]\|_{\dot H^b}+R^{-b}\|[G]\|_2\right)=o(1).
 \tag{3}
$$
Consequently the tails of $(p_i,\bar E_i^{(n)})$ outside
$|i|\le m$ vanish in $\ell^2_i(\mathbb R^4\times H^a)$
as $m\to\infty$, uniformly in $n$ and including the limit.
Compare all sufficiently late terms with the limit, then enlarge
$m$ for the finitely many earlier ones.

At $p=p_i$ apply the **same** (18.6) to both perturbations.
In particular
$$
 \bar v_i^{(n)}=(C_p^{-T}\bar E_i^{(n)})\circ D_p^{-1},\qquad
 \bar F_{i,1}^{(n)}
 =n_p^{-1}(\bar f_{i,1}^{(n)}-\beta_p\cdot
                 \partial_y\bar f_{i,0}^{(n)})\circ D_p^{-1}.
$$
The height $\bar F_{i,0}^{(n)}=\bar f_{i,0}^{(n)}\circ D_p^{-1}$
converges for each $i$ in $H^{a+1}$. Indeed in $y$ the difference
is supported in $B_3$, so integration along one coordinate bounds
its $L^2$ norm by its gradient norm, and (3) controls the gradient
in $H^a$. The spatial linear maps and both slope matrices are
uniformly bounded at each fixed order by (2.2) and (18.6).

Let $c_{15}$ be the allowed coefficient of $\sqrt\Delta$ in
Proposition 41. Use $c\le c_{15}$ in the initial choice (18.7).
With $v_i$ the normalized limit traces,
$$
 \sup_i\|\bar v_i^{(n)}\|_{H^r}
 \le \sup_i\|v_i\|_{H^r}
       +C\|(\bar E_i^{(n)}-E_i)_i\|_{\ell_i^2H^r}
 \le c\Delta^{3/4}+o(1)<c_{15}\sqrt\Delta
$$
eventually, since $0<\Delta\le1/12$. This works simultaneously
on all cells without changing $R$. It also bounds
$\Delta^{-3}\|\bar v_i^{(n)}\|_{H^r}^4$ uniformly by taking the
error at most $c\Delta^{3/4}$ for all sufficiently large $n$.

## Identification and the two time directions

Write $F_i^{(n)}$ for the normalized solution with these corrected
data, $q^{(i,n)}=dF_i^{(n)}$ and
$U_i^{(n)}=C_p^Tq^{(i,n)}\circ C_p$. The associated physical height is
$$
 \phi_0^{(n)}(z_i)+R\left(p_i\cdot(\sigma,y)
                    +F_i^{(n)}(C_{p_i}(\sigma,y))\right).
$$
Its affine constant in $X$ is $\phi_0^{(n)}(z_i)-p_i'\cdot z_i$.
The slope is $p_i+U_i^{(n)}$. The initial height and velocity agree
with the $n$th data on $B(z_i,2R)$ by (2) and the shift in (18.6).
As in (18.8) it solves the physical divergence equation with
$Q\ge3Q_{p_i}/4$ and $|t|=n_{p_i}|\sigma|\le1/2$ on $J$.
Use Proposition 44 against the already constructed solution
for the $n$th data. Both have locally bounded $H^r$ slopes and a
positive margin up to the faces by (15.5)–(15.6) and Proposition 47.
Lemma 3 supplies the traces. Take (17.1) with center $z_i$,
$R_0=15R/8$, $d=R/2$, $\tau_0=0$, $\epsilon=\pm1$.
The smallest radius is $11R/8>5R/4$, so the slopes and heights
agree on a neighborhood of each partition support in the slab.
The initial heights fix the constant. The same holds at the limit.

## From individual cells to physical sums

On $I_0=J/R$, put
$$
 B_i^{(n)}=
 \|[U_i]\|_{X_a(I_0)}+
 \|\partial_{\sigma,y}[U_i]\|_{X_{a-1}(I_0)}
 +\mathcal I([U_i],I_0)^{1/2}.
$$
For every fixed $i$, $B_i^{(n)}\to0$ by Proposition 41 at $p_i$
and the linear transfer in (18.11). Explicitly, the time row is
$$
 \partial_\sigma[U_i]=
 C_p^T\big((n_p\partial_t+(D_p\beta_p)\cdot\partial_x)
                   [q^{(i)}]\big)\circ C_p .
$$
The spatial rows use $D_p$. Input and output indices differ by
a bounded amount under $\xi_y=D_p^T\xi_x$, including the ball.
Spatial translation preserves the slice norms. For the observation
use $n_p^{-1}\mathcal I([q^{(i)}],n_p I_0)$ up to a uniform factor,
where $0<c_*\le n_p\le1$. Convergence follows from (15.4),
which includes intervals across zero.

For the tail use the triangle inequality on the two solutions.
By (15.5), (18.11) and the uniform smallness just proved,
$$
 B_i^{(n)}\lesssim_a
 \|\bar E_i^{(n)}\|_{H^a}+\|E_i\|_{H^a}.
$$
Here $|n_p I_0|=n_p\le1$ and $1+6\Delta>\rho$, so the sixth power
term in (15.5) is bounded by a constant times the quadratic one.
By the tails after (3) and convergence on each finite set,
$\|(B_i^{(n)})_i\|_{\ell^2}=o(1)$.

The two **full** sums (18.12) give
$$
 [P]=\mathcal T_R[U],\qquad
 \partial_X[P]=R^{-1}\mathcal T_R(\partial_{\sigma,y}[U]).
$$
The plane terms cancel in the difference. The partition derivatives
cancel before restricting either sum because they multiply a common
slope on the supports. Apply Lemma 49 separately to these expressions.
For $(\infty,2)$ the two factors are $R^{3/2-a}$ and
$R^{-1}R^{3/2-(a-1)}$. For $(2,\infty)$ at order $1/2$ the factor
is $R^{1/2-1/2}=1$. For each order $\alpha=a,a-1,1/2$ take even
$d>\alpha$. The kernel $\omega_{\alpha,d}(j-k-l)$ of (18.10)
is summable in the index difference, including $j=0$, with
$R=2^{-k}$. Take $\ell^2_j$ after the mixed norm. Only sums of
nonnegative squares over $l,i$ are interchanged. Thus
$$
 \|[P]\|_{X_a(J)}+\|\partial_X[P]\|_{X_{a-1}(J)}
 +\mathcal I([P],J)^{1/2}
 \lesssim_a (R^{3/2-a}+1)\|(B_i^{(n)})_i\|_{\ell^2}=o(1).
$$
This is the difference version of the summation in (18.13)–(18.14).
The lower orders follow from $\mu_j\ge1$.

Finally, integrate the physical velocity from zero, in either direction,
and invert the spatial gradient only on the annuli. This gives
$$
 \sup_J\|P_0[\phi]\|_2
 \le\|P_0[\phi_0]\|_2+(R/2)\sup_J\|P_0[P_{\rm t}]\|_2,\qquad
 \mu_j\|P_j[\phi]\|_2\le2\|P_j[P']\|_2\quad(j\ge1).
$$
The data topology and the slope limit prove (1). By bounded Fourier
overlap, $\sup_J\|W\|_{H^b}\lesssim_b\|W\|_{X_b(J)}$. Apply this to
the continuous paths of Proposition 47 including the time rows
$[P_{\rm t}]$ and $\partial_\tau[P]$. This yields convergence in
$C(J,H^s)\cap C^1(J,H^a)$ for heights and
$C(J,H^a)\cap C^1(J,H^{a-1})$ for slopes, with the one-sided
derivatives at both faces.

## Checks on the hypotheses

* Proposition 41 alone does not give convergence of
  $q_{p_i^{(n)}}(v_i^{(n)})$ to $q_{p_i}(v_i)$ when the planes move.
  The correction (2) and cone identification remove that inference.
* With zero height, translate a nonzero small smooth compactly supported
  velocity by $mRe_1$ for integers $m\to\infty$. Its lattice rows are
  translated in the index and their squared tail cannot tend to zero
  uniformly on this bounded timelike family. Convergence in (3) matters.
* For a real unit $L^2$ Schwartz function $\psi$ supported in Fourier
  space in the unit ball take $\phi_0=h^{-3/2}\psi(z/h)$, $\phi_1=0$,
  $h\ge1$. Then $Q(G)\ge1$, $\|G\|_{H^a}=O(h^{-1})$ but
  $\|P_0\phi_0\|_2=1$. The low height term is necessary even at time zero.

No further implication is missing for (1) under the stated article
inputs. Persistence above $a$ at the original lower threshold and
the maximal flow are separate steps. This derivation has had a
self-check only. Independent review of the integrated proof remains.

## Frozen inputs

Raw SHA-256 prefixes for edition 16 final, 27 December 2026.

| File | Locator | Prefix |
|---|---|---|
| [Theorem](../review/2026-12-27-publication-16-final/sections/theorem.tex) | Theorem 1, (1.1)–(1.5), lines 10–83 | 7BA10FD03844 |
| [Geometry](../review/2026-12-27-publication-16-final/sections/geometry.tex) | (2.1)–(2.3), lines 21–65 | 13622645D624 |
| [Traces](../review/2026-12-27-publication-16-final/sections/traces.tex) | Lemma 3, lines 7–19 | 651A0D6CA847 |
| [Strong limits](../review/2026-12-27-publication-16-final/sections/completion.tex) | Proposition 41, (15.4)–(15.6), lines 180–219 | 61C5D5860187 |
| [Physical cones](../review/2026-12-27-publication-16-final/sections/cones.tex) | Proposition 44, (17.1), (17.8), lines 11–24 and 189–205 | 000FA001E00B |
| [Assembly](../review/2026-12-27-publication-16-final/sections/assembly.tex) | Proposition 47, Lemmas 48–49, (18.1)–(18.14) and lines 323–342 | 93D1647589AA |
