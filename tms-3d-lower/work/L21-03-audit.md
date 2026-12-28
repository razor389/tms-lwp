# L21-03 · Independent audit of the corrected phase on a graph slice

25 December 2026 · [Claim](L21.md) · [Conventions](../notes/notation.md)
· [Manuscript](../tex/fixedtime.tex) · [Determinants](L21-01-fixed.md)
· [Multiplier and edges](L21-02-sharp.md)

**Supported.** All three estimates in (L21.1)–(L21.2) hold with
nine amplitude derivatives and the $C^{10}$ norm of the smooth
profile, including the interpolated phases in Lemma 1. I derived
the projection, chord, frequency divergence, box summation and
radial powers before reading the new drafts. I checked the older
L4 argument as a lead. I found no missing step in the fixed-time
lemma. The amended contraction and plane-family clarification
also check out.

**False.** The first failed scalar implication in the directional
Taylor test is $\tau^{18}P_M^3\lesssim D+\tau$. I give a second
exact realization below. The first failed operator extension is
small comparison for a discontinuous profile even after compression
to the same band. These tests use different graphs.

## 1. Signs and coefficient costs

Keep $y=C_p X=(t,x)$, $|p|\le A_1$, $Q_p\ge q_1>0$, given
smooth exact $q=dF\in C(J,H^\infty)$, $0<|J|\le1$,
$2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$,
$E=\sup_J\|q\|_{H^{1+\gamma}}$. For closed $I\subseteq J$ of
length $d>0$, dyadic $M\ge1$, $\lambda\ge\max(M,2)$, take
$A=\mathsf S_k F$, $M=2^k$, $v=dA$, $h=F-A$ and
$$
 \Lambda=\sum_{l\ge0}\min(M,2^l)\|P_lq\|_\infty,\quad
 \mathcal J=\int_I\Lambda^2/M\,dt,\quad D^2=Md\mathcal J,\quad
 P_M=1+Md,\quad m_*=\lambda/P_M .
$$
Use small $E,D$, $MP_M\le C_0\lambda$, one common interior
$t_*$ with $d\Lambda(t_*)^2\le2M\mathcal J$, and original bounds
on restrictions. All estimates are uniform through both faces,
signs, cutoffs, exponents and higher norms for fixed plane bounds,
$C_0$, cutoff, annuli and indicated orders. Use positive component
norms in $dt,dx$, unitary Fourier transform and
$d\xi=\rho^2d\rho\,d\omega$. The spacetime density is $a_0/a_q$.
The aperture $\min(1,(\lambda d)^{-1/2})$ gives transverse radius
$\max(\lambda^{-1},\sqrt{d/\lambda})\lesssim_{C_0} M^{-1}$.
No cap gain or small $(\lambda/M)\mathcal J$ enters. The latter
quantity can diverge at fixed admissible $I,M$ with $\mathcal J>0$.

Use $V=L'_v=H_vdu$, $b_v^{-1}=-T_vu$, $L_v=b_v V=T_v+N_v$,
$c=(\ell+v)(V)$ and $S=(\mathbf D^v)^2 u$. By [L13](../tex/frame.tex),
$$
 \mathcal E_v V=\mathcal E_q V-Z(Vh)
 =\mathcal E_q(V-(Vh)U_q)-a_q(Vh)\nu_q .
$$
The exact pullback of the ambient covector is $du+c\,dh$.
Its exact square is $-a_q^2(Vh)^2$ because the ambient vector
is null and the normal spacelike. Differentiating $c$ gives
$dc=S(\cdot,U_v)+a_v^2\partial^2 A(\cdot,V)$, so
$dc(V)=a_v^2\partial^2 A(V,V)$ by the eikonal equation. Thus
$$
 \begin{aligned}
 H_q(d(u+hc),d(u+hc))
 &=-a_q^2(Vh)^2+2h a_v^2\partial^2 A(V,V)
 -2h(Vh)dc(U_q)+h^2 H_q(dc,dc),\\
 \square_{\mathbf g}(u+hc)
 &=H_q^{\alpha\beta}(S_{\alpha\beta}+2\partial_\alpha h\,
       \partial_\beta c+h\partial_{\alpha\beta} c).
 \end{aligned}                                                     \tag{R1}
