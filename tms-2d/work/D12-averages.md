# D12b · The thin averages and their sources

22 December 2026 · [Chord](D12-chord.md) · [Translations](D11-translations.md) · [Differentiation](D08-current.md)

## 1. The two estimates

Assume D12a (1), (9) with $m_*\le1$, and fix $j\ge1$ with
$r=2^{-j}$, $d=\eta r$, $8d\le|J|$. We recall the sequences
of D11a–c,
$$
\begin{aligned}
 b_l&=\mu_l\sup_J\|q_l\|_2+
              \sum_{\alpha=0}^2\sup_J\|\partial_\alpha q_l\|_2,
 &h_l&=\mu_l^\sigma b_l,\qquad H_\sigma=\|h\|_{\ell^2},\\
 \mathfrak d_j(\theta)&=\sum_{l\ge0}\min(1,\theta r\mu_l)b_l,
 &\Omega_j(\theta)&=r^{-\sigma}\mathfrak d_j(\theta).
\end{aligned} \tag{1}
$$
Use $\mathfrak d_j,\Omega_j$ for the values at $\theta=1$.
Here $b_l$ is a numerical sequence. For $0<\theta\le1$,
$\|\Omega(\theta)\|_{\ell^2}\lesssim\theta^\sigma H_\sigma$.
D11c (1) bounds the $L^2_x$ difference of $w$ at any
constant displacement of size at most $C_0\theta r$ by
$C\mathfrak d_j(\theta)$, for all admissible times.
It bounds the $L^1_tL^2_x$ difference of the column source
$\mathcal S=\mathcal P_e w$ on the time overlap by
$C\mathfrak d_j(\theta)\mathcal I(J)$. All constants may
depend on the fixed support size $C_0\ge8$.

Take nonnegative smooth unit masses $k$ and $\psi_0$ with
compact support in $(1,2)$ and $|z|<1/4$, respectively,
and $\psi_0$ even. Put $\psi=-\Delta_x\psi_0$.
For $f=\psi,\psi_0$ set
$$
\begin{aligned}
 K_f(P,R)&=r^{-3}\eta^{-1} k(\iota\vartheta^0/\eta)
                                  f(\vartheta_{\rm sp}),\\
 B_f V(P)&=\int_{J\times\mathbb R^2}K_f(P,R)V(R)\,dV_{\mathbf g}(R),
 &m_f&=B_f1,\\
 \alpha&=m_\psi/m_{\psi_0},\qquad
 \mathcal T=B_\psi-\alpha B_{\psi_0}.
\end{aligned} \tag{2}
$$
The sign is chosen as in D12a §4. These $B_f$ are integral
operators. The norm $B(t)$ has no subscript. For each fixed
column $b$ of the second form use
$$
 U_j(t,x)=\int\psi(z)w(t,x+rz)\,dz,\qquad
 F_j^\iota=\mathcal T w,\qquad
 G_{j,b}^\iota=(F_j^\iota)_{ab} e^a
$$
with $e^a$ the full dual coframe and
$\mathcal L G=(\mathbf D^\alpha G_\alpha,dG)$.

**Claim.** Uniformly in $\eta$ and the other parameters
of D12a,
$$
\begin{aligned}
 R_j^\iota&=\sup_{J^\iota}\|F_j^\iota-U_j\|_2
       \lesssim \mathfrak d_j(\eta),\\
 Z_j^\iota&=\sum_b\|\mathcal LG_{j,b}^\iota\|_{L^1_{J^\iota}L^2_x}
       \lesssim \eta^{-1}\mathfrak d_j\,\mathcal I(J).
\end{aligned} \tag{3}
$$
This implies D12 (3). In the first bound the spatial
comparison will cost $\delta_p$ in place of $E/\eta$.

## 2. The masses and the spatial comparison

D12a (11)–(12) give
$$
 |m_\psi|+|m_{\psi_0}-1|+|\alpha|\lesssim E^2 r^{2/3},
 \qquad
 |K_f|\lesssim D_{d,r}(h)
   =\frac{\mathbf1_{\{|\tau|\le3d,\ |z|\le r\}}}{d r^2}. \tag{4}
$$
Indeed the profile integrals in $d\vartheta$ are zero
and one, the absolute integrals are bounded, and
$m_{\psi_0}\ge1/2$. The kernel majorant also holds with
respect to $dR=dt'\,dy$ since $dV_{\mathbf g}=\varrho\,dR$.
The normalized operator kills constants.

At fixed $P,z$ integrate first in $\tau$. Denote the
kernel with $k$ replaced by $k'$ in (2) by $K_f'$.
We have
$$
 \left|\int K_f\varrho(R)\,d\tau-r^{-2}f(z/r)\right|
     +\left|\int K_f'\varrho(R)\,d\tau\right|
 \lesssim \delta_p r^{-2}\mathbf1_{\{|z|\le r\}} .
 \tag{5}
