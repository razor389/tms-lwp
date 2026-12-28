# L34-02 · Physical graphs and the time supremum in each block

26 December 2026 · Independent calculation for [L34](L34.md)

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L34.md) | Assume (L34.1)–(L34.2) for the compatible cutoffs, including differences. Test (L34.3)–(L34.4). | 51C8AFA508FC |
| [Conventions](../notes/notation.md) | Plane matrix, signs, positive norms, spatial blocks | F19C3033D2F3 |
| [L13](../tex/frame.tex) | §1, eq:frame-symbols, Lemma 1, eq:frame-main for the frame distinction | B24472725A08 |
| [L31](../tex/completion.tex) | Lemma 1, §§2–3, eq:lim-envelope, eq:lim-time, eq:lim-count through eq:lim-tail, Lemma 3 and eq:lim-pulse through eq:lim-array | 7E3A111AEA50 |
| [L33](../tex/local.tex) | §1, Lemma 1, eq:loc-product for fixed cutoffs, Lemmas 4 and 7 and §9 | 3336B178A42D |

**Result.** Both estimates follow, with $K$ any positive length
closed **interval** in $J$. There is a sharper logarithmic
bound at equality. Only one solution needs the local weighted
hypothesis to propagate equality. I use no comparison of unequal
data at arbitrary radius.

## One family of planes and one physical interval

Use real data on $\mathbb R^3$, $s=1+a$, $a\ge5/3$ finite,
$r=\min(a,7/4)$, $\rho=r-3/2$, $\vartheta=2\rho$,
$\Delta=r-5/3$. Write $G=(\phi_1,\partial_z\phi_0)$,
$Q(P)=1+m^{-1}(P,P)$ with $m=\operatorname{diag}(-1,1,1,1)$.
Assume $A_r(G)\le M$ and $Q(G)\ge q_0>0$ as in the card.
All norms use positive components, $d\tau,dz$ in physical
coordinates and the indicated Lebesgue measures under rescaling.
Constants allow $M,q_0,r$, the fixed profiles and the order
displayed. We keep the dependence on $R=2^{-k}\le1/2$ explicit.

Allow room for $M+1,3q_0/4$. Point evaluation is bounded by
Fourier Cauchy–Schwarz since $\langle\xi\rangle^{-5/3}\in L^2$.
Thus all $p_i=G(Ri)$ lie in the one compact family
$|p|\le C(M+1)$, $Q_p\ge3q_0/4$. Define
$$
 \sigma=\tau/R,\qquad Y=z/R,\qquad y=Y-i,\qquad
 (t,x)=C_i(\sigma,y)=(n_i\sigma,D_i(y+\beta_i\sigma)),
 \tag{1}
$$
where $D_i=(I_3+p_{i,\rm sp}p_{i,\rm sp}^T)^{1/2}$,
$\beta_i=p_{i,0}D_i^{-2}p_{i,\rm sp}$,
$n_i=\sqrt{Q_{p_i}}/\det D_i$. In particular $0<c\le n_i\le1$,
$\det C_i=\sqrt{Q_{p_i}}$, and the matrices and their inverses
are uniformly bounded. This preserves the physical slices.

For the cutoff $\eta$ of the card write
$$
 \begin{aligned}
 f_{i,0}(y)&=\eta(y)\big[
 R^{-1}(\phi_0(Ri+Ry)-\phi_0(Ri))-p_{i,\rm sp}\cdot y\big],\\
 f_{i,1}(y)&=\eta(y)(\phi_1(Ri+Ry)-p_{i,0}),\qquad
 E_i=(f_{i,1},\partial_y f_{i,0}).
 \end{aligned}
$$
Use chart height $F_i(0)=f_{i,0}\circ D_i^{-1}$ and slope
$$
 v_i=\big(n_i^{-1}(f_{i,1}-\beta_i\cdot\partial_y f_{i,0}),
             D_i^{-T}\partial_y f_{i,0}\big)\circ D_i^{-1}.
 \tag{2}
$$
The height has a finite ball and its gradient is the spatial
row of $v_i$. Spatial frequencies satisfy $\xi_y=D_i^T\xi_x$.
Thus each chart block of $v_i$ uses at most a fixed number of
$E_i$ blocks at bounded index distance, including the ball.
Their $L^2$ norms pay at most a constant since
$dx=\det D_i\,dy$. Both $H^b$ and the shifted weights
$w_{h+l}=\sqrt{1+h+l}$ transfer uniformly for $h\ge0$.

