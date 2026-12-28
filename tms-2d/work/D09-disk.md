# D09a · The disk formula and the jump of the source kernel

22 December 2026 · [Question](D09.md) · [Original calculation](D01-forms.md) · [Conventions](../notes/notation.md)

## 1. A constant frame

Fix a real matrix $A$ in a sufficiently small closed neighborhood
of $I_3$. Its columns give constant vector fields $A_a=A^\mu_a
\partial_\mu$ in one time and two spatial variables. Frame indices
are raised using $m=\operatorname{diag}(-1,1,1)$. Set
$$
 \Lambda=Am^{-1}A^T,\qquad
 \square_A=m^{cd}A_c A_d=\Lambda^{\mu\nu}\partial_\mu\partial_\nu .
$$
Let $\psi$ be a smooth even compactly supported spatial function
of integral zero. Write $P=(t,x)$, $R=P+h$, $h=(\tau,y)$, and
$(\sigma,z)=h/r$, $r>0$. Define
$$
 P_r^\psi v_1(P)=\int_{\mathbb R^2}\psi(z)v_1(t,x+rz)\,dz .
$$
Here $v_1$ is a column with three entries. Given a sign
$\iota=\pm1$, we will recover this test by two spacetime kernels
supported on the side $\iota\tau\ge0$. The first acts away from
the testing slice. The second acts only on divergence and curl
and reaches the slice with a jump. This distinction is needed
when the frame varies.

For a frame covector $\eta$ define the two algebraic maps
$$
\begin{aligned}
 \mathsf P(\eta)v_1
    &=\big(m^{cd}\eta_c(v_1)_d,\ 
             \eta_c(v_1)_d-\eta_d(v_1)_c\big),\\
 \big(\mathsf J(\eta)(D,C)\big)_a
    &=\eta_a D+m^{cd}\eta_c C_{da}.
\end{aligned}
$$
Here $C$ is antisymmetric. Write $\eta_A^\mu=A^T dx^\mu$ and
$\mathcal P_A=\mathsf P(\eta_A^\mu)\partial_\mu$.
Multiplication gives
$$
 \mathsf J(\eta)\mathsf P(\zeta)v_1
  =m^{-1}(\eta,\zeta)v_1+\eta\,m^{-1}(\zeta,v_1)
                                      -\zeta\,m^{-1}(\eta,v_1).
 \tag{1}
$$
In particular $\mathsf J(\eta)\mathsf P(\eta)=m^{-1}(\eta,\eta)I_3$.
Polarizing yields
$\mathsf J(\eta_A^\mu)\partial_\mu\mathcal P_A=\square_A I_3$.
This retains the whole curl, with no gradient hypothesis on the input.

## 2. A derivation in physical space

Use dimensionless variables $(\sigma,z)$ for the test. Put
$$
 a_*=\Lambda^{00},\quad b_*^i=\Lambda^{0i}/a_*,
 \quad C_*=\big(b_*b_*^T-(\Lambda^{ij}/a_*)_{i,j=1,2}\big)^{1/2}.
$$
Here $a_*<0$, $b_*$ is a drift vector, and the positive symmetric
square root is smooth near $I_2$ by its power series. We have
$$
 \square_A=a_*\left((\partial_\sigma+b_*\cdot\nabla_z)^2
                 -\sum_{i,j}(C_*^2)_{ij}\partial_i\partial_j\right).
$$
In this calculation $\nabla_z$ is the Euclidean gradient.
Let $M(\sigma,z)$ be the normalized spherical mean on
$\mathbb S^2$ of $\psi(z+\sigma C_*\omega_{\rm sp})$,
where $\omega_{\rm sp}=(\omega_1,\omega_2)$.
For $\sigma>0$ the divergence theorem on the three-ball gives
$$
 \partial_\sigma(\sigma^2\partial_\sigma M)
      =\sigma^2\sum_{i,j}(C_*^2)_{ij}\partial_i\partial_j M .
