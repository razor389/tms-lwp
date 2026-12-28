# D21c · Traces and the timelike margin

23 December 2026 · [Physical equation](D21-flux.md) · [Multipliers](D20-uniqueness.md) · [Contact example](D21-contact.md)

## 1. Recovering continuity before a lower bound on the margin

Consider one graph satisfying the bounded pair, almost
everywhere timelikeness and interior current assumptions
of D21a §1. No uniform positive margin is assumed here.
Work first on an interior cylinder, using smaller spatial
balls. Put $P=(v,z)=d\phi$, $A=1+|z|^2$, and
$$
 s_0=\frac v{\sqrt A},\qquad
 M=\frac v{\sqrt Q}=\frac{s_0}{\sqrt{1-s_0^2}},\qquad
 j=\frac z{\sqrt Q}.
$$
In distributions we have
$$
                  \partial_t z=\partial_x v,\qquad
                  \partial_t M=\operatorname{div} j . \tag{1}
$$
Thus $z$ is locally Lipschitz into $H^{1/3}$ by taking
a time primitive. Its bounded $H^{4/3}$ norm extends
to each time by weak compactness. Interpolation gives
continuity in every lower order, in particular in
$C^0_x$ by embedding at $7/6$.

For each ball with rational center and radius compactly
contained in the spatial domain, choose one nonnegative
smooth bump inside it of integral one. For these countably
many tests $\psi$, each $\int M\psi\,dx$ has a locally
absolutely continuous representative by (1). Take a common
full measure set of times on which the representatives are
given by the integrals, $Q>0$ spatially almost everywhere
and the trace bounds hold.

At any interior time, along such times tending to it,
$s_0$ has subsequential locally uniform limits by the
$H^{4/3}$ bound and spatial compactness. Two different
limits would have a fixed positive separation in one order
on a rational ball. For large indices the two sequences
would have the same separation there up to a factor two.
But $s\mapsto s/\sqrt{1-s^2}$ has derivative at least one
on $(-1,1)$. Thus the two momentum integrals against the
chosen bump would stay separated, contradicting (1).
This proves uniqueness of the limit even at saturation.
By approximation from the full measure set it gives
continuous $s_0$ and $v$, with $Q\ge0$ in the interior.

## 2. The solved equation also at contact

On an open cylinder where $Q$ stays positive with a
uniform margin, (1) and the spatial chain rule imply
$\partial_t M\in L^\infty_t H^{1/3}_{\rm loc}$.
Use $v=M\sqrt A/\sqrt{1+M^2}$ and the ordinary chain rule
in time, first in $L^2_{\rm loc}$, as in D20a §3.
For example the local momentum primitive is absolutely
continuous into $L^2$ and its values and $z$ are continuous
in $C^0_x$, so the averaged derivatives in difference
quotients converge uniformly. Solving the equation gives
$$
 \partial_t v=\mathcal B(P),\qquad
 \mathcal B(P)=
 \frac{2v z\cdot\partial_x v+
       (Q\delta^{ij}-z_i z_j)\partial_i z_j}{A}. \tag{2}
$$
Indeed $Q H^{00}=-A$, $QH^{0i}=v z_i$ and
$QH^{ij}=Q\delta^{ij}-z_i z_j$.

The expression on the right of (2) is defined throughout
the cylinder. It lies locally in $L^\infty_t H^{1/3}_x$
with bounds independent of $\inf Q$. Each coefficient
is smooth with bounded derivatives on bounded slope sets.
It has bounded supremum and spatial gradient in $L^3$.
Apply the multiplier bound D20a (4) after localization,
subtracting constants for Sobolev norms on the plane.
An $H^{4/3}$ slope has spatial gradient in $L^3$.

To extend (2) in distributions, fix almost every spatial
point. On its time line $z$ is absolutely continuous by
(1), $\mathcal B(P)$ is integrable, and $v$ is locally
absolutely continuous with derivative (2) on the strict
set. Use a countable cover by interior strict cylinders
and the continuous representatives above. The contact
set $\{Q=0\}$ has time measure zero on this line by Fubini.
Near a contact time $v$ has fixed sign $\sigma$. The
continuous function $v-\sigma\sqrt A$ vanishes on the
closed contact set. Its derivative off that set has
an integrable majorant. Hence it is absolutely continuous.
Indeed bound increments by the integral of the majorant,
splitting at the first and last zeros if the interval
meets the set. Thus (2) holds along almost every line
and hence on the full interior cylinder.

