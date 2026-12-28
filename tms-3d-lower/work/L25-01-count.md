# L25-01 · A common bound for the excess interval counts

25 December 2026 · [Card](L25.md) · [Conventions](../notes/notation.md) · Independent calculation for review

All three estimates (L25.1)–(L25.3) hold. With a uniform
quadratic conclusion one may take initial size
$c\Delta^{1/(2\beta)}$ for $\Delta>0$. The last test shows
optimality of this power for the numerical implication from the
positive scalar inequalities. Its optimality for the equation
is open.

## Inputs and first test

Use the smooth exact graph and original slices of [L24, §1](../tex/transfer.tex),
$\phi=c_0+p\cdot X_{\rm phys}+F(C_pX_{\rm phys})$,
$|p|\le A_1$, $Q_p\ge q_1>0$, $\ell=C_p^{-T}p$,
$q=dF\in C(J,H^\infty)$ in that fixed chart, $J$ closed,
$0<|J|\le1$. Write $\mathbf g=\mathbf g_q$, $H_v=\mathbf g_v^{-1}$,
$\Theta=a_q\partial q$, $w_{ab}=\Theta(e_a,e_b)$ with the
[L13 frame](../tex/frame.tex). Use $dt,dx$, positive component
norms, $2/3\le\gamma\le3/4$. Take $E=\sup_J\|q\|_{H^{1+\gamma}}$
small first. Both chart matrices are uniformly bounded.
Sobolev embedding gives $|q|+|\mathsf S_k q|\lesssim E$ and
$|Q(p+C_p^T v)-Q_p|\lesssim E(|p|+E)$ for either slope $v$.
Fix the threshold to give $Q\ge3Q_p/4$ and $-H_v^{00}\ge1/2$.

For closed $K\subseteq J$, $h=|K|>0$, use $P_l$ of L24,
$\mu_l=2^l$, $q_l=P_lq$, $d_l(t)=\|q_l(t)\|_\infty$ including
the unit ball. Set $\lambda=2^j$ and
$$
\begin{aligned}
 b_l&=\mu_l\sup_K\|q_l\|_2+\sum_{\nu=0}^3\sup_K\|\partial_\nu q_l\|_2,
 &a_l&=\mu_l^\gamma b_l,\qquad H_\gamma(K)=\|a\|_{\ell^2},\\
 D_j(K)&=\sum_l\min(1,\mu_l/\lambda)b_l,
 &c_j&=\lambda^\gamma D_j(K),\\
 x_l&=\mu_l^\sigma d_l,\qquad X_l=\int_K x_l^2\,dt,
 &X&=\mathcal I_\sigma(K)=\sum_l X_l,\qquad \mathcal I=\mathcal I_{1/2}.
\end{aligned}
$$
Use $1/2\le\sigma<1$, $\beta=(1+\sigma)^{-1}$, $\alpha=2\beta-1$,
$\gamma_\sigma=\sigma+\alpha/2$, $r_\sigma=2/(1-\beta)$.
Constants allow the plane bounds, fixed cutoffs, profiles,
$\sigma$ and the fixed exponents invoked. Thresholds are
independent of higher smooth norms, time direction, length, indices
and sequence truncations.

First try mixed Hölder on one L24 interval $I$ of length $d$,
$j\ge1$, $2<p_t<\infty$, $1/p_t+1/p_x=1/2$. On the output
$\lambda q_j$ the mixed norm costs
$\lambda^{2/p_t}\min(1,(\lambda d)^{1/p_t})D_j(I)$.
Multiply by $d^{1/2-1/p_t}\lambda^{3/p_x+\sigma-1}$
for time Hölder, Bernstein and normalization. Squaring gives
$$
 X_j(I)\lesssim_{p_t}\lambda^{2\sigma}D_j(I)^2
 (\lambda d)^{1-2/p_t}\min(1,(\lambda d)^{2/p_t}).                 \tag{1}
$$
At $(3,6)$, $d=\lambda^{-1/3}$ the extra power is $\lambda^{2/9}$.
Use the $p_t=2$ row directly for the slope.

## Cost on one interval

For $0\le k\le j$, $M=2^k$, define
$$
\begin{aligned}
 \Lambda_k&=\sum_l\min(M,\mu_l)d_l,\quad
 \mathcal J_k(I)=M^{-1}\int_I\Lambda_k^2dt,\quad B^2=\sum_l\mu_l d_l^2,\\
 U_k(I)&=M^2d/\lambda,\qquad V_k(I)=(\lambda/M)\mathcal J_k(I),\\
 D^2&=Md\mathcal J_k(I)=U_k(I)V_k(I).
