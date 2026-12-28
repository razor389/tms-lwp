# L22-03 · Independent audit of the Cauchy rows and wave error

25 December 2026 · [Card](L22.md) · [Conventions](../notes/notation.md)
· [Traces](L22-01-traces.md) · [Wave](L22-02-wave.md)
· [Manuscript](../tex/error.tex)

**Supported under the card hypotheses.** Both lemmas of the
manuscript and its comparison for a given scalar hold. The stronger
separate wave bound in L22-02 (1) also passes, by an additional
argument on the original slices. I derived the two-row product,
leakage, signed forcing and a different proof of the combined
pointwise estimate before reading the proposed proofs. Below I
also check the refinements and tests. Only the graph equation,
elementary analysis and the reviewed modules listed at the end
enter this audit.

**Failed extensions.** A sharp incoming edge coinciding with either
data edge can prevent a uniform lift. The wave bound with only
$\Lambda R/M$ fails even at $S=0$ on a time tilt. Small $E,D$
alone do not give small integrated forcing for general input.
The first distinct-time estimate still needed is (R14) below.

## Scope

Keep $y=C_pX=(t,x)$, $|p|\le A_1$, $Q_p\ge q_1>0$,
$\ell=C_p^{-T}p$, and a smooth exact $q=dF\in C(J,H^\infty)$
on closed $0<|J|\le1$. Write $\mathbf g_v=m+\ell\otimes v+
v\otimes\ell+v\otimes v$, $H_v=\mathbf g_v^{-1}$,
$a_v=Q(p+C_p^Tv)^{-1/2}$, $U_v=H_v(\ell+v)$,
$\mathbf g=\mathbf g_q$, $\varrho_q=a_0/a_q$.
Take $2/3\le\gamma\le3/4$, $\delta=\gamma-1/2$,
$E=\sup_J\|q\|_{H^{1+\gamma}}$. On closed $I\subseteq J$,
$d=|I|>0$, let
$$
 \begin{gathered}
 M=2^k\ge1,\quad \lambda=2^j\ge\max(2,M),\quad
 P_M=1+Md,\quad MP_M\le C_0\lambda,\quad
 A=\mathsf S_k F,\quad v=dA,\quad h=F-A,\\
 \Lambda=\sum_{l\ge0}\min(M,2^l)\|P_lq\|_\infty,\quad
 \mathcal J=\int_I\Lambda^2/M,\quad D^2=Md\mathcal J,\quad
 d\Lambda(t_*)^2\le2M\mathcal J,\quad
 K=\Lambda(t_*)+M\mathcal J,\quad R=\Lambda+K .
 \end{gathered}
$$
Use small $E,D$, one interior anchor $t_*$ and original budgets
on restrictions. All bounds are uniform through both faces,
in signs, frequencies and higher graph norms, allowing the plane
bounds, $C_0$, cutoffs, fixed profiles, annuli and derivative
counts. Norms use $dt,dx$, positive components and unitary Fourier
transform with $d\xi=\rho^2d\rho\,d\omega$, $\rho=|\xi|$.
The aperture $\min(1,(\lambda d)^{-1/2})$ gives transverse radius
$\max(\lambda^{-1},\sqrt{d/\lambda})\lesssim M^{-1}$. This audit
uses the whole annulus. No smallness of $\lambda\|h\|_\infty$
or $(\lambda/M)\mathcal J$ enters either lemma.

## The trace operator

**L22-01 (1)–(4), Lemma 1 of the manuscript.** Use the future
eikonal of $\mathbf g_v$, $u(t_*)=x\cdot\omega$,
$V=L'_v=H_vdu$, $b_v^{-1}=-T_vu$, $L_v=b_v V=T_v+N_v$,
$S=(\mathbf D^v)^2u$, $c=(\ell+v)(V)$. For $\zeta=\xi/\lambda$,
$\omega=\epsilon\xi/\rho$, $(\Psi,C)=\epsilon\rho(u,c)$,
$\Phi_\epsilon=\Psi+h C$ one has exactly
$$
 d\Phi_\epsilon=d\Psi+C\,dh+h\,dC,\qquad
 B_\epsilon=(1,-\partial_t\Phi_\epsilon/\lambda,
                        \mathrm i\partial_x\Phi_\epsilon/\lambda)^T .
$$
For $\psi_f=\lambda^{-1}\sum_\epsilon T_\epsilon[\vartheta]f_\epsilon$
the five rows have amplitude $\vartheta(\zeta) B_\epsilon$.
Here $T_\epsilon$ always uses the complete exponential. Let
$B_\epsilon^0=(1,\epsilon|\zeta|,\mathrm i\zeta)^T$ and let
$A_\epsilon^0$ denote its first two entries. Denote by $[\cdot]_9$
the suprema through total order nine in $M^{-1}\partial_x$ and
$M\partial_\xi$. On the fixed annulus the scaled label cost is
$MP_M/\lambda\le C_0$ per derivative. By L20–L21 the seminorms of
$(d\Psi-(-\epsilon\rho,\xi))/\lambda,C/\lambda,dC/\lambda$
cost $O(E+D),O(1),O(R)$. Pull $dh,h$ out on the output. The
replacement by $B_\epsilon^0$ therefore costs
$O_\vartheta(E+D+\Lambda/M+\Lambda R/M^2)=O_\vartheta(E+D)$
by the column estimate. The products pair equal signs on the
input direct sum. The smooth comparison of L21 applies separately
to the ten-derivative profiles before summing, with cost
$O_\vartheta(D+EM^{-\delta})$. The resulting multiplier is
$$
 \sum_{\epsilon=\pm1}\vartheta^2 B_\epsilon^0(A_\epsilon^0)^*
 =2\vartheta^2\begin{pmatrix}1&0\\0&|\zeta|^2\\
                               \mathrm i\zeta&0\end{pmatrix}.
 \tag{R1}