## 3. Time faces and a uniform modulus

On every smaller cylinder the right sides of (1) for
$z$ and (2) for $v$ remain bounded in $H^{1/3}$ up
to each included face by the hypotheses. A time
primitive therefore gives canonical traces
$$
\begin{aligned}
 P&\in {\rm Lip}_t H^{1/3}_{\rm loc}
                 \cap C_{\rm weak} H^{4/3}_{\rm loc},\\
 \phi[\,\cdot\,]&\in C_{\rm weak}\mathcal H^{7/3}_{\rm loc}
                 \cap C_t\mathcal H^{7/3-\epsilon}_{\rm loc}
                         \qquad(\epsilon>0).
\end{aligned} \tag{3}
$$
Here weak continuity is in time. To obtain it at each
order use uniqueness of every weak subsequential limit
by the lower trace, and for $\phi$ use $\partial_t\phi=v$.
The spatial derivative identity persists at every time.
In particular $\phi$ has a $C^1$ representative up to
one-sided time faces, and $Q\ge0$ everywhere. Estimates
on cylinders meeting the faces used only the top bound
there and current integrability in the interior.

For a spatial cutoff of $P$, let $M_0$ bound its
$H^{4/3}$ norm and $M_1$ its Lipschitz constant into
$H^{1/3}$. For $|t-t'|=h\le1$, spatial Bernstein and
Cauchy–Schwarz give the two bounds on the time difference,
$$
\begin{aligned}
 \|S_j\Delta_t P\|_\infty&\lesssim 2^{2j/3}h M_1,\\
 \|(1-S_j)\Delta_t P\|_\infty&\lesssim 2^{-j/3}M_0 .
\end{aligned}
$$
Here $P$ includes the cutoff. Choose $2^j\simeq h^{-1}$
for $h>0$. This gives a common modulus $C(M_0+M_1)h^{1/3}$.
For spatial increments of length $h$, the low part costs
$Ch2^{2j/3}M_0$ and the same high bound applies.
Consequently the slopes are locally $1/3$-Hölder in
spacetime. A point of strict timelikeness admits a
neighborhood with a uniform margin.

## 4. Integrability of the momentum at the faces

One can also bound the spatial mass of $M$ uniformly in
time on compact subcylinders, including at their faces.
Choose a smooth convex $\eta(s)\ge|s|$ agreeing with
$|s|$ for $|s|\ge1$ and $|\eta'|\le1$, for instance by
even compact mollification. Put
$$
 E=1+\eta(M),\qquad F=\eta'(M)j .
$$
In the interior,
$$
 \partial_t E-\operatorname{div}F
       =-\eta''(M)\partial_x M\cdot j=:\mathcal R,\qquad
 |F|\le E,\qquad |\mathcal R|\le C|\partial_x P|. \tag{4}
$$
In a strict neighborhood the identity follows by the
chain rules of §2. On $|M|\le1$, $Q=A/(1+M^2)\ge1/2$,
so the source bound uses only the slope bound and $\eta$.
On each open patch $\pm s_0>1/\sqrt2$ the two functions
are $1\pm M$ and $\pm j$ almost everywhere. There (4) is
linear by (1), with zero source. These neighborhoods cover
the cylinder. The inequality for $F$ follows from
$|j|=|z|\sqrt{1+M^2}/\sqrt A$.

On a ball with spatial clearance choose an interior
$L^1_x$ Lebesgue time of $E$ as start sufficiently close
to a time face. In either
orientation, test (4) against a smooth decreasing cutoff
of $|x-x_*|+l-r$, flat near the center. The boundary
term $\chi'(E-\iota F\cdot\omega)$ is nonpositive since
$\chi'\le0$ and $|F|\le E$. Thus the
mass in a shrinking smaller ball at almost every later
elapsed time is bounded by the initial mass on $B_r$
plus the integral of $|\mathcal R|$ on the cylinder.
For fixed cutoff this follows by taking a time primitive
of the tested equation. Choose the distance to the face
smaller than the spatial clearance, then exhaust the
interior times. A finite covering gives a local
$L^\infty_t L^1_x$ bound. Fatou and continuity of $s_0$
give the same bound for the function $|M|$ on every slice,
assigning infinity at $|s_0|=1$. In particular contact
has spatial measure zero at every time. No identification
of possible singular parts of weak measure limits is needed.
