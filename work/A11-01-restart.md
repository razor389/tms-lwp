# A11-01 · Restart on the open set

21 December 2026 · [Card](A11.md) · [Local comparison](A11-01-local.md) · [Result](A11-01.md)

Put $I=[-1,1]$, $s=7/4$, $\mathcal H^l=H^{l+1}_x\times H^l_x$,
$r[D]=(f_1,\partial_x f_0)$ for $D=(f_0,f_1)$ and
$e(D)=\|r[D]\|_{H^s}$. Use the **open** set
$\mathcal B_\delta=\{D\in\mathcal H^s:e(D)<\delta\}$
of [A10](A10-01.md), with $|p|\le A_1$,
$Q_p=1+m^{-1}(p,p)\ge q_1>0$, $m=\operatorname{diag}(-1,1,1,1)$.
Use real data in the original harmonic graph coordinates. Write
$$
 \phi_D(t,x)=p_0t+p_{\rm sp}\cdot x+f_D(t,x),\qquad
 \mathcal S_t^pD=(f_D(t),\partial_t f_D(t)).
$$
The state stores the derivative in increasing graph time even
when following the solution backwards. An exterior constant can
be added to $\phi_D$ and is never put in the global Sobolev state.

## Identity on the entire overlap

For every $h\in I$ with $D,\mathcal S_h^pD\in\mathcal B_\delta$,
$$
 \boxed{\displaystyle
 \mathcal S_a^p(\mathcal S_h^pD)=\mathcal S_{h+a}^pD
       \quad\text{for all }a\in J_h=I\cap(I-h).} \tag{R1}
$$
Here $0\in J_h$ and $J_h$ is a closed interval. The equality
holds as continuous paths there in $\mathcal H^s$, also in
$\mathcal H^l$ if $D\in\mathcal H^l$ for real $l\ge s$.

Take smooth Sobolev data $D_j\to D$ strongly in $\mathcal H^l$.
By [A10 strong approximation](A10-01.md) the smooth states
$\mathcal S_b^pD_j$ converge in $C_I\mathcal H^l$.
For fixed $h$ set $\eta=\delta-\max(e(D),e(\mathcal S_h^pD))>0$.
Eventually both smooth input sizes are below $\delta-\eta/2$.
On $J_h$ compare the two smooth graphs
$$
 \phi_{D_j}(h+a,x)-p_0 h,\qquad
 p_0a+p_{\rm sp}\cdot x+f_{\mathcal S_h^p D_j}(a,x).
$$
They have identical full data at $a=0$. The first subtraction
removes precisely the height offset of the affine plane.
Both have positive timelike margins and solve the same autonomous
equation. Apply [A9 (C1)–(C5)](A9-01-cones.md) to a compact
shrinking cone of initial radius greater than $|a|$ about each
observation point. The graph-dependent comparison constant
multiplies zero data. The argument works with either sign of $a$,
including at the ends of $I$ by the one-sided smooth traces.
Thus (R1) holds for $D_j$ on $J_h$.

Now the sequence of **restarted data** $\mathcal S_h^pD_j$
is itself smooth and converges strongly in $\mathcal H^l$ to
$\mathcal S_h^pD$. Use A10 once more on precisely this sequence.
Its solutions converge on $I$, while the translated original
solutions converge on $J_h$. This proves (R1) without any
uniqueness input for rough graphs. There is no requirement
that every intervening state be in $\mathcal B_\delta$.

The same passage is uniform for $h$ in a compact subset of
$\{h\in I:e(\mathcal S_h^pD)<\delta\}$. The minimum margin is
positive there. If uniform convergence of restarted solutions
failed, take $h_j\to h$ on a subsequence. The two sequences
$\mathcal S_{h_j}^pD_j$ and $\mathcal S_{h_j}^pD$ converge to
the same state by uniform convergence and continuity. A10
then gives the same limit in $C_I\mathcal H^l$ for both restarts.
In particular $\mathcal S_{-h}^p\mathcal S_h^pD=D$ under (R1).

## A uniform interior range and the energy norm

Let $K\ge1$ depend only on the plane bounds and profiles, with
$\sup_{a\in I} e(\mathcal S_a^p D)\le K e(D)$ by A10 (1)–(2).
Then
$$
 e(D)<\varepsilon_*=\delta/(2K)
   \quad\Longrightarrow\quad
 \sup_{a\in I}e(\mathcal S_a^pD)<\delta/2 . \tag{R2}
$$
For any fixed $D\in\mathcal B_\delta$, continuity at zero
alone puts $\mathcal S_b^p D$ in the open set for all sufficiently
small $|b|$, with size of the time neighborhood allowed to depend
on $D$. For an initial state satisfying $e(D)<\varepsilon_*$
all $|b|\le1$ work for this step from $D$.

For an open ball $U$ let $\mathcal H^0(U)=H^1(U)\times L^2(U)$
with the ordinary integral norm in $dx$ and positive component
squares. On the whole space and for two inputs in $\mathcal B_\delta$
at the same $p$, [A10 (3)](A10-01.md) implies
$$
 \sup_{a\in I}\|\mathcal S_a^pD^1-\mathcal S_a^pD^0\|_{\mathcal H^0}
 \le C\|D^1-D^0\|_{\mathcal H^0}. \tag{R3}
$$
For $B_L=B(x_*,L)$ and $|a|\le1$, $|a|<L$, [A10 (4)](A10-01.md)
likewise gives
$$
 \|\mathcal S_a^pD^1-\mathcal S_a^pD^0\|_{\mathcal H^0(B_{L-|a|})}
 \le C\|D^1-D^0\|_{\mathcal H^0(B_L)} . \tag{R4}
$$
Indeed the plane parts cancel, the fixed positive slope norm
is uniformly equivalent to the component norm and the height
estimate adds the initial $L^2$ difference with coefficient one.
The constant is independent of center, radius and higher norms.
Thus if $E(a)$ stays in $\mathcal B_\delta$ and is continuous
only in $\mathcal H^0$, and $b(a)\in I$ is continuous, then
$\mathcal S_{b(a)}^pE(a)$ is continuous in $\mathcal H^0$.
Use (R3) for the input change and then time continuity at the
fixed limiting state. This statement concerns a path in the
open strong domain and asserts no extension to all energy data.
