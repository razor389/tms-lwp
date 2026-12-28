# D10d · The optimal measure of observation times

22 December 2026 · [Statement](D10-oneforms.md) · [Current](D08-current.md)

## 1. Matching lower bound on each graph

Assume D10a (1) with its smallness thresholds and fix
$Q_{\rm out}\ne0$ as there. For
any closed subinterval $K\subset I$ and any finite positive
Borel measure $\mu$ supported on $K$, we claim
$$
 \sup_{\substack{G=dz,\ \square_{\mathbf g}z=0\\
                         \mathcal E_K(G)>0}}
 \frac{\|Q_\lambda G\|_{L^4(d\mu)L^\infty_x}}{\mathcal E_K(G)}
       \simeq_Q \lambda\, m_r(\mu)^{1/4},
 \qquad m_r(\mu)=\sup_s\mu([s,s+r]).
 \tag{1}
$$
It suffices to use smooth real scalar waves on $I$ of finite
gradient energy. D10a (4) proves the upper bound even for
general one-forms with nonzero source. We prove the converse
on each given graph with uniform constants.

Choose a real Schwartz function $V$ with $\|V\|_2=1$ and
$c_Q=\|Q_{\rm out}(D_x)V\|_\infty>0$. Take smooth frequency
data in a ball where the symbol is nonzero and add their
reflected conjugates on a disjoint ball, then normalize.
Set $V_\lambda(x)=\lambda V(\lambda x)$. At any chosen
time $s\in K$ solve the homogeneous scalar wave on $I$
with data $(0,V_\lambda)$ at $s$. Existence in the smooth
class is detailed in §2. The current D08c (1) gives
$$
 1\le\mathcal E_K(dz)=\sup_K\|dz(t)\|_2\le C .
$$

Compare with the function $z_1(t,x)=(t-s)V_\lambda(x)$.
It has the same data. Since the graph coordinates are
harmonic and $H_q=\mathbf g^{-1}$ is uniformly bounded,
$$
 \|\square_{\mathbf g} z_1(t)\|_2
 =\|2H_q^{0i}\partial_i V_\lambda
               +(t-s)H_q^{ij}\partial_{ij} V_\lambda\|_2
 \le C_Q(\lambda+|t-s|\lambda^2).
$$
In particular no derivative of a metric coefficient enters.
For $0<c\le1$ apply D08c (1) to $d(z-z_1)$ on
$I\cap[s-cr,s+cr]$ with zero trace at $s$. We obtain
$$
 \sup_{|t-s|\le cr,\ t\in I}\|d(z-z_1)(t)\|_2\le C_Q c .
$$
The $L^2$ to $L^\infty$ cost of the output projection
is $C_Q\lambda$. Choose $c>0$ small, depending only on
the uniform constants and test, to deduce
$$
 \|Q_\lambda\partial_t z(t)\|_\infty\ge c_Q\lambda/2
    \qquad (t\in I,\ |t-s|\le cr). \tag{2}
$$
Indeed $\partial_t z_1=V_\lambda$ has projected supremum
$c_Q\lambda$.

For nonzero $\mu$, choose a closed interval of length $r$
carrying at least $m_r(\mu)/2$. Cover it by at most
$\lceil1/c\rceil$ intervals of length at most $cr$ and take
one with largest mass. Choose $s$ in its intersection with
$K$. Every time in that intersection lies within $cr$ of
$s$. Equation (2) gives the lower bound in (1), including
atoms and observation at a face. For $\mu=0$ both sides
vanish. In particular for $d\mu=\mathbf1_D\,dt$ the exact
order is $\lambda\sup_s |D\cap[s,s+r]|^{1/4}$ for every
measurable $D$, where we use essential values for $dt$.

## 2. Smooth waves on a fixed background

We record the qualitative construction used above so the
lower bound needs no input about propagation of the graph
from rough data. All higher-norm constants in this section
are allowed to depend on the individual smooth graph.
Write $U=(z_t,\partial_1z,\partial_2z)^T$ and $H=H_q$.
The system $\partial_t U=A^i\partial_i U$ has matrices
$$
 A^i=
 \begin{pmatrix}
 -2H^{0i}/H^{00}&-H^{ij}/H^{00}\\
 \delta_k^i&0
 \end{pmatrix},\qquad
 S=\operatorname{diag}(-H^{00},(H^{kj})_{k,j=1,2}).
