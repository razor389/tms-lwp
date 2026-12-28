# D09b · Spatial recovery on the graph

22 December 2026 · [Question](D09.md) · [Frozen identity](D09-disk.md) · [One-form estimates](D08-current.md)

## 1. Statement

Work in the normalized graph coordinates of the conventions.
Let $|p|\le A_1$, $Q_p\ge q_1>0$. Assume a smooth exact
solution $q=dF\in C_IH^\infty$ of the minimal graph equation
as in D06a (1), at height order $7/3$. Thus for $\lambda=2^j$,
$j\ge1$,
$$
 \sup_I\|q\|_{H^{4/3}}\le\varepsilon,\qquad
 \max(|I|,\mathcal I(I))\le\delta\lambda^{-1/3},\qquad
 B^2=\sum_{k\ge0}2^k\|P_kq\|_\infty^2,\qquad
 \mathcal I(I)=\int_I B^2\,dt .
$$
Take $r=\lambda^{-1}$ and $J\subset I$ closed with
$r\le c_*|J|$. Use the sign $\iota=1$ on the first closed
half $J'$ of $J$, and $\iota=-1$ on the second. Both estimates
hold at the common midpoint. Write $P=(t,x)$, $t\in J'$,
$h=(\tau,y)$ and $R=P+h=(t',x')$. Use
$$
 \mathcal A_r f(t)=r^{-1}\int_{J\cap[t-C_0r,t+C_0r]} f(l)\,dl .
$$
Fix $\psi,\chi_0$ as in D09a and a smooth nonnegative
unit mass profile $\kappa_0$ in the one-sided profile box
for each sign. Take $C_0$ large enough for all supports,
then $C_0c_*\le1/4$ and $\varepsilon,\delta$ sufficiently small.
Constants are uniform in higher norms, plane in the given family,
intervals and scales, and may depend on these fixed tests.

Use the full frame $e$ and dual coframe $e^a$ of D08a.
Take a locally $C^1$ one-form $G$ up to both time faces of $J$,
with $E_G=\sup_J\|G(t)\|_2<\infty$ and
$\mathcal L G=(\mathbf D^\alpha G_\alpha,dG)\in L^1_J L^2_x$.
The norms use $dt,dx$ with time outermost. Write $w_a=G(e_a)$.
Freeze the partial frame and slope at the center,
$$
 A=e^{(j)}(P)=\widehat e,\qquad v=S_jq(P).
$$
Use the profile $K_A$ of D09a (8) in the mass-subtracted
operator $\mathcal T[K_A]$ of D08c. The resulting one-form
is $G_{K_A}[w]=(\mathcal T[K_A]w_a)e^a$ at $P$.

**Claim.** For each $t\in J'$ the coordinate convolution obeys
$$
\begin{aligned}
 P_r^\psi G &=\varrho^{-1}G_{K_A}[w]+\mathcal R_G,\\
 \|\mathcal R_G(t)\|_2
   &\lesssim_\psi \varepsilon r^{1/3} E_G+
      r\mathcal A_r\big(\|\mathcal LG(\cdot)\|_2+B^2 E_G\big)(t).
\end{aligned} \tag{1}
$$
This is D01b (10). No frequency restriction on $G$ is imposed.
The proof uses D08a–c and D09a. It requires no spacetime
estimate for scalar waves or one-forms. All differentiations
below are in $R$, keeping $P,A$ fixed.

## 2. Two supports and a subtraction

Let $w$ first be any locally $C^1$ column. Allow
$w_P(R)=w(R)$ or $w_P(R)=w(R)-w(P)$. At a given $t$ suppose
$$
 \|x\mapsto w_P(P+h)\|_2\le D_*(t)
 \quad\text{for every fixed } |h|\le C_0r,\quad t+\tau\in J .
 \tag{2}
$$
In particular the bound must hold for $\tau=0$. The remote
kernel $K_A$ sees only $\iota\tau\ge cr/2$ by D08b §5.
The source kernel $H_{A,r}$ of D09a reaches $\tau=0$.
The union of the two supports and the spatial test disk fits
the displacement range in (2). This is the meaning of the
box needed in D01b §4. The variable $x$ enters both the center
and the translated argument in (2).

