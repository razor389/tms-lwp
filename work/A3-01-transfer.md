# A3-01 · Frozen reproduction and density transfer

21 December 2026 · [Question](A3.md) · [Chord estimates](A3-01-chord.md) · [Result and tests](A3-01.md)

Use the hypotheses and notation of [(C1)–(C8)](A3-01-chord.md).
In particular $r=2^{-j}\le c_*|I|$ and $\varepsilon=+1$ on the
first closed half $I'$, $-1$ on the second. Fix a smooth compactly
supported spatial profile $\psi$ with $\int\psi=0$, and set
$P_r^\psi w(P)=\int\psi(z)w(t,x+rz)\,dz$. Choose the support box
and then $c_*,e$ for these profiles. Constants can depend on $\psi$.

## Frozen wave identity

Fix $P$, $\mathsf M=\mathcal Z^{(j)}(P)$, $v=s_j(P)$ and work in $R$.
For $\widehat Z_c=\mathsf M_c^\alpha\partial_{R^\alpha}$ write
$\Lambda=\mathsf M m^{-1}\mathsf M^T=\mathbf g_v^{-1}$ and
$\widehat\Box=m^{cd}\widehat Z_c\widehat Z_d$. If
$(\widehat H,\widehat C)=\mathcal P_{\widehat Z}w$ on a column, then
$$
 \widehat\Box w_a=\widehat Z_a\widehat H+
       m^{cd}\widehat Z_c\widehat C_{da}. \tag{T1}
$$
The two terms involving $\widehat Z_a w_d$ cancel by constancy.
Use dimensionless variables $(\sigma,z)$ and let
$$
 a_*=\Lambda^{00}=-n_v^{-2},\qquad
 b_*^i=\Lambda^{0i}/a_*=-\beta_{{\rm sh},v}^i,\qquad
 C_*=(b_*b_*^T-(\Lambda^{ij}/a_*)_{ij})^{1/2}.
$$
Here $C_*^2=n_v^2 g_v^{-1}$ with $g_v$ the spatial metric,
and the square root is positive. The normalized operator in these
variables is
$\widehat\Box/a_*=(\partial_\sigma+b_*\cdot\partial_z)^2-
\sum_i((C_*^T\partial_z)_i)^2$. For $e^{i(\sigma\tau+z\cdot\xi)}$
the roots are $-b_*\cdot\xi\pm |C_*^T\xi|$.
For $\xi\ne0$ the minus sign gives positive time component after raising the
covector by $\Lambda$. Both roots enter for each choice of $\varepsilon$.

Use surface measure $d\omega$ of mass $4\pi$ and put
$$
 V(\sigma,z)=\frac{\sigma}{4\pi a_*}
 \int_{\mathbb S^2}\psi(z-\sigma b_*+\sigma C_*\omega)\,d\omega,\qquad
 W=\varepsilon{\bf1}_{\varepsilon\sigma>0}\chi(\sigma)V .