$$
For the five-by-five product the two nonzero eigenvalues on
$\{\vartheta\ne0\}$ are $2\vartheta^2(1+|\zeta|^2)$ and
$2\vartheta^2|\zeta|^2$. This confirms the extra norm formula.

For norm continuity, two coordinate derivatives of $\psi_f$
cost $O_\vartheta(\lambda)\|f\|_2$. In the phase Hessian divided
by $\lambda$, all terms except $(C/\lambda)\partial^2h$ cost
$O_\vartheta(R+\Lambda R/M+E^6\Lambda/M)$, using L20's Hessian
identity and L21's jets. The product of two first phase derivatives
divided by $\lambda$ costs $O_\vartheta(\lambda)$ by the same
factorization as above. For the remaining term,
$$
 \|\partial^2h\|_3\lesssim\|\partial_x q\|_3\lesssim E,\qquad
 \|T_\epsilon[\vartheta C/\lambda]\|_{2\to6}
 \le\|T_\epsilon[\vartheta C/\lambda]\|_{2\to2}^{1/3}
    \|T_\epsilon[\vartheta C/\lambda]\|_{2\to\infty}^{2/3}
 \lesssim_\vartheta\lambda .
 \tag{R2}
$$
These follow from L13's solved equation and Bernstein, the
$L^3$ bounded cutoff, L21 and volume $O_\vartheta(\lambda^3)$.
Local differentiation uses compact label support. Integrate
the time derivative on balls, apply Minkowski and increase
the radius. This proves the $O_\vartheta(\min(1,\lambda|t-s|))$
modulus for the row operator, hence also its adjoint. Integrating
the velocity gives $C(I,H^1_x)\cap C^1(I,L^2_x)$ with inward
derivatives. On $q=0$ one sign gives the matching lower rate
from $|e^{-\mathrm i\epsilon(t-s)\rho}-1|$ inside the band.

**L22-01 (5)–(7), manuscript trace inverse.** Let $\Pi_l$
be the sharp projection onto $b_0\le|\zeta|\le b_1$ in $l$
components with $0<b_0<b_1$, and keep the smooth radial real
plateau $\vartheta=1$ there. Put $\beta=\min(1,b_0)$,
$D_0=\operatorname{diag}(1,|D_x|/\lambda)$ on the data band,
$\eta_*=C_\vartheta(E+D)$, $\kappa=\eta_*/\beta^2$.
For $s\in I$ let $S_s=\Pi_2\mathcal A_s\mathcal A_s^*\Pi_2
=2D_0^2+R_s$ on that range. By (R1), $\|R_s\|\le\eta_*$.
For $\kappa<2$, $(2-\kappa)I\le D_0^{-1}S_sD_0^{-1}
\le(2+\kappa)I$ gives a bounded inverse. For any band datum
$d_s=(\lambda w_0,\mathrm i w_1)$ the order of factors is
$$
 y=(2I+D_0^{-2}R_s)^{-1}D_0^{-2}d_s,\qquad
 f_s=\mathcal A_s^*\Pi_2 y,\qquad
 \|f_s\|_2^2=\langle d_s,S_s^{-1}d_s\rangle .
 \tag{R3}
$$
This proves the two weighted bounds with denominators $2\pm\kappa$.
The lift is orthogonal to the kernel of the projected rows.
It is unique at minimum norm, supported on the input profile,
and norm continuous as an operator in $s$ by the inverse identity.
The conjugations $f_\epsilon(\xi)\mapsto\overline{f_{-\epsilon}(-\xi)}$
and $(a,b')\mapsto(\bar a,-\overline{b'})$ intertwine since
$\Phi_{-\epsilon}(-\xi)=-\Phi_\epsilon(\xi)$. The minimum lift of
real physical data therefore gives a real wave.

The projected spatial rows equal $\partial_xw_0$ by commutation
at this trace. If $\mathcal R_s=\mathcal B_s\mathcal A_s^*
-\mathcal M(D_x/\lambda)$, the full discrepancy is
$(1-\Pi_5)\mathcal R_s\Pi_2 y$, including all low and high returns.
With $a=\|D_0^{-2}d_s\|_2$, $r=\|R_sy\|_2$ its squared norm obeys
$$
 \eta_*^2\|y\|_2^2-r^2
 \ \le\ (\eta_*a+\kappa r)^2/4-r^2
 \ \le\ \eta_*^2 a^2/(4-\kappa^2)
 \tag{R4}