$$
The coordinate Hessian is $\partial^2 u=S+c\,\partial^2 A$.
Only the complete $c\,\partial^2 F$ cancels here. At the label
$\epsilon\xi/\rho$ the two rows for $\Phi=\Psi+hC$ acquire
$\rho^2,\epsilon\rho$, respectively. The exponential wave coefficient
uses minus the first signed row plus $\mathrm i$ times the second.

By [L20](../tex/rays.tex), $K=\Lambda(t_*)+M\mathcal J$,
$R=\Lambda+K$ satisfy $R/M\lesssim E M^{-\delta}$,
$P_M K/M=K/M+dK\lesssim E M^{-\delta}+D$. In the signed pair
$\epsilon\lambda(\mathcal U,\mathcal C)$ at $\eta=\epsilon\xi/\lambda$,
one frequency derivative uses $\epsilon^2=1$. Further
$m_*\partial_\xi$ give $\epsilon P_M^{-1}\partial_\eta$.
Thus the mixed matrix of $\Psi$ differs from identity by $O_r(D)$
and $\partial_\xi C=O_r(1)$ in the starred seminorm of the manuscript.
The pure spatial bounds extend off zero by homogeneity. Euler and
$\partial_tu=\beta_v\cdot\partial_xu-n_v|\nabla u|_{g_v}$
give the normalized spacetime gradient error $O_r(E+D)$.
The formula for $dc$ yields $dC/\lambda=O_r(R)$ and
$\partial_\xi dC=O_r(P_M K+\Lambda)$ since $V$ retains one
ordinary label derivative. This avoids charging $P_M$ to $\Lambda(t)$.

Use $M^2|h|+M|dh|\lesssim\Lambda$ in (R1). The four principal
costs are bounded by $C_r\Lambda^2/M^2$ times
$1,1,R/M,(R/M)^2$. Eliminate $S(V,\cdot)=0$ as a label identity
before taking scaled angular derivatives. The wave row costs
$C_r(K+\Lambda R/M+E^6\Lambda/M)$. Indeed $\partial_t S$ costs
$O_r(MK+R^2)$ by transport. Only the $00$ row of $\partial^2 c$
contains $a_v^2 V^0\partial_t^3 A$ beyond $O_r(MR)$. In L20's
sharp term the tail norm exponent is at least six and the power
of $M$ is in $[0,1]$. Multiplying by $h$ gives the last cost.
This checks L20-01 (12)–(14) and L20-02 (15). Exterior multipliers
$h,dh,H_q,U_q,a_q$ require no scaled spatial derivatives.

