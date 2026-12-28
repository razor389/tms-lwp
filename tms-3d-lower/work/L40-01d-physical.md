# L40-01d · Higher comparison on the physical interval

26 December 2026 · [Card](L40.md) · [Free estimate](L40-01b-free.md)
· [One-plane reduction](L40-01c-normal.md) · [Physical flow](../tex/flow.tex)

## Statement conditional on a common-plane bound

Take the two physical solutions of L35 with $A=s-1>7/4$,
$r=7/4$, $\gamma=3/4$, $b=A-1$. For
$G^i=(\phi_1^i,\partial_z\phi_0^i)$ assume
$\|G^i\|_{H^r}\le M$, $Q(G^i)\ge q_0>0$ and
$(\phi_0^i,\phi_1^i)\in H^{1+A}\times H^A$.
Let $D_*=G^1-G^0$, $M_A=\sum_i\|G^i\|_{H^A}$,
$W=\phi^1-\phi^0$ and
$$
 \mathcal D=\|D_*\|_{H^b}+M_A\|D_*\|_{H^\gamma}.
$$
Given (10) of L40-01c at this $b$, I obtain on the
lower-norm interval $J=[-R/2,R/2]$ of L39,
$$
 \|d_XW\|_{X_b(J)}\lesssim_{M,q_0,A}\mathcal D,\qquad
 \|W\|_{X_A(J)}\lesssim_{M,q_0,A}
         \|P_0W(0)\|_2+\mathcal D .                                \tag{1}
$$
Here $X=(\tau,z)$ and $X_a(J)$ uses the separate time
suprema of the $dz$ norms in each spatial block including
zero. All constants allow the fixed profiles.

## Analysis and synthesis with high derivatives

First fix a sufficiently small dyadic $R$ depending only
on the lower bounds. For large trace separation in supremum,
use L39 §6. The bound
$\|D_*\|_\infty\lesssim(1+2M)^{3/(2r)}\|D_*\|_2^{1-3/(2r)}$
gives a lower bound for $\|D_*\|_{H^\gamma}$ if the small
tolerance fails. L35 eq:fl-flow bounds the individual $X_A$
norms of the slopes by $C_{M,q_0,A}M_A$, which suffices.

