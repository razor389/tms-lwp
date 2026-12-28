# L16-02b · How much the slope norm can grow

25 December 2026 · Supplement to [Lemma 2](../tex/current.tex)
· [Question](L16.md)

This is a separate test of the stronger estimate in (3.2).
Use the chart, constants, regularity and notation of Section 1
of the manuscript. For each admissible $p$, each sufficiently
small $\alpha>0$ and either traversal, we test whether exact
graphs with $E\simeq\alpha$ on an interval of fixed positive
length can satisfy
$$
 \|q(t)\|_2-\|q(0)\|_2\gtrsim
          \alpha(|p|+\alpha)\|q(0)\|_2 .                         \tag{S1}
$$
All constants can depend on the fixed profiles and the
plane bounds, uniformly as $p\to0$. This concerns Euclidean
norms in $dx$ and the perturbation $q=dF$.

## A derivative at the face

Put $\ell=(\kappa,r)$, $q=(b_*,v)$ in time and space components.
Write $D=\operatorname{div}_x v$, $A=\partial_x v$,
$f=\partial_x b_*$. Then $A$ is symmetric. By the solved row set
$$
 N=\partial_t b_*-D
 =-\frac{(H^{ij}+H^{00}\delta^{ij})A_{ij}+2H^{0i}f_i}{H^{00}},
 \qquad
 \frac{d}{dt}\frac{\|q(t)\|_2^2}{2}=\int b_* N\,dx .              \tag{S2}
$$
The two linear terms cancel after spatial integration by parts
since $\partial_t v=f$. The calculation uses the fixed graph
coordinates and retains the shift through $H^{0i}$.

To first order $H=m^{-1}-\ell^\sharp\otimes q^\sharp
-q^\sharp\otimes\ell^\sharp+O(|q|^2)$ with flat sharps. For
$p=0$, $H=m^{-1}-q^\sharp\otimes q^\sharp/(1+m^{-1}(q,q))$.
Taylor expansion gives
$$
 \begin{aligned}
 N_2&=-2\kappa b_*D+2\kappa v\cdot f
                      +2b_*r\cdot f-2r\cdot Av,\\
 N_{3,0}&=-b_*^2 D+2b_* v\cdot f-v\cdot Av,\\
 |N-N_2-N_{3,0}|&\lesssim (|p|+|q|)|q|^2 |\partial_xq| .
 \end{aligned}                                                     \tag{S3}
$$
Indeed $N$ is linear in $\partial_x q$ with coefficients
smooth on the common ball. The difference of the quadratic
Taylor coefficients at $\ell$ and zero is $O(|p|)$ by
$|\ell|\lesssim |p|$ and smoothness. Equivalently interpolate
$\ell$ to zero directly in the normalized metric on the ball.

For $q(0)=\alpha(B_*,V)$ with $V$ a gradient and both entries
uniformly Schwartz, (S2) at zero is
$$
 \begin{gathered}
 \alpha^3 C_3+\alpha^4 C_4+O(\alpha^4(|p|+\alpha)),\\
 \begin{aligned}
 C_3&=-3\kappa\int B_*^2\operatorname{div} V\,dx+
                    \int |V|^2 r\cdot\partial_x B_*\,dx,\\
 C_4&=-\tfrac53\int B_*^3\operatorname{div}V\,dx
                -\int B_* V\cdot(\partial_x V)V\,dx .
 \end{aligned}
 \end{gathered}                                                     \tag{S4}
$$
Here $\int B_*^2 r\cdot\partial_x B_*\,dx=0$ and
$2(\partial_x V)V=\partial_x |V|^2$. The terms involving
$V\cdot\partial_x B_*$ integrate against derivatives of
$B_*^2$ and $B_*^3$, respectively.

## Two choices of data

Let $\psi$ be a nonzero nonnegative real radial Schwartz
function with Fourier support inside the ball of radius $1/4$,
for example the square of a nonzero real radial Schwartz
function of half this bandwidth. Fix $\epsilon>0$ small
depending only on $\psi$. Let $\sigma=1$ for forward and
$\sigma=-1$ for backward traversal.

1. If $|\kappa|+\alpha\ge |r|$, take $B_*=\tau\psi$,
   $V=\sigma\tau\epsilon\partial_x\psi$, with $\tau=\pm1$
   chosen to give $\tau\kappa=|\kappa|$. By parity the spatial
   tilt term vanishes. Integration by parts yields
   $$
    \sigma C_3=6\epsilon|\kappa|\int\psi|\partial_x\psi|^2\,dx,
    \qquad
    \sigma C_4=5\epsilon\int\psi^2|\partial_x\psi|^2\,dx
                        +O_\psi(\epsilon^3).
   $$
   Both integrals are strictly positive, so the fourth order
   term supplies a lower bound even on the horizontal plane.
2. If $|r|>|\kappa|+\alpha$, set $\omega=r/|r|$,
   $W=|\partial_x\psi|^2$, $B_*=-\sigma\partial_\omega W$
   and $V=\pm\partial_x\psi$. The spatial term in
   $\sigma C_3$ equals
   $|r|\int|\partial_\omega W|^2\,dx$ by integration by parts.
   The integral is positive and independent of the direction,
   since $W$ is nonconstant and radial. Choose the sign of $V$
   to make the other term nonnegative. Both terms in $C_4$
   vanish by oddness of $B_*$ and $V$.

Thus for either choice $\sigma$ times (S2) at zero is at
least $c_*\alpha^3(|p|+\alpha)$ after decreasing the
threshold for $\alpha$, since $|\ell|\simeq|p|$.

## An interval independent of the parameters

The data are compatible with Fourier radius one, uniformly
in direction. The construction in [the frame estimate,
Section 3.1](../tex/frame.tex) gives exact smooth graphs on
$|t|\le(\log2)/2$, $Q\ge Q_p/2$. The coefficient bounds and
the flat linear group there are uniform for the present plane
family. The series yields $\sup_t\|q(t)\|_{H^k}\lesssim_k\alpha$
for fixed $k$ and the solved row gives the same estimate for
$\partial_t q$. In (S2), write $N=L^i(q)\partial_i q$.
Directly from the metric, $|L^i|\lesssim\delta_p$ and
$|\partial_q L^i|\lesssim |p|+\alpha$. The solved row and
Sobolev give
$$
 \|N(t)\|_2+\|\partial_t N(t)\|_2\lesssim
       \alpha^2(|p|+\alpha),\qquad
 \left|\partial_t\int b_* N\,dx\right|
       \lesssim \alpha^3(|p|+\alpha).                             \tag{S5}
$$
Consequently the lower bound persists up to a factor two
for $0\le\sigma t\le t_*$ with fixed $t_*>0$. Integrate and
divide by $\|q(\sigma t_*)\|_2+\|q(0)\|_2\lesssim\alpha$.
This yields (S1) at $t=\sigma t_*$. The initial norm is
comparable to $\alpha$ in both cases. The joint dependence on
$E$ and $p$ in the second line of (3.2) is therefore sharp
up to constants. No frequency propagation result is used.

| Local input | Locator | SHA-256 prefix |
|---|---|---|
| [Conventions](../notes/notation.md) | Chart | F19C3033D2F3 |
| [Frame](../tex/frame.tex) | eq:frame-solved, sec:frame-series | B24472725A08 |
| [Current](../tex/current.tex) | eq:cur-slope | 726E074326D3 |
