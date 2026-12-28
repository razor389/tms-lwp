# D13b · Recovery on one short interval

22 December 2026 · [Statement](D13-dispersion.md) · [Recovery](D09-increments.md) · [One-forms](D10-oneforms.md)

## 1. A fixed profile

Use D13a (3)–(5) with the hypotheses on $I$ in (6). We
prove (6) for $P_j w$. By D13a §3 it remains to treat
$r\le c_* |I|$. Use $I'$ for either closed half, with
$\iota=1$ on the first and $-1$ on the second. At
$P=(t,x)$ in this half put $v=S_j q(P)$,
$\widehat e=e^{(j)}(P)$. For $R=P+h$, $h=(\tau,z)$, set
$$
 r\widehat e\vartheta=h+U_v(F(R)-F(P)-v(h)).
$$
Use a fixed smooth profile $K$ supported in
$|\vartheta|\le H$, $\iota\vartheta^0\ge c_0>0$ and a
fixed smooth nonnegative unit mass $\kappa$ there. Choose $C_0$ for
the supports and then $c_*$ with $C_0c_*\le1/4$ as in
D08b §5. Both kernels use only times interior to $I$.
Each sign is used up to the midpoint. Define
$$
\begin{aligned}
 B_K f(P)&=\int_{I\times\mathbb R^2} r^{-3}K(\vartheta)
                              f(R)\,dV_{\mathbf g}(R),\\
 \mathcal T[K]&=B_K-\alpha B_\kappa,\qquad
          \alpha=B_K1/B_\kappa1,\\
 G_{K,b}[w]&=(\mathcal T[K]w_{ab})e^a,\qquad
 \mathcal L G=(\mathbf D^\alpha G_\alpha,dG).
