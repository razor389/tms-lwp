# L55.02 · Exact solutions and comparison on a short interval

27 December 2026 · Independent derivation for [L55](L55.md) · Frozen article, edition 13

## Claim

Fix the card's parameters, writing $\alpha=a_0$, $\alpha'=a_1$ and
$\beta=b_0$ to avoid collisions with the graph coefficients and the ball.
Thus $16/9<\theta<11/6$, $2/3<\alpha<\alpha'<3\theta/8$ and
$1<\beta<3\alpha/2$. Take $j\ge2$, $h_j=(1+j)^{-1}$,
$r=5/3$, $\gamma=2/3$. Use the spatial Fourier blocks of §1,
including $P_0$, in whichever chart the norm refers to. Put
$$
 \omega_{jl}=\max\{1,\sqrt{1+l}\,2^{-(l-\alpha j)_+/32},
                            2^{(l-j)_+/32}\},\qquad
 R_j(v)=\|v\|_{H^r}+\sup_{l\ge0}\omega_{jl}\mu_l^r\|P_l v\|_2 .
$$

Let $|p|\le A_1$, $Q_p\ge q_1>0$. On a physical slice $\tau_*$ take
smooth compatible data for $\phi=c_0+p\cdot X+f$, $X=(\tau,z)$,
with perturbation slope $V_*=(f_1,\partial_z f_0)\in H^\infty$.
There exist $c>0$ and $C$ depending only on the plane bounds, fixed
profiles and parameters such that if $R_j(V_*)\le c$, the smooth exact
graph exists uniquely in the smooth slope class on
$I_*=[\tau_*-h_j,\tau_*+h_j]$. Its slope $V=d_X f$ belongs to
$C(I_*,H^\infty)$, $Q(p+V)\ge3Q_p/4$, and
$$
 \begin{aligned}
 &\sup_{I_*} R_j(V)+\|V\|_{X_r(I_*)}
   +\|\partial_XV\|_{X_\gamma(I_*)}+\mathcal I(V,I_*)^{1/2}
      \le C R_j(V_*),\\
 &\sup_{I_*}\|V\|_{\dot H^d}\le C_d\|V_*\|_{\dot H^d}
                      \quad(d=0,1,2,\ldots).
 \end{aligned} \tag{1}
$$
Two such data at the **same** $p$ obey
$$
 \sup_{I_*}\|V^1-V^0\|_{\mathcal Y}
 \le C\|V_*^1-V_*^0\|_{\mathcal Y},
 \qquad \mathcal Y=L^2,\ \dot H^{-1}.
 \tag{2}
$$
For the second bound assume only that the initial difference has finite
negative norm. Additive constants are arbitrary. A uniform further
decrease of $c$ leaves room for both comparisons from any intermediate
slice, even after small smooth compatible perturbations there. The time
and final comparison constants are uniform in higher norms and $j$
apart from the displayed length $h_j$.

## Propagation on an existing exact graph

Use the slice preserving chart of §2.1, translated to start at zero,
$t=n_p(\tau-\tau_*)$, $x=D_p(z+\beta_p(\tau-\tau_*))$,
$q=dF$, $V=C_p^T q\circ y$. Use positive component norms and $dt\,dx$.
Let $J$ be an existing closed half interval from zero in either direction
with $0<|J|\le h_j$. Set $R=R_j(q(0))$. Assume temporarily
$$
 E=\sup_J\|q\|_{H^r}\le\varepsilon,\qquad \mathcal I(q,J)\le1 .
 \tag{3}
$$
Take $\varepsilon$ within the thresholds of §§2,12,13 and §14.1–2
at $r=5/3$. No positive gap $r-5/3$ is available.

For $K\subseteq J$ closed of length $d>0$ define
$$
 \begin{aligned}
 \zeta_m&=\mu_m^r\|P_m q(0)\|_2,\quad
 C_l^2=\sum_{m\ge0}2^{-|l-m|/4}\zeta_m^2,\\
 b_l(K)&=\mu_l\sup_K\|P_lq\|_2+
            \sum_{\nu=0}^3\sup_K\|\partial_\nu P_l q\|_2,\\
 c_l(K)&=\mu_l^\gamma\sum_{m\ge0}\min(1,\mu_m/\mu_l)b_m(K).
 \end{aligned}
