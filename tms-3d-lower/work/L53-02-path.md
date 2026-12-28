# L53-02 · Smooth paths, terminal tests and real orders on one plane

27 December 2026 · [Card](L53.md) · [Article through §13, edition 11](../review/2026-12-27-publication-11-final/main.tex)

**Conclusion conditional on the forced vertical estimate (V).**
On a single admissible plane the compatible smooth path gives both
comparisons (1) and the tails (14)–(16) below. The proof constructs
terminal tests directly on each fixed graph. No small terminal datum
is needed for this construction. A second derivation by terminal
increments checks the order of limits. This calculation precedes
review of the integrated §14.

## 1. Inputs and claim

Keep $|p|\le A_1$, $Q_p\ge q_1>0$ and (2.2)–(2.4) throughout.
Thus $y=C_pX=(n_p\tau,D_p(z+\beta_p\tau))=(t,x)$,
$\phi=c_0+p\cdot X+f(X)$, $f=F\circ C_p$, $q=dF$, $P(q)=p+C_p^Tq$ and
$Q(P(q))\ge3Q_p/4$ on the small slope ball. The physical slices
are unchanged. Use $dx,dt$ and positive component norms. Write
$I_*=[-1,1]$ and $I$ for either closed half from zero. Take
$5/3<r=1+\gamma\le7/4$, $\Delta=r-5/3$ and two real smooth traces
as in (13.1),
$$
 q_*^i=(F_1^i,\partial_x F_0^i)\in H^\infty,\qquad
 \max_i\|q_*^i\|_{H^r}\le c\sqrt\Delta .
$$
Here $i=0,1$ labels solutions. There is no size restriction on the
height constants. With $[q]=q^1-q^0$, the claim is
$$
 \sup_{I_*}\|[q](t)\|_2\lesssim\|[q_*]\|_2,\qquad
 \sup_{I_*}\|[q](t)\|_{\dot H^{-1}}\lesssim\|[q_*]\|_{\dot H^{-1}}
       \quad\text{if }[q_*]\in\dot H^{-1}.                         \tag{1}
$$
Use $\dot H^1$ with its $L^6$ representative and spatial gradient
norm, and its dual $\dot H^{-1}$ with Fourier weight $|\xi|^{-1}$.
Only the difference needs the negative norm. Constants in (1)
allow $A_1,q_1$ and the fixed profiles. They are independent of the
gap, higher norms, smooth approximants and direction of time.

For a **given** smooth exact graph on a closed interval $K$ of
length in $(0,1]$ with $5/3\le r\le7/4$, assume (2.10) with a
sufficiently small uniform $\varepsilon$ and $\mathcal I(q,K)\le1$.
The sole projected input from §14 is the consequence of
[L28-04 (2)–(3)](L28-04-result.md) stated here. At any $s\in K$,
for a smooth vertical field $v$ with finite right side,
$$
 \sup_K\|dv\|_2\lesssim
 \|dv(s)\|_2+\|\mathcal L_q v\|_{L^1_KL^2_x},\qquad
 \mathcal L_q v=\partial_\alpha(\mathsf A_q^{\alpha\beta}
                      \partial_\beta v),\qquad
 \mathsf A_\zeta=a_\zeta H_\zeta .                                \tag{V}
$$
Use the single constant $c_v$ with $v(s)-c_v\in L^6$. The
Jacobi field to estimate in (2.9) is $a_q(v-c_v)$, with the
signed potential $\Theta_{\alpha\beta}\Theta^{\alpha\beta}$.
The measure in that energy is
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$ and
$\varrho_q a_q=a_0$. Thus (V) uses the displayed coordinate
divergence with no further density. A bound for a scalar wave
without the potential would leave this term to estimate.

The basic stress in (3.4) contracts the symmetric stress with
$\mathbf D e_0$, hence sees only the deformation tensor divided
by two. By contrast the two source rows in (3.7) involve
$H^{\alpha\beta}\Theta(\partial_\beta,\mathbf D_\alpha e_b)$
and $\Theta(\partial_\beta,\mathbf D_\alpha e_b)
-\Theta(\partial_\alpha,\mathbf D_\beta e_b)$.
In particular the mixed time curl needs the full bound (2.13).
For a constant frame seed $c'$ the raw increment (2.16) acts
on $Y_-c'$ with the same norm bound as for each column, and
the Gram normalization in (2.12) preserves the matrix estimate.
The sum in (2.15) is bounded by
$\sum_{j,l}2^{-|j-l|/2}\sqrt{\mu_j\mu_l}\,d_jd_l\lesssim B^2$,
including $j=0$ and the solved time rows. This explains which
estimate enters §§11–13. No stronger multiplier bound is needed
for the path.