\end{aligned}                                                       \tag{2}
$$
Use $C_0=2$ in L24. For $E\le\eta$ and
$U_k(I)+V_k(I)+\mathcal I(I)\le\eta\le1$ we have
$M(1+Md)/\lambda\le2$, $D,V_k,\mathcal I(I)\le\eta$ and
$(EM^{1/2-\gamma})^2 V_k\le\eta^3$. Take $\eta$ sufficiently
small for L19–L24. In L24 this means fixing the finite number
of internal source pieces first, then the sharp data band
$[a_*\lambda,b_*\lambda]$ with $0<a_*<1/4$, $b_*>4$, then the
smooth radial plateau across the band and the smallness threshold,
including $C_{\rm band}(E+D)\le a_*^2$ in the lift. A finite
list of time exponents can use the minimum threshold.

Choose $t_*\in I^\circ$ with $d\Lambda_k(t_*)^2\le2M\mathcal J_k(I)$
by averaging, arbitrary in the zero case. Use the same anchor,
phases and parent budgets for both signs and every restriction,
including the source pieces and their two halves. Put
$A=\mathsf S_k F$, $v=dA$, $H=F-A$ here denoting the height
tail. [L20, Lemmas 1–2 and §3](../tex/rays.tex) give the future
optical family on $\mathbf g_v$,
$u(t_*)=x\cdot\omega$, $V=L'_v=H_vdu$,
$b_v^{-1}=-T_vu$, $b_vV=T_v+N_v$ with $b_v=1+O(E+D)$,
$n_v=1+O(E)$ and shift $O(E)$. The aperture
$\min(1,(\lambda d)^{-1/2})$ gives radius
$\max(\lambda^{-1},\sqrt{d/\lambda})\lesssim M^{-1}$.

The ambient lift of $V$ has vertical component $c=(\ell+v)(V)$.
Its covector pulls back on the exact graph to
$du+c\,dH$ and its upward normal component is $-a_q VH$.
Project off the spacelike normal and restore $H\,dc$ for
$\widetilde u=u+cH$. With $S=(\mathbf D^v)^2u$ this gives
$$
\begin{aligned}
 H_q(d\widetilde u,d\widetilde u)
   &=-a_q^2(VH)^2+2H H_q(du+c\,dH,dc)+H^2 H_q(dc,dc),\\
 \square_{\mathbf g}\widetilde u
   &=H_q^{\mu\nu}(S_{\mu\nu}+2\partial_\mu H\,\partial_\nu c+
                             H\partial_{\mu\nu}c).
\end{aligned}
$$
Indeed $\partial^2u=S+c\partial^2A$ and $\square_{\mathbf g}F=0$.
The operators of [L21, §§1–2](../tex/fixedtime.tex) and
[L22, Lemmas 1–2](../tex/error.tex) give a lift at any curl-selected
trace time, leakage on the full complement including low returns, and
$\|\square_{\mathbf g}\psi_f\|_{L^1_I L^2_x}
\lesssim_{\rm band}(D+V_k(I))\|f\|_2$.
The trace errors are $O_{\rm band}(E+D)$ per unit datum.
The one-form current costs $e^{C\mathcal I(I)}$.
L24 retains both stationary modes in recovery, uses every
spatial curl, and takes Bernstein on pieces with
$a_*\lambda|P|<1$. Its subtraction before divergence gives
$D_j(I)$ even at $p_t>3$.

### Angular check

In $(\lambda\psi_f,d\psi_f)$ each signed row integrates
$(2\pi)^{-3/2} e^{\mathrm i\epsilon\rho\widetilde u}
\vartheta(\rho/\lambda) f_\epsilon(\epsilon\rho\omega)$
against $\rho^2d\rho\,d\omega$ with factor
$1$ or $\mathrm i\epsilon(\rho/\lambda)\partial_\mu\widetilde u$,
$\epsilon=\pm1$, $f_\epsilon\in L^2_\xi$. There is no spatial
cutoff. The cap of aperture $\theta$ costs at most
$C\lambda^{3/2}\theta\sqrt d\,\|f_\epsilon\|_2$ in
$L^2_I L^\infty_x$ by volume. On the plane a normalized
constant profile on a box in the plateau realizes the order
on $x=(t-t_*)\omega_0$ for $\lambda d\theta^2$ small by phase
coherence. A local parallel profile along $x\cdot\omega_0-t$
has $\widetilde u$ depending only on that coordinate and the
anchor, with the tilt term retained as in [L23, §1](../tex/dispersion.tex).

For two rows of one sign in the adjoint product the angular masks
enter by their overlap. Two radial integrations by parts after
$\rho=\lambda z$ and L23 Lemma 1 at widths $2^m/\lambda$ bound
the kernel, divided by $\lambda^3$, by
$$
 C\min\left(\theta^2,\sum_{m\ge0}2^{-2m}
    \min(1,2^m/(\lambda |t-s|))\right)
 \lesssim\min(\theta^2,(1+\lambda|t-s|)^{-1}).
