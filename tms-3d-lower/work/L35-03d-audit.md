# L35-03d · Review of the sharp interval observation

26 December 2026 · [Card](L35.md) · [Radial test](L35-03c-focus.md)

## Quantifiers and verdict

I find (1) of the radial test supported by L31–34. Fix
$5/3\le a\le2$, any sufficiently small positive radius in
$\mathcal D_a$ about zero, and one common physical slab
$J=[-R/2,R/2]$ of L34 with initial margin $Q(G)\ge1/2$.
Here $X=(\tau,z)$, $P=d_X\phi$, $G=P|_{\tau=0}$,
$Q(P)=1+m^{-1}(P,P)$ and $\mathbf g=m+P\otimes P$.
Use positive component norms in $d\tau,dz$ and the data norm
$$
 \|(\phi_0,\phi_1)\|_{\mathcal D_a}
 =\|\phi_0\|_{H^{a+1}}+\|\phi_1\|_{H^a}
   +1_{\{a=5/3\}}\|(\sqrt{1+l}\,2^{5l/3}\|P_l G\|_2)_l\|_{\ell^6}.
$$
Write $Z(G)$ for the sequence norm.
The first false strengthening of (L35.2) is
$$
 \sup_{K\subset J}
 \frac{\sum_{l\ge0}2^l\|P_l(P^1-P^0)\|_{L^2_K L^\infty_z}^2}
      {F_a(|K|)}
 \ \stackrel{?}{\le}\ \omega(\|\mathcal D^1-\mathcal D^0\|_{\mathcal D_a})^2,
 \qquad \omega(h)\longrightarrow0\quad(h\downarrow0).
 \tag{R1}
$$
Here $\mathcal D^i=(\phi_0^i,\phi_1^i)$, $K$ is a positive length
closed interval, $F_a(h)=h^{2a-3}$ in the strict range and
$F_{5/3}(h)=h^{1/3}/(1+\log_2(1/h))$. The left side is
$\mathcal M_a(P^1-P^0;J)^2$. The test concerns distances of
slopes. Individual observations are bounded on this ball by L34
eq:asm-log and §7.2. Each fixed $\tau_*\in J\setminus\{0\}$
allows its own sequence. The separation constant may depend
on $\tau_*$ and the ball.

## Independent construction from an exact pulse

I tested (R1) first by prescribing the pulse at the observation
time and solving backwards. This also checks that the effect
survives without approximating a nonlinear solution by a free
wave over a fixed travel time.

Let $\lambda=2^j$, $\delta_j=\delta$ in the strict range,
$\delta_j=\delta/\sqrt{1+j}$ at equality and
$A=\delta_j\lambda^{3/2-a}$. Use $p_d=(d,0,0,0)$,
$d=c,c'=c+\lambda^{-1}$, $0<c<1/4$ fixed,
$n_d=\sqrt{1-d^2}$ and $t=n_d\tau$, $x=z$.
Write $t_*=n_c\tau_*$. Take $\widehat\psi$ smooth, even,
nonnegative, nonzero and supported in a thin annulus around
the unit sphere where $m_*(\xi)=\chi(\xi)-\chi(2\xi)\ge1/2$.
Such an annulus exists since $m_*=1$ on the sphere.
On $p_c$ take the exact chart slope $q=dF$ of L27, L31
with data $(F,\partial_tF)=(0,A\psi(\lambda x))$ at $t_*$.
The interval $[t_*-1,t_*+1]$ contains $[-1/2,1/2]$.
The initial $H^r$ cost is $O(\delta_j\lambda^{r-a})$,
$r=\min(a,7/4)$, and the equality weight costs $O(\delta)$.
Choose $\delta$ for the L32 path threshold after propagation.
By L31 eq:lim-regularity and eq:lim-height and L27 eq:sm-common,
$$
 \sup_t\big(\|F\|_{H^{a+1}}+\|q\|_{H^a}\big)\lesssim_a\delta_j,\qquad
 \sup_t\|\partial_x^k q\|_2\lesssim A\lambda^{k-3/2}
 \quad(0\le k\le2),
 \qquad \sup_t\|q\|_\infty\lesssim A .
 \tag{R2}