Define $\mathcal S=\mathcal P_e w$ and keep the source integral
$$
 \mathcal U(P)=\int H_{A,r}(h)\varrho(R)\mathcal S(R)\,dR .
 \tag{3}
$$
Here $H_{A,r}=r^{-2}H_A(h/r)$ includes the factor $r$ of
D01b (13). Both choices of $w_P$ give exactly (3), since
the derivative list $\mathcal P_e$ acts only on the entries
of the column. This fact would fail for a list containing
undifferentiated connection terms.

We will show
$$
\begin{aligned}
 \varrho(P)P_r^\psi w(P)
    &=\mathcal T[K_A]w(P)+\mathcal U(P)+\mathcal V(P),\\
 \|\mathcal V(t)\|_2
    &\lesssim_\psi \big(\varepsilon r^{1/3}
                       +r\mathcal A_r(B^2)(t)\big)D_*(t).
\end{aligned} \tag{4}
$$
The first convolution in (4) acts on frame components.
The distinction from coordinate components matters when
using a subtracted column.

## 3. The exact trace matrix

For a matrix $E$ with vector fields as columns set
$\eta_E^\mu=E^T dx^\mu$. With the algebraic maps of D09a put
$$
 \Delta^\mu(R)=\eta_A^\mu-\eta_e^\mu(R),\qquad
 d_e(R)=(\operatorname{div}_{\mathbf g}e_c(R))_{c=0,1,2}.
$$
Apply D09a (6) to $v_1(R)=\varrho(R)w_P(R)$. The product rule
at fixed $P$ yields
$$
 A_c v_1=\varrho e_c w_P+
       \partial_{R^\mu}\big((A_c^\mu-e_c^\mu)v_1\big)
       +(\operatorname{div}_{\mathbf g}e_c)v_1 .
$$
Indeed $\partial_\mu(\varrho e_c^\mu)=
\varrho\operatorname{div}_{\mathbf g}e_c$ includes the derivative
of the density. Contract and antisymmetrize to obtain
$$
 \mathcal P_A v_1
   =\varrho\mathcal S+
      \partial_{R^\mu}\big(\mathsf P(\Delta^\mu)v_1\big)
         +\mathsf P(d_e)v_1 . \tag{5}
$$
In particular there is no need to bound $\partial\varrho$
in supremum norm.

In the middle term of (5) integrate by parts against $H_{A,r}$.
Formula D09a (5) gives a regular term with a minus sign and adds
the following boundary term on the right,
$$
 \int r^{-2}\psi(y/r)\,
     \frac{\mathsf J(\eta_A^0)\mathsf P(\Delta^0(R))}{a_*}
     v_1(R)\,dy,\qquad R=(t,x+y),\qquad a_*=\Lambda^{00}.
$$
Subtract this term on the left. By D09a (1) the trace now
carries the matrix
$$
 \mathsf M_A(R)=\frac{\varrho(R)}{a_*}
                       \mathsf J(\eta_A^0)\mathsf P(\eta_e^0(R)).
 \tag{6}
$$
Let $R_z=(t,x+rz)$. The full identity is
$$
\begin{aligned}
 \int\psi(z)\mathsf M_A(R_z) w_P(R_z)\,dz
    &=\int\Psi_{A,r}(h)v_1(R)\,dR+\mathcal U(P)\\
    &\quad+\int H_{A,r}(h)\mathsf P(d_e(R))v_1(R)\,dR\\
    &\quad-\int r^{-3}(\partial_\mu^{\rm reg}H_A)(h/r)
                           \mathsf P(\Delta^\mu(R))v_1(R)\,dR .
\end{aligned} \tag{7}
$$
This also follows by applying the divergence theorem directly
to $H_{A,r}\mathsf P(\eta_e^\mu)v_1$ in the open half-slab
and taking its one-sided trace. Only the values of $w_P$ occur
at the face. The formula keeps the time row of $e$ and so
allows a shift.

## 4. Geometric errors

Throughout $|h|\le C_0r$, D08a §5 and D08b (5) give
$$
\begin{aligned}
 |e(R)-A|+|\varrho(R)-\varrho(P)|
        +|\epsilon_F|/r &\lesssim \varepsilon r^{1/3},\\
 \epsilon_F&=F(R)-F(P)-v(h).