$$
By §12, `eq:count-envelope`, $\mu_l^\gamma b_l(K)\le c_l(K)\le
c_l(J)\lesssim C_l$ and $E+\|C\|_{\ell^2}\lesssim\|q(0)\|_{H^r}$.
The time suprema precede the square sum. We use the centered envelopes
of §6, since the article's propagation weights are bounded by one.
For each of the three entries of the maximum, hence for the maximum,
$$
 \frac{\omega_{jl}}{\omega_{jm}}
     \le (1+|l-m|)^{1/2}2^{|l-m|/32}.
$$
Consequently
$$
 \omega_{jl}^2 C_l^2
    \le R^2\sum_m(1+|l-m|)2^{-3|l-m|/16}\lesssim R^2 .
 \tag{4}
$$
This gives (1) in the chart except for mass, integer estimates and
continuation. In particular $(1+l)c_l^2\lesssim R^2$ for
$l\le\alpha j$, and $c_l^2\lesssim R^2 2^{-(l-j)/16}$ for $l>j$.

**Connection and time derivatives in this input.** The quantization is
$\mathsf S_l=\chi(-\mathrm i\partial_x/\mu_l)$, $P_l=\mathsf S_l-
\mathsf S_{l-1}$, $\mathsf S_{-1}=0$, $q_m=P_m q$. We use the exact equation
$\partial_t q=A^i(q)\partial_iq$, with the $2H^{0i}$ term in §2.2.
In particular, for $m>l$ the time row of $\partial_t\mathsf S_l q$
uses
$$
 \mathsf S_l(A^i\partial_i q_m)
   =\partial_i\mathsf S_l(A^i q_m)-\mathsf S_l((\partial_i A^i)q_m).
$$
The differentiated $L^1$ and undifferentiated $L^{3/2}$ kernels cost
$O(\mu_l)$, and $\|\partial_x A^i\|_3\lesssim E$.
Together with Bernstein below $l$ this costs $\Lambda_l=
\sum_m\min(\mu_l,\mu_m)d_m$ for $d_m=\|q_m\|_\infty$. The full frame
increments of §2.3 cost $d_l\Lambda_l$ in every slot. Their sum is
bounded by $CB^2$, $B^2=\sum_l\mu_l d_l^2$, by the $\ell^2$ pairing of $(\sqrt{\mu_l}d_l)_l$
with its convolution against $2^{-|l|/2}$. The deformation term alone
in the stress current for multiplier $e_0$ would miss
$\Theta(\partial_\nu,\mathbf D_\mu e_b)-
\Theta(\partial_\mu,\mathbf D_\nu e_b)$ in the curl. Here the slice
energy uses $T=-nHdt$ and $d\mu_g=(\varrho/n)dx$.

For a reconstruction coefficient $A$ of §5.1 take
$K_A=\sup_J (|p|+\|q\|_{H^r})\|q\|_{H^r}$. The commutator in §5.2 expands as
$$
 [P_l,A]v_m=\int K_l(x-y)(A(y)-A(x))v_m(y)\,dy ,
 \qquad v_m=P_m v ,
$$
with $K_l$ the block kernel. At $|l-m|\le3$ use its $1/6$ moment.
Otherwise $P_lv_m=0$ and only the coefficient annulus at
$\mu_{\max(l,m)}$ contributes, with $L^2$ cost
$O(K_A\mu_{\max(l,m)}^{-5/3})$ in the notation of §5. Use Bernstein
on $v_m$ for $m<l$ and the $L^1$ product against the output $L^2$
kernel for $m>l$, including $l=0$. Thus
$$
 \mu_l^{5/6}\sup_J\|[P_l,A]v_m\|_2
 \lesssim K_A\mu_m^{2/3}\sup_J\|v_m\|_2
 \begin{cases}
  2^{-5(l-m)/6},&l\ge m+4,\\
  1,&|l-m|\le3,\\
  2^{-7(m-l)/3},&m\ge l+4 .
 \end{cases}