Take the affine segment of both initial heights and velocities,
with parameter $\theta\in[0,1]$. Proposition 32 constructs
$q_\theta$ on $I_*$. By convexity, (12.2) and (13.2), on each
half the lower supremum is $\le Cc\sqrt\Delta$ and the mass
is $\le C(c^2\Delta+c^6)$. Choose $c_{\rm path}$ uniformly small
enough for that proposition, the hypotheses of (V) and the
symmetrizer ball of (13.14) for all such paths. To allow a filtered
endpoint in §5 impose $c\max(1,\|\chi\|_\infty)\le c_{\rm path}$.
The optional terminal increment argument below uses one additional
fixed reduction. None of these choices involves a higher order.

## 2. The finite increment and both forcing norms

Put $0<\delta\le1-\theta$, $q=q_\theta$, $\widetilde q=q_{\theta+\delta}$,
$h=\widetilde q-q=dv$ with $v$ the height difference up to a constant.
Use $C_{\rm pair}$ for finite constants allowed to depend on the two
smooth slope traces but uniform in $\theta,\delta$ and time. Equation
(13.2) at $d=0,5$ supplies a uniform bound of this kind in $C H^5$
along the entire segment. In (13.20) both errors vanish. In the
notation of (13.14) write
$$
 \partial_t h=A^i(q)\partial_i h+\mathsf B h,\qquad
 \mathsf B z=\int_0^1 dA^i(q+\sigma h)[z]\,
                           \partial_i\widetilde q\,d\sigma .        \tag{2}
$$
Here $A^i$ denotes the solved matrices, distinct from $\mathsf A$.
Both $A^i(q)$ and $\mathsf B$ are bounded in $W^{2,\infty}_x$
by $C_{\rm pair}$ since $H^5\subset W^{3,\infty}$ in dimension
three. Equation (2.7) bounds $\partial_t\mathsf M(q)$ in
$L^\infty$ with the same dependence.

In the order-two equation the largest commutator is
$$
 [\partial_i\partial_j,A^l(q)]\partial_l h
 =(\partial_i A^l)\partial_j\partial_l h
   +(\partial_j A^l)\partial_i\partial_l h
   +(\partial_i\partial_j A^l)\partial_l h .
$$
These terms and
$\partial_{ij}(\mathsf B h)=\mathsf B\partial_{ij}h+
(\partial_i\mathsf B)\partial_j h+(\partial_j\mathsf B)\partial_i h+
(\partial_{ij}\mathsf B)h$ cost $C_{\rm pair}\|h\|_{H^2}$ in $L^2$.
For $w=\partial_x^\alpha h$, $|\alpha|\le2$, let $G_\alpha$ denote
the commutator and differentiated order-zero term together. We get
$$
 \frac{d}{dt}\langle w,\mathsf M w\rangle
 =\langle w,(\partial_t\mathsf M-\partial_i(\mathsf M A^i))w\rangle
   +2\langle w,\mathsf M G_\alpha\rangle .
$$
The weighted matrices are symmetric and all spatial integrations
by parts follow by $L^2$ exhaustion. Sum over $\alpha$ and use
$h(0)=\delta[q_*]$. Gronwall in both directions and then (2) give
$$
 \sup_{I_*}\big(\|h\|_{H^2}+\|\partial_t h\|_{H^1}\big)
       \le C_{\rm pair}\delta .                                    \tag{3}
$$
The high norms here cannot be used as a uniform trace threshold.

For $\mathcal P(\zeta)=a_\zeta C_p m^{-1}P(\zeta)$ the physical flux derivative
is $a_\zeta(m^{-1}-a_\zeta^2m^{-1}P(\zeta)\otimes m^{-1}P(\zeta))$ before
conjugation by $C_p,C_p^T$. Consequently
$d\mathcal P(\zeta)=\mathsf A_\zeta$ and both chart divergences vanish.
Set
$$
 \mathcal R=\mathcal P(q+h)-\mathcal P(q)-\mathsf A_qh,\qquad
 D=\partial_\alpha\mathcal R^\alpha,\qquad
 \mathcal L_q v=-D .                                                \tag{4}
