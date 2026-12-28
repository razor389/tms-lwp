# D15a · The order zero estimate and a differentiated profile

22 December 2026 · [Question](D15.md) · [Original estimate](D03-scalar.md) · [One-forms](D10-oneforms.md)

## 1. Statement on a given graph

Use the normalized harmonic coordinates of the conventions
at the end, with $|p|\le A_1$ and $Q_p\ge q_1>0$. On a
closed interval $I$ take a smooth exact minimal graph with
$q=dF\in C_IH^\infty$. Write $H=H_q=\mathbf g^{-1}$ and
$dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g$.
Let $\lambda=2^j\ge2$, $r=\lambda^{-1}$, and assume
$$
\begin{aligned}
 E&=\sup_I\|q(t)\|_{H^{4/3}}\le e_*,\qquad
 B(t)^2=\sum_{l\ge0}\mu_l\|P_lq(t)\|_\infty^2,\\
 0&<|I|\le\delta r^{1/3},\qquad
 \mathcal I(I)=\int_I B^2\,dt\le\delta r^{1/3}.
\end{aligned} \tag{1}
$$
Let $Q_\lambda=Q_{\rm out}(D_x/\lambda)$ be any fixed
smooth spatial annular output, in particular $P_j$.
Use $dt,dx$ for norms unless indicated, time outermost.

**Proposition.** For a smooth scalar $z$ up to both faces
put $Z_I=\sup_I\|z(t)\|_2<\infty$ and $f=\square_{\mathbf g}z$.
If $f=0$, then for every measurable $D\subset I$,
$$
 \|Q_\lambda z\|_{L^4_D L^\infty_x}
 \lesssim_Q \lambda^{3/4}\min(1,(\lambda|D|)^{1/4})Z_I .
 \tag{2}
$$
There is no frequency restriction or global derivative
bound on the input. For sufficiently small $e_*,\delta$
the thresholds and constants depend only on the plane
bounds, fixed cutoffs and output symbol.

We prove a stronger statement. Allow a smooth source in
the form
$$
 \varrho f=f_\circ+\partial_\alpha J^\alpha,\qquad
 \mathcal F_r(I)=
 r^{2-2/\kappa}\|f_\circ\|_{L^1_I L^\kappa_x}
 +r^{1-2/\kappa}\sum_{\alpha=0}^2\|J^\alpha\|_{L^1_I L^\kappa_x},
 \qquad 1\le\kappa\le2 . \tag{3}
$$
Assume the displayed size is finite and the decomposition
is smooth up to the faces. This is a coordinate divergence
with the density already included. With $\kappa=2$,
$J^\alpha=0$, the cost is comparable to $r\|f\|_{L^1_I L^2_x}$.

For $C_k=[s+kr,s+(k+1)r]$ use the following norm on closed
$L\subset I$, with zero for empty cells. Uniformly in the
origin $s$, including the faces, we have
$$
 \mathcal N_L(U)=r\left\|\sup_{t\in L\cap C_k}\|U(t)\|_\infty
                     \right\|_{\ell^4_k},
 \qquad \mathcal N_I(Q_\lambda z)\lesssim_Q Z_I+\mathcal F_r(I).
 \tag{4}
$$
Indeed (4) implies (2) since every cell has observation
length at most $\min(r,|D|)$. The two proofs of (4) use
the same one-form estimate below. D15b checks the disk
argument of D03a and D15c uses one fixed profile per side.
D15d gives the sharp joint dependence on the source and
the observation measure.

## 2. The two ends of the projected chord

The $L^2$ kernel bound for $Q_\lambda$ costs $C_Q\lambda$.
It proves (2) directly if $|D|\le r$, and (4) if
$r>c_*|I|$ since only $O(1+c_*^{-1})$ cells occur.
Henceforth $r\le c_*|I|$. The earlier closed half $I^+$
has sign $\iota=1$ and the later one $I^-$ has $\iota=-1$.

Let $P=(t,x)$, $R=(t',x')$, $h=R-P=(\tau,y)$. Use the
frame $e_b$, dual coframe $e^a$ and partial frame of D08a.
At $P$ put
$$
 v=S_j q(P),\qquad M=e^{(j)}(P),\qquad
 \pi=m^{-1}(E_v M)^T\bar m,\qquad
 r\vartheta=\pi(X(R)-X(P)).