$$
The spatial block is taken from the inverse spacetime
metric. The matrices $SA^i$ are symmetric and $S$ is
uniformly positive because $H=m^{-1}+O(\varepsilon)$.
All fixed coefficient derivatives are bounded on the slab
by smooth Sobolev regularity and the solved graph equation.

Use a real even smooth spatial multiplier $J_R$ equal to
one for $|\xi|\le R$ and zero above $2R$, obtained by dilation.
Solve
$$
 \partial_t U_R=J_R(A^i\partial_i J_R U_R),\qquad
 U_R(s)=J_R( V_\lambda,0,0)^T .
$$
For fixed $R$ this is a linear integral equation with bounded
continuous operators on each $H^m$, solvable by successive
approximation on short intervals and iteration in both directions.
For a spatial derivative $w=\partial_x^\alpha U_R$,
$|\alpha|\le m$, differentiate $\int w^T S w\,dx$.
The top term pairs $J_R(Sw)$ with $A^i\partial_i J_R w$.
Use symmetry and integration by parts for $S J_Rw$.
The other term costs $C\|w\|_2^2$ by
$\|[J_R,S]w\|_2\le C R^{-1}\|w\|_2$ and
$\|\partial_i J_Rw\|_2\le C R\|w\|_2$.
The first bound follows from the first absolute kernel
moment. The derivative of $S$ and the terms with a spatial
derivative on $A^i$ cost $C_{m,q}\|U_R\|_{H^m}^2$ in the
energy derivative. Gronwall gives bounds independent of
$R$ at every fixed order on $I$.

The residual for the exact system tends to zero in
$C_I L^2_x$ by the $H^2$ bound and
$\|(J_R-1)f\|_2\lesssim R^{-1}\|\partial_x f\|_2$ applied
both outside and inside the coefficient. The order-zero
symmetric energy for the difference of two regularizations,
with residual difference as source, gives convergence in
$C_I L^2$. Interpolation gives convergence at every fixed
spatial order. For the limit put $z(t)=\int_s^t U_0(l)\,dl$.
The lower two rows give $U_i=\partial_i z$, and the first
row gives $\square_{\mathbf g}z=0$. The equation yields
smoothness up to the faces. The quantitative estimates in
§1 used only D08c and bounds on $H$ itself.

## 3. A flat packet in the two time regimes

For clarity we also check the original free propagation
test in D01b §7. Set $q=0$ and let $D\subset K$ be an
interval of length $d>0$ centered at $t_0$. For either
sign $\sigma$ write $\xi=\sigma\rho\omega$,
$d\xi=\rho\,d\rho\,d\omega$ on $\mathbb R^2$. Select a
sector $E$ in a region where $|Q_{\rm out}(\xi/\lambda)|$
is bounded below, of radial width comparable to $\lambda$
and angular radius
$$
 \vartheta=c_0\min(1,(\lambda d)^{-1/2})
$$
about some $\omega_0$. All fixed constants in the sector
may depend on $Q_{\rm out}$. Set $Q=Q_{\rm out}(\xi/\lambda)$
in the next formula. Use unit input and the flat wave
$$
\begin{aligned}
 f(\xi)&=|E|^{-1/2}\mathbf1_E(\xi)\overline Q/|Q|
                  \quad\text{on }E,\qquad f=0\quad\text{off }E,\\
 z(t,x)&=\frac{i\sigma}{2\pi\sqrt2}
  \int e^{i(x\cdot\xi-\sigma(t-t_0)|\xi|)}
                             |\xi|^{-1} f(\xi)\,d\xi .
\end{aligned}
$$
By Plancherel $\|dz(t)\|_2=1$ and $\mathcal L(dz)=0$.
On $x(t)=(t-t_0)\omega_0$ the remaining phase has modulus
at most $C_Q\lambda d\vartheta^2<\pi/3$ for small $c_0$.
In $Q_\lambda\partial_t z$ the symbol phase cancels,
so the real part is at least $c_Q'|E|^{1/2}$ there.
Since $|E|\simeq_Q\lambda^2\vartheta$ we obtain
$$
 \|Q_\lambda dz\|_{L^4_D L^\infty_x}
       \gtrsim_Q \lambda d^{1/4}\sqrt\vartheta
       \simeq_Q W_\lambda(d).
$$
The annular data yield smooth waves even with the sharp
sector boundary. One of the real or imaginary parts also
gives the lower bound up to a fixed factor by the triangle
inequality. At fixed aperture the packet stays coherent
over a time of order $r$.
The narrower aperture tests persistence over longer intervals.