$$
Commuting the two argument derivatives of $\mathcal P$ yields
$$
 \begin{aligned}
 D={}&(\mathsf A_{q+h}-\mathsf A_q)^{\alpha\beta}\partial_\alpha h_\beta\\
     &+(\mathsf A_{q+h}-\mathsf A_q-d\mathsf A_q[h])^{\alpha\beta}
                                                  \partial_\alpha q_\beta,\\
 |\mathcal R|&\lesssim |h|^2,\qquad
 |D|\lesssim |h||\partial_{t,x}h|+|h|^2|\partial_{t,x}q|.
 \end{aligned}
$$
This includes $\partial_t\mathcal R^0$, even when both input indices
are temporal. With $p_x=\infty,3$ and $1/z=1/p_x+1/2$,
$$
 \begin{aligned}
 \|D\|_z &\lesssim \|h\|_{p_x}
    (\|\partial_{t,x} h\|_2+\|h\|_\infty\|\partial_{t,x}q\|_2),\\
 \|\mathcal R\|_z&\lesssim\|h\|_{p_x}\|h\|_2 .
 \end{aligned}
$$
Using (3), (2.7) and $H^2\subset L^\infty\cap L^3$ gives
$$
 \sum_{z=2,6/5}\left(\|D\|_{L^1_{I_*}L^z_x}
                   +\sup_{I_*}\|\mathcal R\|_z\right)
       \le C_{\rm pair}\delta^2 .                                  \tag{5}
$$

For a gradient $h^{\rm sp}\in L^2$ at zero, take the primitive
whose Fourier transform off zero is
$-{\rm i}\xi\cdot\widehat{h^{\rm sp}}/|\xi|^2$. Annular truncations
converge in gradient $L^2$ by curl freeness and in $L^6$ by
Sobolev. The resulting representative differs from the given one
by a unique constant. Fix it once and propagate by
$v(t)=v(0)+\int_0^t h_{\rm t}(s)\,ds$ using (13.21). This adds a
continuous $H^2$ function. If $[q_*]\in\dot H^{-1}$ the initial
representative is also in $L^2$ by the same Fourier formula.
Then $v\in C(I_*,L^2)$ for the given pair, with no hypothesis
on the final trace. Apply (V) from zero on each half to get
$$
 \sup_{I_*}\|h\|_2\le C\delta\|[q_*]\|_2+C_{\rm pair}\delta^2 .        \tag{6}
$$

## 3. Canonical momentum and exact terminal tests

In this section use just the single graph assumptions of (V),
including the lower endpoint. Define
$$
 \pi_q(v)=-\mathsf A_q^{0\beta}\partial_\beta v
   =\frac{a_q}{n}T(v)
   =\frac{a_q}{n^2}(\partial_t v-\beta_{\rm sh}^i\partial_i v).
                                                                    \tag{7}