By (L34.1) choose a dyadic $R_*\le1/2$ so that for all
$R\le R_*$ the chart sizes $A_r(v_i)\le C R^\rho(M+1)$
are strictly below L31's threshold, with $e_i=\|v_i\|_{H^r}$
at most $c_{31}\sqrt\Delta$ for $\Delta>0$. We may instead impose
$e_i\le c_{31}\Delta^{3/4}$ to keep the subsequent quadratic
mass constant uniform in the gap. Both choices depend only on
the indicated lower parameters. The small chart coefficient ball
can be fixed once. No threshold at the higher order $a$ is used.

Let $q^{(i)}=dF_i$ be L31's solution. For all
$\tau\in J=[-R/2,R/2]$ define
$$
 \begin{aligned}
 \phi^{(i)}(\tau,z)&=\phi_0(Ri)+R
     [p_i\cdot(\sigma,y)+F_i(C_i(\sigma,y))],\\
 P^{(i)}(\tau,z)&=p_i+V_i(\sigma,y),\qquad
 V_i=C_i^T q^{(i)}\circ C_i,\\
 \partial_\sigma V_i&=C_i^T\big[
 n_i\partial_t+(D_i\beta_i)\cdot\partial_x\big]q^{(i)}\circ C_i .
 \end{aligned}                                                    \tag{3}
$$
In the last row differentiate before composition. In particular
$P^{(i)}=d_X\phi^{(i)}$, including the time row.
The affine constant restores the original height on $B_{4R}(Ri)$
at time zero. The lapse factor $n_i\le1$ places the whole slab
inside the chart interval. L31 gives
$Q(P^{(i)})\ge3Q_{p_i}/4\ge9q_0/16$ even with the enlarged data.

For $\mathcal P(P)=Q(P)^{-1/2}m^{-1}P$ the integral of
$\mathcal P(P^{(i)})\cdot d_X\psi$ against $d\tau\,dz$ equals
$$
 \frac{R^3}{\det C_i}
 \int C_i\mathcal P(p_i+C_i^Tq^{(i)})\cdot d_{t,x}\widetilde\psi\,dt\,dx
 =0
$$
by L31, with $\widetilde\psi$ the transported test. Thus we use
the original graph equation, preserving both signs of time.
Here $\mathbf g=m+P\otimes P$, $g=I_3+P_{\rm sp}\otimes P_{\rm sp}$,
$n^2=Q/(1+|P_{\rm sp}|^2)$, $T=-n\mathbf g^{-1}d\tau$,
$\partial_\tau=nT+P_{\rm t}P_{\rm sp}/(1+|P_{\rm sp}|^2)$
where $P_{\rm t}=\partial_\tau\phi$. The metric volume
$n\,d\tau\,d\mu_g=\sqrt Q\,d\tau\,dz$ does not enter the coordinate
divergence test. The margin and the uniform $L^\infty$ bound
on $P$ control these coefficients and $1/n$.

On each compact cylinder the full patch slope satisfies L33's
local $H^{5/3}$ and $Z_\infty$ hypotheses. Indeed L31 gives
$X_r$ and, at equality, $Z_I$ for the perturbation. In the
strict case $\sup_l w_l2^{-\Delta l}<\infty$. Smooth spatial
cutoffs preserve these bounds by eq:loc-product, and a fixed
dilation and shear preserve them by frequency overlap (there
are only finitely many exceptional low blocks for fixed $R$).
Cut off the constant plane separately. At a point of overlap
of the balls $B_{4R-|\tau|}(Ri)$ choose a ball about that point
of radius strictly greater than $|\tau|$ contained in both
initial balls. L33 Lemma 7 on its shrinking cone gives equality
of slopes and a constant height difference, zero by the base.
This works up to both faces and across time zero. The balls
cover the slab and contain $B_{3R}(Ri)$ there. The common
height and slope solve the equation distributionally by
locality. In a partition test all cutoff derivatives cancel
since the flux has a common value.

## Projecting the sum and the separate products