$$
as an upper bound, since the projected first two rows already
use $r^2$. Thus $\kappa\le1$ suffices for both card constants.
On the affine plane in the normalized chart the inverse is the
sum and difference of the two Fourier rows with phases
$e^{\mathrm i\epsilon(s-t_*)\rho}$. It has zero leakage and
norm $2^{-1/2}\|D_0^{-1}d_s\|_2$ on each input. This gives the
stated limiting ratios at both edges. A single complex sign
forces the second datum to be $\epsilon |D_x|/\lambda$ times
the first even after projection.

## Sharpness and additional trace claims

**Sharp input edges.** The first failed extension would replace
the smooth profile in (R1) by the indicator of the data band.
Use the manuscript data with $p=(0,A_1,0,0)$, $M=1$, support
radius nine and sign $\sigma$ on the high sine. This plane
maximizes $Q_p$ in the allowed ball. L13's series works for
these data and all the tests below since the linear matrices
in the chart are symmetric and the rational coefficients have
uniform convergent series near $q=0$. With $d=\lambda^{-2}$,
zero is an interior good anchor for large $\lambda$ at fixed
small $\alpha>0$, and $\lambda\mathcal J=O(\alpha^2/\lambda)$.
Both launch phases are $\varkappa(x)\cdot\xi$. At zero the
first diagonal derivative is $1+\sigma\nu$ with
$\nu=8\alpha(l+\alpha/2)/(1+l\alpha+\alpha^2/4)>0$,
$l=A_1/\sqrt{1+A_1^2}$, and the other two are one.
For $Ww=w\circ\varkappa$, $W^*$ includes the inverse Jacobian.
The unit packet of width $\lambda^{-1/2}$ at output frequency
$\lambda b_e(1+\sigma\nu/2)\mathbf e_1$ pulls back under $W^*$
to normalized frequency $b_e(1+\sigma\nu/2)\mathbf e_1/(1+\sigma\nu)$
with $L^2$ error in $D_x/\lambda$ of order $O_\alpha(\lambda^{-1/2})$.
Indeed the bump derivative and variation of the inverse derivative
on the support both have this cost, and differentiating the
density costs $O_\alpha(\lambda^{-1})$.

For $(b_e,\sigma)=(b_0,+1),(b_1,-1)$ this exits the band,
including the horizontal case. Plancherel and the two fixed
gaps give $\|\Pi_1W^*\Pi_1w_\lambda\|_2=o_\alpha(1)$ and
$\|\Pi_1 w_\lambda\|_2\to1$. The sharp adjoint on value-only
data has norm $\sqrt2$ times the first quantity. This disproves
a uniform bound for lifts, with no conclusion on individual
surjectivity. Reversing the sign interchanges inside and outside
and gives the reverse uncompressed discrepancy. A fixed collar
permits a smooth subprofile and a bounded lift. Real and imaginary
parts separate since $\Pi_1,W^*$ preserve reality.

**L22-01 (8) and low returns.** Write $\sigma_0=|\ell|+E$.
In L20's scaled seminorms, $\mathcal C$ and its first unscaled
label derivative cost $O_r(\sigma_0)$, the metric error
$O_r(\sigma_0 E)$ and the connection $O_r(\sigma_0\Lambda)$.
In the Hessian transport equation put one factor of every
$S^2$ term in the known $O_r(K)$ bound. The commutator rate
$C_r(R+M/P_M)$ has bounded integral. Initial $S$ costs
$O_r(\sigma_0\Lambda(t_*))$ and the curvature costs $O_r(\Lambda^2)$.
Gronwall first for $S$, then for the mixed derivative, gives
$$
 [S]_{r,*}\lesssim_r\sigma_0\Lambda(t_*)+M\mathcal J,\qquad
 [\partial_\xi\partial_x\Psi-I]_{r,*}\lesssim_r\sigma_0D+D^2 .
 \tag{R5}
$$
Indeed $[\partial_x(V/V^0)]_{r,*}\lesssim_r\sigma_0 R+M\mathcal J$
and $dM\mathcal J=D^2$. The frequency Jacobian increment at
zero rough chord in L21 costs $O_r(\sigma_0D+D^2+\sigma_0\tau)$,
where $\tau=(2\pi)^{-3/2}\|(M+|\xi|)\widehat h\|_1$.
The linear coefficient in the averaged rough gradient costs
$O_r(\sigma_0)$. This uses one extra spatial derivative of
$\partial_\xi C$. All higher powers of that gradient vanish
in the determinants by the common column direction. L21's
paired estimate and rough average cost $\tau$ give precisely
(8) after including the column errors.

For the fixed large $\lambda$, $M=1$ examples in L22-01,
the Fourier radii stay fixed and $d=\alpha^2$ gives
$D=O_\lambda(\alpha^3)$ by the series and solved equation.
At zero $h=0$, $h_t=\alpha a$, $\tau=0$. Put $P_{\rm low}$
on $|\xi|\le1$. Directly applying (R3) to the velocity row gives
the following leading terms in the low discrepancy, in the
order of the three examples.
$$
 \mathrm i\alpha P_{\rm low}(a^2),\qquad
 -\mathrm i\alpha\ell_0 P_{\rm low}(w^2),\qquad
 \mathrm i\alpha^2 P_{\rm low}(a^2).
 \tag{R6}
