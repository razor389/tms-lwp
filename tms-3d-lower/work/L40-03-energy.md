# L40-03 · Independent audit of covariant propagation and comparison

26 December 2026 · [Question](L40.md) · [Calculation](L40-01-energy.md)
at $\mathtt{63B6986F62A9}$

**Finding.** I find (2) for the tensor system, (4) for the
scalar, (1) for the vertical equation and (15) for finite
differences supported. All use one lower threshold. In (2)
the interval of orders is open at both ends. This review
concerns the plane estimate. The transfer of its two different
trace sizes to the physical cover is a separate calculation.

Take L40-01 §1, with the original slices in the chart $C_p$,
$|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF$ a smooth L27 perturbation,
$Q=Q(p+C_p^Tq)\ge3Q_p/4$. Take $I=[-1,1]$, $K$ a subinterval
of either closed half, $h=|K|$, $\gamma=3/4$, $r=7/4$,
$b=A-1>\gamma$ finite. The smallness is on $H^r$ of $q(0)$,
as in L39. For $H=\mathbf g^{-1}$ use $T=-nHdt$,
$n=(-H^{00})^{-1/2}$, $\partial_t=nT+\beta_{\rm sh}$ with
$\beta_{\rm sh}^i=n^2 H^{0i}$, $n\,dt\,d\mu_g=\varrho\,dt\,dx$,
$\varrho=\sqrt{Q/Q_p}$. Positive component norms use $dt,dx$.
The bounds for $E_a$ and $\mathcal I(K)$ in L40-01 lines 40–47
follow from L31 at $a+1$ equal to $r,b+1$. In particular
$2\gamma-1=1/2$, and $\Delta^{-3}\|q(0)\|_{H^r}^6\le c^6$.
These bounds precede the new estimates.

## 1. Testing the tensor system independently

On the direct sum of exterior powers tensored with $N$
covector slots put $c(\xi)=\xi\wedge+\iota_{H\xi}$.
In a Lorentz orthonormal coframe, writing $\epsilon_a$ for
exterior multiplication and $\epsilon_a^*$ for its Euclidean
adjoint, the matrices are
$c^0=\epsilon_0-\epsilon_0^*$, $c^i=\epsilon_i+\epsilon_i^*$.
In the positive norm count each increasing exterior index list
once. Thus $A^a=-c^0c^a$ is symmetric with $A^0=1$ and
$(\sum_i v_i A^i)^2=|v|^2$. The time matrix has smallest
eigenvalue at least $e_0^0-(\sum_i(e_i^0)^2)^{1/2}$.
The difference of the two squares is $-H^{00}\ge1/2$
and $e$ is bounded. Tensoring with the identity preserves
this lower bound. The upper face is outgoing with positive
time matrix. For a homogeneous solution with frame coordinates
$w$, differentiation of $\varrho e_a^\alpha w^*A^a w$
and summation gives the frame equation paired with $w$ and
the coefficient $\varrho\operatorname{div}_{\mathbf g}e_a$.
All remaining frame terms cost $C_NB^2 |w|^2$ by L13, including
time. Spatial exhaustion costs a vanishing $O(R^{-1})$ times
the integrated squared norm. This proves two-sided energy
after smooth solvability. For the latter L13 gives smooth
frame convergence and the L39 symmetric cutoff argument
applies to this finite system after taking the square root
of the time matrix. The auxiliary high bounds on the fixed
graph need no uniformity.

For duality let $J_H$ denote the Gram matrix for the determinant
pairing on each exterior degree and the Lorentz pairing on
the remaining slots. The contraction identity gives
$c(\xi)^*J_H=J_H c(\xi)$ for real $\xi$. Metric compatibility
therefore gives for homogeneous $U,V$
$$
 \partial_\alpha\big(\varrho U^*J_H c(dx^\alpha)V\big)=0 .
$$
Using coordinate components and $C_t=\varrho J_H c(dt)$ gives
$S(t,s)^*C_t S(t,s)=C_s$. Since $c(dt)^2=H^{00}$ the inverse
exists, and the adjoint is $C_s S(s,t) C_t^{-1}$ as claimed.
For example, already on a plane $c^0$ is skew in the positive
product. Substituting that product for $J_H$ in this derivation
would change the time sign. Multiplication by $C_t^{\pm1}$
is bounded on $H^1$ by spatial derivatives in $L^3$ and
$\|f\|_6\lesssim\|\partial_xf\|_2$. The same applies to the
source matrix $c(dt)^{-1}$ and its coordinate adjoint.