$$
Thus $\pi_q(v)\,dx=(a_q/\varrho_q)T(v)\,d\mu_g$.
For any entry $B'$ of $\mathsf A_q$ or $1/\mathsf A_q^{00}$,
$$
 \|B'\|_\infty\lesssim1,\qquad
 \|\partial_{t,x} B'\|_3\lesssim (|p|+E)E,\qquad
 \|\partial_x(B' f)\|_2
 \le\|B'\|_\infty\|\partial_x f\|_2+\|\partial_x B'\|_3\|f\|_6 .
$$
Indeed $-H_q^{00}\ge1/2$, $a_q$ is bounded above and below, and
the coefficient differentials cost $O(|p|+|q|)$ by (2.3).
Bernstein gives
$\|\partial_x q\|_3\lesssim\sum_{j\ge0}\mu_j^{3/2-r}
\mu_j^r\|P_jq\|_2\lesssim E$ since $r-3/2\ge1/6$. Use (2.7)
for the time row. Density and duality give bounded multiplication
on $\dot H^{-1}$. With the representative above,
$$
 \|dv\|_{\dot H^{-1}}\simeq
      \|v\|_2+\|\pi_q(v)\|_{\dot H^{-1}} .                          \tag{8}
$$
In either direction the spatial identity is
$\|\partial_x v\|_{\dot H^{-1}}=\|v\|_2$. To recover the time row
solve $\partial_t v=-(\pi_q(v)+\mathsf A_q^{0i}\partial_i v)/
\mathsf A_q^{00}$. Thus either side finite implies the other.

At an arbitrary $s_1\in K$ take real test functions
$f,g_*\in C_c^\infty(\mathbb R^3)$, using $f$ locally for a test height.
Prescribe $w(s_1)=f$, $\pi_q(w)(s_1)=g_*$. Set
$$
 z_*=\left(-\frac{g_*+\mathsf A_q^{0i}\partial_i f}
                           {\mathsf A_q^{00}},\ \partial_x f\right)_{s_1},
 \quad \mathsf B_0 z=dA^i(q)[z]\partial_i q,\qquad
 \partial_t z=A^i(q)\partial_i z+\mathsf B_0z,\quad z(s_1)=z_* .     \tag{9}
$$
The time component has the shift built in. We verify solvability
without a rough existence input.

Use $J_R=\chi(-{\rm i}\partial_x/R)$, $R\ge1$, on both sides of
the spatial operator in (9),
$$
 \partial_t z_R=J_R(A^i(q)\partial_i J_Rz_R+\mathsf B_0J_R z_R),
 \qquad z_R(s_1)=J_Rz_* .
$$
This is a continuous bounded linear operator on the real Fourier
ball of radius $2R$ in $L^2$ for each fixed $R$. Successive
integration on short intervals constructs the solution over $K$
in either direction. The chosen graph is smooth, so the coefficients
and their derivatives of any fixed order are bounded. For
$w_\alpha=\partial_x^\alpha z_R$, $|\alpha|\le d$, the lower
terms inside $J_R$ are
$$
 [\partial_x^\alpha,A^i(q)]\partial_i J_Rz_R
       +\partial_x^\alpha(\mathsf B_0J_Rz_R).
$$
They cost $C_{q,d}\|z_R\|_{H^d}$ by Leibniz. The outer commutator
from moving the real even multiplier in the energy is exactly
$$
 2\langle [J_R,\mathsf M(q)]w_\alpha,
                       A^i(q)\partial_i J_Rw_\alpha\rangle .
$$
The kernel difference contains $\mathsf M(y)-\mathsf M(x)$.
Its first moment costs $C R^{-1}\|\partial_x\mathsf M\|_\infty$.
By Plancherel and finite overlap,
$$
 \|\partial_x J_R w_\alpha\|_2^2
    \lesssim\sum_{\mu_l\le4R}\mu_l^2\|P_lw_\alpha\|_2^2
    \lesssim R^2\|w_\alpha\|_2^2 .
$$
This accounts for the transition annulus and the ball even when a
coefficient changes the output frequency. The other two top terms
in (13.18) use $\partial_t\mathsf M(q)$ and
$-\partial_i(\mathsf M A^i)(q)$, with $\partial_t q$ from (2.7).
Gronwall yields $\sup_K\|z_R\|_{H^d}\lesssim_{q,d}\|z_*\|_{H^d}$
independently of $R$.

For $\mathsf L=A^i(q)\partial_i+\mathsf B_0$, the error in (9) is
$(J_R-1)\mathsf L J_Rz_R+\mathsf L(J_R-1)z_R$.
Its $L^\infty_K L^2_x$ norm is $\lesssim_q R^{-1}\sup_K\|z_R\|_{H^2}$
since $1-\chi$ vanishes on the unit ball. Apply the uncut order-zero
energy with the two errors subtracted. The solutions are Cauchy
in $C(K,L^2)$ and by interpolation in every $C(K,H^d)$. Equation
(9) gives the limit and its time derivatives. The spatial rows
now give $z=dw$ for $w=f+\int_{s_1}^t z_{\rm t}\,dt'$. Before this
limit the mixed row would have $(J_R^2-1)\partial_i(z_R)_{\rm t}$
as defect.

For a closed slope $q'$,
$\partial_\alpha\mathcal P^\alpha(q')
=a_{q'}H_{q'}^{00}(\partial_t q'_{\rm t}
                    -(A^i(q')\partial_i q')_{\rm t})$ by (2.7).
Differentiate this identity at $q'=q$ in the closed direction $z$.
The coefficient variation multiplies zero and the remaining
variation vanishes by (9). This proves $\mathcal L_qw=0$.
Apply (V) only to the limit. Since $w$ is in $C(K,H^1)$,
$$
 \sup_K\big(\|dw\|_2+\|w\|_6+\|\pi_q(w)\|_2\big)
    \lesssim\|\partial_x f\|_2+\|g_*\|_2=:D_* .                     \tag{10}
$$
All fixed-graph constants have disappeared. In particular this
test exists backward from the right face or forward from the left
without a weighted hypothesis at $r=5/3$.

## 4. The oriented pairing and order of limits

Take $\dot H^{-1}$ data difference in (1), fix $\theta,\delta$
and choose $s_1\in I_*\setminus\{0\}$. Use (10) on the closed
interval between zero and $s_1$. For general $v,w$ the current
$J^\alpha=w\mathsf A_q^{\alpha\beta}\partial_\beta v
-v\mathsf A_q^{\alpha\beta}\partial_\beta w$ has
$J^0=v\pi_q(w)-w\pi_q(v)$. Symmetry cancels the two mixed products.
For the increment (4) and the test (9) this gives
$$
 \left[\int (v\pi_q(w)-w\pi_q(v))\,dx\right]_0^{s_1}
     =\int_0^{s_1}\!\!\int (w\mathcal L_qv-v\mathcal L_qw)\,dx\,dt
     =-\int_0^{s_1}\!\!\int wD\,dx\,dt .                           \tag{11}
$$
The integral is oriented also for $s_1<0$. Exhaust space with a
cutoff on $B_{2R}$ equal to one on $B_R$. The boundary error is at
most $C R^{-1}\int_K(\|w\|_2\|dv\|_2+\|v\|_2\|dw\|_2)\,dt$,
which tends to zero for the fixed traces. This uses finiteness
before uniform estimates. As a check, moving the divergence in
$D$ onto $w$ gives
$$
 \left[\int (v\pi_q(w)-w(\pi_q(v)-\mathcal R^0))\,dx\right]_0^{s_1}
       =\int_0^{s_1}\!\!\int\mathcal R^\alpha\partial_\alpha w\,dx\,dt .
$$
The additional spatial cutoff term vanishes by (5) and $w\in C L^2$.
Both face terms $w\mathcal R^0$ cost $C_{\rm pair}\delta^2D_*$
by (5), (10). The corrected momentum is exactly
$-\mathcal P^0(q+h)+\mathcal P^0(q)$.

In (11) the initial pairing is bounded by
$C\delta\|[q_*]\|_{\dot H^{-1}}D_*$ by (8), (10).
For the source use $L^\infty L^6$ against $L^1L^{6/5}$ in (5).
We obtain
$$
 \left|\int (v(s_1)g_*-f\pi_q(v)(s_1))\,dx\right|
 \le \left(C\delta\|[q_*]\|_{\dot H^{-1}}
                  +C_{\rm pair}\delta^2\right)D_* .               \tag{12}
$$
Set $f=0$ and then $g_*=0$, taking the independent suprema by
density. This proves the final $L^2$ and $\dot H^{-1}$ bounds for
the two variables without presupposing final negative regularity.
Use (8) at $s_1$ to recover the entire slope and take the supremum
over $s_1$. The bound at zero is immediate.

The same pairing on the given graph, for any $s\in K$ and smooth
$v$ with $\sup_K\|dv\|_2<\infty$ and finite right side, gives
$$
 \sup_K\|dv\|_{\dot H^{-1}}
 \lesssim \|dv(s)\|_{\dot H^{-1}}
              +\|\mathcal L_qv\|_{L^1_KL^{6/5}_x}.
$$
Indeed fix the $L^2$ representative at $s$, integrate the time
row to keep it in $L^2$, and replace $-D$ by $\mathcal L_qv$
in (11). This remains valid at $r=5/3$ under (V)'s graph
hypotheses with no assumption on weighted data.

**Independent check using a second increment.** For the strict
data alone one may replace (9) by a nonlinear test from $s_1$.
Decrease $c$ so that (13.2) puts every such trace, including
filtered paths, at most $c_{\rm path}\sqrt\Delta/2$ in $H^r$.
Fix $(f,g_*)$, $\theta,\delta,s_1$. The terminal trace
$q(s_1)+\epsilon z_*$ is compatible with height
$F_\theta(s_1)+\epsilon f$. For $\epsilon>0$ small enough, the
entire segment up to this perturbed datum is admissible. Translate
time in Proposition 32 and use uniqueness on the overlap at zero
increment. Write $w_\epsilon$ for the difference of heights divided
by $\epsilon$ with $w_\epsilon(s_1)=f$. Equations (3)–(5) on this
fixed second segment imply
$$
 \|\mathcal L_q w_\epsilon\|_{L^1L^2}
   +\|\mathcal L_q w_\epsilon\|_{L^1L^{6/5}}
        \le C_{q,f,g_*,s_1}\epsilon .
$$
Here one fixes an admissible upper step first, then rescales
the segment parameter. Equations (V) and (7) give (10) with
an additive $C_{q,f,g_*,s_1}\epsilon$. The left terminal pairing
is unchanged, and the new integral of $v\mathcal L_qw_\epsilon$
vanishes for this fixed increment by $v\in L^\infty L^6$.
Let $\epsilon\downarrow0$ in the scalar inequality **before**
taking any supremum over tests, $s_1$ or the original mesh.
This again proves (12).

Finally take $\delta=1/M_*$, $\theta=i/M_*$, $0\le i<M_*$
with $M_*$ a positive integer. For each
of the two slope norms $Y$ use (6) or (12) converted by (8).
The triangle inequality gives
$$
 \sup_{I_*}\|[q]\|_Y
     \le C\|[q_*]\|_Y+C_{\rm pair}/M_* .
$$
Let $M_*\to\infty$ for the fixed smooth pair. This proves (1) before
any limit of smooth approximations. One never sums the momenta
linearized at different graphs, nor differentiates a solution map.

## 5. Separate block suprema, height and mass

Use (1.2)–(1.3) with $D_x=-{\rm i}\partial_x$, $\mu_j=2^j$,
$j\ge0$, $P_0=\mathsf S_0$. These are spatial multipliers, with
no frequency restriction in time. For each output $j$ solve the
exact graph equation from $\mathsf S_j q_*$ and denote the solution
by $q^{\le j}$. The compatible data are
$(\mathsf S_j F_0,\mathsf S_j F_1)$ since the cutoff commutes with
the spatial gradient. The height is tempered because its spatial
gradient is bounded. The multiplier norm in $H^r$ is at most
$\|\chi\|_\infty$ even for nonmonotone cutoffs. Both these data
and the comparison segment satisfy the original path hypothesis.
Filtering is on the input only.

Take real $a>-1$, an integer $d>\max(a,0)$, and
$b_l=\mu_l^a\|P_lq_*\|_2$ in this section. Finite overlap gives
$$
 \begin{aligned}
 \|\mathsf S_j q_*\|_{\dot H^d}^2
     &\lesssim_d\sum_{l\le j}\mu_l^{2d}\|P_lq_*\|_2^2,\\
 \|(1-\mathsf S_j)q_*\|_{\dot H^{-1}}^2
     &\lesssim\sum_{l>j}\mu_l^{-2}\|P_lq_*\|_2^2 .                 \tag{13}
 \end{aligned}
$$
The second estimate uses only annular inputs. It holds even when
the entire original slope has infinite negative norm. For $j\ge1$,
apply (13.2) to $q^{\le j}$ and use
$\|P_j q^{\le j}\|_2\lesssim_d \mu_j^{-d}\|q^{\le j}\|_{\dot H^d}$.
For $j=0$ use (13.2) at order zero on the datum $P_0q_*$.
For all $j$ including zero, (1) gives
$$
 \sup_{I_*}\|P_j(q-q^{\le j})\|_2
    \lesssim\mu_j\|(1-\mathsf S_j)q_*\|_{\dot H^{-1}}
$$
because $|\xi|\,|P_j(\xi)|\lesssim\mu_j$ on the whole support.
Squaring the two contributions separately gives
$$
 \mu_j^{2a}\sup_{I_*}\|P_jq\|_2^2\lesssim_d
    \sum_{l\le j}2^{-2(d-a)(j-l)}b_l^2
   +\sum_{l>j}2^{-2(1+a)(l-j)}b_l^2 .                             \tag{14}
$$
Thus on summing the outputs $j\ge J\ge0$,
$$
 \sum_{j\ge J}\mu_j^{2a}\sup_{I_*}\|P_jq\|_2^2
  \lesssim_{a,d}
       \sum_{l\ge J}b_l^2+\sum_{l<J}2^{-2(d-a)(J-l)}b_l^2 .          \tag{15}
$$
The two geometric constants are bounded by the sum of
$(1-2^{-2(d-a)})^{-1}$ and $(1-2^{-2(1+a)})^{-1}$ up to $C_d$.
The same two halves work for all outputs. A supremum was taken
in each block before summation. At $J=0$ this gives
$\|q\|_{X_a(I_*)}\lesssim_a\|q_*\|_{H^a}$ with a suitable $d$.
The constants in (14)–(15) are independent of higher norms and
can be uniform over compact ranges of $a>-1$ with $d$ fixed
above that range. Along $H^a$-Cauchy traces the right hand side
of (15) tends to zero uniformly as $J\to\infty$. Split at a fixed
large input index and then send $J$ to infinity.

For $j\ge1$ use $\mu_j\|P_j F\|_2\le2\|P_j q^{\rm sp}\|_2$.
For the ball, (13.21) controls
$\sup_{I_*}\|P_0(F-F_0)\|_2\le\sup_{I_*}\|P_0q_{\rm t}\|_2$.
Thus with finite $\|P_0F_0\|_2$,
$\|F\|_{X_{a+1}(I_*)}\lesssim_a\|P_0F_0\|_2+\|q_*\|_{H^a}$.
Otherwise the annuli and ball increment remain controlled.
If homogeneous orders are desired, extend $\mathsf S_j$ by its
same symbol to all $j\in\mathbb Z$ and take
$\dot P_j=\mathsf S_j-\mathsf S_{j-1}$ there. With
$q_*\in\dot H^a$, (13)–(14) hold for these annuli on the whole
integer lattice. Finite overlap applies down to $-\infty$ by
Plancherel, and every output uses the annular argument. Consequently
$$
 \sum_{j\in\mathbb Z}\mu_j^{2(a+1)}
      \sup_{I_*}\|\dot P_j F\|_2^2
 \lesssim_a\|q_*\|_{\dot H^a}^2 .
$$
This ignores a height constant. At $a\ge0$ the extra homogeneous
finiteness follows from the smooth slope hypothesis. For $a<0$
it need not follow.

For the mass use (12.15) on either half with the **original**
trace at zero. Let $K\subseteq I$ be closed of positive length
$h_K$, $X=\mathcal I(q,K)$ and $\rho=2r-3$. The $\ell^6$ tail
of the envelope is bounded by its $\ell^2$ tail. Sum the kernel
from eq:envelope-outline over $j\ge J$ to obtain
$$
 \sum_{j\ge J}\mu_j\|P_jq\|_{L^2_K L^\infty_x}^2
 \lesssim h_K^\rho(1+\Delta^{-1}X^{2/3})
      \sum_{l\ge0}2^{-\max(J-l,0)/4}\mu_l^{2r}\|P_lq_*\|_2^2 .     \tag{16}
$$
For fixed $\Delta>0$ this is uniformly small at large $J$ on
$H^r$-Cauchy traces since $X\le1$. Under the stronger size
$c\Delta^{3/4}$, (12.2) gives $\Delta^{-1}X^{2/3}\lesssim1$
uniformly. With $c\sqrt\Delta$ retain the displayed dependence.
For the whole interval add the two mass bounds. The estimate on
a given graph under (12.3) at $\Delta=0$ uses (12.14) with its
logarithm still present. No unweighted endpoint conclusion follows.

Returning to the physical variables at this fixed plane multiplies
the slope by $C_p^T$ and changes spatial variables by the uniformly
invertible $D_p$ and a translation depending on time. The Jacobian
is $\det D_p$ and $dt=n_p\,d\tau$. Plancherel gives equivalent
$L^2$ and homogeneous norms of $d_Xf$ with these fixed factors.
For $X_a$, the physical and chart multipliers overlap only at
bounded index distance by the uniform bounds on $D_p^{\pm1}$.
Translation preserves each block norm. For the mass the same
overlap and the uniform $L^1$ convolution bounds suffice.
The constant plane slope is excluded from a single perturbation norm.

## 6. Tests, scope and sources

* On an affine plane $q=0$ the test equation is $a_0\square_m w=0$
  and $\pi_0(w)=a_0\partial_t w$, including a physical plane with
  nonzero shift. The time derivative of the flat pairing is
  $a_0\int(v\partial_t^2w-w\partial_t^2v)\,dx$, as in (11).
  For $p=0$, $\phi=f(t-x^1)$ has $Q=1$ and signed potential zero
  by the null covector. This tests (2.9) locally only. The full
  plane wave has infinite transverse slope norm.
* Take real Schwartz $\psi$ with nonzero Fourier transform supported
  in $1<|\xi|<5/4$, and $\lambda=2^k\gg1$. With
  $F_0=\eta\lambda^{1/2-r}\psi(\lambda x)$, $F_1=0$, the trace has
  $H^r$ size comparable to $\eta$ and $H^5$ size comparable to
  $\eta\lambda^{5-r}$. Its $L^2$ and $\dot H^{-1}$ sizes have ratio
  comparable to $\lambda$. These smooth graphs are admitted by
  Proposition 32 at sufficiently small $\eta$. This tests the gain
  at $j=0$ and the need to remove $C_{\rm pair}$ before varying
  the smooth pair. With only $L^2$ comparison the high input in
  (14) would have exponent $a$ in place of $1+a$. A single input
  at $k$ would then be charged $k$ times at $a=0$. The same
  summation issue occurs at $a=-1$ in (14). It concerns the
  majorant and proves no failure for the equation.
* For $-1<a<0$, use the same $\psi$ and take
  $F_0=\eta\sum_{k\le-1}2^{(1/2-a)k}\psi(2^kx)$, $F_1=0$.
  The series converges uniformly with every derivative. The
  spatial gradient has squared $H^r$ size comparable to
  $\eta^2\sum_{k\le-1}2^{-2ak}$ and belongs to every $H^d$.
  Yet its squared $\dot H^a$ cost is comparable to
  $\eta^2\sum_{k\le-1}1$ by disjoint supports, and $P_0 F_0$
  is outside $L^2$. This tests the two low-frequency qualifications
  of §5 already on compatible smooth data.

The path argument closes conditional on (V). The first input still
to be checked independently upstream is the three-factor estimate
on [L53](L53.md), leading to (V). The next comparison beyond the
present proof is
$$
 \|d_X(\phi^1-\phi^0)(\tau)\|_{L^2(B_{R-|\tau-\tau_0|})}
 \stackrel{?}{\lesssim}
 \|d_X(\phi^1-\phi^0)(\tau_0)\|_{L^2(B_R)}
$$
for compatible solutions presented on possibly different physical
planes. That needs local agreement and an extension argument.
No construction at rough regularity or uniqueness for rough
competitors is used here.

The following local sources are frozen at edition 11 or dated
25 December for the two target records. Only elementary Fourier,
Sobolev, duality and energy arguments were added. The tests above
are self-checks. Fresh paper review is separate.

| Local source | Locator | SHA-256 prefix |
|---|---|---|
| [Theorem conventions](../review/2026-12-27-publication-11-final/sections/theorem.tex) | eq:blocks, eq:paths | 7BA10FD03844 |
| [Introduction](../review/2026-12-27-publication-11-final/sections/introduction.tex) | eq:envelope-outline | 7D39E8DAAB8F |
| [Geometry](../review/2026-12-27-publication-11-final/sections/geometry.tex) | (2.2)–(2.16) | 13622645D624 |
| [Energy](../review/2026-12-27-publication-11-final/sections/energy.tex) | (3.4), (3.7), (3.9) | 64824FCC7B06 |
| [One-forms](../review/2026-12-27-publication-11-final/sections/transfer.tex) | Proposition 26, eq:transfer-goal, ball after eq:transfer-slope | 5B2DAD19D718 |
| [Mass](../review/2026-12-27-publication-11-final/sections/counting.tex) | (12.2)–(12.3), (12.10), (12.14)–(12.15) | 740662B9B540 |
| [Smooth graphs](../review/2026-12-27-publication-11-final/sections/smooth.tex) | Proposition 32, (13.14), (13.16), (13.18)–(13.21) | 98B7E6FD008C |
| [Vertical target](L28-04-result.md) | (2)–(4), assumed (V) | 608F0808D9B4 |
| [Comparison targets](L29-04-result.md) | (1)–(3) for statements only | 731C2C35837B |