$$
For $|z|\le r$, $r\partial_\tau\vartheta^0=1+O(\delta_p)$.
At $\tau=0$ the time component is $O(\delta_p)$ and at
$\tau=3\iota d$ it is $3\iota\eta+O(\delta_p)$.
Thus the variable $s=\iota\vartheta^0/\eta$ covers $[1,2]$
once, with absolute Jacobian $d(1+O(\delta_p))$ for $d\tau$
relative to $ds$. Also $\vartheta_{\rm sp}=z/r+O(\delta_p)$
there. Use the smooth spatial factor, $\varrho=1+O(\delta_p)$,
$\int k=1$ and $\int k'=0$. This proves (5) for both signs.

In (2) replace $w(R)$ by $w(R_0)$, $R_0=(t,x+z)$.
The error in $\mathcal T w$ is bounded in $L^2_x$ by
$C\mathfrak d_j(\eta)$ by (4) and D11c at displacement
$(\tau,0)$ followed by spatial translation by $z$.
Use a fixed $\tau,z$ after majorizing and integrate over
the box last. For the remaining spatial integral the
normalized kernel differs from $r^{-2}\psi(z/r)$ by at
most $C\delta_p r^{-2}\mathbf1_{\{|z|\le r\}}$ by (4)–(5).
Its difference has integral zero, so subtract $w(P)$
and apply D11c at $(0,z)$. This costs $C\delta_p\mathfrak d_j$.
Since $\delta_p\lesssim\eta$ and
$\eta\mathfrak d_j\le\mathfrak d_j(\eta)$, the first
line of (3) follows.

## 3. Differentiation and both mass derivatives

For positive $a$ let
$$
 \mathcal A_a f(t)=a^{-1}\int_{J\cap[t-C_0a,t+C_0a]}f(s)\,ds,
 \qquad \mathcal W(t,\tau)=B(t)^2+B(t+\tau)^2+
                                       \mathcal A_d(B^2)(t).
$$
On the support the time integral term in D12a (6) is
bounded by $\eta\mathcal A_d(B^2)(t)$.
In the commutator $[e_c,B_f]$ integrate by parts in $R$
with the volume of the graph. The kernel relative to that
volume is
$$
\begin{aligned}
 \mathcal C_{c,f}&=(e_c^P+e_c^R)K_f+
                       (\operatorname{div}_{\mathbf g}e_c)(R)K_f,\\
 |\mathcal C_{c,f}|&\lesssim\eta^{-1}D_{d,r}(h)\mathcal W(t,\tau).
\end{aligned} \tag{6}
$$
The divergence has a plus sign and costs $CB_R^2$ by the
full frame estimate. There is no boundary term by D12a
(11). The spatial profile derivative costs only the box
size times $|\Xi_c|$. The extra $\eta^{-1}$ comes entirely
from $(\iota/\eta)K_f'\Xi_c^0$.

Apply each raw commutator to $1$ and use the quotient rule.
Since the integral of $D_{d,r}B_R^2$ in $R$ costs at most
$C\mathcal A_d(B^2)(t)$ we find
$$
 |e_c m_\psi|+|e_c m_{\psi_0}|+|e_c\alpha|
    \lesssim\eta^{-1}\big(B_P^2+\mathcal A_d(B^2)(t)\big).
$$
The kernel of the normalized commutator is
$$
 \mathcal C_{c,\psi}-\alpha\mathcal C_{c,\psi_0}
                                -(e_c\alpha) K_{\psi_0}. \tag{7}
$$
It obeys the same bound as (6) and has zero integral in $R$.
This proves D02 (9) in the thin range without the window
of radius $r$. All differentiations at faces use one-sided
limits. Each averaged form is smooth up to its two faces
and has finite slice norms by (4) and the given smoothness.

## 4. The divergence and curl list

Fix $b$ and write $w_a=w_{ab}$. Use
$$
 \mathcal P_e w=(m^{ca} e_c w_a,\ e_c w_a-e_a w_c).
$$
Let $\mathfrak C$ be the same list of contractions with
$w_d A(e_c)^d{}_a$ in place of $e_c w_a$, where
$\mathbf D_{e_c}e_a=e_d A(e_c)^d{}_a$.
Then, in the frame,
$$
 (\mathcal L G_{j,b}^\iota)_e
   =\mathcal T\mathcal S+[\mathcal P_e,\mathcal T]w
                        -\mathfrak C\mathcal T w . \tag{8}
$$
Here $\mathcal S=\mathcal P_e w$ includes **both** terms
$\Theta(\mathbf D_{e_c}e_a,e_b)+\Theta(e_a,\mathbf D_{e_c}e_b)$
before contraction by D11b (1). The final correction in (8)
is for the one-form slot only. It costs $C B_P^2$ times
the size of the average.

In the first term subtract $\mathcal S(P)$ and in the other
two subtract $w(P)$ inside the kernels. Dominate by (4),
(6)–(7) before taking spatial norms. For each fixed $h$
the time set is $J_h=J^\iota\cap(J-\tau)$. We have
$$
 \int_{J_h}\mathcal W(t,\tau)\,dt
          \le(2+2C_0)\mathcal I(J).
$$
This uses time translation and Fubini. Apply D11c (1)
at $\theta=1$ with its $L^1_tL^2_x$ bound for the first
term and its time supremum for the other two. Minkowski
in $h$ now costs $\int D_{d,r}\lesssim1$. Sum the three
columns to obtain the second line of (3).