Take a smooth $\zeta$ supported in $B_2$ whose integer translates
sum to one, obtained by normalizing a bump positive on
$\overline B_1$. Write $\zeta_i(Y)=\zeta(Y-i)$. For any cell
set $U$, use $\mathcal T_U W=\sum_{i\in U}\zeta_i(Y)W_i(\sigma,Y-i)$.
View this as a physical function. For the full lattice,
$$
 P=\mathcal T(p+V),\qquad
 \partial_X P=R^{-1}\mathcal T(\partial_{\sigma,y}V).
 \tag{4}
$$
In the second identity the spatial cutoff derivatives sum to
zero by agreement. For a proper subset the right side represents
cut products of the derivatives, without differentiating the cut.

Use only the real even spatial multipliers of the conventions,
$D_Y=-\mathrm i\partial_Y$, $P_l$ built from $\chi$, with
$P_0=\chi(D)$. For a physical output $j\ge0$ let $d=j-k$.
In $Y$ its multiplier is
$$
 \Pi_{j,k}=\chi(2^{-d}D_Y)-1_{\{j>0\}}\chi(2^{1-d}D_Y).
$$
For $(v,w)=(\infty,2)$ or $(2,\infty)$ put
$$
 A_l=\Big(\sum_{i\in U}\|W_{i,l}\|_{L^v(K/R)L^w_y}^2\Big)^{1/2}.
$$
Here $W_{i,l}$ is the $l$th chart block transported as in (3),
using a chart derivative block for the differentiated list.
Its spatial Fourier support is in a ball of radius $C2^l$
and outside $c2^l$ if $l>0$. Include constant planes only
at $l=0$, with separate cost $(|K|/R)^{1/v}\|(p_i)_{i\in U}\|_2$
in $A_0$. Only their cut products are measured in space.

For any even $m_0>0$ the following bound holds also for the
$\ell^2_i$ norm of the separate product norms on the left, with
the mixed norm taken first,
$$
 \|P_j\mathcal T_U W_{\cdot,l}\|_{L^v(K)L^w_z}
 \lesssim_{m_0} R^{1/v+3/w} 2^{-m_0|d_+-l|} A_l .
 \tag{5}
$$
First consider finite lists. Bounded overlap **before** projection
controls either spatial norm by the square sum of the cell norms
at that time. For $v=2$ integrate this sum. For $v=\infty$
put the supremum inside the sum as an upper bound. The projection
has uniformly bounded kernel $L^1$ norm. If $d>l$, use instead
the inverse annular Laplacian power at cost $C2^{-m_0d}$,
and differentiate the products at cost $C2^{m_0 l}$.
If $l>d_+$ write $W_{i,l}=2^{-m_0l}(-\Delta_Y)^{m_0/2}B_{i,l}$
with $B_{i,l}$ of comparable cost by a smooth enlarged annular
inverse. Move derivatives onto the product and the cutoff using
$$
 \zeta_i\partial^\alpha B_{i,l}
   =\sum_{\nu\le\alpha}(-1)^{|\nu|}{\alpha\choose\nu}
        \partial^{\alpha-\nu}((\partial^\nu\zeta_i)B_{i,l}).
$$
The outside derivatives cost at most $C2^{m_0 d_+}$ on
$\Pi_{j,k}$, also on the physical ball. This proves (5)
without any support assumption after projection.

Explicitly the cutoff commutator at scale $d$ integrates
$[\zeta_i(Y-H)-\zeta_i(Y)]W_{i,l}(\sigma,Y-H-i)$ against the
kernel of $\Pi_{j,k}$ in $H$. For fixed $H$ the two families
of supports each have bounded overlap. The difference costs
$C\min(1,|H|)$ and the integral thus gains $C2^{-d_+}$.
For separated frequencies the second product
$\zeta_i\Pi_{j,k} W_{i,l}$ vanishes, so the full decay in
(5) applies there. The projections commute with time derivatives.
No common sign, wave partition or chart time is required.

For $0<b<m_0$ multiply by $2^{bj}$ and optionally by $w_j$.
For $d\ge0$ the kernel on $2^{bl}A_l$ (respectively
$w_{k+l}2^{bl}A_l$) after removing $R^{1/v+3/w-b}$ is at most
$$
 \sqrt{1+|d-l|}\,2^{-(m_0-b)(d-l)_+-(m_0+b)(l-d)_+}.
