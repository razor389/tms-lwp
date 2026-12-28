# D22b · Assembly and continuity of the physical solution

23 December 2026 · [Data](D22-data.md) · [Physical flow](D21-chart.md) · [Comparison](D21-flux.md)

## 1. A single choice of interval

Use the scale $R>0$ of D22a §2 and assume
$\mathcal A_R(P)\le\epsilon_0$. Allow all base planes
$|p|\le A_1=A+1$, $Q_p\ge q_1=3q_*/4$. Let $K\ge1$
bound the slope growth in D21b (3) at $s=7/3$,
the slope map from $\mathcal H^{7/3}$ and the spatial
embedding at order $4/3$, increasing it to include
their product. Choose $\epsilon>0$ with
$$
 2K\epsilon<c_0,\qquad
           (2A_1+2K\epsilon)2K\epsilon\le q_*/4 ,
$$
where $c_0$ is the D21b data threshold. Choose $\epsilon_0$
so that D22a (3) gives $\sup_i\|D_i\|_{\mathcal H^{7/3}}\le\epsilon$.
For the prescribed $R$ choose $c\le1$ so that even
$C R^{1/3}(1+M)\le\epsilon_0$ in that same bound for
$\mathcal A_R$. We allow up to $2\epsilon$ for the
cutoff data when varying the initial traces.

Let $f_i[\tau]=\mathcal P^{p_i}_\tau D_i$ for $|\tau|\le1$
and put
$$
 U_i(\tau,y)=h_i+p_{i,0}\tau+p_{i,{\rm sp}}\cdot(y-i)
                                    +f_i(\tau,y-i).
 \tag{1}
$$
These solve the physical equation on the whole spatial
plane. In D21b (2) the normalized velocity is
$n_{p_i}^{-1}(\partial_\tau-\beta_{p_i}\cdot\partial_y)f_i$
at the corresponding point. The shift acts on the entire
cutoff height. The return to physical time uses $0<n_{p_i}\le1$.
For the current the density change is precisely D21b (1).
Every graph in (1) satisfies
$$
 |df_i|\le2K\epsilon,\qquad Q(dU_i)\ge q_1-
               (2A_1+2K\epsilon)2K\epsilon\ge q_*/2 .
$$
Only the lowest index enters these choices.

## 2. Gluing on overlaps and uniqueness

At zero (1) has the original rescaled data on $B(i,4)$.
If $y\in B(i,2)\cap B(j,2)$ the two sets of initial data
therefore agree on $B(y,2)$. D21b §3, allowing different
planes, gives agreement on $B(y,2-|\tau|)$, still containing
$B(y,1)$ at either time face. The sets $B(i,2)$ cover the
plane. Thus $U=U_i$ on each such cylinder is well defined.

Use a partition of unity $\lambda_i$ supported in $B(i,2)$,
made from translates of a smooth bump positive on $B_1$
by division by the positive periodic sum. Test on each
cylinder with $\lambda_i$ times the test function.
The terms with $\partial_y\lambda_i$ cancel by agreement
of the slopes. There are finitely many terms on each
compact support. Dilation now gives
$$
       \phi(t,x)=R U(t/R,x/R),\qquad
       d\phi(t,x)=dU(t/R,x/R). \tag{2}
$$
In the weak equation the common factor is $R^3/R$.
The height, both components of its spatial gradient
and the velocity are recovered at zero. The estimate
for $Q$ is unchanged.

The local top traces in (1) give those of (2). Thus
D21a (2) on arbitrarily large physical balls proves
uniqueness in the class of D22a §1. In that comparison
take (2) as the first graph. The other graph needs the
distributional equation, the local pair bounds up to
both faces, almost everywhere timelikeness and local
integrability of its current in the interior. D21c
identifies the traces, including at zero. This also
proves independence of the extensions and of $R$ on
common intervals. The domain of dependence in D21e (6)
applies to the resulting physical solution.

## 3. Reconstructing the global norm

