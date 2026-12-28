# A17-01 · Differentiating the physical slope map

22 December 2026 · [Vertical waves](A17-01-rough.md) · [Flux comparison](A17-01-comparison.md) · [Result](A17-01.md)

Keep the open set and time interval of [the result](A17-01.md).
Write $\Phi(D)=d\phi[D]$, $A=A(q)=Q^{-1/2}\mathbf g^{-1}$,
$\mathcal T_D=\mathcal T_{D,0}$, $s=7/4$, $r=3/4$.

## First differential

For any whole segment $D+\theta H$, $0\le\theta\le1$ in
$\mathcal U$, we have the identity in $X_r$
$$
 \Phi(D+H)-\Phi(D)=\int_0^1\mathcal T_{D+\theta H}H\,d\theta .
 \tag{D1}
$$
First take smooth data. By [R1](A17-01-rough.md) the integrand
is continuous into $X_r$. On the blocks through $K$ use
[A15 (T6)](A15-01-tail.md) to replace each step $h=1/m$
by its left endpoint variation with error
$C_{K,\mathrm{seg}}h^{3/2}$. The full error on those
outputs vanishes as $m\to\infty$. This proves (D1)
on each finite output set and hence in $X_r$ by exhaustion.
Next smooth both endpoints with $S_j$. Their interpolants
converge uniformly in $\mathcal H^s$ along the segment,
which has positive distance from the complement of the
open set by compactness. The new segments lie in the same
set for large $j$. Their slopes at both endpoints converge
by A13 (2), and their integrands converge uniformly by (R1).
Indeed any contrary subsequence has a further one with
$\theta_j\to\theta$ and both backgrounds tending to
$D+\theta H$. This proves (D1) in general.

For $H\to0$ all the points of the shrinking segment tend to
$D$ uniformly. Consequently
$$
 \|\Phi(D+H)-\Phi(D)-\mathcal T_D H\|_{X_r}
 \le \|H\|_{\mathcal H^s}\sup_{0\le\theta\le1}
  \|\mathcal T_{D+\theta H}-\mathcal T_D\|_{\mathcal L(\mathcal H^s,X_r)}
       =o_D(\|H\|_{\mathcal H^s}). \tag{D2}
$$
This is continuous Fréchet differentiability.
Height differentiation into $X_{r+1}$ follows by the
ball primitive and spatial inversion in (R1). No rate
uniform over all base points was used.

## A consequence one can prove at order minus one

Keep the entire flux, including its time component. On
a smooth graph let $\mathcal S_D R=dY$ for zero height
and velocity at zero and
$$
 \partial_a(A^{ab}\partial_b Y)=-\partial_a R^a .
$$
Here $R^a$ denotes a flux distinct from the interval radius.
By [C5–C6](A17-01-comparison.md),
$\mathcal S_D:C_I L^2\to X_{-1}$ is bounded uniformly by
completion from smooth fluxes. We will use the following
continuity property on a bounded family $\mathcal B\subset
C_I L^2$ of fluxes with
$\sup_{R\in\mathcal B}\|(1-S_j)R\|_{C_I L^2}\to0$,
$$
 D_n\to D\text{ in }\mathcal U
 \quad\Longrightarrow\quad
 \sup_{R\in\mathcal B}\|(\mathcal S_{D_n}-\mathcal S_D)R\|_{X_{-1}}
     \longrightarrow0 . \tag{D3}
$$

To construct the extension and prove (D3), first compare
two smooth backgrounds tending to $D$. At fixed $j$
use $S_j R$ in (C5). The initial homogeneous state and the
jump states, expressed in ordinary height and velocity,
are bounded in $\mathcal H^r$ by a constant depending on $j$
and the bound of $\mathcal B$. Their differences go to zero
there uniformly in $R$ and the jump time. In fact the
jump height is $f=B^{-1}S_j R^0$ in $H^s$ and the velocity is
$$
 B^{-1}\partial_i(S_j R^i+\beta^i S_j R^0)
        +\beta^i\partial_i f\quad\text{in }H^r .