$$
For $-k\le d<0$ it is bounded by $2^{bd-(m_0+b)l}$.
Young and the geometric series give uniform $\ell^2_j$
or $\ell^6_j$ bounds from the corresponding input norm.
This includes $j=0$, $l=0$, and high input into every low output.
The same sum works for the commutator by the separated bound
and the finite width remaining strip.

## Slope, time row, height and geometry

Taking $(v,w)=(\infty,2)$ on $J$ introduces the spatial factor
$R^{3/2}$. By (3), L31 Lemma 1 and (5), for $b=r,a$,
$$
 \begin{aligned}
 &\|\mathcal T_U(p+V)\|_{X_b(J)}
    +R^{-1}\|\mathcal T_U(\partial_{\sigma,y}V)\|_{X_{b-1}(J)}\\
 &\quad\lesssim_b R^{3/2-b}
      \Big(\sum_{i\in U} (|p_i|^2+\|E_i\|_{H^b}^2)\Big)^{1/2}
 \lesssim_b D_b .
 \end{aligned}                                                    \tag{6}
$$
Here $D_b=\|G\|_{\dot H^b}+R^{-b}\|G\|_2$ and we use (L34.1)
also at the lower order. In the derivative estimate
$R^{-1}R^{3/2-(b-1)}=R^{3/2-b}$. Both bounds hold for the
$\ell^2_i$ norm of the separate $X$ norms. Hence the cell
tails tend to zero. Finite sums are continuous in $H^b$ and
the derivative lists in $H^{b-1}$ by L31 and strong continuity
of translations. The $X$ bounds imply convergence there by
finite frequency overlap and Plancherel. Thus $P\in C H^a$
and $\partial_XP\in C H^{a-1}$, with one-sided time traces.

For clarity the full physical connection satisfies
$$
 \mathbf\Gamma^\alpha_{\beta\gamma}
   =(\mathbf g^{-1}P)^\alpha\partial_\beta P_\gamma,\qquad
 \Theta_{\beta\gamma}=Q^{-1/2}\partial_\beta P_\gamma,\qquad
 k_{ij}=-n\mathbf\Gamma^0_{ij}.
$$
These also have $X_{b-1}$ bounds $C_b D_b$. Indeed after
removing $R^{-1}$ each is a sum of chart terms
$B(q)\partial_j q$ with $j$ spatial and smooth uniform
coefficients, by L31 eq:lim-solved for the time row.
For $s_l=\mathsf S_l q$, the increment is
$$
 B(s_l)\partial_j P_l q+
 \left(\int_0^1 dB_{s_{l-1}+\lambda P_lq}[P_l q]\,d\lambda\right)
          \partial_j s_{l-1}.