Otherwise take the L39 groups $D'$ at scaled coordinates
$(\sigma,y)=X/R$, with the same thresholds, reduced once
at the lower order if needed. Each group is $20$-separated
and uses a common admissible plane $p$. Nonzero planes occur
only for singletons. The centered height and cutoff velocity
are precisely eq:st-trace, giving the compatible slope trace
$E_{D'}^i$ in the scaled coordinates. Their difference is
$\mathcal L_{D'}(D_*(R\,\cdot))$. L39 uses the low mass
bound eq:st-charges to ensure smallness for both launches
on every group. This selection uses no norm above $H^r$.

For $a=b,A,\gamma$ choose an integer $k>A$ and replace the
kernel of eq:st-analysis and eq:st-synthesis by
$$
 K_{a,k}(l-n)=2^{-(k-a)(l-n)_+-(1+a)(n-l)_+}.
$$
Indeed at input $n$ the sum of squares of the group costs
in $L^2$ is bounded by $C\|P_nV\|_2^2$ for compatible
$V=(v,\partial_y h)$. This uses disjointness before
projection, bounded overlap across groups and Poincaré
on the centered primitive on each $B_8$. Applying $k$
derivatives to the cutoff product costs at most $C_k2^{kn}$
in norm. One or more derivatives on a primitive leave at
most $k$ derivatives on the input row, and zero derivatives
use the same mean subtraction. Invert on $l>n$. On $l<n$
use the divergence representation at $n$ for each slope
component, moving the derivative onto the profile or output,
and use the $2^{-n}$ gain for the annular primitive itself.
This covers output zero. On synthesis the functions
$\Pi_{D'}=\sum_{i\in D'}\zeta(y-i)$ of eq:st-synthesis
satisfy $\sum_{D'}|\partial^j\Pi_{D'}|^2\le C_k$ through
$j=k$ by bounded overlap. Cauchy–Schwarz on each input band
gives the same kernel. Take the supremum in time only after
this bound and use the sum of the individual suprema.
Both kernels are summable. Truncating the input and using
Poincaré for the means gives the assertions for the original
Sobolev data and groups of infinite size.

For each nonzero plane cell the affine term removed from the
individual data is the slope of a centered affine height times
a fixed cutoff together with the cutoff time component. Its
$H^A$ cost is at most $C_A|p|$. Here $p=G^0(Ri)$ at a site
$i$ used for a singleton. A direct bound is
$$
 \sum_{i:p_i\ne0}|p_i|^2
 \lesssim \sum_i\|\chi_i G^0(R\,\cdot)\|_{H^r}^2
 \lesssim_R \|G^0\|_{H^r}^2,
$$
where $\chi_i$ are translates of a fixed compact cutoff equal
to one near the site. Use $H^r\subset C^0$ and the preceding
analysis for simple multiplication with $k>r$, or use the
bounded number of singletons in eq:st-number directly. Thus
there is no additive constant in the high input size.
Fixed dilation is bounded on the inhomogeneous norms by the
frequency shift on annuli and finite low outputs. Young gives
$$
 \begin{aligned}
 \sum_{i=0,1}\left(\sum_{D'}\|E_{D'}^i\|_{H^A}^2\right)^{1/2}
     &\lesssim_{M,q_0,A} M_A ,\\
 \left(\sum_{D'}\|E_{D'}^1-E_{D'}^0\|_{H^a}^2\right)^{1/2}
     &\lesssim_{M,q_0,A} \|D_*\|_{H^a},\qquad a=\gamma,b .
 \end{aligned}                                                      \tag{2}
$$
The cutoff heights are in $L^2$ by Poincaré and hence in
$H^{1+A}$ by (2).

## Physical slices and length

Use $(t,x)=C_p(\sigma,y)=(n_p\sigma,D_p(y+\beta_p\sigma))$
as in L39 eq:st-chart. Launch with
$q_{D'}^i(0)=C_p^{-T} E_{D'}^i\circ D_p^{-1}$, including
the velocity $n_p^{-1}(f_1-\beta_p\cdot\partial_y f_0)$
at $D_p^{-1}x$. Return the perturbation by
$C_p^T q_{D'}^i\circ C_p$. This includes the time component
$n_p q_{\rm t}+(D_p\beta_p)\cdot q_{\rm sp}$. The spatial
frequency map $D_p^T$ gives bounded overlap at every order,
$dx=(\det D_p)dy$, $dt=n_p\,d\sigma$ with $n_p\le1$ bounded
below and the slice translation is isometric. The weak flux
factor is $R^3/\sqrt{Q_p}$. For the physical slope $(v,w)$
the density, lapse and shift are $\sqrt Q$,
$\sqrt{Q/(1+|w|^2)}$ and $vw/(1+|w|^2)$. The chart margin
is $3Q_p/4$ or better.

Use L33, Lemma 7 as in L39 §6 separately for each trace.
The physical slopes agree with their local solutions on
$B_{4R-|\tau|}(Ri)$ since they agree initially on $B_{4R}(Ri)$.
Thus their difference is the reconstruction in eq:st-synthesis.
Apply the one-plane estimate before synthesis. The product
of the two group sizes in (10) of L40-01c costs at most the
product of their separate square norms in (2) since
$\ell^2\subset\ell^\infty$. Apply the new synthesis kernel
and undo the fixed dilation. This proves the first bound in
(1). On annuli recover the height from its spatial derivatives
and on the ball integrate $P_0\partial_\tau W$. This proves
the second bound. All the comparisons take place on the two
time halves with the same constants.

If the initial lower reserve had to be reduced, keep the
original interval as follows. Use L35 on its original fixed
interval for the individual $H^r$ and $H^A$ bounds and the
common margin. Restart both solutions at successive faces,
using the smaller admissible radius for these new **lower**
parameters only. Uniqueness gives the same solutions.
The number of pieces is bounded in terms of the original
lower parameters. Apply the L39 $X_\gamma$ comparison on
each piece, or on the whole original interval, to bound
the restarted lower difference. The higher input is at
most $C_{M,q_0,A}M_A$ by L35. Iterate the first bound in (1)
using the preceding $X_b$ bound on the next trace and sum
over this finite partition. Integrate the ball once globally.
Shorter observation intervals can be taken by restriction.
This leaves no dependence of the time on $A$ or $M_A$.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L40.md) | (L40.1) | 106394EE7625 |
| [One plane](L40-01c-normal.md) | (10) | 9E1BE6B2BC7A |
| [Cones](../tex/local.tex) | Lemma 7 | 3336B178A42D |
| [Assembly](../tex/assembly.tex) | §4 | A0A8C1491A0F |
| [Physical flow](../tex/flow.tex) | eq:fl-data, eq:fl-flow, Lemma 1 | 7D2DE3FFE08C |
| [Comparison](../tex/stability.tex) | eq:st-main, eq:st-chart, eq:st-trace, eq:st-analysis, eq:st-number, eq:st-synthesis | 8EB95FB7CF9D |