\end{aligned}
$$
Here $e^a$ is the full dual coframe and
$dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g$.
The signed divergence is
$\varrho^{-1}\partial_\alpha(\varrho H_q^{\alpha\beta}G_\beta)$.
We claim
$$
\begin{aligned}
 \sum_b\sup_{I'}\|G_{K,b}[w]\|_2
       &\lesssim\|K\|_{C^1}\mathfrak d_j,\\
 \sum_b\|\mathcal L G_{K,b}[w]\|_{L^1_{I'}L^2_x}
       &\lesssim\|K\|_{C^1}\mathfrak d_j\mathcal I(I).
\end{aligned} \tag{1}
$$
This is D13 (3) with the source separated.

Fix $b$ and write $w_a=w_{ab}$. Use
$\mathcal P_e w=(m^{ca}e_c w_a,e_c w_a-e_a w_c)$.
Since $\mathbf D\Theta$ is totally symmetric and the
mean curvature vanishes, $\mathcal S=\mathcal P_e w$
is the same list of contractions on
$$
 \Theta(\mathbf D_{e_c}e_a,e_b)+\Theta(e_a,\mathbf D_{e_c}e_b).
$$
By D08c (8) and D11b (1),
$$
 (\mathcal L G_{K,b}[w])_e
   =\mathcal T[K]\mathcal S+
       [\mathcal P_e,\mathcal T[K]]w-\mathfrak C\mathcal T[K]w .
 \tag{2}
$$
In $\mathfrak C$ replace $e_c w_a$ by the component of
the column applied to $\mathbf D_{e_c}e_a$. This corrects
the first slot only, at cost $CB(t)^2$.

The kernel of $[e_c,B_K]$ is
$(e_c^P+e_c^R)k_K+(\operatorname{div}_{\mathbf g}e_c)(R)k_K$
relative to $dV_{\mathbf g}(R)$, for $k_K=r^{-3}K(\vartheta)$.
Include the analogous term times $-\alpha$ and
$-(e_c\alpha)k_\kappa$ in the normalized commutator.
D08c (4)–(7) give $B_\kappa 1\ge1/2$ and the majorant
$$
 C\|K\|_{C^1}\mathcal B_r(h)
       \big(B(t)^2+B(t+\tau)^2+\mathcal A_r(B^2)(t)\big),
 \quad \mathcal B_r=r^{-3}\mathbf1_{|h|\le C_0r},
$$
where $\mathcal A_r f(t)=r^{-1}\int_{I\cap[t-C_0r,t+C_0r]} f$.
The bound for $\mathcal T[K]$ has weight one.

Both $\mathcal T[K]$ and its commutator kill constants. Subtract $\mathcal S(P)$
in the first term of (2), and $w(P)$ in the others and
in $G_{K,b}$ itself. Dominate the kernels and density
before taking spatial norms. For every fixed $h$ in the
box, D11c (1) gives
$$
\begin{aligned}
 \sup_{t,t+\tau\in I}\|\delta_h w(t)\|_2
          &\lesssim\mathfrak d_j,\\
 \int_{I\cap(I-\tau)}\|\delta_h\mathcal S(t)\|_2\,dt
          &\lesssim\mathfrak d_j\mathcal I(I),
\end{aligned}
$$
with $\delta_h w(P)=w(P+h)-w(P)$. The time integral of
the weight over $I'\cap(I-\tau)$ is at most
$(2+2C_0)\mathcal I(I)$ by Fubini. Integration in $h$
now costs only $\int\mathcal B_r\lesssim1$. This proves
(1). The fixed-profile forms are locally $C^1$ at both
faces by the support property and smoothness.

## 2. The spatial test and the source at the face

Let $\psi=-\Delta\psi_0$ with $\psi_0$ a smooth even
nonnegative unit mass supported in $|z|<1/4$. The convolution
$P_r^\psi w(P)=\int\psi(z)w(t,x+rz)\,dz$ has symbol
$m_\psi(r\xi)$ with
$$
 m_\psi(\zeta)=|\zeta|^2\int\cos(z\cdot\zeta)\psi_0(z)\,dz
       \ge|\zeta|^2\cos(1/2)\quad (1/2\le|\zeta|\le2).
$$
Use one smooth annular output $Q_\lambda$ whose symbol is
that of $P_j$ divided by $m_\psi$ on the rescaled support.
Division is smooth on a neighborhood by positivity, and the
quotient is extended by zero. Hence $P_j=Q_\lambda P_r^\psi$.

Use D09d (2) on $I$ with $J$ of D13a as the ambient interval.
With the one-sided profile $K_{\widehat e}$ of D09a (8),
$$
\begin{aligned}
 P_r^\psi w&=\varrho^{-1}\mathcal T[K_{\widehat e}]w+\mathcal R_j,\\
 \|\mathcal R_j(t)\|_2
   &\lesssim\mathfrak d_j\big(E r^{1/3}+r\mathcal A_r(B^2)(t)\big).
\end{aligned} \tag{3}
$$
Indeed the factor $\|U_{S_jq(t)}\|_\infty$ in D09d is bounded
on the plane family. We recall the two cancellations required
to keep $\mathfrak d_j$. Freeze $\widehat e$ at $P$ and use
$w(R)-w(P)$ in D09b (4). This leaves $\mathcal P_e w$ unchanged
under differentiation in $R$. The trace of the frozen kernel
times the time matrix is $-\iota r^{-2}\psi(z/r)I_3$ on
the active side by D09a (5)–(6). The outward conormal
$-\iota\,dt'$ gives the full test for both signs. The
variable trace matrix of D09b (6) differs from
$\varrho(P)I_3$ by $O(E r^{1/3})$.

The remaining source is exactly
$$
 \int H_{\widehat e,r}(\tau,z)
  \big((\varrho\mathcal S)(t+\tau,x+z)-
            (\varrho\mathcal S)(t+\tau,x)\big)\,dz\,d\tau .
$$
Here $H_{\widehat e,r}$ is the source kernel of D09b (3).
It has zero spatial integral at each $\tau$ by D09a (7)
in the original variables $h/r$, before the change of variables
in the remote profile. Its bound by $Cr\mathcal B_r$ and
the spatial difference in D11c (1) yield the last term of
(3). The variation of the density is included in that difference.
The remaining geometric errors of D09b (4) use the field
translation at fixed $h$. This recovers D02 (13) with $B^2$
in the time average.

Since $r\mathcal A_r(B^2)(t)\le\mathcal I(I)\le\delta r^{1/3}$,
the output $L^2$ to $L^\infty$ cost $C\lambda$ and the cell
count give
$$
 \mathcal N_{I'}(Q_\lambda\mathcal R_j)
 \lesssim (E+\delta)\lambda^{-1/6}\mathfrak d_j . \tag{4}
$$

## 3. Freezing before differentiation

Expand $A\mapsto K_A$ first, as in D10b (5).
All profiles for $A$ near $I_3$ are supported in one box
for the chosen sign. Insert a smooth parameter cutoff
equal to one on the range of $\widehat e$ and supported
inside a cube about $I_3$. Extend periodically in the nine
entries. For a fixed period factor $c_1$,
$$
 K_A=\sum_{\nu\in\mathbb Z^9} z_\nu(A)K_\nu,\qquad
 z_\nu(A)=e^{ic_1\nu\cdot(A-I_3)},\qquad
 \sum_\nu\langle\nu\rangle\|K_\nu\|_{C^1}<\infty . \tag{5}
$$
Here $\langle\nu\rangle=(1+|\nu|^2)^{1/2}$. Eleven integrations
by parts in a largest frequency coordinate give decay
$\langle\nu\rangle^{-11}$ also after one profile derivative
by D09a §4. On a dyadic shell of radius $R\ge1$ the weighted
sum is $O(R^{-1})$.

The normalization in §1 is linear in $K$ for a fixed
denominator. Thus for column $b$ the first term in (3)
is the sum of
$$
 A_\nu G_{K_\nu,b}[w],\qquad
 A_\nu(P)=\varrho(P)^{-1}z_\nu(\widehat e(P))\,e(P)^T .
$$
The last matrix converts the coordinate form to the frame
column. By D08a §5,
$\|A_\nu\|_\infty\lesssim1$ and
$[A_\nu]_{C^{1/3}_x}\lesssim E\langle\nu\rangle$.
The series converges in the time supremum of $L^2_x$ by
(1), (5), so for fixed $\lambda$ the output passes through
the sum. Only the fixed $G_{K_\nu,b}$ enter the derivative
estimate (1).

Commute $Q_\lambda$ through $A_\nu$. The $L^2$ kernel
moment in D13a (9), (1) here and the cell count give
$$
 \mathcal N_{I'}([Q_\lambda,A_\nu]G_{K_\nu,b})
 \lesssim E\lambda^{-1/6}\langle\nu\rangle
                     \|K_\nu\|_{C^1}\mathfrak d_j .
$$
Apply D10a (3) with energy interval $I'$, ambient slab $I$
and the same $Q_\lambda$ for all $\nu$. The input one-form
has no frequency restriction. By (1),
$$
 \mathcal N_{I'}(A_\nu Q_\lambda G_{K_\nu,b})
    \lesssim\|K_\nu\|_{C^1}\mathfrak d_j(1+\mathcal I(I)).
$$
Sum by (5), use (4) and add the fourth powers for both
closed halves. This proves D13a (6) for $P_j w$ and hence
for all entries by D13a §3. The argument uses the estimates
of D10 on a given smooth slab, independently of the
initial-data assertion in D02.