$$
The last estimate follows by splitting the Fourier integral at
$\lambda$ with weights $1,|\xi|^{-2}$. At equality $Z(q(t))$
stays $O(\delta)$.

Launch $q'$ on $p_{c'}$ with $q'(0)=q(0)$. In the L32
system $\mathsf A_d^i(0)$ is independent of $d$.
Integrating the mixed derivative in $d$ and the state gives
$$
 |(\mathsf A_c^i-\mathsf A_{c'}^i)(q)|\lesssim\lambda^{-1}|q|.
$$
The smooth path $q$ in the second chart has compatible spatial
rows and vanishing lower defects. The residual costs at most
$C\lambda^{-1}\|q\|_\infty\|\partial_x q\|_2$ in $L^2$
on each slice. L32 eq:path-fixed and (R2)
give $\sup_{|t|\le1/2}\|q'(t)-q(t)\|_2\lesssim A^2\lambda^{-3/2}$.
For $|t-t_*|\le C/\lambda$, compare $q$ to the free chart
slope from its pulse by the same lemma. The free path obeys
(R2) directly by Fourier support and its defect costs
$O(A^2\lambda^{-1/2})$ in $L^2$. This gives the same error
up to $C$. After $P_j$ both errors cost $O_C(A^2)$ in
$L^\infty$. Use physical traces $(F(0),d\eta+n_d q_{\rm t}(0))$
with the cutoff of (7) in the radial test. The cone argument
and projected lower bound below apply unchanged. In particular
the two physical evaluations use distinct chart times.

## Audit of (2)–(9) in the radial test

For (2)–(4), the radial integral has no residual power of
$\rho$. The angular integral contributes
$4\pi\sin(|x|\rho)/(|x|\rho)$ to $\rho^2d\rho$ and the
height multiplier supplies $1/\rho$. On $|x|\ge|s'|/2$,
$|s'|>2$, differentiation costs $O(1/|x|)$.
Inside, the two radial phase derivatives have modulus at
least $|s'|/2$. One radial integration by parts has no
boundary term. Thus the translated real wave satisfies
$$
 \int_{-1}^1\|V(t)\|_\infty\,dt
 \lesssim A\lambda^{-1}\log(2+\lambda)
$$
uniformly in $t_*$. Translation changes the two Fourier
phases by unit factors. Plancherel gives
$\|\partial_x V\|_2\lesssim A\lambda^{-1/2}$ and
$\|V\|_{H^b}+\|F\|_{H^{b+1}}\lesssim_b\delta_j\lambda^{b-a}$
for $0\le b\le a$. The input support meets only $O(1)$
adjacent blocks. This proves the claimed weighted bound as
well as small $B_{r-1}$ on **every** launch slice, choosing
$\delta$ after the fixed strict gap $r-5/3$ when positive.

In (5) the free path is auxiliary. Its initial value launches
the exact graph on each plane, with $Q\ge3n_d^2/4$.
At zero state $H_0=m^{-1}$ and the top row is
$(0,\delta^{ij})$ for each $i$. The spatial rows express
$\partial_t V_l=\partial_l V_{\rm t}$. Thus only the
top row of $(\mathsf A_d^i(0)-\mathsf A_d^i(V))\partial_i V$
remains. L32 Lemma 4 applies on either closed half in
$L^2$, with one restart allowed and constants independent
of $j$. The integrated cost is
$O(A^2\lambda^{-3/2}\log(2+\lambda))$.
The chart has $dx=dz$, $dt=n_d\,d\tau$, zero plane shift,
and the time component gains $n_d$ on pullback. Bernstein
on the output $P_j$ gives (6) because
$A\log(2+\lambda)\to0$. A uniform $O(A)$ bound alone
in the integrand would give $O(A^2\lambda)$ here.

In (7) both physical heights agree and the velocity difference
is $\lambda^{-1}\eta+(n_{c'}-n_c)V_{\rm t}(0)$.
Its $H^a$ and required $Z$ costs are $O((1+\delta)/\lambda)$
since $H^2$ controls $Z$ for the fixed cutoff.
These estimates also apply to the independent construction
by (R2). Both use $Q(G)\ge1-|\phi_1|^2\ge1/2$.
Taking $c,\delta$ sufficiently small and $j$ large
fits the ball and margin uniformly in the chosen center time.
L34 eq:asm-pull uses smooth compatible cell data here, so
L27 gives local smoothness. The L33 Lemma 7 reference
condition holds on compact cones by smoothness and the
uniform timelike margins. The full physical slopes agree
with their infinite-plane realizations on $B_{3-|\tau|}$
in either direction. Both are uniformly bounded by L31 and
L34. On $B_1$ the substitution error for $P_j$ is therefore
$O_N(\lambda^{-N})$ by the kernel tail beyond distance one.
The constant infinite-plane slope is killed by $P_j$, $j>0$.

At $\tau=\tau_*+h'/\lambda$, $z=0$, divide the projected
velocity difference by $A$. The free multiplier is the
cosine of $(n_d h'+\lambda(n_d-n_c)\tau_*)|\xi|$ times
$n_d m_*(\xi)$. This proves (8) since
$\lambda(n_{c'}-n_c)\to-c/n_c$. Convergence is uniform for
bounded $h'$ by the integrable majorant
$C(1+|\xi|)|m_*\widehat\psi|$. At zero offset the limiting
difference is strictly negative by positivity on the annulus.
Continuity gives a fixed $\kappa>0$ on the side toward zero,
also for a slab endpoint. The projected field is continuous
in space, so its absolute value here gives a lower bound
for the spatial essential supremum.
For the resulting $K_j$ of length $\kappa/\lambda$, the single
block contributes at least a constant times
$$
 \frac{\lambda |K_j| A^2}{F_a(|K_j|)}
 =\begin{cases}
 \delta^2\kappa^{2/3}(1+j-\log_2\kappa)/(1+j)&a=5/3,\\
 \delta^2\kappa^{4-2a}&5/3<a\le2 .
 \end{cases}
 \tag{R3}
$$
This includes $a=2$. No exchange of a time supremum and
a frequency sum or convergence of a family of optical sheets
enters. The contradiction to (R1) leaves continuity at each
datum and the unweighted endpoint question separate.

## Lower observation on a bounded higher ball

When $a>r=7/4$, the lower observation $\mathcal M_r$
is uniformly continuous on bounded $\mathcal D_a$ balls
with common margin on a fixed common local slab. Choose
$R$ with room for L31 Lemma 2 in L34 eq:asm-small.
Take $r<b<\min(a,2)$, $\eta_*=b-r$,
$\theta=2r-3=1/2$. Here is a check of the gain before
the last step of L35 eq:fl-count using reviewed inputs.

On a chart half use $X_l=\mu_l\|P_l q\|_{L^2_K L^\infty_x}^2$,
$h=|K|$ and $C'_l=\mu_l^{b-1}D_l([-1,1])$ of L31
eq:lim-count and eq:lim-top at order $b$. The lower
threshold remains $r$ and the two kernel gaps $2-b,b-1$
give $\|C'\|_2\lesssim_b\|v\|_{H^b}$ for chart trace $v$.
L31 eq:lim-block with L25 eq:cnt-opt at weight $1/2$
uses $N_l\lesssim1+(\mu_l h)^{1/3}$ since the mass is
at most one. For $l\ge1$, $y=\mu_l h$,
$$
 \mu_l^{2\eta_*} h^{-\theta}X_l
 \lesssim y^{-\theta}(1+y^{1/3})\log(1+y)(C'_l)^2
 \lesssim(C'_l)^2 .
 \tag{R4}
$$
The ball costs $O(h\|v\|_{H^b}^2)$ before normalization.
The count includes both signs. Split at zero and use the
increasing time power. For rough inputs pass first on a
fixed interval through finite output sums by L31 §3.

Put $D_b=\|G\|_{\dot H^b}+R^{-b}\|G\|_2$ in physical
variables. Apply L34 eq:asm-out with $(p_t,p_x)=(2,\infty)$
and block order $1/2+\eta_*$. The dilation factor is
$R^{-\eta_*}$ before squaring. The index shift $k$ for
$R=2^{-k}$ preserves the kernel sum, including low returns.
Each chart has bounded index overlap and time Jacobian
$n_{p_i}^{-1}$, and its spatial translation at each time
preserves $L^\infty$. For $d=|K|$ in physical variables
the cell length is $n_{p_i}d/R$ in chart time. Constants
cost $(d/R)|p_i|^2$ before dilation. Young in $\ell^2$,
(R4) and L34 eq:asm-square at order $b$ give
$$
 \sum_j\mu_j^{1+2\eta_*}\|P_jP\|_{L^2_K L^\infty_z}^2
 \lesssim_b R^{-2\eta_*}(d/R)^\theta
      \sum_i (|p_i|^2+\|E_i\|_{H^b}^2)
 \lesssim_b d^\theta D_b^2 ,
$$
since $2b-3=\theta+2\eta_*$. All sums are on individual
solutions. No common small spatial tail of a bounded ball
is needed.

For the difference apply L31 eq:lim-balls on each pair of
unit physical cells from $B_3$ at zero to $B_2$ at
$\tau/R$, $|\tau/R|\le1/2$. Both faces lie in the L34
overlap regions. Multiply both norms by $R^{3/2}$ and
sum squares by bounded overlap and coverage. This gives
$\sup_J\|P^1-P^0\|_2\lesssim\|G^1-G^0\|_2$. Below $j_0$
Bernstein costs $d\sum_{j<j_0}\mu_j^4$ times this squared
bound, including $j=0$. At and above $j_0$ use the last
weighted mass estimate on each solution. Since $d^{1-\theta}\le1$,
$$
 \mathcal M_r(P^1-P^0;J)^2
 \lesssim_b 2^{4j_0}\|G^1-G^0\|_2^2+
 2^{-2\eta_*j_0}\big((D_b^1)^2+(D_b^0)^2\big).
 \tag{R5}
$$
Fix $j_0$ large at the common data bound and then take the
distance small. This repair requires the positive order
gap. The use of L35 here is for locating the proposed
formula only. The separate reviews of the flow draft and
other supplements are outside this verdict.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Conventions](../notes/notation.md) | Physical and normalized slopes, spatial blocks | F19C3033D2F3 |
| [Card](L35.md) | (L35.2) | F004FA6B44B4 |
| [Radial test](L35-03c-focus.md) | (1)–(9), scope | 6FC39968A336 |
| [Draft](../tex/flow.tex) | §1 eq:fl-mass, §3 eq:fl-count, §6.2 eq:fl-split | 7D2DE3FFE08C |
| [L25](../tex/counting.tex) | Lemma 1 eq:cnt-opt, Lemma 2 proof eq:cnt-block | 4B6C648D4DDB |
| [L27](../tex/construction.tex) | Lemmas 3–4, eq:sm-small and eq:sm-common | CF0679C22C1B |
| [L31](../tex/completion.tex) | Lemmas 1–3, eq:lim-regularity, eq:lim-height, eq:lim-count, eq:lim-block, §3, eq:lim-balls, eq:lim-top | 7E3A111AEA50 |
| [L32](../tex/uniqueness.tex) | §1 eq:path-system, eq:path-data, §6 Lemma 4 eq:path-fixed | 6963A4D21C4D |
| [L33](../tex/local.tex) | Lemma 7 on compact cones | 3336B178A42D |
| [L34](../tex/assembly.tex) | Lemmas 1–4, eq:asm-log, eq:asm-square, eq:asm-small, eq:asm-pull, eq:asm-out, eq:asm-interval, §7.2 | A0A8C1491A0F |