## 2. One derivative and the frequency supremum

The compatibility $\mathbf D c=0$ as a bundle map gives
$$
 \mathscr D^2 U= \mathbf D^\alpha\mathbf D_\alpha U+
 \tfrac12 c(dx^\alpha)c(dx^\beta)
                    [\mathbf D_\alpha,\mathbf D_\beta]U .
$$
One can verify this in a parallel frame at the point by
splitting into symmetric and skew base indices. The Hessian
includes the connection in the new slot. For a homogeneous
solution this gives (3) by L26 eq:hi-columns with $W=U$,
using curvature in every slot, including
$\mathbf{Ric}=-\Theta H\Theta$. Solving for $\mathbf D_t U$
by $c(dt)^{-1}$ controls it by the spatial covariant rows.
For equivalence to $H^1$ the connection error is bounded by
$C_N E\|U\|_2^{1/10}\|\partial_x U\|_2^{9/10}$ since
$\|\mathbf\Gamma\|_{10/3}\lesssim E$ and $1/5+3/10=1/2$.
Young's inequality absorbs the gradient while allowing the
other constant to grow with $N$.

In the projected estimate for $w_A=U(e_A)$ the frame error
after inverse gradient at $\lambda=2^j$ costs
$C_N\lambda^{3a-1}\min(1,B^2/\lambda)V_*$. Indeed the product
uses spatial $L^3 L^6$ into $L^2$, or $L^\infty L^6$ into
$L^6$, with the full derivative bounds of L13 and L19.
The minimum costs $\min(h^a,\lambda^{-a})$ in $L^{1/a}$
up to constants since $\mathcal I(K)\le1$. This fits line
170 on both sides of $\lambda h=1$. The other term uses
L25 eq:cnt-finite for the actual one-forms $G_A$ including
all their divergence and curl, with the original transfer
for both branches. The ball uses $L^6$ and fixed convolution.
For the two graph entries use L28 eq:jac-block, first line.
With the shifts of eq:jac-shift, the extracted length
$h^{1/3+2/12}$ leaves exactly the kernel
$2^{-(\max(i,l,j)-\min(i,l,j))/12}$ since $7/(3\cdot28)=1/12$.
The $j$ sum costs $C(1+|i-l|)2^{-|i-l|/12}$, summable against
the two square envelopes. L16 applies to $G_A$ on each piece.
Cutting at increments of length plus mass $\tau_N$ costs at
most $2+(h+\mathcal I(K))/\tau_N$ pieces in both directions.
Take $C_N(\tau_N+\sqrt{\tau_N}E^2)$ sufficiently small for
absorption on each. This proves the $H^1$ bound with no
rank-dependent smallness assumption.

For a single input $P_k f$ and $j<k$ use a real smooth
enlarged annular identity $\widetilde P_k$ on its support.
The adjoint estimate gives
$\|\widetilde P_k S(t,s)^*P_j\|_{2\to2}\lesssim_N2^{j-k}$.
For $j>k$ the forward bound gives $2^{k-j}$. This permits
the supremum in time **before** convolving with
$2^{\beta(j-k)-|j-k|}$ and includes the ball. As a sequence
test, the forward bound alone would send an input unit
mass at $k$ to a majorant with square norm at least $\sqrt k$
at $\beta=0$. The adjoint cures this particular loss.
At $\beta=\pm1$ one tail of the new kernel would still be
constant. These tests concern the estimates used for summation.
The same two bounds apply to the injection matrix by the
multiplier test. Integrate from $t_0$ to $t$ with this matrix
on the source, reversing orientation on the other side.
Restrict each impulse before using Minkowski. This proves (2).

## 3. Real orders of the scalar gradient

Use $m=\lfloor b\rfloor$, $\beta=b-m$, $D=(H^{00})^{-1}\square_{\mathbf g}$,
$z=dy$ with $Dy=0$. For $m=0$ (2) applies directly by
closure and zero divergence. For $m\ge1$, the curl of the
outer derivative in $\mathbf D^m z$ is curvature on
$\mathbf D^{m-1}z$. For divergence start with
$\square_{\mathbf g} z=\mathbf{Ric}\cdot z$. Commuting
the remaining derivatives by L26 eq:hi-slot distributes
$m-1$ derivatives on two second forms and $z$ in total.
Each Christoffel factor adds one differentiated $q$.
The solved time rows preserve that count and give (5).
There is no differentiation of a frame on this source.