$$
Use $s_{-1}=0$. With $v'=0,m_0$ spatial derivatives,
the supremum $L^2$ cost is at most
$C_{m_0}2^{(1+v')l}\sup\|P_l q\|_2$ by placing the displayed
block in $L^2$ and all truncated factors in $L^\infty$.
The chart output $j'$ at weight $b-1$ therefore has kernel
$2^{-(m_0+1-b)(j'-l)_+-(b-1)(l-j')_+}$ on the $b$ blocks.
Use (5) on these chart outputs. This controls every connection
slot at the indicated order. L13's $L^\infty$ bound by $B(t)^2$
is for $\mathbf D e$ in its particular frame. A deformation
tensor bound alone would not give the above full array.

Integrating $P_{\rm t}=\partial_\tau\phi$ from $\phi_0$ recovers
the common height, as each point lies in a fixed inner cylinder.
On the ball
$\sup_J\|P_0\phi\|_2\le\|P_0\phi_0\|_2+(R/2)\sup_J\|P_0P_{\rm t}\|_2$.
For $j\ge1$, $2^j\|P_j\phi\|_2\le2\|P_j P_{\rm sp}\|_2$.
This gives (L34.3), including $C H^s\cap C^1 H^{s-1}$ by
the same inequalities for two times. No sum of the separate
height constants is needed.

## The weighted block sum

At $r=5/3$ define for $h=0,k$
$$
 S_h(U)=\left\|\left(w_{h+l}2^{rl}
       \Big(\sum_{i\in U}\|P_l E_i\|_2^2\Big)^{1/2}\right)_l\right\|_6,
 \qquad B_h(U)=S_h(U)+w_h\|(p_i)_{i\in U}\|_2 .
$$
These letters denote input numbers only. For
$d_l^r(q)=2^{rl}\sup_{[-1,1]}\|P_l q\|_2$, use L31
eq:lim-envelope with integer order two. It passes by
the smooth convergence in §3. After summing in $i$,
$$
 \sum_{i\in U} w_{h+l}^2 d_l^r(q^{(i)})^2
 \lesssim \sum_m (1+|l-m|)2^{-|l-m|/2}
             w_{h+m}^2\sum_{i\in U} d_m^r(E_i)^2 .               \tag{7}
$$
Here $d_m^r$ for traces omits time. We weakened the upper
decay $2(2-r)=2/3$ to absorb the bounded changes of indices
in (2). Apply Young in $\ell^3_l$ then take a square root.
Using (5) with $w_j$ gives
$$
 Z_J(\mathcal T_U(p+V))\lesssim R^{-1/6}B_k(U)
 \lesssim Z(G)+\sqrt{1+k}\,R^{-5/3}\|G\|_2 .                     \tag{8}
$$
The first bound holds also with the separate block suprema
square-summed in $i$ **inside** the sixth power norm.
The last step uses (L34.2). Exchanging the order to
$\ell^2_i\ell^6_j$ would require more than this argument.

## Observation on every interval

Let $H=|K|/R\le1$, $I_i=n_i K/R$ of length $h_i=n_i H$,
and $F_U=\mathcal T_U(p+V)$. Applying (5) with $(2,\infty)$
and $b=1/2$ leaves $R^{1/2-1/2}=1$. Thus
$$
 \mathcal I(F_U,K)\lesssim H\sum_{i\in U}|p_i|^2
            +\sum_{i\in U} n_i^{-1}\mathcal I(q^{(i)},I_i).
 \tag{9}
$$
The same right hand side bounds the sum of the masses of
the separate products. The time Jacobian is inside the cell
sum. L31 eq:lim-mass uses each actual interval, counting both
signs and adding the two parts if it crosses zero. In the
strict case the excess is
$$
 \Delta^{-3}h_i^{1+6\Delta} e_i^6
 \le h_i^\vartheta e_i^2
 \begin{cases}
 c_{31}^4 & (e_i\le c_{31}\Delta^{3/4}),\\
 c_{31}^4/\Delta &(e_i\le c_{31}\sqrt\Delta).
 \end{cases}
$$
Here $1+6\Delta-\vartheta=2/3+4\Delta$. At equality put
$T_6(U)=\sum_{i\in U} Z(E_i)^6$. Then
$$
 \begin{aligned}
 \mathcal I(F_U,K)
 &\lesssim H^\vartheta\sum_{i\in U}(|p_i|^2+\|E_i\|_{H^r}^2)
       +1_{\{\Delta=0\}} H T_6(U),\\
 T_6(U)&\le S_0(U)^6
 \lesssim R\big(Z(G)+R^{-5/3}\|G\|_2\big)^6 \quad(\Delta=0).
 \end{aligned}                                                    \tag{10}
$$
Indeed each sum of sixth powers is bounded by the cube of
the sum of squares, followed by (L34.2) at $h=0$.
Together with $H^\vartheta R^{2r-3}=|K|^\vartheta$, (10)
proves (L34.4). If $T_6(\mathbb Z^3)\lesssim R Z(G)^6$,
the last cost in the mass is just $C|K|Z(G)^6$.

### A direct check of the sixth power input

In fact use the shifted trace $Z_k$ from L33. Split the
original data as $G_-=\mathsf S_{k-1}G$, $G_+=G-G_-$,
applying the same cut on the heights. All extension operations
are linear. For $G_+$, (L34.2) at shift $k$ suffices since
$w_k R^{-3/2}\|G_+\|_2\lesssim R^{1/6} Z(G)$ by summing the
high annuli geometrically, and $Z(G_+)\lesssim Z(G)$.
The localization inequalities are linear norm bounds, with
no timelikeness needed for the separated inputs. Equivalently
one can multiply each by a sufficiently small scalar before
applying the inequalities with a fixed positive margin.

For $l<k$ write $g_l=P_lG$, $\lambda=2^l$. For $j=1,2$,
$$
 \Big\|\big(\sup_{B_{8R}(Ri)}|\partial_z^j g_l|\big)_i\Big\|_6
     \lesssim R^{-1/2}\lambda^j\|g_l\|_6.
$$
Indeed reproduce the derivative with a smooth enlarged
multiplier. Since $R\lambda\le1$, its absolute kernel
throughout the ball is bounded by
$C\lambda^{3+j}(1+\lambda|Ri-z|)^{-6}$. Jensen after
normalization and the lattice sum $\lesssim (R\lambda)^{-3}$
give the bound. Centering and the mean value formula give
one factor $R\lambda$ even on the zeroth row of $E_i(g_l)$.
For the height times a derivative of $\eta$, integrate the
centered gradient radially, using at most its first derivative
for the $H^2$ bound. Thus by Bernstein
$$
 \Big\|(\|E_i(g_l)\|_{H^2})_i\Big\|_6
 \lesssim R^{1/2}\lambda^2\|g_l\|_2
 =R^{1/6}2^{-(k-l)/3}d_l^{5/3}(G).
$$
Since $Z_k\lesssim w_k\|\cdot\|_{H^2}$ and
$w_k/w_l\le \sqrt{1+k-l}$, Hölder in $l$ proves
$$
 \sum_i Z(E_i)^6\le\sum_i Z_k(E_i)^6\lesssim R Z(G)^6 .
 \tag{11}
$$
This uses sixth powers only and also holds for differences.

### Keeping the short interval logarithm

Set $\ell(d)=1+\log_2(1/d)$ for $0<d\le1$. Work first on
one side of zero. For $r=5/3$, L31 eq:lim-tail with all
outputs, $x_i=h_i^{-1/3}\mathcal I(q^{(i)},I_i)$, gives
$$
 x_i\lesssim \sum_l g(2^l h_i) C_{il}^2
             +h_i^{2/9}x_i^{2/3} Z(v_i)^2,\qquad
 C_{il}^2=\sum_m2^{-|l-m|/4}d_m^r(v_i)^2,\quad
 g(y)=y^{-1/3}\log(1+y).
$$
Young absorbs half of $x_i$ at cost $C h_i^{2/3}Z(v_i)^6$.
The inequality passes at each fixed interval by L31 §3,
or by taking finite output sums in the absorbed estimate.
For $l_*=\log_2(1/H)$, $h_i\simeq H$ gives
$$
 g(2^l h_i)\lesssim (1+|l-l_*|)2^{-|l-l_*|/3},\qquad
 \frac{1+k+l_*}{1+k+l}\le1+|l-l_*|.
$$
As in (7), $\sup_l w_{k+l}^2\sum_{i\in U} C_{il}^2
\lesssim S_k(U)^2$ by the summable kernel with exponent
$1/4$ and the $\ell^3$ bound. Sum over $i$ first and then
over $l$. For planes use $H^{2/3}(1+k+l_*)\lesssim1+k$.
Consequently
$$
 \mathcal I(F_U,K)\lesssim
 \frac{H^{1/3}}{1+k+l_*} B_k(U)^2 + H T_6(U).
 \tag{12}
$$
The same estimate holds for the sum of separate masses.
For a crossing interval apply this to the two parts separately
and use monotonicity in $H$ of each time factor. With
(L34.2), (11), and $1+k+l_*=\ell(|K|)$, this gives
$$
 \mathcal I(P,K)\lesssim
 \frac{|K|^{1/3}}{\ell(|K|)}
  \big(Z(G)+\sqrt{1+k}\,R^{-5/3}\|G\|_2\big)^2
     + |K| Z(G)^6 .                                              \tag{13}
$$
Without (11) the last term can use (10). Summing L31
Lemma 3 cell by cell with $Z(v_i)^2$ would lose (12).

## Tails, uniqueness and sharpness

For fixed $R$ the estimates hold on arbitrary subsets of
cells. In (6), (8), (10), (12) take $U=\{|i|>N\}$.
Every right hand cell norm tends to zero by absolute summation
or by dominated convergence in the **outer** sixth powers.
For (12) this holds even after multiplying by
$\ell(|K|)|K|^{-1/3}$ and taking the supremum over $K$,
since $\sup_{d\le1}d^{2/3}\ell(d)<\infty$. Thus the estimates
pass from finite lists and frequency truncations. In detail,
in each mixed input space (5) bounds the discarded block
list by its sequence tail, finite by (6), (7) or (9) and L31.
Physical projected limits identify with the blocks of the sum
by convergence in distributions, and finite frequency sums
then give the asserted inequalities. For convergent initial
data with common $R$, even with changing planes, the input
tails are uniformly small by (L34.1)–(L34.2) on differences,
(11), and comparison with the limit and a finite initial
list. The same holds on compact sets by finite covers.
This settles the spatial tails. Continuity for the remaining
finite list with varying planes is a separate issue.

L33 Lemmas 1 and 7 apply to any distributional graph competitor
on common compact cones, with a locally uniform positive margin
and local $L^\infty_\tau H^{5/3}_z$ slope through included faces.
The constructed reference satisfies the required local
$Z_\infty$ bound by (6) at positive gap and (8) at equality.
No weight, approximation or mass bound is needed on the
competitor. Equality of canonical full slope traces on the
base propagates in either direction with a constant height
difference, zero for matching heights. This yields global
uniqueness on the common slab and independence of cutoff,
radius and plane choices producing such graphs. L33 Lemma 4
also gives quantitative comparison on sufficiently small
balls with its two-sided local $A_r$ hypotheses. The
corresponding unequal-data assertion with only a one-sided
weight is unsupported by this proof.

**Assembled graph.** By uniqueness we can estimate at $R_*$
and restrict to any smaller $J$. Since $\|G\|_{H^{5/3}}\lesssim
Z(G)$ by Hölder and $Z(G)\le M$ at equality, (13) implies
$$
 \mathcal I(P,K)\lesssim_{M,q_0}
        |K|^{1/3}Z(G)^2/\ell(|K|).
 \tag{14}
$$
Similarly the strict estimate has power $2r-3$ with
$C_{M,q_0,r}\|G\|_{H^r}^2$. If using the higher input norm,
L31 Lemma 3 in (9) gives power $\theta_a=\min(2a-3,1)$
for every $a>5/3$ with $C_{M,q_0,r,a}\|G\|_{H^a}^2$.
Indeed in unit variables bound the plane term by
$H^{\theta_a}$ and apply (L34.1) at $a$ with $R=R_*$.

To test the powers take the smooth exact zero-plane graphs
of L31 §5 with zero initial height and velocities
$\delta_j\lambda^{3/2-b}\psi(\lambda z)$, $\lambda=2^j$,
where $\psi$ is real annular Schwartz with nonzero projected
value at zero. For $b=r$ or $b=a<2$ take $\delta_j=\delta$
at positive gap and $\delta_j=\delta/w_j$ at equality.
They have the required bounded input norms and common
margin for fixed small $\delta$. L33 identifies them with
the assembled solutions. The projected time derivative has
supremum at most $C_b\delta_j\lambda^{5/2-b}$ by L31 and
Bernstein. Thus for $d=c_b/\lambda$ the projected velocity
retains half its initial size on $[0,d]$, giving
$\mathcal I\gtrsim_b d^{2b-3}\delta_j^2$. This attains (14)
and the strict powers, with $b=r$ testing only the lower
input when $a>r$. For $a\ge2$ one fixed nonzero smooth
velocity gives the order $d$ by continuity.

For $5/3\le a<2$ the mass divided by the sharp time factor
tends to zero uniformly on compact sets in the data topology.
Indeed use $R=R_*$ and discard a spatial tail by (12) or
the higher order version of (9). In the remaining finite
cells the chart inputs form compact sets by (2). To see
this for varying $D_i$, approximate the traces by finite
frequency cutoffs and then by Schwartz functions there,
using uniform bounds for the slice transformations, including
the weighted bound. On Schwartz functions continuity follows
by differentiation and decay, and $H^2$ controls $Z$.
Apply the proof of L31 Lemma 3 on those compact input
sets. Its uniformity under changes of plane follows directly.
At equality the tail in eq:lim-tail after multiplication by
$\ell(h_i)$ tends to zero by the same weight ratio as in
(12) with $k=0$ and the uniform sixth-power tails in
eq:lim-weight. The excess uses boundedness of
$h_i^{2/9}\ell(h_i)$ and bounded normalized mass. At positive
gap the output coefficients in eq:lim-top have uniform
$\ell^2$ tails by eq:lim-envelope and eq:lim-time. All
kernels are independent of the plane. A fixed list of
outputs costs $O(h_i)$ by Bernstein. Now $h_i\simeq |K|/R_*$
and the plane mass costs $O(|K|)$. This argument uses only
compactness of transformed inputs.

**Separate terms.** Take a smooth compact velocity equal to
a small nonzero constant on $B_2$, with zero height. In
$\gtrsim R^{-3}$ cells inside $B_1$ the cut slope equals
this constant times $\zeta_i$ throughout $J$ by cone
agreement with the plane. The physical output $j=k$ of
each has $L^2$ size comparable to $R^{3/2}$ and supremum
size comparable to one by dilation and the nonzero annular
projection of $\zeta$. Thus the separate $X_a$ square sum
costs at least $cR^{-2a}$, the weighted mixed norm at least
$cw_kR^{-5/3}$ and the sum of masses on $J$ at least
$cR^{-3}$. This explains the low scale price before assembly.
For the height ball take $\phi_0=L^{-3/2}\psi_0(z/L)$
with a fixed nonzero smooth compact $\psi_0$ and $\phi_1=0$.
For fixed $R$ the slope cost tends to zero as $L\to\infty$
while $\|P_0\phi_0\|_2$ tends to $\|\psi_0\|_2$.

**Interval limitation.** A whole-slab estimate alone cannot
replace (9) with its interval input. For $a=r$, set
$d=\lambda^{-1+\epsilon}$, $0<\epsilon<1/3$,
$A=\lambda^{-\epsilon(1-\vartheta)/2}$ and take the test
height $A\lambda^{1/2-r}\psi(\lambda z)\eta_0(\tau/d)$
with smooth compact time cutoff one near zero and a nonzero
projected spatial gradient. Its slope $X_r$ and
derivative $X_{r-1}$ cost $O(A)$ since $\lambda d\ge1$,
and the additional weight costs $O(w_j A)$ at equality.
The whole mass is $O(d^\vartheta)$ yet the mass on a
central interval of length comparable to $d$ divided by
$d^\vartheta$ is bounded below by the spatial rows.
This tests a norm implication only. L31 counts on intervals.
Replacing intervals by arbitrary disconnected sets of the
same measure would need a further argument.

All bounds above are uniform on smooth approximants with
the enlarged lower bounds and common $R$ in the allowed
range. The logarithmic gain presupposes the weighted trace.
The first missing unweighted input is a small-plane
subinterval bound at $r=5/3$ from $H^{5/3}$ alone.
For the next strict module the remaining finite-list issue
is joint continuity of the physical perturbation in $(p,E)$.
For instance, on $[-1/2,1/2]$ in unit physical variables,
one needs to justify for $p'\to p$ and $E'\to E$ in the
data topology, with $[V]=V(p',E')-V(p,E)$,
$$
 \|[V]\|_{X_a}+\|\partial_{\sigma,y}[V]\|_{X_{r-1}}
   +\sup_{K}|K|^{-\vartheta/2}\mathcal I([V],K)^{1/2}
       \stackrel{?}{\longrightarrow}0
$$
and also $Z_{[-1/2,1/2]}([V])\to0$ at equality. The fixed
plane continuity statement of L31 alone has a different
quantifier.

I derived the synthesis and interval estimates before
consulting the following leads. They serve only as cross-checks.

| Lead | Locator | SHA-256 prefix |
|---|---|---|
| [Point samples](L11-01-patching.md) | (6)–(10) | D675474C02A5 |
| [Mean planes](L11-02-comparison.md) | (6)–(9) | 8E6D82704A7C |
| [Earlier audit](L11-03-audit.md) | (R1), (R4)–(R8) | 0703A29D550A |
| [Earlier synthesis](L11-04-result.md) | (4)–(7) | 320CD7CBBEC9 |