\end{aligned}
$$
Use the tail at $P$ as well as Hölder continuity for
$e(R)-A$. The density and frame and their inverses are
uniformly bounded. By (6) and D09a (1),
$|\mathsf M_A(R_z)-\varrho(P)I_3|\lesssim\varepsilon r^{1/3}$.
Consequently replacing the left side of (7) by
$\varrho(P)P_r^\psi w(P)$ costs $C_\psi\varepsilon r^{1/3}D_*(t)$
in $L^2_x$, using (2) on $\tau=0$ and $\int\psi=0$.

Put $\mathcal B_r(h)=r^{-3}\mathbf1_{|h|\le C_0r}$. The last
kernel in (7) is bounded by $C_\psi\varepsilon r^{1/3}
\mathcal B_r(h)$. For the preceding kernel use
$|d_e(R)|\lesssim B(t')^2$ by D08a (1), giving
$C_\psi r B(t')^2\mathcal B_r(h)$.
In all estimates take the absolute kernel majorant before
translating. At fixed $h$ use (2), then Minkowski and
$$
 \int_{t+\tau\in J}\mathcal B_r(h)|f(t+\tau)|\,dh
                   \lesssim\mathcal A_r |f|(t). \tag{8}
$$
The last two terms of (7) have exactly the costs in (4).

For the first integral of (7), use the frozen projection
$\pi=m^{-1}(E_v A)^T\bar m$ and
$r\theta=\pi(X(R)-X(P))$. D08b (7) and D09a (8) give
$$
 r^{-3}K_A(\theta)=r^{-3}\Psi_A\big((h+U_v\epsilon_F)/r\big).
$$
Both this kernel and $\Psi_{A,r}(h)$ are supported in
$|h|\le C_0r$. Their difference is bounded by
$C_\psi\varepsilon r^{1/3}\mathcal B_r(h)$ by the mean value
theorem. The changed integral is $B_{K_A}w_P$ with the graph
measure $dV_{\mathbf g}(R)=\varrho(R)dR$. Its difference from
$\mathcal T[K_A]w$ is exactly
$$
 \frac{m_{K_A}(P)}{m_{\kappa_0}(P)}\, B_{\kappa_0}w_P(P).
$$
Indeed $\mathcal T[K_A]$ kills the constant $w(P)$ with
$P$ fixed. By $\int K_A=0$ and D08c (4) this quotient has
size at most $C_\psi\varepsilon^2 r^{2/3}$. The remaining
average has norm at most $CD_*(t)$ by (2), (8).
This proves (4) for both choices of input.

## 5. Coordinate one-forms

Return to $w=e^T G$ and take $w_P=w$ so $D_*\le C E_G$
is admissible. D08c §4 gives
$$
 \|\mathcal S(t')\|_2
 \lesssim\|\mathcal LG(t')\|_2+B(t')^2 E_G .
$$
By $|H_{A,r}|\lesssim_\psi r\mathcal B_r$, (3) and (8),
$$
 \|\mathcal U(t)\|_2
 \lesssim_\psi r\mathcal A_r\big(\|\mathcal LG(\cdot)\|_2+B^2 E_G\big)(t).
$$
Divide (4) by $\varrho(P)$ and apply $e(P)^{-T}$ to recover
the coordinate form. The difference between
$e(P)^{-T}P_r^\psi w(P)$ and $P_r^\psi G(P)$ is
$$
 \int\psi(z)\big(e(P)^{-T}e(R_z)^T-I_3\big)G(R_z)\,dz .
$$
Its norm is at most $C_\psi\varepsilon r^{1/3}E_G$ by D08a §5.
This proves (1). When using increments in (2), keep (4) for
the frame column itself. An increment bound for $w$ alone
does not pay for the coordinate conversion on the last line.

For example, writing $G=e^{-T}w$ gives the exact identity
$$
\begin{aligned}
 P_r^\psi G(P)-e(P)^{-T}P_r^\psi w(P)
   &=\big(P_r^\psi(e^{-T})\big)(P)w(P)\\
   &\quad+\int\psi(z)\big(e(R_z)^{-T}-e(P)^{-T}\big)
                           \big(w(R_z)-w(P)\big)\,dz .
\end{aligned}
$$
The second term retains the increment. The first contains
the full value of the column. This is why D02 first recovers
the array $\Theta[e]$ and uses a separate commutator for
its coordinate coefficients.