$$
Both tails remain summable in $\ell^1$ after the centered weight
quotient $2^{|l-m|/8}$. This applies to reconstruction. Propagation
itself uses the spacetime average of §6, avoiding an extra derivative
on $v_m$. Its graph volume commutator has kernel
$(e_c^y+e_c^{y'})\mathcal K+
(\operatorname{div}_{\mathbf g}e_c)(y')\mathcal K$, annihilates
constants and costs $O(\mathcal I(q,J)\mu_l^{-\gamma} c_l(J))$
in $L^1_tL^2_x$ on each applicable half by §6.3 for input
$w_{ab}=\Theta(e_a,e_b)$. For $\mu_l |J|<1$ or $l=0$ use §6.4–6.6.
No truncated graph equation
is substituted.

## The sum for the fixed coarse index

Write $X_l=\mu_l\|P_l q\|_{L^2_KL^\infty_x}^2$,
$X=\sum_l X_l=\mathcal I(q,K)\le1$. For output $l\ge1$ choose
$\lambda=\mu_l$, $k_l=\lfloor2l/3\rfloor$, $M=2^{k_l}$. With
$\mathcal J_k=M^{-1}\int_K\Lambda_k^2\,dt$ for $M=2^k$, §12.1
partitions by successive small increments of
$M^2d/\lambda+(\lambda/M)\mathcal J_k+X$. With both signs and one
interior launch time per piece, §12.1–3 gives
$$
 \begin{aligned}
 N_{l,k_l}&\lesssim 1+\lambda^{1/3}(d+\mathcal J_{k_l}),\\
 X_l&\lesssim \lambda^{-1/3}c_l(K)^2
 N_{l,k_l}\log(1+\lambda d/N_{l,k_l}).
 \end{aligned}
$$
This sums squares of observations of the original projected field
on disjoint time interiors. The ball costs $O(d b_0(K)^2)$.
Consequently for all $l\ge0$,
$$
 X_l\lesssim (1+l)c_l(K)^2
       (2^{-l/3}+d+\mathcal J_{k_l}),\qquad
 \mathcal J_k\lesssim\sum_{m\ge0}2^{-|k-m|/2}X_m .
 \tag{5}
$$
The second bound follows also by weighted Cauchy–Schwarz in
$M^{-1/2}\Lambda_k$ followed by integration.

Set $Y=\sup_{m\le\alpha j}(1+m)X_m$. For $l\le\beta j$ the
gap $\sigma=\alpha-2\beta/3>0$ gives
$$
 \begin{aligned}
 (1+l)\mathcal J_{k_l}
 &\lesssim Y\sum_{m\le\alpha j}2^{-|k_l-m|/2}
                          \frac{1+l}{1+m}
        +(1+\beta j)2^{-\sigma j/2} X\\
 &\lesssim Y+C_\sigma X .
 \end{aligned} \tag{6}
$$
Indeed $1+l\lesssim1+k_l$ and $(1+k_l)/(1+m)\le1+|k_l-m|$.
For $l\le\alpha j$ use (4) in (5) and multiply by $1+l$.
Since $(1+l)(2^{-l/3}+d)\lesssim1$ through $\beta j$, (6) gives
$$
 Y\lesssim R^2(1+Y+C_\sigma X).
$$
Choose $R$ small enough to absorb the $Y$ term, obtaining
$Y\lesssim_\sigma R^2$. Return to (5) for **all** $l\le\beta j$,
now using (6) and $\sum_l c_l(K)^2\lesssim R^2$.
Their total is $O_\sigma(R^2)$. For every output above $\beta j$
use $\mathcal J_k\lesssim X$ and (4), giving
$$
 \sum_{l>\beta j} X_l
 \lesssim (1+X)R^2\sum_{l>\beta j}(1+l)2^{-(l-j)/16}
 \lesssim_\beta R^2
$$
because $l-j>(1-1/\beta)l$. This closes $X\lesssim R^2$,
in particular with $K=J$. The parameters $\alpha'$ and $\theta$
play no role in this closure. The optimized count is unnecessary
here. The forced estimate imported from §14.2 has its own finite
exponent argument in §14.1.

## Strict improvement and continuation

Choose a uniform threshold $c_s$ on $R$ so the preceding absorptions
hold and (3) implies
$$
 E\le\varepsilon/2,\qquad \mathcal I(q,J)\le1/2,\qquad
 \sup_J\|q\|_\infty\le\eta/4 ,
$$
where $\eta$ is the slope radius of §13.3. Use $H^{5/3}\subset
L^\infty$ also on the initial slice. Decrease $\varepsilon$ first
if needed to preserve $Q\ge3Q_p/4$. Section 13.3 gives a local exact
solution for these data. Apply (3) only after passage to that exact
solution. The auxiliary Fourier cutoff evolution of §13.3 has a
mixed curl error and need not satisfy (3)'s geometric inputs.
As the end moves, $E$ is continuous and so is the mass, by Bernstein
and uniform $H^3$ boundedness on each existing compact interval.
The two quantities start strictly inside (3), so neither can reach
its temporary threshold in either time direction.

Now §13.1–2, `eq:integer`, gives
$\sup_J\|q\|_{\dot H^d}\lesssim_d e^{C_d\mathcal I(q,J)}
\|q(0)\|_{\dot H^d}$ for every integer $d\ge0$ with a common lower
threshold. In particular $\|q(t)\|_{H^3}\le C_3\|q(0)\|_{H^3}$.
If a maximal smooth end is at distance at most $h_j$, restart on
the existing side less than $c_* /(2(1+C_3\|q(0)\|_{H^3}))$ from
that end. The actual height and velocity are compatible. The local
time in §13.3 reaches beyond the end, and its uniqueness identifies
the solutions on the overlap. This proves (1) in the chart by
adding the two halves. Write $C_s\ge1$ for a uniform propagation
factor of $R_j$ there. Neither the local time nor the preliminary
higher bounds below enter the choice of $c_s$.

## Two increments and two comparison norms

Use §14.1–2 on each closed half and its restrictions. In particular
the forcing estimate for the vertical variation holds from either face
because (3) holds and $\kappa=|K|^{1/3}H_\gamma(K)^2\lesssim
\varepsilon^2$. The divergence density in coordinates is
$A_q=a_q H_q$ and
$$
 \mathcal L_q v=\partial_\alpha(A_q^{\alpha\nu}\partial_\nu v)
 =(\square_{\mathbf g}+\Theta_{\alpha\nu}\Theta^{\alpha\nu})(a_qv).
$$
Here $H_\gamma(K)=\|(\mu_l^\gamma b_l(K))_l\|_{\ell^2}$.
The identity uses the signed contraction and $\varrho a_q=Q_p^{-1/2}$.
Section 14.2 handles the additive constant in the conversion to a
normal field. We use its estimate for $dv$.

**First increment.** Interpolate both height and velocity data at
zero by a segment of parameter $\lambda'\in[0,1]$. Convexity of
$R_j$ keeps the entire segment within $c_s$. Denote the exact
solution by $F_{\lambda'}$. For a step $\delta>0$ along it put
$q=dF_{\lambda'}$, $v=F_{\lambda'+\delta}-F_{\lambda'}$,
$z=dv$, $\widetilde q=q+z$. With $D_*=q_*^1-q_*^0$ one has
$z(0)=\delta D_*$. On $I=[-h_j,h_j]$,
$$
 \partial_t z=A^i(q)\partial_i z+B_1 z,\qquad
 B_1 h=\int_0^1 dA^i(q+\sigma z)[h]\,\partial_i\widetilde q\,d\sigma .
$$
Here and below $C_{\rm pair}$ can depend on the two fixed smooth data
and is uniform along this segment. The order zero and five estimates
control all spatial coefficient derivatives through order two in
$L^\infty$, including those of $B_1$ which use three derivatives of
$\widetilde q$. For $|\nu|\le2$ the commutator contains only
$$
 [\partial_x^\nu,A^i]\partial_i z
  =\sum_{0<\rho\le\nu}\binom{\nu}{\rho}
     (\partial_x^\rho A^i)\partial_i\partial_x^{\nu-\rho}z ,
$$
of $L^2$ cost $C_{\rm pair}\|z\|_{H^2}$, as for
$\partial_x^\nu(B_1z)$. With $\mathsf M$ of §13.3 the energy
derivative for $\partial_x^\nu z$ uses the bounded matrix
$\partial_t\mathsf M-\partial_i(\mathsf M A^i)$ by the solved time
equation. Gronwall in each direction and the difference equation give
$\sup_I(\|z\|_{H^2}+\|\partial_t z\|_2)\le C_{\rm pair}\delta$.

Set $\mathcal P(q)=a_q C_p m^{-1}P(q)$, so $d\mathcal P(q)=A_q$.
Subtract the two **exact** divergence equations. Taylor's formula gives
$$
 \begin{aligned}
 \mathcal L_q v&=-\partial_\alpha\mathcal R^\alpha,\qquad
 \mathcal R=\mathcal P(q+z)-\mathcal P(q)-A_q z,\\
 |\partial_{t,x}\mathcal R|&\lesssim
 |z|\,|\partial_{t,x}z|+|z|^2|\partial_{t,x}q|,\\
 \|\mathcal L_qv\|_{L^1_I L^2}+
 \|\mathcal L_qv\|_{L^1_I L^{6/5}}&\le C_{\rm pair}\delta^2 .
 \end{aligned} \tag{7}
$$
For the two estimates take one $z$ in $L^\infty$ and $L^3$
respectively, any other $z$ in $L^\infty$, and the differentiated
factor in $L^2$ even in the time row. There is no extra $\varrho$
in this source. Section 14.2 gives
$$
 \sup_I\|z\|_2\le C\delta\|D_*\|_2+C_{\rm pair}\delta^2 .
 \tag{8}
$$
Sum over $D$ equal steps and send $D\to\infty$, eliminating
$C_{\rm pair}/D$. This proves the uniform $L^2$ comparison at threshold
$c_s$ before making the next perturbation.

**Momentum and the second increment.** Now assume
$D_*\in\dot H^{-1}$ and decrease the original threshold to
$c_n=c_s/(2C_s)$. The background at every observation slice
$s\in I$ has $R_j(q(s))\le c_s/2$. In a step of (7) remove a constant
from $v$ so that $v(0)\in L^2$. Indeed the Fourier primitive of the
initial spatial gradient has $L^2$ norm
$\|\partial_x v(0)\|_{\dot H^{-1}}$, by inversion away from zero and
passage to the limit. The spatial gradient determines this primitive
up to a constant. Time integration gives $v\in C(I,H^1)$.

For $\pi_q(v)=-A_q^{0\nu}\partial_\nu v$, every entry $a$ of $A_q$
and $1/A_q^{00}$ satisfies
$\|a\|_\infty+\|\partial_x a\|_3\lesssim1$ by §2 and (3).
The bound $\|\partial_x(a f)\|_2\lesssim\|\partial_x f\|_2$ follows
by Hölder and the homogeneous $L^6$ inequality, hence gives the dual
multiplier bound. Solving for the time row, with the shift retained,
gives
$$
 \|z\|_{\dot H^{-1}}\simeq
 \|v\|_2+\|\pi_q(v)\|_{\dot H^{-1}}
 \tag{9}
$$
allowing infinity until bounded. The norm for an $L^2$ row is recovered
by compactly supported smooth tests of gradient norm at most one,
as follows by truncating $|\xi|^{-2}\widehat z$ to finite annuli
and approximating in $H^1$.

Fix $0\ne s\in I$, let $K$ join $s$ and zero, and take real
$f,g_*\in C_c^\infty$. Prescribe terminal velocity
$$
 f_1=-\frac{g_*+A_q^{0i}(s)\partial_i f}{A_q^{00}(s)},\qquad
 \|(f_1,\partial_x f)\|_2\lesssim N_*=\|\partial_x f\|_2+\|g_*\|_2 .
$$
Add $\epsilon(f,f_1)$ to the background data at $s$. Fix
$\epsilon_0>0$ small enough that
$\epsilon_0 R_j((f_1,\partial_x f))\le c_s/2$. This can depend on
the tests, background, $s$ and $j$. For $0<\epsilon\le\epsilon_0$
the exact launches reach zero since $|s|\le h_j$. Smooth uniqueness
identifies the zero perturbation with the background on $K$.
For the height difference divided by $\epsilon$, denoted by $w$,
the already proved $L^2$ comparison and (7) imply
$$
 w(s)=f,\qquad \pi_q(w)(s)=g_*,\qquad
 \sup_K\|dw\|_2\lesssim N_*,\qquad
 \|\mathcal L_q w\|_{L^1_K L^{6/5}}
 \le C_{\rm fixed}\epsilon/\epsilon_0^2 .
$$
The last estimate applies (7) to the **fixed** segment ending at the
$\epsilon_0$ perturbation, with step $\epsilon/\epsilon_0$, then
divides by $\epsilon$. Thus $C_{\rm fixed}$ is independent of
$\epsilon$. Also $w\in C(K,H^1)$ by time integration.

Symmetry of $A_q$ gives, with the indicated orientation also for $s<0$,
$$
 \left[\int(v\pi_q(w)-w\pi_q(v))\,dx\right]_0^s
  =\int_0^s\!\int(w\mathcal L_qv-v\mathcal L_qw)\,dx\,dt .
$$
This is coordinate divergence of $wA_qdv-vA_qdw$. Its spatial
flux is integrable by the $H^1$ bounds, justifying exhaustion.
The initial term costs $C N_*\delta\|D_*\|_{\dot H^{-1}}$ by (9).
The first bulk term costs $C_{\rm pair}N_*\delta^2$ by (7) and
$\|w\|_6\lesssim\|\partial_x w\|_2$. The second tends to zero for
each fixed step, time and tests since $\sup_K\|v\|_6<\infty$.
The terminal pairing is independent of $\epsilon$. Pass to zero
**before** taking the two test suprema separately, then use (9).
This gives
$$
 \sup_I\|z\|_{\dot H^{-1}}\le
 C\delta\|D_*\|_{\dot H^{-1}}+C_{\rm pair}\delta^2
$$
uniformly in the position of the first step. Sum the slope differences,
each with its own background momentum already eliminated, and let
the first mesh tend to zero. This proves (2) in the chart.

## Transfer, reserve and a failure test

On each physical slice $dx=(\det D_p)\,dz$ and
$\xi_z=D_p^T\xi_x$. Translation in space contributes a phase of
modulus one. The bounded linear maps $C_p,D_p$ and their inverses
give equivalence for $L^2$, every fixed homogeneous order used
above, including $-1$, and $H^{5/3}$. A block in one chart meets
only $|l-m|\le L(A_1,q_1)$ in the other, allowing the ball.
Insert the sum of those blocks before each time supremum or mixed
norm and use the uniform $L^1$ kernel bound of the output block.
The quotient preceding (4) is bounded on these pairs, so this
transfers $R_j$ in both directions uniformly. The chain rule gives
$\partial_\tau=n_p\partial_t+(D_p\beta_p)\cdot\partial_x$ on
compositions. We have $dt=n_p\,d\tau$ with $0<c'\le n_p\le1$,
so the normalized interval covers the physical one and the mass
transfers too. No time dependent plane is used.

Let $C_T\ge1$ be the two-way transfer constant for $R_j$. Physical
data up to $c_P=c_n/C_T$ admit (1)–(2). With
$C_P=C_T^2 C_s$, start instead below $c=c_P/(2C_P)$.
Every intermediate physical trace is then at most $c_P/2$ and has
room for perturbations of size $c_P/2$ for the same comparisons
on a fresh interval of length $h_j$ in either direction. Uniqueness
identifies any unperturbed overlap. For comparisons from one slice
to another in the original interval at separation $>h_j$, compose
through $\tau_*$. The negative difference is finite there by the
first leg. This reserve allows a restart, with no assertion that
the same bound is invariant under arbitrarily many restarts.

For the compact physical smoothing $S$ in L55 a sufficient input is
$$
 R_j(SV)\lesssim \|V\|_{H^{5/3}}
 +\sup_{l\le\alpha' j}\sqrt{1+l}\,\mu_l^{5/3}\|P_l V\|_2 .
$$
Indeed its multiplier is bounded and on $l>j$ decays faster than
any power of $2^{l-j}$ by integration by parts. For $l>\alpha'j$
one has $l-\alpha j>(1-\alpha/\alpha')l$, bounding the middle
weight uniformly. Smoothing preserves compatibility on a global
trace and produces $H^\infty$ slopes. This observation assumes a
given compatible global input. No extension from a ball is used.

**Failure test.** At $l=j$ the weight is one for large $j$.
Replacing $\mathcal J_{k_j}$ by $O(X)$ directly in (5) can cost
$(1+j)R^2 X$ for a single block, which does not absorb uniformly.
Equation (6) repairs this loss. Also $H^{5/3}$ smallness alone
cannot ensure $R_j(SV)$ small. At $p=0$ take zero height and
velocity $\epsilon\mu_l^{3/2-5/3}\psi(\mu_l z)$ with
$l=\lfloor\alpha j\rfloor$ and a fixed real Schwartz profile
whose Fourier transform is supported inside an annulus where
$|\chi(\xi)-\chi(2\xi)|$ is bounded below. These smooth timelike
traces have $H^{5/3}$ slope norm comparable to $\epsilon$, whereas
$R_j(SV)\gtrsim\epsilon\sqrt{1+l}$ since the mass one multiplier
converges uniformly to one on the rescaled support. This tests
only the launch hypothesis. It gives no counterexample to a flow
at the unweighted endpoint.

Within this short smooth claim I find no remaining gap conditional
on the cited frozen estimates. To use it for local rough comparison
one still needs compatible global launch data meeting the threshold
and a way to control the returned difference on the smaller ball.
Neither a rough flow nor that localization follows from (2).
Fresh review is separate.

## Inputs and locators

All mathematical inputs after [the card](L55.md) (SHA-256 prefix
`3F8617A80903224A`) are from the
[edition 13 snapshot](../review/2026-12-27-publication-13-final/main.tex)
of 27 December 2026 and elementary analysis. The table uses SHA-256
prefixes on the files as read, and line numbers in the snapshot.
Section paths are relative to its sections directory.

| File | SHA-256 prefix | Lines used |
|---|---|---|
| main.tex | D99275B59617B64B | 17, 36–52, edition and order |
| theorem.tex | 7BA10FD038443A8B | 10–18, 28–47, graph and norms |
| introduction.tex | 58E3C1B867962C60 | 95–104, 127–144, envelope and optical budget |
| geometry.tex | 13622645D6242A74 | 21–78, 92–115, 140–178, 186–268, 286–325, chart, equations and full frame |
| energy.tex | 64824FCC7B0689E2 | 12–63, 122–169, current and column curl |
| sources.tex | F56409F9D2C002F9 | 294–302, 362–384, block sizes and weight gaps |
| reconstruction.tex | 49DC7541BDA3ABCC | 11–44, 52–96, 160–245, coefficient commutator and time row |
| propagation.tex | 45392886B5482E72 | 12–44, 225–240, 315–358, 406–482, 546–630, averaging, short scales and centered envelope |
| transfer.tex | 5B2DAD19D7183FDF | 12–52, projected output and last entry |
| counting.tex | 740662B9B540B320 | 11–31, 51–134, 165–233, 275–294, 354–357, temporary assumptions, fixed count and local mass |
| smooth.tex | 98B7E6FD008C403C | 10–17, 48–58, 254–306, 403–468, integer bound and local construction |
| comparison.tex | 19407752ACB02435 | 38–68, 139–233, 235–422, 506–522, forced variations, two increments and chart transfer |
| completion.tex | 61C5D58601873A63 | 11–15, compatibility convention and strict scope only |

The strict propositions of §§12–15 and Theorem 1 are not invoked at
equality. Section 14.3–4 supplies the argument for increments with its
strict existence and restart inputs replaced above.