$$
Take the bound $1$ in the second minimum at coincidence.
The full angular sum uses $\sum_\kappa|\chi_\kappa|^2=1$
inside the kernel before the strip bound. Triangle over
$O(\theta^{-2})$ output summands costs $\theta^{-1}$ against
the input square sum and spends the volume gain.
Time integration costs $C\lambda^2\log(1+\lambda d\theta^2)$
for the squared cap norm. Use full aperture for L24, adding
the two sign estimates separately. The plane already gives
opposite-sign phase coincidence at $t+s=2t_*$ and $x=y$.

There is no characteristic flux assumption in this row argument.
Representing a Hessian by $du\otimes du$ in a signed contraction
on a true optical sheet would require $b^{-2}\Theta_{\rm other}(L,L)$,
hence the partner square against $nb^{-3}dt\,d\mu_{\gamma_{AB}}$
by $dV_{\mathbf g}=nb\,dt\,du\,d\mu_{\gamma_{AB}}$. Reversing the
representation requires the first Hessian on the second family's
sheets. The corrected phase gives no such substitution here.

## Counting

Cut $K$ from either end in increments $\eta$ of
$U_k+V_k+\mathcal I$, using positive lengths only.
Accumulation is continuous and strictly increasing by the first
density. The final increment may be smaller. For arbitrary
concentrations or separated bursts this gives
$$
 N_{j,k}\le1+\eta^{-1}(U_k(K)+V_k(K)+\mathcal I(K)).             \tag{3}
$$
Writing $y_k=M^{\sigma-1}\|\Lambda_k\|_{L^2_K}$ we have
$$
\begin{aligned}
 M^{\sigma-1}\Lambda_k
 &=\sum_{l\le k}2^{-(1-\sigma)(k-l)}x_l+
         \sum_{l>k}2^{-\sigma(l-k)}x_l,\\
 \sum_k y_k^2 &\lesssim_\sigma X,\qquad V_k(K)=\lambda M^{-2\sigma}y_k^2 .
\end{aligned}                                                      \tag{4}
$$
Use discrete Young before time integration. The fixed choice
$k=\lfloor\beta j\rfloor$ gives
$N_{j,k}\lesssim_\sigma1+X+\lambda^\alpha(h+y_k^2)$.
One can instead cut by small increments of
$\lambda^\alpha(dt+\sum_l x_l^2dt)$ since (4) holds on restrictions.

Assume $X\le1$, whence $\mathcal I(K)\le1$. If $X=0$ use $k=0$,
$R_j=0$. Otherwise define
$$
 \rho_k=\frac{\sqrt h\,2^{2k}}{\|\Lambda_k\|_{L^2_K}},
 \qquad \frac{U_k(K)}{V_k(K)}=(\rho_k/\lambda)^2.
$$
All denominators are positive and $2\le\rho_{k+1}/\rho_k\le4$
by $\Lambda_k\le\Lambda_{k+1}\le2\Lambda_k$.
Use the first $0\le k\le j$ with $\rho_k\ge\lambda$.

* If $k=0$, then $V_0\le U_0=h/\lambda$.
* If none exists take $k=j$. Both costs are at most
  $V_j=\lambda^{1-2\sigma}y_j^2\lesssim_\sigma1$.
  Use $R_j=0$ at these two boundaries. In fact L20 gives
  $\rho_j\gtrsim E^{-1}\lambda^{1+\gamma-1/2}$ whenever defined.
* At a crossing $\rho_{k-1}<\lambda\le\rho_k$, including a
  crossing at $k=j$, $1\le U_k/V_k<16$. The half-open interval
  contains at most two dyadic outputs. Both costs are bounded by
  a constant times
  $U_k^{1-\beta} V_k^\beta=\lambda^\alpha h^{1-\beta} y_k^{2\beta}$,
  since $2(1-\beta)-2\sigma\beta=0$. Take
  $R_j=h^{1-\beta}y_k^{2\beta}$.

Consequently, with this one $k=k(j,K)$ on the whole of $K$,
$$
 N_j\lesssim1+\lambda^\alpha R_j,\qquad
 \sum_{j\ge1}R_j^{1/\beta}\lesssim_\sigma h^{(1-\beta)/\beta}X,
 \qquad N_j\lesssim_\sigma 1+(\lambda h)^\alpha .              \tag{5}
$$
For the last bound $1-\beta\ge\alpha$. This proves (L25.1).
No comparison wave is restarted through a change of anchor.

## Time summation

For any admissible partition with $N=N_j$ pieces let
$\Pi=\pi(D_x/\lambda)$ be a fixed smooth output in L24's
annulus. Use either
$$
\begin{aligned}
 Y&=((\Theta(\cdot,e_b))_{b=0}^3,w,\Theta,\partial_{t,x}q,\lambda q),
 &A(I)&=D_j(I),\\
 Y&=G,
 &A(I)&=\sup_I\|G\|_2+\|(\mathbf D^\nu G_\nu,dG)\|_{L^1_I L^2_x}.