$$
The smooth $\chi$ equals one on $[-1,1]$ and vanishes outside $(-2,2)$.
Integrating in the polar cosine gives the Fourier multiplier of $V$ on
$\psi$ as
$e^{-i\sigma b_*\cdot\xi}\sin(\sigma|C_*^T\xi|)/(a_*|C_*^T\xi|)$,
continued at zero. Thus $\widehat\Box V=0$. For the jump
$[A]_0=A(0+)-A(0-)$ we get $[W]_0=0$,
$[\partial_\sigma W]_0=\psi/a_*$ on both choices. Therefore
$$
 \begin{aligned}
 \widehat\Box W&=\delta_0(\sigma)\psi-\Psi_{\mathsf M},\\
 \Psi_{\mathsf M}&=-\varepsilon{\bf1}_{\varepsilon\sigma>0}
 \big(a_*(2\chi'\partial_\sigma V+\chi'' V)+
                 2\Lambda^{0i}\chi'\partial_i V\big),\\
 (H_{\mathsf M}(D,C))_a
 & =-(\widehat Z_a W)D-m^{cd}(\widehat Z_c W)C_{da},\\
 ([H_{\mathsf M}]_0(D,C))_a
 &=-\frac{\psi}{a_*}(\mathsf M_a^0D+m^{cd}\mathsf M_c^0 C_{da}).
 \end{aligned} \tag{T2}
$$
The derivatives in (T2) are dimensionless. The profiles are compactly
supported, $\Psi_{\mathsf M}$ smooth in $1\le\varepsilon\sigma\le2$
and zero elsewhere, $H_{\mathsf M}$ smooth up to either side of zero
with the indicated jump. Their spatial integrals vanish at **each**
coordinate time, including one-sided values. This follows by spatial
translation of $\psi$ and persists under parameter differentiation.
The square root and coefficients are smooth on an open neighborhood
of $I_4$ in all sixteen entries, with uniform bounds of each fixed
order on a smaller closed neighborhood. The support statements for
$H_{\mathsf M}$ and its derivatives are understood piecewise.

Testing (T1) with $r^{-2}W((R-P)/r)$ gives
$$
 P_r^\psi w(P)=\int r^{-4}\Psi_{\mathsf M}(h/r)w(R)\,dR+
 r\int r^{-4}H_{\mathsf M}(h/r)\mathcal P_{\widehat Z}w(R)\,dR .
 \tag{T3}
$$
The two derivatives on the test function give
$r^{-3}\delta(t'-t)\psi((y-x)/r)-r^{-4}\Psi_{\mathsf M}(h/r)$.
Moving one derivative off the divergence and curl lists supplies
the minus signs in $H_{\mathsf M}$ and the factor $r^{-3}$.
One can first use smooth inputs, moving derivatives in distributions,
then approximate in local $C^1$ on the compact integration box.
For $t$ at the outer endpoint take the interior limit from the
same half, with the frozen parameters and input fixed. The entire
one-sided trace is retained. This derives [F2-01-transfer (T3)–(T4)](F2-01-transfer.md)
on the tilted plane.

## Which measure is frozen

At each $P$ take $w(R)=\varrho(R)\mathsf w_P(R)$, where the column $\mathsf w_P$
denotes $g^G(R)$ for a general one-form or a column of
$\mathsf f(R)-\mathsf f(P)$ for the array. The subscript denotes
a frozen center throughout the calculation. Componentwise
$$
 \widehat Z_c w
 =\varrho\mathcal Z_c \mathsf w_P+
   \partial_{R^\alpha}\big((\mathsf M_c^\alpha-\mathcal Z_c^\alpha(R))w\big)
    +(\operatorname{div}_{\mathbf g}\mathcal Z_c)w . \tag{T4}
$$
Indeed $\partial_{R^\alpha}(\mathcal Z_c^\alpha w)
=\varrho\mathcal Z_c \mathsf w_P+(\operatorname{div}_{\mathbf g}\mathcal Z_c)w$.
Only $R$ is differentiated, with the subtracted value retained even
in the divergence.

Define the fixed-profile operations of (C8) first, then evaluate
the profile parameter at $P$ using
$$
 K_{\mathsf M}(\theta)=\Psi_{\mathsf M}(\mathsf M\theta).
 \tag{T5}
$$
It lies in a common ball on the chosen side away from zero, and
$\int K_{\mathsf M}=0$ by a linear change of variables. Spatial mean
zero at fixed $\theta^0$ is unnecessary and need not persist under
mixing of space and time. By (C1) the raw average against $dR$ has
kernel
$$
 r^{-4}\varrho(R)\Psi_{\mathsf M}((h+U_v\epsilon_F)/r).
$$
The first term of (T3) already contains $\varrho(R)$ in $w$.
Consequently (T5) uses no determinant. The outside factor will be
$\varrho(P)^{-1}$ on both outputs.

For comparison, on **bare** components against $dR$ without this
outside factor, the profile of [F2-01-transfer (T6)](F2-01-transfer.md)
takes $|\det\mathsf M|K_{\mathsf M}$. Its kernel contains
$\varrho(R)/d_v$, equal to one at $q(R)=v$. This also checks the
time derivative comparison in [L1-01-frame](L1-01-frame.md).
In detail write $A=\varrho(R)/d_v$, $Y=h/r$, $D=U_v\epsilon_F/r$.
By (C3) and (R10), on the union of the supports,
$$
 \begin{aligned}
 |A-1|+|D|&\lesssim\sqrt r D_j(t,t'),\\
 |r\partial_t(A,D,\mathsf M)|&\lesssim\sqrt r B(t),\qquad
 |r\partial_t\mathsf M|\lesssim e r^{1/4}.
 \end{aligned}
$$
Here $R$ is fixed and $|\epsilon_F|\lesssim er$ also holds.
Apply $1$ and $r\partial_t$ separately to
$A\Psi_{\mathsf M}(Y+D)-\Psi_{\mathsf M}(Y)$. The common
$r\partial_t Y$ terms use a first derivative difference and the
parameter terms use bounded mixed derivatives. Both results cost
$C\sqrt r D_j$ on the box. Integrate to estimate the mass and its
derivative, since the flat mass is identically zero. The kernel of
$A_j^0$ against $dR$ and its $r\partial_t$ derivative cost at most
$Cr^{-4}$ on the box by (C1), (C2), $r|\partial_t(s_j,\mathsf M)|\lesssim e$
and $|q(P)|\lesssim e$. Thus the mass subtraction adds at most
$Cr^{-4}\sqrt r (B(t)+\overline B_j(t))$ on the box in either bound.
No derivative comparison is needed for (T4).

## The two remainders

Write $E_0=\sup_I\|G\|_2$. For every constant displacement $h$ in the
box with $t,t+\tau\in I$, (C7) and [A2-01 (6)](A2-01.md) allow
$$
 \|\mathsf w_P(P+h)\|_{L^2_x}\lesssim D_*,
 \qquad D_*=E_0\quad\text{or}\quad D_*=r^{3/4}\Omega_j . \tag{T6}
$$
Apply this only **after** a box majorant in $h$, including when
$\mathsf M$ varies with $x$. A spatial box on the diagonal has
density $r^{-3}{\bf1}_{|z|\le C_0r}$. The spacetime box has density
at most $r^{-4}{\bf1}_{|\tau|+|z|\le C_0r}$. We give the errors in
$L^2_x$ at time $t$ before integrating in time.

* Multiply the left side of (T3) by $\zeta^a(P)/\varrho(P)$ on
  component $a$ for the one-form. Moving this factor to the translated
  point recovers $P_r^\psi G$. For the array freeze $\varrho$ at
  $P$, divide it out and use $\int\psi=0$. In each case the error
  is bounded by $C\sqrt r B(t)D_*$ by the spatial $C^{1/2}$
  seminorm in [A2-01 (4)](A2-01.md).
* Replacing $h$ in the first kernel by $h+U_v\epsilon_F$ costs
  $C\sqrt r (\overline B_j(t)+B(t'))$ times the spacetime box,
  by (C3). For the mass subtraction one has even
  $|m_{K_{\mathsf M}}|\lesssim r\mathfrak b_j(t)$ by (C2).
  Indeed $|q(R)-v|\lesssim\sqrt r(\overline B_j+B(t'))$ by the
  time-first path, and the Jacobian back to $h$ is $O(r^{-4})$
  for $d\theta$. The integral of the flat profile is zero.
  Also $\|A_j^0 \mathsf w_P(P)\|_2\lesssim D_*$, where this means
  averaging in $R$ at fixed $P$. For the array this is
  $A_j^0\mathsf f(P)-\mathsf f(P)$. Since $\mathcal T$ kills
  constants this recovers $\mathcal T_j[K_{\mathsf M}]\mathsf f$.
* Insert the coordinate divergence in (T4) in the second term of
  (T3). Transfer its derivative to $r^{-3}H_{\mathsf M}(h/r)$.
  In each contracted slot the resulting kernel is
  $-r^{-4}(\partial_\alpha H_{\mathsf M})_{\rm reg}(h/r)$ plus
  $-{\bf1}_{\alpha=0}r^{-3}\delta(t'-t)[H_{\mathsf M}]_0((y-x)/r)$.
  This is also the boundary term from one-sided integration at
  the outer endpoint. Both terms retain
  $|\mathsf M-\mathcal Z(R)|\lesssim\sqrt r D_j(t,t')$.
  The spatial diagonal uses $t'=t$ and arbitrary $|y-x|\le C_0r$.
* The last term of (T4) costs $Cr\mathfrak b_j(t)D_*$ by the
  connection bound (R10).

These contributions together are bounded at each time by
$$
 C\{\sqrt r(B(t)+\overline B_j(t))+r\mathfrak b_j(t)\}D_* .
 \tag{T7}
$$
Here the diagonal and the average of $D_j$ have both been included.
Since $\overline B_j^2\lesssim\mathfrak b_j$,
$\int_I\mathfrak b_j\lesssim X_I$ and $r\mathfrak b_j\le X_I\le1$,
(T7) costs $C\sqrt{rX_I}D_*$ in $L^2_t$.

There remains the first term of (T4) after the signed contractions.
For $G$ use the identity preceding (C8). With zero extension of the
nonnegative time inputs this costs at most
$$
 Cr\mathcal A_r\big(\|\mathcal LG(\cdot)\|_2+B^2 E_0\big)(t)
$$
in $L^2_x$. The $L^1_t\to L^2_t$ norm of $r\mathcal A_r$ is at
most $C\sqrt r$. For $\mathsf f$ the contracted input is
$\varrho\mathcal S$. At fixed $t'$ subtract its value at $(t',x)$
using the spatial mean of $H_{\mathsf M}$. Translation by each
fixed $|z|\le C_0r$ now costs
$$
 C\sqrt r\,\|\varrho\mathcal S(t')\|_{H^{1/2}}
 \lesssim \sqrt r\,e^2 B(t')
$$
by Plancherel, the coefficient multiplier in [A2-01-frame](A2-01-frame.md)
and [A2-01 (4)](A2-01.md). The $L^2_t\to L^2_t$ norm of $\mathcal A_r$
is bounded. The source cost is $Cr^{3/2} e^2\sqrt{X_I}$, absorbed
using $\Omega_j\ge e^2 r^{1/4}$.

We have proved the following version of (F12) on either half.
$$
 \boxed{\begin{aligned}
 \mathcal R_G&=P_r^\psi G-\varrho(P)^{-1}G_{K_{\mathsf M}},\\
 \|\mathcal R_G\|_{L^2_{I'}L^2_x}
 &\lesssim \sqrt r\big(\|\mathcal LG\|_{L^1_I L^2_x}
                             +\sqrt{X_I}\,E_0\big),\\
 \mathcal R_{f,j}&=P_r^\psi\mathsf f-
      \varrho(P)^{-1}\mathcal T_j[K_{\mathsf M}]\mathsf f,\\
 \|\mathcal R_{f,j}\|_{L^2_{I'}L^2_x}
 &\lesssim r^{5/4}\sqrt{X_I}\,\Omega_j .
 \end{aligned}} \tag{T8}
$$
The parameter in (T5) is substituted only for values. No derivative
of a substituted average enters (C8) or (T8).