Write $a=s-1$. Use D21b (3) and D22a (4) to get
$$
 \sum_i\sup_{|\tau|\le1}\|df_i(\tau)\|_{H^a}^2
                           \lesssim_s\mathcal K_s^2 . \tag{3}
$$
All constants hereafter may depend on $A,q_*$ and the
fixed cutoffs. The time supremum is inside the sum.
On the support of $\lambda_i$ the affine slopes cancel
in each increment. Hence
$$
 dU(\tau)-W=\sum_i\lambda_i
           \big(df_i(\tau,\cdot-i)-df_i(0,\cdot-i)\big). \tag{4}
$$
Synthesis by D22a (5) gives convergence in $C_\tau H^a$
by the tail in (3). In physical variables we obtain
$$
 \sup_{I_R}\|d\phi(t)-P\|_{H^a}
           \lesssim_s (R+R^{1-a})\mathcal K_s . \tag{5}
$$
Indeed the $L^2$ factor is $R$ and the homogeneous
factor is $R^{1-a}$. This recovers D04c (7) for
$R\le1$. D22d–f address the loss on slow slopes.
Integrating the velocity from $\phi_0$ recovers the
height in $C_t L^2$. Its spatial gradient now gives
$C_t H^s$ and the velocity gives $C^1_t H^{s-1}$.

D19a (3) and D19e §4 applied to (1) also bound
$\partial df_i,\Theta_i,\mathbf\Gamma_i,k_i$ in
$C_\tau H^{a-1}$ by $C_s\|D_i\|_{\mathcal H^s}$
with continuous dependence for fixed plane. Here
$\partial$ includes time. Return through the constant
linear chart, with the shift and the velocity in D21b (2).
The coordinate connection transforms linearly in its
components since the coordinate change has zero Hessian.
The slices are preserved. Synthesis at $a-1$, now
without subtracting initial values, gives global continuity
of all these fields, in particular $\phi_{tt}\in C_tH^{s-2}$.
In (2) they scale with one factor $R^{-1}$.

## 4. Dependence on the data

Let $D^{(j)}\to D$ in $\mathcal H^s$, and use the same
$R$ as for $D$. The enlarged bounds $A+1$, $3q_*/4$
and $M+1$ cover all sufficiently late data by embedding
and norm convergence. Freeze the planes $p_i$ at those
for $D$. Recompute the means $h_i^{(j)}$. In the
resulting data the affine terms cancel on subtraction.
D22a (5) and Cauchy–Schwarz on the means give
$$
 \sum_i\|D_i^{(j)}-D_i\|_{\mathcal H^s}^2
     \lesssim_s\|(f^{(j)}-f,v^{(j)}-v)\|_{\mathcal H^s}^2
     \longrightarrow0 . \tag{6}
$$
Dilation is fixed. Thus the supremum over cells of the
lowest data norm is at most $2\epsilon$ eventually. The
frozen construction works on $I_R$ with the same margin.
This proof also gives an open neighborhood of existence
at the same scale when $R$ was chosen by the local bound
alone.

For every finite subset of the lattice use D21b §2 and
D19a at the finitely many fixed planes. The complementary
tail in (3) for the approximating solutions is at most
$$
 C_s\left(\sum_{i\ {\rm outside}}\|D_i\|_{\mathcal H^s}^2+
                 \sum_i\|D_i^{(j)}-D_i\|_{\mathcal H^s}^2\right).
$$
The same bound works for the differentiated fields of
§3. First choose the finite set, then $j$ sufficiently
large. Formula (4), convergence of the initial slopes
and integration of the velocities prove the required
top continuity, including the acceleration. This argument
requires continuity at the limiting datum on each of the
finitely many cells. It uses no uniform top modulus on a
ball.

This completes D22a (1), first for $7/3\le s\le19/8$
using D22a §3, then at all higher orders by D22a §4.
Uniqueness identifies the solutions at different orders.
For smooth Sobolev data we may take every integer order.
Successive time differentiation of the solved system
D21c (1)–(2) uses smooth coefficients of the slope on
bounded sets and gives smoothness up to both faces.