For $q=0$ the phase is $x\cdot\xi-\epsilon(t-t_*)\rho$.
For $F=f(z')$, $A=f_c(z')$, $z'=x\cdot\omega-t$, write
$V_0=m^{-1}dz'$. Then
$\mathbf g_v(V_0,\cdot)=(1+f_c'\ell(V_0))dz'$.
The corrected profile depends only on $z'$ up to a constant and
$H_q(dz',dz')=0$. Both tests give zero defects. The parallel
test is local because of its infinite transverse volume.

## 2. Chord, Piola formula and absorption

The Fourier tail vanishes below $M$ including the constant ambiguity.
Using $|\zeta||\widehat h|\lesssim|\widehat q_{\rm sp}|$ elsewhere gives
$$
 M\|h\|_\infty+\|\partial_x h\|_\infty
 \le \tau=(2\pi)^{-3/2}\|(M+|\zeta|)\widehat h\|_1
 \lesssim E\left(\int_M^\infty r^{-2\gamma}dr\right)^{1/2}
 \lesssim E M^{-\delta}
$$
also at $M=1$. Use $z_x=Mh(x)/\tau$ or zero if $\tau=0$ and
$\Phi_s=x\cdot\xi+s(\Phi-x\cdot\xi)$, $0\le s\le1$.
Let $\langle\cdot\rangle$ average over $y+r(x-y)$. Put
$$
 p_c=\langle\partial_x\Psi-\xi\rangle+
       (\tau w/M)\langle\partial_x C\rangle+j'C(x,\xi),\quad
 \Xi_s=\xi+s p_c,\quad A_s=D_\xi\Xi_s .
$$
At $w=z_y$, $j'=J_h=\langle\partial_x h\rangle$ the paired phase
is $(x-y)\cdot\Xi_s$. Before substitution the mixed estimates,
one extra scaled spatial derivative on $\partial_\xi C$ and Euler
give $[D_\xi p_c]_{r,*}+[p_c/\lambda]_{r,*}\lesssim_r D+\tau+|j'|$,
with bounded coefficients of $j'$. For a fixed small parameter
ball $\|D_\xi p_c\|\le1/4$ off zero. Extend $p_c(0)=0$, split
segments there and use contraction for the inverse. The forward
determinant $J_s$ is positive off zero by interpolation.

Use columns, $(A_s)_{ij}=\partial_{\xi_j}(\Xi_s)_i$,
$B_s=\operatorname{adj}(A_s)p_c$, $e_s=e^{\mathrm i(x-y)\cdot\Xi_s}$.
The columns of the adjugate are cyclic cross products of row
gradients, with zero divergence. Thus
$\operatorname{div}_\xi B_s=\operatorname{tr}(\operatorname{adj}(A_s)D_\xi p_c)
=\partial_s J_s$ and $A_s B_s=J_s p_c$ gives
$\operatorname{div}_\xi(e_s B_s)=\partial_s(e_s J_s)$.
Each component of $B_s$ replaces one column of the determinant
by $p_c$. All column increments are parallel to $j'$, giving
affine dependence of both $J_s$ and $B_s$. Integration yields
$$
 \mathcal K_s[g]-g(D_x)=
 \mathcal K_s[(1-J_s)g]-\int_0^s\mathcal K_a[\partial_\xi g\cdot B_a]\,da .
                                                                    \tag{R2}
$$
For $W=(1+|\xi|^2/\lambda^2)^{-2}$ truncate to annuli first.
Each boundary costs $O(L^3W(L))$ at radius $L$, vanishing at
either limit. The final integrands are bounded by $CW$ although
the absolute first moment diverges.

On a cube $Q$ of side $M^{-1}$ take $S_s=\mathbf1_Q T_s[\sqrt W]$.
The finite Hilbert–Schmidt starting bound is
$H=\sup_s\|S_s\|^2\le(2\pi)^{-3} M^{-3}\pi^2\lambda^3=(\lambda/M)^3/(8\pi)$.
A product $f(x)g(y)m(\xi)$ against $W$ costs
$H\|f\|_\infty\|g\|_\infty\|m\|_\infty$. The integrated product of
suprema is submultiplicative for integral representations.
Each entry of $D_\xi p_c$ has this cost $O(D+\tau)$ before the
factor $H$. Expand the coarse fields with a cutoff on a larger cube
in $Mx$. Four derivatives give summable $(1+|n|)^{-4}$ in dimension
three uniformly in $\xi\ne0$. Modes on the chord separate at the
endpoints. The remaining factors $Mh(y)$ and
$$
 J_h=(2\pi)^{-3/2}\int_0^1\!\int
       \mathrm i\zeta\widehat h(\zeta)
       e^{\mathrm i r x\cdot\zeta}e^{\mathrm i(1-r)y\cdot\zeta}
       \,d\zeta\,dr                                                \tag{R3}
$$
cost at most $\tau$. Euler gives the same small bound for
$p_c/|\xi|$. Thus $1-J_s$ and $-4\xi\cdot B_s/(\lambda^2+|\xi|^2)$
cost $O(D+\tau)$. Compressing (R2) yields $H\le1+C(D+\tau)H$,
hence $H\le2$. In L21-02 the alternative forward change of
variables gives $(11/10)(9/10)^{-2}-1=29/81<1/2$, also sufficient.
Local annular columns follow by the bounded input factor
$\mathbf1_\Omega(\xi/\lambda)W^{-1/2}$.

## 3. Derivative count and smooth comparison

For two cubes at scaled distance $a=|i-l|$ use independent
$X=(M(x-x_i),z)$ and $Y=(M(y-x_l),w)$ on enlarged boxes.
For $a$ large the derivative $M(i-l)\cdot\partial_\xi/a$ of
the phase difference divided by $a$ equals
$1+O(D+(1+\tau)/a)\ge1/2$. The chord factor $M(x-y)/a$ has
bounded derivatives and the two corrections carry $\tau/a$.
Four frequency integrations leave an amplitude with five box
derivatives bounded by $C(1+a)^{-4}[B]_9$ since $M/m_*\le C_0$.
Use zero steps on near pairs. No derivative hits a substituted tail.

For its localized eight-variable series Parseval gives
$$
 \sup_\xi\sum_{n,m\in\mathbb Z^4}
 (1+|n|^2+|m|^2)^5|b_{nm}(\xi)|^2
 \lesssim (1+a)^{-8}[B]_9^2 .
$$
Keep the supremum outside. Distinct disjoint frequency bumps of
unit height for each weighted coefficient would invalidate an
exchange. Substitute the two tails and pair the modes using the
local adjoint columns on modulated tests $g,f$. Their $L^2_\xi$
norms cost $C\|g\|_2,C\|f\|_2$. Cauchy–Schwarz first in the modes
at fixed $\xi$, then in $\xi$, works since
$(1+|n|^2+|m|^2)^{-5}\le\langle n\rangle^{-5}\langle m\rangle^{-5}$
and each weight sums in four dimensions. The pair bound sums in
three dimensions in both cube indices. Exhaust for compact inputs
and extend by density. On finite output unions the column product
with its adjoint uses $B=\sigma(x,z,\xi)\overline{\sigma(y,w,\xi)}$,
$[B]_9\lesssim[\sigma]_9^2$. Exhaust again. The absolute mode
proofs with $4+9$ or $5+10$ derivatives also work.

For $g=G(\xi/\lambda)$ the constant terms of the two amplitudes
in (R2) at $j'=0$ have order-nine seminorm
$O((D+\tau)\|G\|_{C^{10}})$ and the three linear coefficients
cost $O(\|G\|_{C^{10}})$. The frequency derivative on $g$
pays for $B_s/\lambda$. Apply the pair estimate at $w=z_y$ and
(R3) to each linear term. All modulations act isometrically on
full $L^2$, even when returning to the ball. Compact tests suffice
for Fubini. This proves the smooth comparison without a Taylor
expansion in $\lambda h$.

## 4. Independent multiplier and Taylor powers

**Supported under the stated tail regularity.** For L21-02 (8)–(10)
fix $y$, $X=Mx$, and let $U$ denote $a\cdot J_h$ with $r$ in
(R3) truncated below by $\eta>0$. For $\sigma=1,5/3$,
$$
 \|U\|_\infty\le |a|\tau,\quad
 \|U\|_{\dot H_X^\sigma}
 \lesssim |a| E M^{\sigma-1-\gamma}
 \int_\eta^1 (r/M)^{\sigma-3/2}dr\lesssim |a| E M^{-\delta}.
$$
The truncation gives $L^2_X$ at each fixed $\eta$. For
$R_0=e^{\mathrm i U}-1-\mathrm i U$, the ordinary gradient costs
$\|U\|_\infty\|\partial_X U\|_2$. For the second difference
Taylor at the midpoint gives the same product with $\Delta_z^2$
plus $C\|\Delta_z U\|_4^2$. Since $U$ is real,
$$
 \|\Delta_z U\|_4^4=\int U\Delta_{-z}((\Delta_z U)^3)
 \le 3\|U\|_\infty\|\Delta_z^2 U\|_2\|\Delta_z U\|_4^2 .
$$
Squaring the resulting second difference estimate and integrating
against $|z|^{-3-10/3}dz$ gives the $\dot H^{5/3}$ estimate by
Plancherel. For $w=(|\xi|^2+|\xi|^{10/3})^{1/2}$, $1/w\in L^2$.
The correct kernel multiplier estimate follows from
$$
 \int\|\widehat R_0(\xi,\cdot)f\|_{L_y^2}d\xi
 \le\|1/w\|_2\sup_y\|w\widehat R_0(\cdot,y)\|_2\|f\|_2
 \lesssim |a|^2\tau E M^{-\delta}\|f\|_2 .
$$
The output modulation is unitary. Remove the truncation on compact
tests by dominated convergence for locally bounded kernels, then
use density. Add $|a|\tau$ for the linear term. The six parameter
integrations give summable $(1+|n|)^{-6}(1+|n|)^2$ in three
dimensions. With fifteen amplitude derivatives this gives
$C^{21}$ comparison and $C^{r+21}$ cost times $\tau^r$ for the
actual remainder by extracting $r$ copies of (R3).

**Absolute estimates.** Write $R_1=|x-y|$, expand the forward
difference amplitude in $j'$ through degree $r-1$, $r\ge2$.
The polynomial uses at most $r+14$ derivatives of $G$. For the
remainder five integrations at scale $m_*$ give
$C_{G,r}\tau^r\lambda^3(1+m_*R_1)^{-5}$. In L21-01 the normalized
directional derivative is $e\cdot A_1 e$ with $e=(x-y)/R_1$ and
$A_1$ here the chord matrix at $s=1$. It is degree zero and at
least $1/2$. In L21-02 change to $\eta=\Xi_1(\xi)$ first.
The inverse Jacobian is $A_1^{-1}$ composed with the inverse map,
so repeated scaled derivatives are bounded by induction. Both
proofs preserve two Euler derivatives because
$[\xi\cdot\partial_\xi,m_*e\cdot\partial_\xi]=-m_*e\cdot\partial_\xi$
and degree-one changes preserve Euler derivatives. This uses
$r+7$ derivatives of $G$ in the remainder. In linear phase
variables two radial integrations give the angular integral
$2\pi\int_{-1}^1(1+\lambda R_1|s|)^{-2}ds=4\pi/(1+\lambda R_1)$.
In the original variables replace $s=e\cdot\omega$ by
$e\cdot\Xi_1(\omega)$, with derivative at least $1/2$ in the
middle strip and magnitude at least $1/4$ elsewhere.

The directional majorant has Schur cost $C\tau^r P_M^3$.
Keeping both gains gives $C\tau^r P_M^2$ by integration of
$\lambda^2 R_1(1+m_*R_1)^{-5}$. Taking only the smaller of the
separate bounds gives power $5/2$, since with $t=m_*R_1$ the
integral of $t^2\min((1+t)^{-5},(1+P_Mt)^{-1})$ is comparable
to $P_M^{-1/2}$ by splitting at $P_M^{1/4}$. At $\delta=1/6$
the exponents of $M$ before and after extracting $\tau$ are
$a-r/6$ and $a-(r-1)/6$.

| Power $a$ | First $O(E^r)$ | First $O(\tau E^{r-1})$ |
|---|---:|---:|
| $3$ | 18 | 19 |
| $5/2$ | 15 | 16 |
| $2$ | 12 | 13 |

Thus order 18 suffices for a small absolute directional bound.
For a linear slice bound use 19, or 13 with coupled integrations,
or use (R2). There is no lower bound here for the true remainder.

## 5. Exact realization of the scalar obstruction

Fix any admissible plane, $\gamma=2/3$, $I=J=[0,1]$,
$\lambda=c_* M^2$ with a fixed dyadic $c_*\ge\max(1,2/C_0)$.
In both drafts the chirp on a ball about $4M\mathbf e_1$ and
its reflected conjugate give real data, with $\partial_t F(0)=0$.
Rescaling gives $\|q(0)\|_2\simeq\alpha M^{-1-\gamma}$,
$\|q(0)\|_{H^{1+\gamma}}\simeq\alpha$ and
$\tau(0)\simeq\alpha M^{-1/6}$. In the oscillatory coordinate a
strip of radius $e^{-8M}$ about the stationary point costs its
length. Outside, the reciprocal phase derivative and its total
variation on each side are $O(e^{-8M})$. This verifies the
supremum gain uniformly in space.

**Second construction.** Take $m_0=\lceil e^{3M}\rceil$,
$b=M/(100m_0)$ and $k'\in\{1,\ldots,m_0\}^3$.
Put $\xi_{k'}=4M\mathbf e_1+3b k'$, $x_{k'}=k'/b$.
For a nonzero smooth bump $\chi_1$ supported in the unit ball let
$$
 F_+(\xi)=\alpha M^{-7/2-\gamma}\sum_{k'}
   e^{-\mathrm i x_{k'}\cdot\xi}\chi_1((\xi-\xi_{k'})/b),\qquad
 \widehat F(0,\xi)=F_+(\xi)+\overline{F_+(-\xi)} .
$$
Use zero time slope. The disjoint cells occupy volume comparable to
$M^3$ on $3M<|\xi|<5M$. This gives the same three sizes above.
Inverting each differentiated bump gives
$$
 |q(0,x)|\lesssim\alpha M^{-1/6}m_0^{-3}
   \sum_{k'}(1+|bx-k'|)^{-4}\lesssim\alpha M^{-1/6}e^{-9M}.
$$
Both constructions have global compatible Schwartz traces.

**Unit-time verification.** L13's short series alone would only
give length comparable to $1/M$. In the solved system the linear
matrices are symmetric since $H_0=m^{-1}$. The rational remainders
have one derivative and degree-$l$ coefficient sums bounded by
$C^l$ uniformly on the plane family. For degree $n$ insert a
linear group cutoff at radius $5Mn$. Four frequency derivatives
after rescaling cost $C(1+Mn|t|)^4$ by the unitary matrix
evolution, yielding that $L^\infty$ operator bound by kernel
integration. In $L^2$ the group is unitary.

For $r_\infty=e^{-5M}$, $r_2=C\alpha M^{-1-\gamma}$ the linear
term obeys both bounds on $[0,1]$. Induct on degree with support
$|\xi|\le5Mn$ and size $r_p n^{-2}(C_*r_\infty e^{Mt})^{n-1}$
in $p=2,\infty$. For a product of length $l\ge2$ place one factor
in $L^p$, the others in supremum. The derivative and group cost
$$
 Mn\int_0^t(1+Mn(t-s))^4 e^{M(n-l)s}ds
 \le e^{M(n-1)t}\int_0^\infty(1+z)^4e^{-z/2}dz .
$$
Convolution of $n^{-2}$ with itself costs $C n^{-2}$ by splitting
at $n/2$. The induction ratio is bounded by
$\sum_{l\ge2} C_2^l C_*^{1-l}<1$ with $C_*$ large.
Since $C_*e^{-4M}\to0$, the series converges in every spatial
Sobolev order for fixed large $M$, with $E\lesssim\alpha$ uniformly.
The solved rows recover time smoothness and $q=dF$ by integration.
The graph is exact with $Q\ge Q_p/2$.

Each degree costs $CM(1+\log n)$ times its supremum in $\Lambda$
by the kernel bounds and support. Thus $D\lesssim Mr_\infty$,
$(\lambda/M)\mathcal J\lesssim c_* M^2r_\infty^2$. Average for
the anchor and test at the allowed face zero. For fixed small
$\alpha>0$,
$$
 \frac{\tau(0)^r P_M^a}{D+\tau(0)}
 \simeq\alpha^{r-1}M^{a-(r-1)/6}.
$$
This diverges at $(r,a)=(18,3),(15,5/2),(12,2)$. In these
examples the pointwise tail slope is tiny. The scalar obstruction
coexists with the $O_{G,r}(\tau^r)$ operator bound of Section 4.

## 6. A genuine edge obstruction and the remaining scope

For $p=(0,A_1,0,0)$, admissible in any nonempty family,
put $l=A_1/\sqrt{1+A_1^2}$. At $M=1$ each of the three choices
of low and high sine data splits exactly by the cutoff. The
extension of L13 §3.1 to this family uses the same symmetry
and rational expansions verified above. Fixed spectral radius
gives smooth exact graphs with $E\lesssim\alpha$ and $Q\ge Q_p/2$.
Short symmetric intervals through zero give a good anchor there
by continuity, with $D\lesssim d\alpha$, $\tau(0)\simeq\alpha$
and $\lambda\mathcal J\lesssim\lambda d\alpha^2$.

At launch $\ell_0=v_{\rm t}=0$, so both phases equal
$\kappa(x)\cdot\xi$ with $\kappa=x+h g_v^{-1}(\ell_{\rm sp}+\partial_x A)$.
Write $\partial_x A(0)=a\mathbf e_1$, $\partial_x h(0)=b\mathbf e_1$.
Then $\kappa(0)=0$ and
$$
 D\kappa(0)=\operatorname{diag}(1+\beta,1,1),\qquad
 \beta=\frac{b(l+a)}{1+2la+a^2}\gtrsim\alpha^2 .
$$
The manuscript uses $(a,b)=(\alpha/2,8\alpha)$, the two notes
$(\alpha,\alpha)$. The map is a global diffeomorphism since its
derivative differs from identity by $O(\alpha)$.
For $Uw=w\circ\kappa$ and the sharp projection $\Pi$ the paired
operator is $U\Pi U^*$, with the inverse Jacobian in $U^*$.
At edge $\rho_*$ choose $\zeta_o=\rho_*(1+\beta/2)\mathbf e_1$
and $\zeta_i=\zeta_o/(1+\beta)$. For a unit smooth compactly
supported bump $a_0$ take
$w_\lambda=\lambda^{3/4}a_0(\sqrt\lambda x)e^{\mathrm i\lambda x\cdot\zeta_o}$.
Then
$$
 \|(\lambda^{-1}D_x-\zeta_o)w_\lambda\|_2+
 \|(\lambda^{-1}D_x-\zeta_i)U^*w_\lambda\|_2\lesssim\lambda^{-1/2}.
$$
The scaled bump derivative and the transformed gradient variation
cost $O(\lambda^{-1/2})$, the Jacobian derivative $O(\lambda^{-1})$.
Thus the wrong sides have norm $O(1/(\sqrt\lambda\beta))$.
Take $\lambda\to\infty$ before $\alpha\to0$, or use either
$\alpha=\lambda^{-1/8}$ or $\lambda^{-1/6}$ as in the notes.

At the inner edge $\|\Pi w_\lambda\|_2\to1$ and
$\|\Pi U^*\Pi w_\lambda\|_2\to0$. The compressed Gram has no
uniform positive lower bound. The two-sign sharp trace adjoint
on $(\Pi w_\lambda,0)$ has norm $\sqrt2\|\Pi U^*\Pi w_\lambda\|_2$,
excluding a uniformly bounded right inverse for that launch.
At the outer edge the uncompressed quadratic form has the reverse
discrepancy. Upper bounds for sharp restrictions of a bounded
column survive. Use a smooth plateau about the sharp data band.
For the value column $S$ the compression $\Pi SS^*\Pi$ differs
from identity on the band by $O_\vartheta(D+\tau)$ by smooth
comparison. The Neumann inverse and the off-band value estimate
in L21-01 follow since the flat multiplier commutes with $\Pi$.

**Conditional and deferred.** The stopping count of L21-01 uses
$\sum_i D_i\le\sqrt{M|J|\mathcal J_J}$ on disjoint pieces and
additivity of length and mass, including for multiple bursts.
Uniform control by multiplying the individual value inverse
estimates would require control of $\sum_i(D_i+\tau_i)$.
The count alone supplies no such bound. The first further test
posed by both notes for the smooth two-sign wave is
$$
 \sup_{t\in I}\|\mathcal B_t\mathcal A_t^*-\mathcal M(D_x/\lambda)\|_{2\to2}
 \stackrel{?}{\lesssim}_\vartheta E+D,\qquad
 \mathcal M(\zeta)=2\vartheta(\zeta)^2
 \begin{pmatrix}1&0\\0&|\zeta|^2\\ \mathrm i\zeta&0\end{pmatrix},
$$
where $\mathcal A_t f=(\lambda\psi,\mathrm i\partial_t\psi)$ and
$\mathcal B_t f=(\mathcal A_t f,\partial_x\psi)$. The manuscript
separately defers the $L^1_I L^2_x$ wave error at cost
$D+\mathcal J+(\lambda/M)\mathcal J$. Test these by factoring
the rough rows outside the columns before applying the operator
estimates. Full trace inversion, derivative leakage, wave bounds,
dispersion, transfer and mass closure lie outside this review.
The fixed-time bounds at $\gamma=2/3$ give no unrestricted
endpoint conclusion.

## Versions and checks

| Local file | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L21.md) | Hypotheses and (L21.1)–(L21.2) | 27D82ECD0C68 |
| [Fixed-time manuscript](../tex/fixedtime.tex) | §§1–4, Lemma 1 | D1B68587F49D |
| [First derivation](L21-01-fixed.md) | (1)–(17), initialization and count | B3E8B5E22158 |
| [Second derivation](L21-02-sharp.md) | (1)–(18), both edges | B64610086ACB |
| [Frame](../tex/frame.tex) | §§1, 3.1, vertical projection and solved system | B24472725A08 |
| [Rays](../tex/rays.tex) | Lemmas 1–2, §3, vertical coefficient | 652A7846F055 |
| [Ray calculation](L20-01-rays.md) | (12)–(14) | E5A563CF26C6 |
| [Cutoff](L20-02-cutoff.md) | (15) | 91EE1AA85452 |
| [Earlier comparison](L4-04-result.md) | (2)–(7), remainder and edge test | 490EEDC2A1A4 |

An exact rational arithmetic check of the adjugate identity,
determinant derivative and affine dependence passed 1,125 parameter
choices. Rational exponent checks returned $(12,13),(15,16),(18,19)$.
These computations test algebra and powers only.