For (6) my slice calculation with top frequency $L=2^k$
gives the following powers before the two sums in $H_k$.
$$
 \begin{array}{c|c|c}
  \text{highest input} & \text{power before lower sums}
    & \text{lower sums}\\ \hline
  z & L^{\beta+m-1-b}M_b & L H_k(x)^2\\
  q & L^{\beta+m-b-1}E_b & L H_k(x)H_k(u)
 \end{array}
$$
This uses two lower differentiated graph factors in the
first case, one and the undifferentiated wave in the second.
Even if the largest indices nearly cancel, the full
$L^\beta$ weight suffices by the upper support bound.
The $H_k$ kernels sum in squares. Constants and smooth
coefficients of $q$ can be restored afterwards on $H^\beta$
or $X_\beta$ by the two-sided multiplier proof in §2.

For the terms of order $m$ containing a differentiated graph
factor, conversion from a uniform $L^2$ estimate below $C_mL$
to the block path costs at most $C_m\sqrt{1+k}L^\beta$.
With $z$ highest and an allowance of $1/8$ on its input
the remaining power is $-1+3/4+1/8=-1/8$.
With $q$ highest the power is $-1+3/4=-1/4$.
Hence the cost is summable even at integer $b$. The spatial
derivative slots recover the leading derivatives of every
component of $z$. Interpolate $X_{b-1/8}$ between $X_b$
and $X_\gamma$ by Hölder on the dyadic sequence.
After absorption, (2) and (6) leave an integral of the prefix
norm against $C_bB^2$ plus $C_b E_b\|B\|_2\|Z\|_2$.
L39 eq:st-free supplies $Z$ at lower order on each half.
This gives (4) by Gronwall. The impulses for $Dy$ have
zero height and velocity $Dy$ at their starting time since
the normalized second time coefficient is one. This order
of argument avoids a source time derivative.

## 4. Vertical transfer and finite increments

For (7) the ambient unit squares give
$1+c'_j=\nu\cdot\nu_j$ and
$\nu_j\cdot D\nu_j=-A^{\alpha\beta}\partial_\alpha\nu_j
\cdot\partial_\beta\nu_j$.
Thus using the signed Jacobi equation on $\nu$ gives exactly
the displayed $\mathcal B_j$ and the positive commutator
$c'_j[D,P_j]y$ on the remainder side. The full momentum
$-a_qH^{0\beta}\partial_\beta v$ would have a time commutator
under direct projection. This identity accounts for it.
The lower inverse and (8) are L39 §4 and eq:st-free.