$$
For spatial tilt the sign sum leaves
$-2\alpha a\,\ell_{\rm sp}\cdot D_xw/\lambda=2\mathrm i\alpha a^2$
before the half in (R3). For pure time tilt only the left factor
in $(1-\alpha\ell_0w)U(1-\alpha\ell_0w)$ can reach the ball
since $P_{\rm low}U=0$. Horizontally
$g_v^{-1}=I+O(\alpha^2)$ and the sign sum retains
$-2\alpha^2a\partial_xB_0\cdot D_xw/\lambda$ to leading order.
The inverse corrections multiply the error again in the
complement, giving respective remainders $O(\alpha^2)$,
$O(\alpha^2)$ and $O(\alpha^4)$ by (8). The nonzero real
squares have positive Fourier value at zero. Thus $D+\tau$
alone fails for the full product. These examples test dependence
on $E$ at fixed frequencies.

**Cuts.** The stated count follows by charging the stopping
condition on each completed piece, since
$\sum_iD_i\le\sqrt{M|J|\mathcal J(J)}$ by Cauchy–Schwarz, for
one burst or many. For projected restarts put
$a_i=\|D_0^{-1}d_i\|_2$. Minimum norm at the exit on the same
family and (R3) give $a_{i+1}^2\le(2+\kappa_i)a_i^2/(2-\kappa_i)$.
For the orthogonal residual $r_i$, subtract
$(a_i^2-a_{i+1}^2)/2$ from the bound on $\|r_i\|_2^2$.
The remainder costs $C\kappa_i(a_i^2+a_{i+1}^2)$ for
$\kappa_i\le1$. Telescoping, (R4) and Cauchy–Schwarz give the
stated exponential and $\sqrt{m-1}$ loss. This produces no small
accumulated jump estimate.

## Forcing

**L22-02 (2)–(5), manuscript Lemma 2.** Projection of
$\mathcal E_vV=\mathcal E_qV-Z(Vh)$ with upward vertical $Z$
gives the tangent coordinate $V-(Vh)U_q$ and normal component
$-a_q Vh$. Its pullback is $du+c\,dh$. Also $S(V,\cdot)=0$ and
$dc(V)=a_v^2\partial^2 A(V,V)$. For $\widetilde u=u+hc$,
$$
 \begin{aligned}
 \mathcal P&=-a_q^2(Vh)^2+2ha_v^2\partial^2 A(V,V)
             -2h(Vh)dc(U_q)+h^2H_q(dc,dc),\\
 \mathcal W&=H_q^{\alpha\beta}
   (S_{\alpha\beta}+2\partial_\alpha h\,\partial_\beta c
                                   +h\partial_{\alpha\beta}c).
 \end{aligned} \tag{R7}