\end{aligned}
$$
Here $G$ is locally $C^1$ through the faces with finite $A(K)$,
allowing all input frequencies. L24 Lemmas 2–3 use $A(I)\le A(K)$.
For measurable $S\subseteq K$, $h'=|S|>0$, write $d_I=|I\cap S|$,
$B_*=\min(N,\lambda h')$. Closed endpoints have zero $dt$ measure.
Ordinary time gives
$$
\begin{aligned}
 \|\Pi Y\|_{L^2_S L^\infty_x}^2
 &\lesssim\lambda^2\sum_I\log(1+\lambda d_I) A(I)^2
 \le\lambda^2 N\log(1+\lambda h'/N) A(K)^2,\\
 \|\Pi Y\|_{L^{p_t}_S L^{p_x}_x}
 &\lesssim_{p_t}\lambda^{2/p_t} B_*^{1/p_t} A(K).
\end{aligned}                                                      \tag{6}
$$
Use concavity for the first and sum $p_t$-th powers of the
local ordinary bounds in the second. The ordinary bound follows
from the Lorentz one by dyadic layering and $\ell^2\subset\ell^{p_t}$.
In particular at $S=K$, $\Pi=P_j$ the $\lambda q$ row gives
$$
 X_j\lesssim\lambda^{2\sigma-2\gamma} c_j^2
                 N\log(1+\lambda h/N),                          \tag{7}
$$
including $N\log(1+\lambda h/N)\le\lambda h$. This is (L25.2).
For finite $p_t>2$ on $K$, (5)–(6) give the ordinary cost
$$
 C h^{\alpha/p_t}\min(1,(\lambda h)^{(1-\alpha)/p_t})
       \lambda^{(2+\alpha)/p_t} A(K).                           \tag{8}
$$
For $P_0$ use fixed-scale Bernstein with $\lambda=1$ in $Y$,
cost $C(h')^{1/p_t} A(K)$ also for $p_t=2$ and Lorentz time.
For the geometric entries use the solved row and
$D_0(K)=\sum_l b_l$ including all high returns.

For the Lorentz $L^{p_t,2}_S$ version of (6), $p_t>2$, allow
a further factor
$$
 C_{p_t}\min\{N,1+\log_+(\lambda h'/N)\}^{1/2-1/p_t}.            \tag{9}
$$
If $\lambda h'\le N$, use $\|\Pi Y\|_{L^\infty_K L^{p_x}_x}
\lesssim\lambda^{3/p_t}A(K)$ by the projected slice bound
and Bernstein. Otherwise the squared distribution norm
$2\int y\,|\{\|\Pi Y\|_{p_x}>y\}\cap S|^{2/p_t}dy$
is subadditive over pieces, costing $\sqrt N$ times the local
coefficient. Alternatively split the integral at
$y_0=\lambda^{2/p_t}(N/h')^{1/p_t}A(K)$ and at the supremum
bound. Below $y_0$ use the measure $h'$. In the middle use
Hölder with powers $p_t/2,p_t/(p_t-2)$ in $dy/y$ and (6).
This proves (9), with zero input trivial.

The extra power occurs for independent scalar inputs. Take
$N$ intervals of lengths $d_i=4^i/\lambda$, $1\le i\le N$,
with $\lambda$ sufficiently large for $h=\sum d_i\le1$.
On each choose a new unit plane input inside the plateau
with longitudinal frequency width $c\lambda$ and transverse
width $c\lambda(\lambda d_i)^{-1/2}$, one sign. A normalized
constant there gives size $\gtrsim\lambda/\sqrt{d_i}$ on a box
of volume $\simeq d_i/\lambda^2$ around the central ray throughout
that interval by small phase variation. The $L^{p_x}_x$ size
is at least $c'\lambda^{2/p_t}d_i^{-1/p_t}$. The distinct levels
have ratio $4^{1/p_t}$. Integrate just below each in disjoint
level ranges of fixed relative width. The Lorentz cost is at least
$c_{p_t}\sqrt N\,\lambda^{2/p_t}$, while the ordinary sum
costs $C_{p_t}N^{1/p_t}\lambda^{2/p_t}$. This is no lower
bound for a single evolution.

## Positive sum and bootstrap

The kernel on $a_l$ giving $c_j$ is exactly
$2^{-(1-\gamma)(j-l)_+-\gamma(l-j)_+}$, summable uniformly
after the individual suprema. Suppose $\gamma\ge\gamma_\sigma$.
Put $\Delta=\gamma-\gamma_\sigma$, $\vartheta=2(\gamma-\sigma)
=\alpha+2\Delta\in(0,1)$, $z_j=\sqrt{1+j}\lambda^{-\Delta}c_j$,
$r=r_\sigma$. For $X\le1$, (5), (7) and the ball give
$$
\begin{aligned}
 X&\lesssim h^\vartheta H_\gamma(K)^2+\sum_{j\ge1}R_j z_j^2\\
 &\lesssim h^\vartheta H_\gamma(K)^2+
                h^{1-\beta}X^\beta\|z\|_{\ell^r}^2,\\
 X&\lesssim h^\vartheta H_\gamma(K)^2+h\|z\|_{\ell^r}^r .      \tag{10}
\end{aligned}
$$
Use $\lambda^{-\vartheta}\log(1+\lambda h)\lesssim h^\vartheta$
on the constant count, $\log(1+\lambda h)\lesssim1+j$ on the
excess and $h b_0^2\le h^\vartheta H_\gamma(K)^2$. Apply Hölder
with $\beta+2/r=1$ and then absorb $X/2$ by Young.
This proves (L25.3).

From either face $t_0$ put $e_{\rm in}=\|q(t_0)\|_{H^{1+\gamma}}$,
$a_l^0(s)=\mu_l^{1+s}\|q_l(t_0)\|_2$. Temporarily assume on $J$
that $E\le\varepsilon$, $\mathcal I_\sigma(J)\le1$.
[L19, Lemma 3 and §6](../tex/propagation.tex) with unit weights
and then weights $2^{-|j-l|/8}$ centered at each $j$ give
$$
\begin{aligned}
 E&\lesssim H_\gamma(J)\le H_\gamma(J)+W_\gamma(J)
       \lesssim e_{\rm in},\\
 \lambda^{-\Delta}c_j(K)
 &\lesssim \left(\sum_l 2^{-|j-l|/4}a_l^0(\gamma_\sigma)^2\right)^{1/2},
 \qquad W_\gamma=\|w\|_{X_\gamma(J)} .                        \tag{11}
\end{aligned}
$$
Use $\mathcal I(J)\le1$, the second estimate at
$2/3\le\gamma_\sigma\le\gamma$, and the weight margins at least
$1/8$. The first inequality follows by spatial Plancherel and
finite overlap. For the second, Cauchy–Schwarz on the row of
the kernel divided by the centered weights costs $O(1)$.
Bounding the square root by the absolute sum and using
$\sqrt{(1+j)/(1+l)}\le\sqrt{1+|j-l|}$ gives by Young
$\|z\|_{\ell^r}\lesssim Z_{\rm in}
=\|(\sqrt{1+l}\,a_l^0(\gamma_\sigma))_l\|_{\ell^r}$.

At equality (10) gives the cost
$C(h^\vartheta e_{\rm in}^2+h Z_{\rm in}^r)$. More locally one
may use $\sqrt{1+\log_+(\mu_l h)}$ in the second term by keeping
$\log(1+\lambda h)$ on the excess in (10). The ratio of new
weights still costs $C\sqrt{1+|j-l|}$. For a stronger square
hypothesis take $\omega_l=\sqrt{(8+\min(l,L))/(8+L)}$. A forward
step costs at most $\sqrt{9/8}<2^{1/8}$ and backward at most one.
Apply L19, restore $\sqrt{8+L}$ and pass by monotone convergence.
This propagates the weighted square norm. At equality (5) and
(7) then give $X\lesssim h^\alpha\sum_l(1+l)a_l^0(\gamma)^2$,
using (4) and $X\le1$. On truncations of $a_l^0=(1+l)^{-3/4}$
the latter sum diverges and $Z_{\rm in}$ stays bounded since $r>4$.

For $\Delta>0$ one has $Z_{\rm in}\lesssim\Delta^{-1/2} e_{\rm in}$
by $\ell^2\subset\ell^r$ and the maximum of
$(1+l)2^{-2\Delta l}$. In fact $y^{-2\Delta}\log(1+y)\lesssim
\Delta^{-1}$ for $y>0$ by splitting at one. Keeping the logarithm
as above gains $h^{2\Delta}$ on the excess. Hence
$$
 X\lesssim h^\vartheta e_{\rm in}^2+
 h^{1+2\Delta/(1-\beta)}\Delta^{-1/(1-\beta)}e_{\rm in}^{r}.
                                                                    \tag{12}
$$
The second term is bounded by $C h^\vartheta e_{\rm in}^2$ for
$e_{\rm in}\le c\Delta^{1/(2\beta)}$ with uniform constant.
At $\sigma=1/2$ the sufficient power is $3/4$.

Fix $\varepsilon$ below the thresholds above, including both L19
margins, and fix any desired mass bound $0<\eta_1\le1$ for later
comparison. With the temporary bounds $E\le\varepsilon$,
$\mathcal I_\sigma(J)\le\eta_1$, take $c$ sufficiently small
in the strict case, or both $e_{\rm in},Z_{\rm in}$ sufficiently
small at equality. Then (10)–(12) give $E\le\varepsilon/2$ and
$\mathcal I_\sigma(J)\le\eta_1/2$. Use the same constants on
every interval from $t_0$, traversing forward or backward.
The two functions of its length start at $e_{\rm in},0$ and
are continuous by smoothness and uniform summable Bernstein
majorants. At the first time either threshold is reached the
strict inequalities contradict it. The timelike margin above
holds through every such closed interval. Apply the result on
$J$ to every $K$ without restarting. L13 also gives
$\|\mathbf D e\|_{L^1_K L^\infty_x}\lesssim\mathcal I(K)\le X$.
This gives a priori estimates only on the given smooth interval.

## Sharpness and the unweighted question

### Exact short interval

Take compatible band data $F(0)=0$, $\partial_t F(0)=a g$
at unit scale, with real Schwartz $g$ supported in Fourier space
near the two unit frequencies on the first axis. Choose $g$ with
nonzero projection there by $\chi(\xi)-\chi(2\xi)$.
[L13, §3.1](../tex/frame.tex) gives exact smooth graphs on a
fixed short interval of length $d_0$ for small $a$. The linear
velocity projection stays bounded below in supremum by $c a$
for small fixed $d_0$ by continuity. The nonlinear tail is
$O(a^2)$ in $C H^{1+\gamma}$ by multiplying degree $n$ at a fixed
small $a_1$ by $(a/a_1)^n$ in the convergent series. The same
support bound gives $O(a)$ in each fixed higher order there.
Scale the height by $\lambda^{-1}$ at $(\lambda t,\lambda x)$.
Then $h=d_0/\lambda$, $e_{\rm in}\simeq a\lambda^{\gamma-1/2}$,
and $X_j\gtrsim\lambda^{2\sigma-1}a^2\simeq h^\vartheta e_{\rm in}^2$.
Take $a$ sufficiently small at each $\lambda$ for the hypotheses
and for the weighted remainder to be negligible. This verifies
sharpness of the first time power. [L23, §3.2](../tex/dispersion.tex)
also attains the logarithm on longer individual intervals on exact
graphs. Neither test gives an accumulating logarithm.

### Shift and localization at $\sigma=1/2$, $\gamma=2/3$

Write $r_j=1+j$. For $A>0$ use
$k=\max(0,\lfloor2j/3-A\log_2 r_j\rfloor)$.
By (3), (4), (7) and weighted Cauchy–Schwarz,
$$
 X_j\lesssim_A c_j^2\left(r_j^{1-2A}+
   r_j^{1+A}\sum_l2^{-|l-k|/2}X_l\right).                       \tag{13}
$$
Indeed $\lambda^{-1/3}U_k\simeq h r_j^{-2A}$,
$\lambda^{-1/3}V_k\simeq r_j^A\mathcal J_k$ away from clipping.
Use exponential decay for the constant count and the short bound
in (7) on the finite clipped range. A single fixed shift fails
even for three numerical entries. Starting with large $j_0$,
take $j_1=k(j_0)$, $j_2=k(j_1)$, $R=r_{j_0}$. Put
$a_{j_i}^2=R^{-1/2}$ and $X_{j_i}=\delta R^{-i(A+1/2)}$ for
$i=0,1,2$, zero elsewhere. The next index pays (13) at the
first two and $X_{j_2}\lesssim R^{1/2-2A}$ at the last.
Thus (13) alone permits fixed small mass with vanishing energy.

The optimized count instead gives, at each crossing,
$$
 h^{-1/3}X_j\lesssim c_j^2
 \big[g(2^jh)+r_j\mathcal J_k^{2/3}\big],\qquad
 g(y)=y^{-1/3}\log(1+y),\quad
 |3k-2j+\log_2 h-\log_2\mathcal J_k|\le4 .                     \tag{14}
$$
Omit the second term at a boundary. As in the [B1 test](M0.B1-04-result.md),
large ratios force chains. Here is the verification. Assume the
temporary bounds of (11), with $c_l\le1$ by smallness. For
$a_*=3/2$, $B_i=3(a_*^i-1)$, $p_i=(1+B_i)/2$, integers $D,m\ge1$,
let $R=1+j\ge C_*[(D+1)a_*^{2D}+a_*^D m]$. If
$X_j>L h^{1/3}c_j^2$ for large fixed $L$, then there exist
$n_i\ge m$, $1\le i\le D$, satisfying
$$
\begin{aligned}
 a^0_{n_i}(2/3)&\ge[2a_*^i(1+n_i)]^{-p_i},\\
 n_{i+1}/n_i&\in[1/2,4/5],\quad
 |n_{i+1}-2n_i/3|\lesssim a_*^{i+1}\log_2(2+n_i)
 \qquad(i<D).
\end{aligned}                                                       \tag{15}
$$

Indeed (14) first gives $X_l\lesssim h^{1/3}r_l c_l^2$ including
the ball, hence $\mathcal J_k\lesssim h^{1/3}R$ for $k\le j$
by (4). The large ratio forces $\mathcal J_k\gtrsim L^{3/2}R^{-3/2}$,
so $h\ge R^{-8}$ for large $R$. Start at $j_0=j$.
Near $j_i=j/a_*^i+O(a_*^i\log_2 R)$ one has
$g(2^{j_i}h)\le R^{-B_i}$ since $R$ dominates
$a_*^{2D}\log_2 R$ by an arbitrarily large fixed factor for
$C_*$ large. At each $i\ge1$ use the inductive lower bound
$X_{j_i}\ge L R^{-B_i}$. By (14), $h\le1$, $c_{j_i}\le1$,
a crossing with $\mathcal J_k\gtrsim L^{3/2}R^{-B_{i+1}}$
is forced since $B_{i+1}=3(B_i+1)/2$. Outside distance
$2B_{i+1}\log_2 R$ from $k$ the convolution in (13) is
$O(R^{-B_{i+1}})$ by total mass. Its summable kernel inside
selects $X_{j_{i+1}}\ge L R^{-B_{i+1}}$ for large fixed $L$.
The crossing locates $k$ within $O(a_*^{i+1}\log_2 R)$ of
$2j_i/3$. These displacements sum geometrically with contraction
$2/3$, closing the location induction.

For $1\le i\le D$ the crude estimate gives
$c_{j_i}\gtrsim\sqrt L R^{-p_i}$. By (11), terms beyond
$16p_i\log_2 R$ cost $O(R^{-2p_i})$ using the absolute
convolution and bounded trace entries. Thus some $n_i$ within
that window has $a^0_{n_i}(2/3)\ge R^{-p_i}$. Increasing $C_*$
makes the relative location errors uniformly small, with
$2a_*^i(1+n_i)\ge R$, $n_i\ge m$ and
$\log(2+n_i)\gtrsim\log R$. This gives (15). If the chain is
excluded, (14) below the cutoff and this implication above it
give the B1 restricted bound with factor
$C[(D+1)a_*^{2D}+a_*^D m]$ multiplying $h^{1/3}c_j^2$.
The condition concerns the initial trace only.

### Numerical tests at every admissible cutoff

For both tests put $K=J=[0,1]$ and use constant numbers
$x_l(t)^2=X_l$, $d_l=\mu_l^{-\sigma}\sqrt{X_l}$,
$b_l=\mu_l^{-\gamma}a_l$, $a_l^0(\gamma)=a_l$. Compute all
positive budgets and $c_j$ from them. These are sequences,
without fields or a wave equation. We check for every admissible
piece and every $k\le j$ the scalar inequality
$$
 d X_j\lesssim\lambda^{-\alpha-2\Delta}c_j^2\log(1+\lambda d).
                                                                    \tag{16}
$$
This includes arbitrarily short pieces and implies (1) by
$\log(1+y)\lesssim_{p_t} y^{1-2/p_t}$ for $y\ge1$.
Its short limit bounds the projected slope supremum.
For any observation measure with positive mass, put
$z=m_T/m_{1/\lambda}$ in L24's notation. Covering gives
$1\le z\le1+\lambda d$. Since $\log(1+z)/z$ decreases and
$\log(2+y)/(1+y)\gtrsim\log(1+y)/y$, (16) gives also the scalar
$L^2$ observation with that measure. The model satisfies the
exponential envelope for $c_j$ directly by its geometric kernel.
Only these scalar implications are being tested.

At equality take the dense test of [L7-04 (9)](L7-04-result.md)
with $r=r_\sigma$, $0\le l\le n$, zero elsewhere,
$$
 a_l^2=\delta^2(1+l)^{-1-2/r},\qquad X_l=\delta^r/(1+l).
$$
The ball has $X_0\le a_0^2$. At $1\le j\le n$ the $k$th block
in $V_k$ and the length cap imply
$$
 d\lesssim\min(\lambda/M^2,M^{2\sigma}(1+j)/(\lambda\delta^r))
 \le\lambda^{-\alpha}((1+j)/\delta^r)^\beta=:d_* .             \tag{17}
$$
Take powers $1-\beta,\beta$. Since $d/\log(1+\lambda d)$
increases and $\log(1+\lambda d_*)\gtrsim1+j$,
$dX_j/\log(1+\lambda d)\lesssim\lambda^{-\alpha}
\delta^2(1+j)^{\beta-2}=\lambda^{-\alpha}a_j^2$.
Take the first $n$ with $X\ge\eta_1/2$, for fixed small $\eta_1$.
Then $X\le\eta_1$, $\|a\|_2\lesssim\delta\to0$ and
$Z_{\rm in}^r=X$. The weighted $\ell^{r,v}$ norm is comparable
to $\delta(1+\log(1+n))^{1/v}$ by monotonicity, tending to zero
for every $v>r$, including infinity. Furthermore even changing
the cutoff on each interval requires
$N_j\gtrsim\lambda^\alpha(\delta^r/(1+j))^\beta$ by (17).
On $n/2\le j\le n$ this forces
$\|R\|_{\ell^p}\gtrsim\delta^{r\beta} n^{1/p-\beta}$
for any count as in (5). Thus a smaller summability exponent
than $1/\beta$ fails numerically.

For the strict gap fix $\gamma_\sigma<3/4$ and set
$A=1/\beta$, $U>1/(1-\beta)$, $0<v<1/\beta$.
As $D\to\infty$, take
$$
\begin{aligned}
 Y_i&=A^{-vD-U(D-i)}\quad (0\le i\le D),\qquad n_0=0,\\
 n_i&=\left\lceil A n_{i-1}+\tfrac12\log_2(1/Y_{i-1})\right\rceil
       \quad (1\le i\le D),\\
 J_*&=n_D,\qquad \Delta=1/J_*,\qquad \gamma=\gamma_\sigma+\Delta,\\
 X_{n_i}&=Y_i,\qquad a_0^2=Y_0,\qquad
 a_{n_i}^2=\frac{Y_i}{(1+n_i)Y_{i-1}^{\beta}}\quad (i\ge1).
\end{aligned}                                                       \tag{18}
$$
All other entries vanish. For $j=n_i$, $i\ge1$, let
$\mu=2^{n_{i-1}}$, $Y=Y_{i-1}$. Then
$\lambda\simeq\mu^{1+\sigma}/\sqrt Y$. At $M\ge\mu$ the length
cap gives $d\lesssim\lambda/\mu^2$. At $M<\mu$ the preceding
block gives $\Lambda_k\ge M\mu^{-\sigma}\sqrt Y$, hence
$d\lesssim\mu^{2\sigma}/(\lambda Y)$ by forcing. Both bounds
are comparable to $\lambda^{-\alpha}Y^{-\beta}$. As in (17),
$$
 \frac{dX_j}{\log(1+\lambda d)}
 \lesssim\lambda^{-\alpha}
       \frac{Y_i}{(1+n_i)Y_{i-1}^\beta}
 \lesssim\lambda^{-\alpha-2\Delta}c_j^2
$$
because $\Delta j\le1$. This proves (16) uniformly even for
cutoffs changing within $K$.

The recurrence gives $n_i\simeq D A^i$ for $i\ge1$ by summing
a geometric series, with the first increment alone giving the
lower bound. Thus
$$
 X\simeq Y_D,\qquad
 e_*^2:=\sum_l a_l^2\simeq Y_D^{1-\beta}/J_*,\qquad
 X/e_*^2\simeq J_*Y_D^\beta\longrightarrow\infty .
$$
Indeed the ratio of entry $i\ge1$ to the last in the energy sum
is comparable to $A^{-[U(1-\beta)-1](D-i)}$. The ball is
negligible since $J_*Y_0/Y_D^{1-\beta}\to0$.
For every prescribed $\kappa<1/(2\beta)$ take $v$ close enough
to $1/\beta$ to have $2\kappa<1+v(1-\beta)$. Then
$e_*=o(\Delta^\kappa)$ although the quadratic constant diverges.
Also $\Delta^{-1/(1-\beta)}e_*^r\simeq X$, testing the second
term of (12) at $h=1$. This sharpens the sparse numerical test
by tuning each successor to its predecessor's mass.
It does not restrict a proof using additional graph information.

The first unresolved estimate for unrestricted exact graphs
under the small slope and mass bootstrap at $8/3$ is
$$
 \sum_{j\ge0}2^j\|P_jq\|_{L^2_JL^\infty_x}^2
                 \stackrel{?}{\lesssim} H_{2/3}(J)^2.
$$
A concrete next test is to retain the common evolution for
groups of $1+j$ admissible pieces with large predecessor mass
in (14) and compare integrated errors and actual observations
before adding squared norms. A chain of numerical masses alone
gives no such estimate.

## Local versions

Only the reviewed manuscript modules and elementary analysis
enter the proof. The earlier calculations are comparisons.
No external paper result is used.

| Source | Locator | SHA-256 prefix |
|---|---|---|
| [L25](L25.md) | (L25.1)–(L25.3) | 7AC6EBBE6EA7 |
| [Frame](../tex/frame.tex) | Lemma 1, §3.1 | B24472725A08 |
| [Propagation](../tex/propagation.tex) | pr-after, pr-error, pr-env | 38C7D1A39BB5 |
| [Rays](../tex/rays.tex) | ray-coarse, ray-small, ray-lapse | 652A7846F055 |
| [Fixed time](../tex/fixedtime.tex) | ft-defect, Lemma 1 | D1B68587F49D |
| [Error](../tex/error.tex) | err-lift, err-leak, err-wave | 8433DCA10741 |
| [Dispersion](../tex/dispersion.tex) | disp-sub, disp-kernel, disp-set, disp-real | DB6E57711D97 |
| [Transfer](../tex/transfer.tex) | trf-budget, trf-goal, trf-absorb, trf-slope | CD946C94DD26 |
| [L7](L7-04-result.md) | (1)–(9) | 8BC8E2A85622 |
| [L7 endpoint](L7-02-endpoint.md) | (2)–(7) | 4A7842805A0A |
| [B1 shift](M0.B1-01-cascade.md) | (4)–(8) | C76160A9BE8D |
| [B1](M0.B1-04-result.md) | (1)–(4) | EFA6717DDDEB |