* In (9) a high coefficient meets a lower sum with power
  $3/2-\gamma=3/4$. Even at the stated $b+3/4$ on the
  coefficient the output convolution $2^{-b(k-l)}$ for
  $l\le k+C$ suffices. At $j$ the tail $f_j$ gains
  $\lambda^{-1}$ at $b$ and $\lambda^{-1/4}$ at $b+3/4$
  by interpolation with $b+1$. Thus (10) uses only a
  single $E_b$. For (11) the two gains in the term with
  $(dc'_j)P_j y$ are $\lambda^{-\rho}$ and
  $\lambda^{-1/4+\eta-\rho}$ by placing $P_j y$ in the
  two multiplier norms. Both sum for the stated $\eta$.
  The ball uses $P_0 y$ bounded by the $L^6$ representative.
  Young's inequality permits high inversion with (8)
  on the lower terms. The same rule applied to $v\,da_q$
  and its reciprocal proves the asserted derivative conversions.
* For (12), low coefficients see only input near $j$ because
  $\mathsf S_j$ is constant below its transition.
  The kernel moment therefore gives
  $\lambda^b\lambda^{-1/2}B\lambda^{1-b}M_b$.
  Comparable coefficients give
  $\lambda^b\lambda^{-1-b} E_b\lambda^{3/2}Z$.
  The separated high terms use the tails
  $\sum_{l>j+6}\mu_l^{1/2-b}$ and
  $\sum_{l>j+6}\mu_l^{-1}$ on the two sides of the projection.
  Both fit (12) even for output zero.
* For (13), $A^{00}=1$ and $DF=0$ give
  $Dq_\alpha=-(\partial_\alpha A^{\mu\nu})\partial_\mu q_\nu$.
  Above $j+5$ the projection of this product has the same
  comparable return as in (12). Below it L39 eq:st-coeff
  gives the derivative supremum. Thus $D\nu_j$ costs
  $C_b\sqrt\lambda B E_b$ including the chain rule terms.
  Multiplication by $f_j$ gains at least $\lambda^{-\rho}$
  in the pair of estimates at $b,\gamma$.
  The remaining truncated derivative gives $\sqrt\lambda B_j$.
  In $dc'_j$ the return tail costs
  $C_bE_b\sum_{k\ge j+2}\mu_k^{-1/2}B_k
  \lesssim_b E_b\lambda^{-1/2}B_j$.
* In (14) the square defining $c'_j$ permits one supremum
  $\lambda^{-1/2}B_j$. Multiplying by (12) leaves the
  summable extra gains $\lambda^{-\rho},\lambda^{-1/4}$.
  The low portions in L39 eq:st-split keep $B^2 M_b$.
  The high ones give $E_b\sum_j\widehat B_j u_j\lesssim E_bBZ$
  with the separate ball height term $E_b BM$. Apply (9)
  to the exterior $A$ using the same estimates at $\gamma$.
  This verifies the linear dependence on $E_b$. Inverting
  $\mathcal P$ on $Dy$ slice by slice and using (8) and
  (4) leaves the stated Gronwall term. This proves (1).

For (15) choose the common smooth pair first. L27 at
sufficiently high order supplies the bounded coefficients
for the L29 symmetric energy through $k=\lceil b\rceil+4$.
A segment step $\delta$ thus costs $O_{\rm pair}(\delta)$
there, including the time derivative one order lower.
Both differentiated and undifferentiated differences fit the
Taylor remainder in $H^b$ after the divergence. The sum of
the quadratic errors tends to zero before any rough limit.
At the threshold boundary one can use a smaller common
constant or compatible contractions of the traces.
L31 gives passage on finite output lists before increasing
the list.

On the zero perturbation of the common plane, take a smooth
half-wave bump in an annulus of fixed relative width and a
cap of radius $\theta$ with unit $L^2$ gradient. The square
root of its Fourier volume is comparable to
$\lambda^{3/2}\theta$. For a future bump at $x=t\omega_0$
the residual phase is bounded by $C|t|\lambda\theta^2$.
The time component retains the peak for sufficiently small
values of this product. Complex conjugation gives the reverse
sign with reflected cap. This agrees with the plane test of
L40-01 and does not require a curved packet approximation.

I find no unsupported inference in the asserted plane
bounds. The first additional estimate for (L40.1) is the
control on the L39 groups $D'$ of the products
$$
 \left(\sum_{D'}\left(
    \sum_i \|E_{D'}^i\|_{H^A}\,
    \|E_{D'}^1-E_{D'}^0\|_{H^\gamma}
 \right)^2\right)^{1/2}
 \lesssim_{M,q_0,A} M_A\|D_*\|_{H^\gamma}.
$$
A fixed profile differentiated more than $A$ times in
the high-output estimate and a bound on the nonzero planes
would suffice together with the separate low comparison.
This line lies outside the plane calculation. No unrestricted
endpoint result follows from this audit.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Question](L40.md) | (L40.1) | 106394EE7625 |
| [Calculation](L40-01-energy.md) | §§1–5, (1)–(15) | 63B6986F62A9 |
| [Conventions](../notes/notation.md) | Geometry, blocks and signs | F19C3033D2F3 |
| [Frame](../tex/frame.tex) | eq:frame-symbols, eq:frame-main | B24472725A08 |
| [Energy](../tex/current.tex) | eq:cur-energy | 726E074326D3 |
| [Frame derivatives](../tex/propagation.tex) | eq:pr-coeff and proof | 38C7D1A39BB5 |
| [Counting](../tex/counting.tex) | eq:cnt-finite | 4B6C648D4DDB |
| [Higher energy](../tex/higher.tex) | eq:hi-slot, eq:hi-columns, §4 | A0BFF4CCCF0C |
| [Construction](../tex/construction.tex) | eq:sm-common | CF0679C22C1B |
| [Jacobi forcing](../tex/jacobi.tex) | eq:jac-block, eq:jac-shift, Lemma 2 | 6EC8BB96984C |
| [Comparison](../tex/comparison.tex) | §2, eq:cmp-solved | 55FF8359763C |
| [Completion](../tex/completion.tex) | eq:lim-regularity, eq:lim-mass | 7E3A111AEA50 |
| [Stability](../tex/stability.tex) | eq:st-free, eq:st-coeff, eq:st-split, eq:st-absorb, §§4–6 | 8EB95FB7CF9D |