$$
These are $H_q(d\widetilde u,d\widetilde u)$ and
$\square_{\mathbf g}\widetilde u$. The second uses harmonicity
and $cH_q:\partial^2 F=0$ on the exact graph. There are no
spacetime derivatives of the amplitude. The signed coefficient
is $\vartheta(-\rho^2\mathcal P+\mathrm i\epsilon\rho\mathcal W)/\lambda$.
On any plane for local profiles of $z=x\cdot\omega-t$,
$V=m^{-1}dz/(1+A'\ell(m^{-1}dz))$ and $\widetilde u$ depends
only on $z$. Both rows vanish since $H_q(dz,dz)=0$.
This identity carries no finite transverse norm assertion.

Keep $h,dh,H_q,U_q,a_q,A_{ttt}$ on the output. L20 controls
$V,a_v,\partial^2 A,S,dc,\partial^2 c-dt\otimes dt\, a_v^2 V^0 A_{ttt}$
through nine scaled derivatives by $C$ times $1,1,\Lambda,K,R,MR$,
respectively. Thus L21 gives the following costs before the
radial factors.
$$
 \begin{array}{c|cccc}
 \mathcal P&\Lambda^2/M^2&\Lambda^2/M^2&\Lambda^2R/M^3&\Lambda^2R^2/M^4\\
 \mathcal W&K&\Lambda R/M&\Lambda R/M&
           \|h\|_\infty\|A_{ttt}\|_\infty
 \end{array}
 \tag{R8}
$$
Estimating $dc$ before the contraction would introduce
$\Lambda K/M^2$ in the principal row. L20's $M(\Lambda+E^6)$
bound on $A_{ttt}$ proves the card pointwise. Integrating
uses $dK+\int_I\Lambda\lesssim D$ and
$\int_I R^2\lesssim M\mathcal J$. This proves the stated
$L^1_I L^2_x$ bound, including all spatial outputs.

**Combined improvement, two checks.** For $X\ge M$ the
high differentiated pair after division by $M$ costs
$C|\ell_0|(M^{-1/2}E\Lambda X^{1-\gamma}+M^2 E^2 X^{-2\gamma})$.
In the first term put the smaller derivative below $X$ in
supremum, the larger and kernel in $L^2$. Above $X$ put both
in $L^2$ and the kernel in supremum. The case with the smaller
frequency $\le M$ costs $O(E M^{1/2-\gamma}\Lambda)$.
The manuscript choice $X=(M/\Lambda)^{1/(2(1-\gamma))}$ for
$0<\Lambda\le1$ gives $O(\sqrt\Lambda+\Lambda^2)$.
The L22-02 (6) optimization with the tail norm gives
$O(\Lambda^{2\gamma/(1+\gamma)}B_*^{(1-\gamma)/(1+\gamma)})$
for $0<\Lambda<B_*$, hence $O(\sqrt{\Lambda B_*})$.

The flux $B=m^{-1}q-\varrho_qH_q q$ is quadratic.
For $P=\mathsf S_l-\mathsf S_k$, $L=2^l\ge M$, the first
kernel moment on $B(v)$ and the rough tail give
$\|PB(q)\|_\infty\lesssim\min(E,\Lambda)\Lambda/M$.
The equation $F_{tt}-\Delta F=-\partial_\alpha B^\alpha$
gives a positive initial $B^0_*$ and negative cosine source
after integrating by parts, in both time orders. The spherical
mean times $r$ has norm at most $|r|$, its derivative at most
$C(1+L|r|)$ on that Fourier support. Thus
$$
 M\|h\|_\infty\lesssim (d+M^{-1})K+\mathbf1_{\{L>M\}}(1+Ld)K+\Lambda/L
 \lesssim K+\sqrt{(d+M^{-1})K\Lambda}
 \tag{R9}
$$
where the second bound uses $L$ just above
$\sqrt{\Lambda/((d+M^{-1})K)}$ when this exceeds $M$.
Otherwise take only the tail at $M$. At $K=0$ the graph is flat.
Using $M\|h\|_\infty\lesssim\Lambda/M$ for the ordinary part,
then (R9) for the extra part, gives
$\|h\|_\infty\|A_{ttt}\|_\infty\lesssim K+\lambda\Lambda^2/M^2$
by $M^2(d+M^{-1})\le C_0\lambda$.

Here is my independent check without the flux form. Set
$a=\Lambda(t)\in(0,1]$. In the high pair choose
$X=M^{3/2}a^{-3/5}$. At $\gamma=2/3$ both terms cost
$O(a^{4/5})$, and larger $\gamma$ decreases them. Thus
$\|A_{ttt}(t)\|_\infty\lesssim M a^{4/5}$. At an intermediate
time $\tau$ put $b'=\Lambda(\tau)/M$. The solved equation
$F_{tt}-\Delta F=G^i(q)\partial_iq$ has $G^i(0)=0$. For
$\mu=2^l>M$,
$$
 \|P_l(G^i(q)\partial_iq)\|_\infty
 \lesssim \mu\Lambda(\tau)^2/M+\mu(b')^{7/5}.
 \tag{R10}
$$
Indeed the low derivative costs $C\Lambda(\tau)$ and
$\|G^i(q)\|_\infty\lesssim\Lambda(\tau)$. Integrate by parts
on $q-v$ of size $O(b')$. The kernel derivative costs
$C\mu b'\Lambda(\tau)$. Differentiating $G^i$ costs $Cb'$
times the absolute kernel convolved with $|\partial_xq|$.
Split at $Y=\max(M,\mu^{9/10}(b')^{-3/5})$, rounded up
dyadically. This convolution costs at most
$C(\Lambda(\tau)+Yb'+\mu^{3/2}E Y^{-2/3})$ by the $L^2$
kernel estimate above $Y$. This proves (R10), trivially
also at $b'=0$.

Use the spherical mean from the anchor on $M<\mu\le L$
with $L=d^{-1}a^{-1/5}$, then the direct tail. Geometric
summation of (R10) and $\int_I\Lambda^{7/5}\le d^{3/10}K^{7/10}$
give
$$
 \|h(t)\|_\infty\lesssim
 (d+M^{-1})K/M+d L K/M+
 d^{13/10}L K^{7/10}M^{-7/5}+a/(M L).
 \tag{R11}
$$
For $L<M$ the final term alone suffices. Multiply by $M a^{4/5}$.
The two middle terms become $a^{3/5}K$ and
$M^{-2/5}(d a^2)^{3/10}K^{7/10}$. The last is $d a^2$.
This gives the same combined estimate. For $a>1$ use
$M\|h\|_\infty\lesssim a/M$ and L20 directly. At $a=0$
the tail vanishes.

## The separate bound in L22-02 (10)–(17)

**Clarification after (9).** The final text correctly isolates the
numerical failure of the
implication $\sqrt{B_*(d+M^{-1})K}\Lambda\lesssim K+\Lambda^2/M$.
For example take $d=1$, $\gamma=2/3$, fixed positive $B_*$,
and a tent of height $M^{-1}$ and width $M^{-1}$ over a floor
$M^{-4}$, with the anchor on the floor. Then $K\simeq M^{-3}$
and the ratio grows like $\sqrt M$. This is a numerical test.
Literally replacing $d+M^{-1}$ on the left by $M^{-1}$ would
make the inequality true by Young. The stronger bound requires
an improvement of the height estimate itself.

**Low frequencies.** For $K>c_*/M$ the direct bound (5)
suffices since $\Lambda/M\lesssim_{c_*}K+\Lambda^2/M$.
For $0<K\le c_*/M$ use $Y=(q_{\rm t}+B^0,q_{\rm sp})$.
Its flat first-order source is $-(\partial_iB^i,\partial_x B^0)$.
At each annulus the homogeneous matrix has $L^\infty$ cost
$C(1+\mu|r|)$ by the smooth longitudinal projection and the
spherical formula. At the ball use the smooth matrix exponential.
For $X=\|q\|_{L^2_t L^\infty_x}$ on either segment from the anchor,
the terms below dyadic $L\le M$ cost
$C(K+LK^2+L^2X^2+EX)$, with a single output cutoff on $B^0$.
The tail costs $C\sqrt K/L$. For $L$ rounded down from
$\min(M,\theta/\sqrt K)$ one has
$L^2(K+\sqrt K/L)\le\theta^2+\theta$.
Taking $E,\theta$ sufficiently small and $c_*\le\theta^2$
strictly improves the doubled bound by continuity from zero.
This yields $X\lesssim K+\sqrt K/M$ on the whole interval.
Integration of $\partial_t v$ from the anchor gives
$\sup_I\|v\|_\infty\lesssim\sqrt K$ and hence
$\int_I\|v\|_\infty^2\Lambda\lesssim K(K+\sqrt K/M)\lesssim K/M$.

**Kernel and signs.** With $r=m^{-1}\ell$, $Z=y+rF(y)$,
$J_Z=I+r\otimes q$, $j=1+r\cdot q$, one has
$\mathbf g=J_Z^TmJ_Z+a_0^2q\otimes q$.
The inverse $\check H$ of $J_Z^TmJ_Z$ gives
$\mathfrak c(q)=j\check H q-\varrho_qH_q q=O(|q|^3)$ with
derivative $O(|q|^2)$ by the rank-one formula. Thus
$\mathfrak r=\mathfrak c(q)-\mathfrak c(v)$ costs $CK/M^2$
in $L^1_I L^\infty_x$, while $\partial_\alpha\mathfrak c^\alpha(v)$
costs $CK/M$. For the first use
$\|v\|_\infty^2\Lambda/M+E\Lambda^2/M^2$. For the second use
$\|v\|_\infty^2\Lambda$. All traces remain on the original slices.

For $y'=(s,z)$ write $l=|Z'_{\rm sp}-Z_{\rm sp}|$,
$\sigma=\operatorname{sgn}(t-t_*)$, $\Psi=\sigma(Z^0-Z'^0)-l$,
$G_\sigma=\delta_0(\Psi)/(4\pi l)$. The cofactor
$jJ_Z^{-1}=jI-r\otimes q$ has divergence-free columns since
$dq=0$. In the interior $Z$ is injective by the small
Lipschitz perturbation of the identity. Pulling back the flat
kernel gives divergence $-\delta_y$ for $j\check H d'G_\sigma$.
Indeed the Fourier multiplier
$\mathbf1_{\{\sigma\tau>0\}}\sin(|\tau|\rho)/\rho$ has first
derivative jump $+1$ for either sign, and the Jacobian cancels
at the vertex. The cone stays in $|x-z|\lesssim|t-s|$,
$l\simeq|t-s|$ off the vertex. The anchor conormal is
$-\sigma\,ds$, giving (14) by the displayed divergence there.
No extra vertex term occurs for a first derivative since the
kernel mass on slices is $O(|t-s|)$ and a cutoff derivative
on a strip of width $\varepsilon$ costs $O(\varepsilon)$
after integration.

In polar variables $Z'_{\rm sp}=Z_{\rm sp}+l\omega$, use
$j_s=1+r_{\rm sp}\cdot q_{\rm sp}$, $w_s=q_{\rm sp}/j_s$,
$a_s=1+\sigma r^0 w_s\cdot\omega$.
The spatial inverse exists by contraction, $-\partial_l\Psi=a_s$
and $a_s=1+O(E)$ gives the unique positive root for
$\sigma(t-s)>0$. Thus $\int G_\sigma dz\lesssim |t-s|$.
The boundary derivative is
$$
 j\check H^{0\beta}\partial_{\beta'}
 =-j_s(\partial_{Z'^0}+r^0 w_s\cdot\partial_{Z'_{\rm sp}}).
 \tag{R12}
$$
After multiplying by $\sigma F l^2/j_s$ the two radial terms
are $F l a_s\delta_0'(\Psi)$ and
$F\sigma r^0 w_s\cdot\omega\,\delta_0(\Psi)$ up to $1/(4\pi)$.
Use $a_s\delta_0'=-\partial_l\delta_0$ and
$\partial_l F=w_s\cdot\omega$. This leaves $F+l w_s\cdot\omega/a_s$
at the root, verifying the sign and density in (15). Its
remaining flux term is $-\sigma l\mathfrak a^0/(a_sj_s)$.
For the local affine check $F=\alpha t$ the root is
$l=(1+r^0\alpha)|t-t_*|$ and $\mathfrak a^0=-\alpha/(1+r^0\alpha)$,
so the boundary expression gives $\alpha t$ in either orientation.
The root and associated $z$ are uniformly Lipschitz in $x$.
The anchor slope modulus $CK(|z-z'|+M^{-1})$ follows from
the low derivative and tail there. Hence the difference of
cutoffs of this boundary term costs $CK/M$ by cancellation.

For (16) transfer $\delta_0'$ to the output derivative with
$W=\partial_x\Psi/|\partial_x\Psi|^2$. Here
$|\partial_x\Psi|=1+O(E)$, and
$|\partial_x W|\lesssim l^{-1}+|\partial_xq(t,x)|$.
Differentiating the source endpoint coefficient in $x$ costs
only $O(l^{-1})$ from the unit separation vector. Integrating
by parts against $\kappa_L$ then integrating in $z$ costs
$$
 C\|\mathfrak r(s)\|_\infty
 \left(\|\kappa_L\|_1+|t-s|
  (\|\partial_x\kappa_L\|_1+\|\kappa_L\|_{3/2}\|\partial_x q(t)\|_3)\right).
 \tag{R13}
$$
This is $O((1+L|t-s|)\|\mathfrak r(s)\|_\infty)$, integrable
up to the vertex. The cone support and Schwartz cutoff justify
spatial exhaustion. This proves (17). Optimizing at
$L\simeq\sqrt{\Lambda M/K}$ if $\Lambda>KM$, using only the
tail otherwise, gives $M\|h\|_\infty\lesssim K+\sqrt{K\Lambda/M}$.
Apply (6) to conclude $\|\mathscr W_t\|\lesssim_\vartheta
K+\Lambda R/M$. This argument for the separate row passes
independently of the combined bound in the manuscript.

## Exact tests, comparison and remaining estimate

**Time tilt, L22-02 (18)–(19) and manuscript.** For the two
carriers $4M,H$ with $H\ge16M$ and
$\alpha=\sigma_0 M^{3/2}H^{-1-\gamma}$, the slope size is
$O(\sigma_0)$, $\Lambda(0)\simeq K\simeq M\alpha$ after
shortening about zero, and $S=0$ there since $A=v=0$ on
the launch slice. The zero harmonic of $4\ell_0|\partial_x F_t|^2$
gives $2\ell_0\alpha^2H^2\psi(Mx)^2$ after cutoff with
$O(M^2\alpha)$ error including all other terms from L14, L20.
Thus the leading wave coefficient is
$2\ell_0 a_0^2 H_q^{00}\alpha^3H^2\psi(Mx)^3\cos(4Mx_1)/M$.
For $\lambda=L_0M$ with fixed large $L_0$, a nonnegative
normalized bump on the positive plateau has real exponential
part bounded below on $|x|\le c/\lambda$ for small $c$ and
small $L_0\alpha$. The column there has size at least
$c'\lambda^{3/2}$. The remainder including the principal term
costs $O_\vartheta(L_0M\alpha^2)$ in $L^2$. This proves the
operator lower bound. At fixed $M$ the ratio grows like
$|\ell_0|\sigma_0 H^{1-\gamma}/\sqrt M$. Taking $H$ just above
$C_*(\sqrt M/(|\ell_0|\sigma_0))^{1/(1-\gamma)}$ gives
$|\ell_0|\alpha^2H^2/M\simeq_{C_*} B_*$, confirming the
isolated additive sharpness after subtracting a fixed quadratic
cost. At $M=1$ the normalized coefficient converges uniformly
to the signed manuscript limit, since $\alpha H^2\to\infty$.
The full bound retains $K$.

**Anchor and integrated tests.** For the low height example
$h=dh=0$ and the section trace of $S_{ij}=-ac\delta_{ij}$ at
zero is $-ac(g_v^{ij}-N_v^iN_v^j)\delta_{ij}$. The positive
section factor is uniformly comparable to one. Evaluating
$\ell+v$ on $T_v\pm N_v$ gives size at least $c'(|p|+a)$ for
some direction, since $\partial_x F$ was aligned with the
spatial tilt. The angular and spatial derivatives on this
example preserve a patch of fixed sign and comparable magnitude.
The same small-ball input gives the claimed $a(|p|+a)$ lower
bound against quadratic costs $O_{L_0}(a^2/M)$.

For the velocity carrier $4M$, $a=\sigma_0 M^{-\delta}$,
one has $\mathcal P=-a_q^2 F_t^2$ at launch and
$\Lambda(0)\simeq Ma$. Continuity on a small fixed ball of
radius $c/M$ and compact directions gives a time interval
independent of $\lambda$ with $\mathcal P\le-c'a^2$ and
$|\partial_\xi\Phi_+|\lesssim M^{-1}$ there by homogeneity.
A single unit input of radius $c_3 M$ about $\lambda\zeta_0$
inside the plateau has phase variation $O(c_3)$ after
factoring its central phase. This gives principal size at
least $c'\lambda a^2 M^{3/2}$ on that ball for all these
times. For $\lambda a\gg M$ the wave cost $O(Ma)$ is negligible
in $L^2_x$. Hence the integrated lower bound
$c'd\lambda a^2\simeq(\lambda/M)\mathcal J$ uses one input
throughout. All these data are realized by L13's series at
their indicated Fourier radii, with $Q\ge Q_p/2$. The intervals
may shrink with the graph. No uniform lifespan is inferred.

**Comparison.** For a given locally $C^2$ scalar $w$ with the
prescribed band traces, inward face derivatives and
$\square_{\mathbf g}w\in L^1_I L^2_x$, the closed one-form
$G=d(w-\psi_{f_s})$ has finite starting norm by (R4).
The real stress is $S_G=G\otimes G-\mathbf g H_q(G,G)/2$,
$\mathfrak j^\alpha=-S_G{}^\alpha{}_\beta e_0^\beta$.
The density is $2\varrho_q\mathfrak j^0dx=2S_G(T,e_0)d\mu_g$,
with $T=-n H_qdt$ and $n\,dt\,d\mu_g=\varrho_q dt\,dx$.
Top minus bottom gives the change in traversal order times
$\operatorname{sgn}(t-s)$. Sum real and imaginary stresses.
L16 applies in both directions, with
$\mathbf D^\alpha G_\alpha=\square_{\mathbf g}w-
\square_{\mathbf g}\psi_{f_s}$ and full exponential
$e^{C\int_I\sum_l\mu_l\|P_lq\|_\infty^2dt}$. This proves
the manuscript energy inequality, also with the stronger
weight $\|D_0^{-1}d_s\|_2$ of L22-02 for the input if
$\kappa\le1$. No projection is commuted through evolution.

**First unresolved formula.** With $S_0=|t-s|+|x-y|>0$
and $\nu\ge\lambda^{-1}$, even allowing small
$(\lambda/M)\mathcal J$, the next module still needs
$$
 \left|\{\omega\in\mathbb S^2:
 |\widetilde u(t,x,\omega)-\widetilde u(s,y,\omega)|\le\nu\}\right|
 \ \stackrel{?}{\lesssim}\ \min(1,\nu/S_0).
 \tag{R14}
$$
The fixed-time comparison does not estimate this distinct-time
angular area. A discriminating test is near $|x-y|\simeq|t-s|$
at $\nu=\lambda^{-1}$, retaining the same anchor and both
endpoint corrections. Observation, one-form transfer and mass
closure remain separate.

## Versions reviewed

SHA-256 of file bytes, reproducible with PowerShell Get-FileHash.
The final manuscript differs from the first checked version
05D90F4AB1B6294441CD21A59388253D8054F953B0D5D03825A5838DA46855F2
only by the uniform-lift wording at line 294. The final wave note
clarifies the $L=M$ case in (8), the numerical failure after (9)
and the affine sign check after (15). These changes pass.

| File | Locator | SHA-256 |
|---|---|---|
| [Card](L22.md) | (L22.1)–(L22.3) | 9806B1AA085363E30FD4506EE155C631AE99AD8FE8783680F97C996D1E735EE6 |
| [Conventions](../notes/notation.md) | Chart, signs, blocks | F19C3033D2F362B9DD81B9489F5E5B77D0E8E64FA827549015217BC0791E2A04 |
| [Traces](L22-01-traces.md) | (1)–(8), examples, cuts | 263AC96B77A35748D03282F90F37016B8510AFDE824F1C331CD450427B163C03 |
| [Wave](L22-02-wave.md) | (1)–(19), tests and current | A95304402C15D9567CE8DAD952AC2983402AA8F3B16AC49B4524EC99B771AF05 |
| [Manuscript](../tex/error.tex) | Final reading, Sections 1–4 | 8433DCA10741787CECD66EF1E2F485F2B4304E9AC38F384642802F1BB7B0D92B |
| [L13](../tex/frame.tex) | eq:frame-vertical, eq:frame-solved, eq:frame-slope, sec:frame-series | B24472725A0881AA1C5BD0E25167A0400D5E9CDD2A6EB4E1A7C5E852E38261B2 |
| [L14](../tex/source.tex) | eq:src-quadratic, eq:src-middle | 002E316EA05A7F7DB0DFA642A1DF03C2B358E11E175460D94BE09DD8918902F7 |
| [L16](../tex/current.tex) | Lemma 1, eq:cur-div through eq:cur-global | 726E074326D3DE0A0C6DD45397F9BEEBA62A84E4DAAFA07C2B45CA763841F7AC |
| [L20](../tex/rays.tex) | Lemmas 1–2, eq:ray-time through eq:ray-min, eq:ray-integrals, eq:ray-transport, eq:ray-label, eq:ray-c | 652A7846F05580817AA269D89D25210296B60042FC06CAA0D409F1F53003BD8B |
| [L21](../tex/fixedtime.tex) | eq:ft-contraction, eq:ft-jets, eq:ft-bounds, eq:ft-return, eq:ft-average, eq:ft-sharp | D1B68587F49DD3AEC027E6EE8476AD9C6C8780ADC6ED49E91015EC21BB69E88A |