$$
Here $\pi E_v=M^{-1}$ and $\pi\nu_v=0$. In particular,
$$
 r M\vartheta=h+U_v\epsilon_F,\qquad
 \epsilon_F=F(R)-F(P)-v(h).
 \tag{5}
$$
Take a fixed smooth profile $K$ with support in
$|\vartheta|\le H_0$, $\iota\vartheta^0\ge c_0>0$.
Use $C_0$ large enough for the box, $C_0c_*\le1/4$,
then small $e_*$. Indeed $|M-I_3|\lesssim E$ and
$|\epsilon_F|\lesssim E|h|$ from the slope bound.
Thus by (5) on the support, $|h|\le C_0r$ and
$\iota\tau\ge c_0 r/2$. For $t\in I^\iota$ this places
$t'$ strictly inside $I$, even from a face or the midpoint.

At fixed $R$ let $D_b{}^a=e_b^P(r\vartheta^a)+\delta_b^a$.
At fixed $P$ put $n_\pi=\pi\nu_{q(R)}$, a vector of three
components. It is unrelated to the lapse $n$. Define
$D(t)=r^{-1}\int_{I\cap[t-C_0r,t+C_0r]} B(l)\,dl$ here.
On $|h|\le C_0r$, D08b (1), (4)–(5), (9) give
$$
 r^{-1}|D_b{}^a|\lesssim D(t)B(t),\qquad
 r^{-1}|n_\pi|^2\lesssim D(t)(D(t)+B(t')). \tag{6}
$$
For the latter, $E_v=E_{q(R)}-Z\otimes(q(R)-v)$ and
$\bar m(Z,\nu_{q(R)})=a_{q(R)}$ imply
$n_\pi=-a_{q(R)}m^{-1}M^T(q(R)-v)$, using column
covectors. Its squared size is a positive component norm.

The upward normal is spacelike, so
$E_{q(R)} H(R) E_{q(R)}^T=\bar m^{-1}-\nu_{q(R)}\nu_{q(R)}^T$.
Also $\pi\bar m^{-1}\pi^T=m^{-1}$ and
$\square_{\mathbf g,R}X=0$ by harmonicity and minimality.
Since $\pi$ is fixed in this calculation,
$$
 r^2\square_{\mathbf g,R}K(\vartheta)
       =(m^{ab}-n_\pi^a n_\pi^b)K_{ab}(\vartheta).
 \tag{7}
$$
Subscripts on a profile denote ordinary partial derivatives.
In particular a null $n_\pi$ can contribute a nonzero dyad.

## 3. The fixed one-form

On $I^\iota$ define
$$
 g_a^K(P)=\int r^{-3} K_a(\vartheta)z(R)\,dV_{\mathbf g}(R),
 \qquad G^K=g_a^K e^a,\qquad
 \mathcal L G=(\mathbf D^\alpha G_\alpha,dG).
$$
The full coframe is at $P$. With constants allowed to
depend on the box, we have
$$
\begin{aligned}
 \sup_{I^\iota}\|G^K(t)\|_2
 &\lesssim\|K\|_{C^1} Z_I,\\
 \|\mathcal LG^K\|_{L^1_{I^\iota} L^2_x}
 &\lesssim\|K\|_{C^2}\mathcal I(I) Z_I+
                      \|K\|_{C^1}\mathcal F_r(I).
\end{aligned} \tag{8}
$$
In particular (8) gives D03a (3) for $f=0$.

The first line follows by spatial translation at fixed
$h$ and integration of $r^{-3}\mathbf1_{|h|\le C_0r}$.
Write $\mathbf D_{e_b}e_a=e_d A_b{}^d{}_a$. Differentiate
at fixed $R$, keeping $K$ independent of $P$,
$$
 (\mathbf D_{e_b}G^K)(e_a)=
 r^{-4}\int(-K_{ab}+D_b{}^dK_{ad})z\,dV_{\mathbf g}
                       - A_b{}^d{}_a g_d^K . \tag{9}
$$
Taking the difference in $b,a$ kills the first Hessian.
Taking the $m^{ba}$ trace, (7) and self-adjointness give
$$
\begin{aligned}
 \mathbf D^\alpha G^K_\alpha
 &=-r^{-2}\int K(\vartheta) f\,dV_{\mathbf g}\\
 &\quad +r^{-4}\int(m^{ba}D_b{}^d-n_\pi^a n_\pi^d)
                              K_{ad} z\,dV_{\mathbf g}
            -m^{ba}A_b{}^d{}_a g_d^K .
\end{aligned} \tag{10}
$$
The support in §2 removes boundary terms. In the flat
case the form is $-r$ times the differential of the
$K$ average of $z$. This gives exactly the first line
of (10) and zero curl.

The full connection costs $CB(t)^2$ by D08a (1).
Use (6) at fixed displacements. The $r^{-3}$ box average
of $D(t)B(t')$ costs $C D(t)^2$. Thus all terms except
the source cost at most
$C\|K\|_{C^2}(B(t)^2+D(t)^2)Z_I$ in spatial $L^2$.
Time integration uses $\|D\|_{L^2(I)}\lesssim\|B\|_{L^2(I)}$.

For the source integrate the coordinate divergence in (3)
by parts in $dR=dt'\,dx'$. By (5),
$|d_R\vartheta|\lesssim r^{-1}$. The kernels for $f_\circ$
and $J^\alpha$ now cost $C\|K\|_\infty r^{-2}$ and
$C\|K\|_{C^1} r^{-3}$ on the box, respectively. For
$1/b_*=3/2-1/\kappa$ the spatial indicator has $L^{b_*}$
norm $O(r^{3-2/\kappa})$. Young's inequality followed by
integration in $t$ over length $O(r)$ for each $t'$ gives
exactly (3). This proves (8), retaining the stronger factor
$\|K\|_\infty$ on the scalar source.

As a local algebra check take $p=0$, $u=x^1-t$,
$F=h_0(u)$ and $\xi=du$. The affine field is
$L'=H\xi=m^{-1}\xi=\partial_t+\partial_1$. For
$q(R)=\rho\,\xi$ we have $b^{-1}=-T(u)=n=(1+\rho^2)^{-1/2}$
and $L=bL'$ at $R$. With $v=\sigma\,\xi$, D08b §7 gives
$M=I_3-\tfrac12\sigma^2 L'\otimes\xi$. Thus
$$
 r\,d_R\vartheta=I_3+(\sigma\rho-\sigma^2/2)L'\otimes\xi,\qquad
 H(R)=m^{-1}-\rho^2 L'\otimes L' .
$$
Contracting the two chord derivatives against $H(R)$ gives
$m^{-1}-(\rho-\sigma)^2 L'\otimes L'$, as in (7). This
checks the sign even though the normal projection is null.
Such a plane wave need not have finite global slope norm.

## 4. Output estimates used in both proofs

D10a (3) applies to each fixed $G^K$ on $I^\iota$ by
local smoothness and (8). In particular for a fixed
smooth annular symbol $R_{\rm out}$ and
$R_\lambda=R_{\rm out}(D_x/\lambda)$,
$$
 \mathcal N_{I^\iota}(R_\lambda G^K)
       \lesssim_R \|K\|_{C^2}(Z_I+\mathcal F_r(I)).
 \tag{11}
$$
It acts on coordinate components. The two closed halves
may be combined by adding fourth powers of the separate
cell suprema, including at the midpoint.

For a scalar coefficient $A$ and a component $U$, the
$L^2$ kernel moment with weight $|x|^{1/3}$ gives
$$
 \|[R_\lambda,A]U(t)\|_\infty
  \lesssim_R \lambda r^{1/3}[A(t)]_{C^{1/3}_x}\|U(t)\|_2 .
 \tag{12}
$$
There are at most $2+|I|/r$ closed grid cells meeting $I$.
Consequently
$$
 r^{1/3}(2+|I|/r)^{1/4}\lesssim r^{1/6}. \tag{13}
$$
When $U$ is $z$ or $G^K$, (12) includes every input
frequency, including high inputs returning to the output.
The same argument with the unweighted kernel bounds
$r\|R_\lambda U(t)\|_\infty$ by $C_R\|U(t)\|_2$.

Finally a local source cost $\mathcal F_r(I_t)$ with
$I_t=I\cap[t-C_0 r,t+C_0r]$ satisfies
$$
 \left(\sum_k\sup_{t\in C_k\cap I}\mathcal F_r(I_t)^4\right)^{1/4}
 \lesssim_{C_0}\mathcal F_r(I). \tag{14}
$$
Enlarge each cell by $C_0r$ at either end and use bounded
overlap even in $\ell^1$. Replacing the local cost by the
global one before summing would waste a factor of order
$(1+|I|/r)^{1/4}$.