$$
The initial height is zero and the initial velocity in
the homogeneous part is $-B^{-1}S_j R^0(0)$ with $B$ evaluated
at zero. Use (P1)–(P2) and convergence of the coefficient
differences in $C_I H^s$. For ordinary gradient propagation
of the same data use (C7) at $a=-1$ from each starting time.
For changed data use A16 (1). Take the restricted output
suprema before integration as in (C6). The moving velocity
term $B^{-1}S_j R^0$ converges in $C_I L^2$ and hence in
$X_{-1}$. This argument first uses smooth time dependence
and passes by uniform approximation at fixed spatial cutoff.
For the remaining flux use (C6) and let $j$ increase.

A singleton $\{R\}$ has this tail property by compactness
of the time image. Thus every $\mathcal S_D R$ is defined
by a unique smooth approximation limit. The preceding proof
gives uniform convergence on $\mathcal B$ along these
approximations. Diagonal approximation in that supremum
gives (D3) for general sequences. The limit solves the
displayed equation with the prescribed ordinary traces by
the primitive argument of (R1), coefficient convergence
as multipliers on $H^{-1}$ and convergence of the flux.
Uniqueness follows for differences from (R3)–(R4).

For $D'=D+H$ in $\mathcal U$ the exact comparison (C2) gives
$$
 (\mathcal T_{D'}-\mathcal T_D)E
   =\mathcal S_{D'}\left((A(\Phi(D'))-A(\Phi(D)))\,\mathcal T_D E\right).
 \tag{D4}
$$
This also follows directly on rough graphs from the
equation and uniqueness. By (D2),
$$
 A(\Phi(D'))-A(\Phi(D))
    =D_q A(q)[\mathcal T_D H]+o_D(\|H\|_{\mathcal H^s})
         \quad\text{in }C_I H^r .
$$
Indeed the coefficient in the integral first-order formula
converges to $D_q A(q)$ with difference small in $C_I H^s$
by A13 (2) and smooth extension. Multiply by the increment
in $C_I H^r$ using (P1). After multiplying once more by
$\mathcal T_D E$ the remainder is small in $C_I L^2$
uniformly for unit $\mathcal H^s$ inputs by $H^r\subset L^4$.

The bilinear flux
$$
 R_D[H,E]^a
    =\left(D_q A^{ab}(q)[\mathcal T_D H]\right)(\mathcal T_D E)_b
$$
has the tail property of (D3) for both inputs in the
unit $\mathcal H^s$ ball at fixed $D$. Indeed use (H1) to
truncate each variation uniformly in $C_I H^r$, and truncate
the coefficient with its constant restored in $C_I L^\infty$
using the $H^s$ bound. The product errors vanish in $C_I L^2$
by the same $L^4$ estimate and the remaining product has
bounded spatial support in Fourier variables. Thus (D3)
replaces $\mathcal S_{D'}$ by $\mathcal S_D$ on the linear
term in (D4) with $o_D(\|H\|_{\mathcal H^s})$ error on that
input ball. This proves
$$
 \boxed{\displaystyle
 D^2\Phi(D)[H,E]=\mathcal S_D R_D[H,E],\qquad
 \|D^2\Phi(D)[H,E]\|_{X_{-1}}
      \lesssim \|q[H]\|_{H^r}\|q[E]\|_{H^r}.} \tag{D5}
$$
The flux varies continuously in bilinear operator norm
on $\mathcal H^s$ inputs into $C_I L^2$ by (R1) and (P1).
Apply the uniform bound (C6) to its change and (D3) to the
fixed flux family. This proves continuity of the second
Fréchet derivative into $X_{-1}$. Its symmetry also follows
from $A=D_q^2\sqrt Q$ in slope variables. The estimate extends
bilinearly to $\mathcal H^r$ directions by density. The
base-point topology throughout is $\mathcal H^s$.

The extension bound alone gives no uniform flux tail in
(D3) on the larger direction ball. On a smooth datum
$(0,v\chi)$ with $\chi=1$ near zero and small $v\ne0$
in $\mathcal U$, take
$H=E=(0,\lambda^{3/4}f(\lambda x))$ with fixed nonzero
compact smooth $f$. The $\mathcal H^r$ costs stay bounded.
At zero time, for large $\lambda$ the time flux is
$$
 R_D[H,E]^0(0)=-3v(1-v^2)^{-5/2}\lambda^{3/2}f^2(\lambda x).
$$
Indeed $A^{00}=-(1-v^2)^{-3/2}$ there on the support.
Its derivative in the velocity gives this coefficient.
The $L^2$ size is fixed while each fixed low cutoff tends
to zero by the $L^1$ size. This tests the flux argument only.
