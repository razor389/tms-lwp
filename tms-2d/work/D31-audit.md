# D31 · Recovery in a constant frame

23 December 2026 · [Question](D31.md) · [PDF](../review/D31.pdf#page=51) · [Reader](../review/D31.html#sec:frozen) · [Expanded TeX](../review/D31.tex) · [Next](D32.md)

## Scope and dependencies

[Proposition 15.1](../review/D31.pdf#page=51) establishes
[(14.13)](../review/D30.pdf#page=50) for any three-component
column locally $C^1$ on the chosen closed side. The source is
the signed divergence and the entire curl of the column in a
constant real frame $A$ near $I_3$. The testing matrix and
the integration measure are constant. The parameter is frozen
before differentiation. No background equation, graph norm,
propagation theorem, optical input or external paper is needed.

| Calculation | Location | Inputs |
|---|---|---|
| First order factorization (15.3)–(15.4) | [p. 51](../review/D31.pdf#page=51) | $m=\operatorname{diag}(-1,1,1)$, constant columns |
| Disk and its Cauchy traces (15.5)–(15.6) | [p. 52](../review/D31.pdf#page=52) | Completion of the square, divergence theorem on a three-ball |
| Scalar and source kernels, jumps (15.7)–(15.10) | [pp. 52–53](../review/D31.pdf#page=52) | Cutoff, (15.4), differentiation on the two sides |
| Both wave signs and a pure curl test | [p. 53](../review/D31.pdf#page=53) | Spatial pairing at $-\xi$, full curl |
| Spatial moments before and after composition | [p. 54](../review/D31.pdf#page=54) | (15.5), (15.7)–(15.8), affine cancellation |
| Parity obstruction for any scalar representation | [p. 55](../review/D31.pdf#page=55) | Test (15.2) on null columns and use Fourier decay |

For the constants fix the spatial test first and the smooth
time cutoff second. If $\psi$ is supported in the disk of
radius $R_0$, then both constructed kernels have
$|z|\le R_0+2(|\beta|+\|C_*\|)$, including all traces.
Shrink the closed matrix neighborhood so that $\theta=A^{-1}(\sigma,z)$
has $\iota\theta^0\ge1/2$ on the smooth profile. Choose $H_*$
for this box, $C_0$ for it and the displacement supports,
and $C_0c_*\le1/4$. For $0<r\le c_*|J|$, $t$ in the selected
closed half, the chosen side has available length at least
$|J|/2$. Both midpoint identities are valid on their own sides.
The bounds on any fixed number of derivatives include the nine
matrix entries. There is no derivative of a varying parameter
in the identity.

## Sign and trace checks

The dimensions in [D09a](D09-disk.md) are retained.
Let $\eta^\mu=A^Tdx^\mu$, $\Lambda=A m^{-1}A^T$,
$a_*=\Lambda^{00}<0$ and $\beta^i=\Lambda^{0i}/a_*$.
The drift in the argument of $\psi$ is $-\sigma\beta$.
For a real spatial frequency $\xi$, put
$\zeta=A^T(0,\xi)$, $\omega=|C_*\xi|$ and
$w=\widehat W(\sigma,-\xi)$, using the unitary spatial transform.
The two cross terms in
$$
 \mathsf J(\eta)\mathsf P(\zeta)v
 =m^{-1}(\eta,\zeta)v+\eta\,m^{-1}(\zeta,v)
                       -\zeta\,m^{-1}(\eta,v)
$$
cancel upon polarization. In the spatial pairing set
$H=\widehat{\mathsf H_A}(\sigma,-\xi)
=-\mathsf J(\eta^0)w'+i\mathsf J(\zeta)w$.
A direct multiplier check of all columns gives
$$
\begin{aligned}
 H'\mathsf P(\eta^0)-iH\mathsf P(\zeta)
 &=-a_*\big((\partial_\sigma-i\beta\cdot\xi)^2+\omega^2\big)w I_3\\
 &=\big(\widehat\Psi_A(\sigma,-\xi)-\delta_0(\sigma)
                         \widehat\psi(-\xi)\big) I_3 .
\end{aligned}
$$
This includes off-cone input and nonzero curl. The disk Fourier
factor is the characteristic function of a uniform coordinate
of the unit sphere, $\sin(\sigma\omega)/(\sigma\omega)$ with
limit one. The two hemispheres give a probability measure
on the entire disk. A boundary-circle average would already
give second moment $1/2$ in one direction in place of $1/3$.
In the pairing with either wave sign the drift cancels only
after reflecting the kernel frequency. For $A=I+\kappa E_{01}$
the phases are $z\cdot\xi+\sigma(\kappa\xi_1/(1-\kappa^2)\pm\omega)$.
The minus branch tends to the future convention $x\cdot\xi-t|\xi|$.
At $\xi=0$ the scalar multiplier test extends by continuity,
without dividing by $\widehat\psi(0)=0$.

**First failed shortcut.** Replacing the derivative of the
source kernel extended by zero by its bounded regular derivative
misses exactly the time delta in (15.10). The resulting two
bulk integrals would cancel for all columns. On the plane at
unit scale take $v=\rho(\sigma)(0,-\partial_2\partial_1\psi,
\partial_1^2\psi)^T$ as in §15.3. Then the last component
of the spatial test is $-\|\partial_1\psi\|_2^2$ for nonzero
real $\psi$, incompatible with this shortcut. This also rules
out dropping the curl. Using only the remote support box for
both kernels would miss this same example.

For $k\ge0$ and a spatial multi-index $\alpha$, repeated
distributional differentiation gives the full scaled formula
$$
\begin{aligned}
 \partial_\tau^k\partial_y^\alpha\mathsf H_{A,r}
  ={}&r^{-2-k-|\alpha|}
    (\partial_\sigma^k\partial_z^\alpha\mathsf H_A)_{\rm reg}(h/r)\\
     &+\sum_{j=0}^{k-1}r^{-2-j-|\alpha|}
        \delta_0^{(k-1-j)}(\tau)
       [\partial_\sigma^j\partial_z^\alpha\mathsf H_A]_0(y/r).
\end{aligned}
$$
The sum is empty at $k=0$. Differentiate the regular piece
once at each step and take its right-minus-left trace. For
$\Psi_{A,r}$ there are only ordinary derivatives with factor
$r^{-3-k-|\alpha|}$. The active value of
$\mathsf H_{A,r}\mathsf P(\eta^0)$ is
$-\iota r^{-2}\psi(y/r)I_3$. The outward conormal is
$-\iota\,d\tau$, giving the full trace on either side.
Integrating first on $\iota\tau>\epsilon$ needs no extension
of the column or trace of its derivatives.

Only the **contracted** jump $[\mathsf H_A\mathsf P(\eta^0)]_0$
is forced by (15.2). At unit scale test on arbitrary compactly
supported columns to recover the second line of (15.8). Comparing
surface measures forces (15.9) after contraction. To see the
freedom in the uncontracted jump, put
$$
 \mathsf B(\xi)(f,\Omega)=
    \xi_0\Omega_{12}+\xi_1\Omega_{20}+\xi_2\Omega_{01}.
$$
Then $\mathsf B(\xi)\mathsf P(\xi)=0$. Add to a row of
$\mathsf H_A$ the row $\mathsf B(A^T dU)$, where
$U=\iota\mathbf1_{\{\iota\sigma>0\}}\sigma\chi(\sigma)g_0(z)$
and $g_0$ is any smooth compactly supported spatial test within
the support allowance. The distributional divergence of this
row composed with the first order symbols vanishes by
polarization, while its jump is $g_0\mathsf B(\eta^0)$.
This leaves (15.2) unchanged. By (15.4) the symbol
$\mathsf P(\eta^0)$ has rank three in a four-dimensional
target. Thus $\mathsf B(\eta^0)$ spans its left nullspace.
For a perturbation preserving (15.12) too, take $g_0$ to
be a second spatial derivative of a bump.

## Which moment cancellations persist

The constructed pair (15.7) annihilates spatial affine
functions at every coordinate time and both traces. In
particular the regular derivatives used in (15.10) enjoy
the same cancellations. By moving derivatives onto polynomials,
$W$ annihilates all affine tests in spacetime, $\mathsf H_A$
all tests of total degree at most two, and
$\Psi_A-\delta_0\psi$ all tests up to degree three.
Only the scalar member is composed with $A$ in (15.13).
The profile $K_A$ has zero total integral. Its spatial slice
mass costs $O(|\ell|^2)$, and the odd part and first moment
cost $O(|\ell|)$, sharp by the shear test. Here $\ell^T$
is the spatial part of row zero of $A$. At zero tilt,
$z-\sigma\beta=Dw$ in the notation of §15.4, even if the
time column of $A$ has spatial entries.

For these particular kernels there is an exact criterion
for vanishing mass on every tilted slice. Put
$\lambda=A^{-T}(1,0,0)^T$. The one-dimensional Fourier
transform of the slice mass, apart from a nonzero normalization,
is the product
$$
 \widehat\psi(\tau\lambda_{\rm sp})\,L_A(\tau),\qquad
 L_A(\tau)=-\iota\int_{\iota\sigma>0}
 e^{-i\sigma\tau(\lambda_0+\beta\cdot\lambda_{\rm sp})}
 \left(2\chi'\cos(\sigma\omega_\tau)
        +\chi''\frac{\sin(\sigma\omega_\tau)}{\omega_\tau}\right)d\sigma ,
$$
where $\omega_\tau=|\tau|\,|C_*\lambda_{\rm sp}|$.
This follows by (15.7) and the change of variables
$(\sigma,z)=A\theta$. Integration by parts gives
$L_A(0)=-\iota\int_{\iota\sigma>0}\chi'=1$.
The restriction of $\widehat\psi$ to this line has an
everywhere convergent power series by compact support.
Hence slice mass vanishes identically exactly when that
restriction is zero. This includes $\ell=0$. For nonzero
tilt and a nonzero radial test the restriction cannot
vanish. A second derivative of a bump transverse to the
line gives a nonradial example where it does vanish.

The slice identities (15.12) depend on the construction.
For example one can add to $W$ a smooth bump in the remote
strip, subtract its wave operator from $\Psi_A$ and change
$\mathsf H_A$ according to (15.7). This preserves recovery
while changing coordinate slice moments. In contrast,
(15.16) uses only recovery on homogeneous null columns.
For nonzero even $\psi$ and nonzero time tilt it forbids
spatial evenness for **any** scalar representation of this
form. It does not exclude a matrix acting on the undifferentiated
column.

## Operator check at a fixed spatial input scale

For $\mathcal K_A$ equal to either uncomposed kernel $\Psi_A$ or
$\mathsf H_A$, take $d=0$ or $1$ respectively and set
$$
 T_{A,r}f(P)=\int r^{d-3}\mathcal K_A(h/r)f(P+h)\,dh .
$$
For a smooth spatial input block $f_\mu$ supported in a fixed
annulus dilated by $\mu$, $1\le p\le q\le\infty$,
$1\le p_x\le\infty$ and any integer $N\ge0$, the kernels give
$$
 \left\|\sup_A|T_{A,r}f_\mu|\right\|_{L^q_{J'}L^{p_x}_x}
 \lesssim_N
 r^{d+1/q-1/p}\min\{(r\mu)^2,(r\mu)^{-N}\}
 \|f_\mu\|_{L^p_J L^{p_x}_x}.
$$
This statement also holds for each fixed parameter derivative
of the kernels. At low frequency subtract the spatial affine
Taylor polynomial at the **input** time $t+\tau$. Equation
(15.12) and the integral remainder cost a factor $r^2$ on
second spatial derivatives. Their $L^{p_x}_x$ norm is bounded
by $C\mu^2$ times the input norm by scaling a smooth cutoff
equal to one on the input support. At high frequency write
$f_\mu=\mu^{-2k}(-\Delta_x)^k g_\mu$ for $2k\ge N$, using a
smooth inverse multiplier on the annulus with uniformly
bounded kernel in $L^1_x$. Integration by parts in space
costs $r^{-2k}$ and creates no boundary term.
For the unit ball one can use the low bound and the trivial
bound, without annular inversion.

In both estimates take the absolute kernel majorant uniformly
in $A$ before Minkowski in the spatial translations. For
the Taylor remainder these shifts are fractions of $y$,
independent of $A$. The remaining time kernel is bounded by
$C r^{d-1}\mathbf1_{\{0\le\iota\tau\le2r\}}$. Extend only the
input norm by zero. Young's inequality gives the displayed
power with time outermost. Continuity in the compact parameter
set allows the supremum to be taken over a countable dense
subset. There is no output projection, angular restriction,
sum over intervals or differentiation of a parameter chosen
at the center. This auxiliary estimate uses the original
coordinate slices. Applying the same spatial Taylor subtraction
to $K_A(s,w)$ after tilting would generally fail by (15.14).

## Review and handoff

Independent calculations checked the disk in physical space,
the tilted Fourier multiplier and the first order trace signs.
Two fresh manuscript reviews supported the recovery and parity
arguments. A further independent review checked the higher
distributional derivatives, the jump freedom, the slice mass
criterion and the spatial input estimate above. These are
internal checks. The distinction between moments of the
constructed kernels and the necessary parity obstruction
is essential to the conclusions.

The [local tests](../tools/check.py) check the two traces,
the shear moments and the full source multiplier on 216
columns in three frames and both time directions. The largest
numerical error was below $4.3\times10^{-10}$. These tests
check signs and scale factors only.

The next manuscript estimate is [(15.18)](../review/D31.pdf#page=55).
[D32](D32.md) must retain the time-row contribution of (15.10)
in changing the frame, then compare the coordinate convolution
with the average on the graph. The variable comparison, the
spacetime estimate for projected forms and the nonlinear
well-posedness argument remain to be written and verified.