$$
Indeed $4\pi\sigma^2\partial_\sigma M$ is the integral of the
Laplacian of $Y\mapsto\psi(z+C_*(Y_1,Y_2)^T)$ on the ball
of radius $\sigma$. Differentiate in the radius. Evenness of
$M$ gives the identity for negative $\sigma$ as well.
Thus $\sigma M$ solves the wave equation without drift.
Translating by $-\sigma b_*$ and projecting both hemispheres
onto the disk gives
$$
\begin{aligned}
 V(\sigma,z)&=\frac{\sigma}{a_*} M(\sigma,z-\sigma b_*)\\
 &=\frac{\sigma}{2\pi a_*}
       \int_{|Y|<1}\frac{\psi(z-\sigma b_*+\sigma C_*Y)}
                            {\sqrt{1-|Y|^2}}\,dY .
\end{aligned} \tag{2}
$$
In the second line $Y\in\mathbb R^2$. Each hemisphere contributes
the area factor $(1-|Y|^2)^{-1/2}$, and the combined weight
including $1/(2\pi)$ has integral one. The interior of the disk
contributes. We have $\square_A V=0$, $V(0)=0$ and
$\partial_\sigma V(0)=\psi/a_*$.

Choose a real smooth cutoff $\chi_0$ equal to one on $[-1,1]$
and supported in $(-2,2)$. Set
$$
\begin{aligned}
 W&=\iota\mathbf1_{\iota\sigma>0}\chi_0 V,\\
 \Psi_A&=-\iota\mathbf1_{\iota\sigma>0}a_*
  \big(2\chi_0'(\partial_\sigma+b_*\cdot\nabla_z)V+\chi_0''V\big),\\
 H_A&=-\mathsf J(A^T dW).
\end{aligned} \tag{3}
$$
The kernel $H_A$ is a linear map on the divergence and curl list.
The symbol $H_v$ for an inverse graph metric will be used only
with a slope as subscript. Dependence of the kernels on
$\iota,\psi,\chi_0$ is suppressed.

## 3. An identity for first derivatives

Use right trace minus left trace for $[\,\cdot\,]_0$.
On either orientation $[W]_0=0$, $[\partial_i W]_0=0$
and $[\partial_\sigma W]_0=\psi/a_*$. In particular the mixed
entries of $\Lambda$ contribute to the regular cutoff term
in (3) and give no delta. As distributions,
$$
\begin{aligned}
 \square_A W&=\delta_0(\sigma)\psi-\Psi_A,\\
 \partial_\mu\big(H_A\mathsf P(\eta_A^\mu)\big)
     &=(\Psi_A-\delta_0(\sigma)\psi)I_3,\\
 [H_A]_0&=-\frac{\psi}{a_*}\mathsf J(\eta_A^0),\qquad
 [H_A\mathsf P(\eta_A^0)]_0=-\psi I_3 .
\end{aligned} \tag{4}
$$
The second line follows from (1) and symmetry of the second
derivatives of $W$. The last line also follows directly from
$m^{-1}(\eta_A^0,\eta_A^0)=a_*$. In particular the sign of the
jump is the same for both choices of the active side.

Use the physical kernels
$$
 \Psi_{A,r}(h)=r^{-3}\Psi_A(h/r),\qquad H_{A,r}(h)=r^{-2}H_A(h/r).
$$
The extra $r$ in the second kernel pays for one derivative.
Writing $\partial_\mu^{\rm reg}$ for the piecewise derivative
in the dimensionless variables, we get
$$
 \partial_{h^\mu}H_{A,r}
  =r^{-3}(\partial_\mu^{\rm reg}H_A)(h/r)
     -\mathbf1_{\mu=0}r^{-2}\delta_0(\tau)
                      \frac{\psi(y/r)}{a_*}\mathsf J(\eta_A^0).
 \tag{5}
$$
Indeed $\delta_0(\tau/r)=r\delta_0(\tau)$. The regular piece is
bounded by $C r^{-3}$ on $|h|\le C_0r$, $0<\iota\tau<2r$,
and vanishes elsewhere for a fixed large $C_0$.

**Frozen identity.** Suppose $v_1$ is locally $C^1$ on the
active side up to the testing slice, with the supports inside
its domain. Then
$$
 P_r^\psi v_1(P)=
 \int\Psi_{A,r}(h)v_1(R)\,dR+
 \int H_{A,r}(h)\mathcal P_A v_1(R)\,dR . \tag{6}
$$
Here $dR=dt'\,dx'$ for $R=(t',x')$.
To see this directly, integrate the second term by parts on
$\iota\tau>0$. Its bulk term is the negative of the first by
(4). At $\tau=0$ the outward conormal is $-\iota\,dt'$.
The trace of $H_{A,r}\mathsf P(\eta_A^0)$ from the active
side is $-\iota r^{-2}\psi(y/r)I_3$. The two signs cancel,
giving the full spatial test on the left. Equivalently integrate
on $\iota\tau>\eta$ and send $\eta$ to zero by local continuity.
There is no factor of one half, derivative trace or norm of an
extension across the time face. This proves D01b (11).

## 4. Profiles and cancellation

All derivatives of fixed order in the nine entries of $A$,
in $z$ and in $\sigma$ on each closed side are uniformly
bounded for the corresponding smooth pieces of (3).
Differentiate (2) under a finite measure for $|\sigma|\le2$.
The supports in $z$ lie in one fixed ball. The factor
$\int\psi=0$ gives, on every time slice,
$$
 \int\Psi_A(\sigma,z)\,dz=0,\qquad
 \int H_A(\sigma,z)\,dz=0 . \tag{7}
$$
Indeed translations and averaging preserve the zero integral,
and derivatives in (3) preserve it, including each trace at zero.

Only $\Psi_A$ is used for the smooth chord profile. Define
$$
 K_A(\theta)=\Psi_A(A\theta). \tag{8}
$$
It is supported in $|\theta|\le H$, $\iota\theta^0\ge c>0$
uniformly after shrinking the matrix neighborhood, since
$1\le\iota\sigma\le2$ on the support of $\Psi_A$. Its full
integral is zero by change of variables with the constant
factor $|\det A|^{-1}$. There is no determinant in the
definition (8). All fixed parameter derivatives are uniformly
bounded in each fixed smooth norm. At $A=I_3$ the profile is
spatially even by symmetry of the disk and has zero spatial
integral at every time. For a general $A$, use (7) in the
original $(\sigma,z)$ variables before composing with $A$.

## 5. A tilted Fourier test

With spatial phase $e^{iz\cdot\xi}$, rotation on the sphere
reduces the average of $e^{i\sigma\omega_{\rm sp}\cdot C_*^T\xi}$
to $\tfrac12\int_{-1}^1 e^{i\sigma\Omega v}\,dv$,
$\Omega=|C_*^T\xi|$. The spatial Fourier transform of (2) is
$$
 \widehat V(\sigma,\xi)
    = e^{-i\sigma b_*\cdot\xi}\frac{\sin(\sigma\Omega)}{a_*\Omega}
                                               \widehat\psi(\xi).
$$
For $A=I_3+\kappa E_{01}$ with row zero, column one perturbed,
put $d=1-\kappa^2$. Then $a_*=-d$, $b_*=(-\kappa/d,0)$,
$\Omega^2=\xi_1^2/d^2+\xi_2^2/d$. The phase of the multiplier is
$+\kappa\sigma\xi_1/d$. The two null phases of the frozen
operator are $z\cdot\xi+\sigma(\kappa\xi_1/d\pm\Omega)$,
with the minus sign future directed in the flat limit.

Test $\Psi_A$ against either plane wave. In the spatial pairing
the multiplier is taken at $-\xi$, canceling the drift.
Relative to the spatial pairing with $\psi$, the remaining
time factor is
$$
 -\iota\int_{\iota\sigma>0}
 e^{\pm i\sigma\Omega}
 \left(2\chi_0'\cos(\sigma\Omega)
             +\chi_0''\frac{\sin(\sigma\Omega)}{\Omega}\right)d\sigma
 =-\iota\int_{\iota\sigma>0}\chi_0'\,d\sigma=1.
$$
Integrate once on $\chi_0''$ to get the middle expression.
The factor is continuous at $\Omega=0$. This verifies the
normalization at both time faces and tests the sign of the
mixed term independently of the jump calculation.
