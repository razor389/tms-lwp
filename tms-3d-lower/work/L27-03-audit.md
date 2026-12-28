# L27-03 · Independent review of smooth construction and restart

25 December 2026 · [Card](L27.md) · [Manuscript](../tex/construction.tex)
· [Flow](L27-01-flow.md) · [Limit](L27-02-limit.md)

I derived the symmetric system, comparison at a common output,
an alternative real-order argument and restart from the card,
chart and reviewed inputs before reading the three drafts. I find
no blocking gap in §§1–6. I take $K$ in §6 to be a closed
**subinterval**, as in the counting lemma. The first unresolved
estimate in this module is (A8) below.

| Assertion | Verdict under the stated inputs |
|---|---|
| §1, solved equation, domain, traces and symmetrizer | Supported, including the physical tilt obstruction. |
| §2, Lemma 1 and (L27.1) | Supported in the real Fourier ball in $L^2$, with one $r,c_*$ and the entire transition annulus. |
| §3, (L27.2) and Lemma 2 | Supported for residual orders $a\ge1$ and solution orders $a>0$, both real. The rates have different powers. |
| §4, Lemma 3 | Supported, including all fixed mixed derivatives and the stated $C^2$ competitor class on full spatial slabs. |
| §5, optimal powers and two proposed improvements | Supported. The tail-only estimate and replacement by $B^2$ in the coordinate energy fail. |
| §6, Lemma 4, height and physical return | Supported on both halves under the two stated trace alternatives. The height bound requires its low input. |
| §7, comparison uniform in higher norms | Unresolved by this argument. The coordinate energy gives (A4) below with a pair-dependent exponent. |

## Domain and exact rows

Use $X=(\tau,z)$, $m=\operatorname{diag}(-1,1,1,1)$,
$\phi=c_0+p\cdot X+f$, $|p|\le A_1$,
$Q_p=1-p_0^2+|p'|^2\ge q_1>0$, $p'=p_{\rm sp}$.
Let $y=C_pX=(n_p\tau,D_p(z+\beta_p\tau))=(t,x)$ with
$D_p^2=I+p'p'^T$, $D_p>0$, $n_p=\sqrt{Q_p}/\det D_p$,
$\beta_p=p_0D_p^{-2}p'$. Then $\det C_p=\sqrt{Q_p}$,
$C_p^Tm C_p=m+p\otimes p$ and $0<c\le n_p\le1$.
Write $F=f\circ C_p^{-1}$, $q=dF$, $P_v=p+C_p^Tv$,
$\ell=C_p^{-T}p$. For the original time slices
$$
 \begin{aligned}
 \mathbf g_v
 &=C_p^{-T}(m+P_v\otimes P_v)C_p^{-1}
   =m+\ell\otimes v+v\otimes\ell+v\otimes v,\qquad H_v=\mathbf g_v^{-1},\\
 T&=-nH_q\,dt,\quad n=(-H_q^{00})^{-1/2},\quad
 \partial_t=nT+\beta_{\rm sh},\qquad \beta_{\rm sh}^i=n^2 H_q^{0i},\\
 dV_{\mathbf g}&=\sqrt{Q(P_q)/Q_p}\,dt\,dx=n\,dt\,d\mu_g .
 \end{aligned}
$$
Here and below use $dx,dt$ and positive component norms for
estimates. All constants can depend on $A_1,q_1$, fixed profiles
and indicated orders. Smooth real data satisfy
$q_*=(F_1,\partial_xF_0)\in H^\infty$, $\|q_*\|_\infty\le r/2$.
There is no condition on the additive constant of $F_0$.

The derivative of the physical flux is
$Q^{-1/2}(m+P\otimes P)^{-1}$. Contract against
$\partial_X P=C_p^T(\partial_y q)C_p$. Solving the resulting
trace with $\partial_t q_i=\partial_i q_{\rm t}$ gives exactly
the rows of the card. In particular, writing
$\mathsf B^i=\mathsf S\mathsf A^i$,
$$
 \mathsf S=\operatorname{diag}(-H_v^{00},(H_v^{lj})),\qquad
 \mathsf B^i=
 \begin{pmatrix}2H_v^{0i}&H_v^{ij}\\ H_v^{li}&0\end{pmatrix}.
 \tag{A1}
$$
Replacing the lower block by $g^{-1}$ adds
$n^{-2}\beta_{\rm sh}\otimes\beta_{\rm sh}$ there, breaking
symmetry for some $i$ whenever the shift is nonzero. Before
normalization the eigenvalue along $p'\ne0$ is
$1-|p'|^2/Q_p$. The examples in §1 and Flow (1) give $-3$
and $-1/3$ respectively when admitted. At $v=0$ the normalized
matrix is $I_4$. Since $\|\ell\|\lesssim |p|$, the metric,
inverse, density, lapse and shift differ from their normalized
plane values by $O((|p|+|v|)|v|)$. Choose $r<1$ sufficiently
small for $Q(P_v)\ge Q_p/2$ and $I_4/2\le\mathsf S\le2I_4$
on the closed ball with room for smooth extension. Inversion
gives $|d_v a|\lesssim |p|+|v|$ for $a=\mathsf A^i,\mathsf S,
\mathsf B^i$. Affine heights with $q=0$ give a stationary
solution, even when $\beta_p\ne0$. At $p=0$ a local profile
$F=h(t-x^1)$ has $Q=1$, $H_q(\,dt-dx^1,dt-dx^1)=0$ and solves
both rows. This sign check makes no global Sobolev claim.

## Cutoff and energy

Use the real even $\chi$ of the card, $J=J_R=\chi(D_x/R)$,
$R\ge1$, $M_3=\|q_*\|_{H^3}$. On the real $L^2$ subspace
supported at $|\xi|\le2R$, the vector field in (L27.1) has
size at most $CR\|v\|_2$ and Lipschitz constant
$CR(1+R^{3/2}D)$ on $\|v\|_2\le D$, $\|v\|_\infty<r$.
Use the bounded matrix and Bernstein on a difference.
The subspace is complete and invariant. Integrating on a
small time interval in both directions gives a contraction
on a path ball with a strict coefficient margin. The same
bounds restart at any bounded norm with that margin. The
alternative extended vector field of Flow (3) has linear
growth for all amplitudes. Both constructions agree until exit.

For $U=\|\partial_xv\|_\infty$, $V=\|v\|_\infty$ and
$d=|p|+V$, the actual cutoff rows give
$\|\partial_t v\|_\infty\lesssim U$ by two $L^1$ kernel bounds.
Thus $\|\partial_{t,x}a(v)\|_\infty\lesssim dU$. For
$b\ge1$ integer, integrate one derivative by parts to get
$Y_j^2\le C_bY_{j-1}Y_{j+1}$ for
$Y_j=\|\partial_x^j Z\|_{2b/j}$, $0<j<b$, $Y_0=\|Z\|_\infty$.
The reciprocals $(j-1)/(2b),(j+1)/(2b),1-j/b$ add to one.
Subtract $j(b-j)\log C_b/2$ from the logarithms and use
convexity. Smooth truncation and convergence in $H^{b+2}$
justify integration for $H^\infty$ arrays. Applying this to
each factor in a derivative of $a(v)$ costs
$V^{l-1}\|\partial_x^b v\|_2$ for $l\ge2$ factors, and
$Cd\|\partial_x^b v\|_2$ for one. Thus on $w=\partial^\alpha_x v$,
$|\alpha|=b$, the commutator
$G=[\partial_x^\alpha,\mathsf A^i(v)]\partial_i Jv$ costs
$C_b dU\|\partial_x^b v\|_2$ by applying the same estimate to
$\partial_x\mathsf A^i$ and $\partial_xJv$ at order $b-1$
with fractions $(j-1)/(b-1),(b-j)/(b-1)$. At $b=1$ use
$L^\infty,L^2$ and at $b=0$ take $G=0$.

Moving $J$ once and integrating the symmetric part yields
$$
 \begin{aligned}
 \frac{d}{dt}\langle w,\mathsf S w\rangle
 &=\langle w,\partial_t\mathsf S\,w\rangle
   -\langle Jw,\partial_i\mathsf B^i\,Jw\rangle\\
 &\quad+2\langle[J,\mathsf S]w,\mathsf A^i\partial_iJw\rangle
        +2\langle J(\mathsf S w),G\rangle .
 \end{aligned}                                                     \tag{A2}
$$
The spatial boundary error costs $O(L^{-1}\|Jw\|_2^2)$ at
radius $L$. The first kernel moment gives $CR^{-1}dU\|w\|_2$
for $[J,\mathsf S]w$. The other factor costs $CR\|w\|_2$,
also by summing $\mu_j\|P_jw\|_2$ at $\mu_j\le4R$ with
Cauchy–Schwarz and Plancherel as in Flow (8). This includes
the ball and the transition. The coefficient output can
return to low frequency from either sign. Summing just the
terms at order $b$ gives the homogeneous inequality. Summing
also over $b\le k$ proves (L27.1).

The sharp and smooth tail bounds at zero use
$(\int_R^\infty\rho^{-4}\,d\rho)^{1/2}M_3$.
Require $CR^{-3/2}M_3\le r/8$, so $V(0)\le5r/8$.
On the bootstrap $V\le7r/8$, $\|v\|_{H^3}\le K M_3$,
Fourier Cauchy–Schwarz with $|\xi|\langle\xi\rangle^{-3}$
gives $\int U\lesssim K c_*$ on $|t|\le c_* /(1+M_3)$.
Then $\|v\|_{H^3}\le CM_3e^{CKc_*}$ and
$V\le5r/8+CKc_*$. Choose $K$ first, then $c_*$ for
$KM_3/2,3r/4$. Zero data are stationary. This closes both
directions including the faces. In particular for every fixed
integer $k\ge0$ on this same interval $J_*$,
$$
 \sup_{J_*}\|v_R\|_{\dot H^k}\lesssim_k\|J_R q_*\|_{\dot H^k}.
 \tag{A3}
$$
Retaining the filtered trace here simplifies the real powers.

## Residual, low output and real orders

The actual spatial rows preserve curl and give
$\partial_t v_i-\partial_i v_{\rm t}=\partial_i(J^2-I)v_{\rm t}$.
For $f_R=\partial_t v-\mathsf A^i(v)\partial_i v$ the scalar
trace defect in Flow (11) is $H_v^{00}(f_R)_{\rm t}+
H_v^{0i}(f_R)_i$. Both follow by substitution without any
graph estimate. The product in
$(J-I)(\mathsf A^i(v)\partial_iJv)$ takes $k-1$ derivatives,
leaving total order $k$ on the fields. The preceding interpolation
with exponents $2k/j$ costs $C_k\|v\|_{\dot H^k}$.
The other term $\mathsf A^i(v)\partial_i(J-I)v$ uses Plancherel.
By (A3) their sum costs $C_k R^{1-k}\|J_Rq_*\|_{\dot H^k}$ in
$C(J_*,L^2)$. For real $a\ge1$ take $k=\lceil a\rceil$ and
use $(2R)^{k-a}\|q_*\|_{\dot H^a}$ for the filtered trace.

For two flows $v,z$ in the ball at the same cutoff, (A2)
at order zero on $w=v-z$ adds a source bounded by
$CU(z)\|w\|_2$ from the coefficient difference. Hence
$$
 \|w(t)\|_2\le C
 \exp\!\left(C\int_{[s,t]}(U(v)+U(z))\,dt'\right)\|w(s)\|_2 .         \tag{A4}
$$
Use the unoriented segment. This includes the identity cutoff
for exact solutions. With unequal cutoffs, treating the two
residuals as forcing adds their $L^1_tL^2_x$ difference inside
the right side after factoring out the exponential. This gives
only the $T_*D^{1-k}$ contribution in Limit (5), $D=\min(R,R')$.

Instead set $\Pi=J_{D/4}$, $v=v_R$, $z=v_{R'}$,
$Y=J_Rv-J_{R'}z$, $w=\Pi Y=\Pi(v-z)$. The preservation of
the low symbol gives $w(0)=0$ and
$$
 \partial_t w-\mathsf A^i(v)\partial_i w
 =[\Pi,\mathsf A^i(v)]\partial_iY
  +\Pi((\mathsf A^i(v)-\mathsf A^i(z))\partial_iJ_{R'}z).             \tag{A5}
$$
Integration by parts in the kernel variable uses the $L^1$
norms of $K_{D/4}$ and $|x|\partial_i K_{D/4}$, uniformly
bounded even if $D/4<1$. Thus the right side costs at most
$C(U(v)+U(z))(\|w\|_2+L_k)$ where
$$
 L_k=C_k D^{-k}\big(\|J_Rq_*\|_{\dot H^k}
                           +\|J_{R'}q_*\|_{\dot H^k}\big).
$$
Indeed $\|Y-w\|_2+\|v-z-w\|_2\le L_k$ by support and (A3).
The unfiltered principal part uses $\mathsf S(v)$, retaining
the cutoff time derivative of that matrix. Apply (A2) with
identity outer operator to the square root regularized by
$+\epsilon^2$ inside, integrate from zero and pass to the limit.
The integral of both $U$ is bounded, so
$\|v-z\|_{C(J_*,L^2)}\lesssim_k L_k$.

For an independent proof at $a>0$ real, take $k=\lceil a\rceil$
and first assume $D\le R,R'\le2D$. Then
$L_k\lesssim_k D^{-k}(4D)^{k-a}\|q_*\|_{\dot H^a}$.
For arbitrary cutoffs insert the intermediate doubles of $D$
below the larger one. All are admissible on $J_*$. The total
cost is bounded by
$$
 C_k D^{-a}\|q_*\|_{\dot H^a}\sum_{j\ge0}2^{-aj}.                   \tag{A6}
$$
This also resolves the order convention in Flow (10)–(14),
where the direct derivative argument uses integers. The
manuscript's sharp projection at $D$ and Limit's smooth
projection inside $D/2$ are valid alternatives. Their auxiliary
traces have $H^3$ norm at most $M_3$ and supremum at most
$5r/8$ after fixing the tail constant. These two bounds suffice
for the same bootstrap. Estimate (A4) handles the replacement.
For the residual difference use $\|\partial_x(v-z)\|_2\lesssim
R\|v-z\|_2$ and $U(z)\lesssim R\|z\|_\infty$ at the single
cutoff. No fractional composition theorem is required.

## Strong limit and uniqueness

Fourier interpolation of the $L^2$ difference with the bounded
$H^k$ difference gives $C_k D^{j-k}\|q_*\|_{H^k}$ in
$C(J_*,H^j)$ for $0\le j<k$, $k$ integer. Thus a single
limit exists in every fixed order. Each cutoff loses at most
$C/R$ from $H^{j+1}$ to $H^j$ upon subtraction of the identity.
In the differentiated product put the last differentiated field
in $L^2$ and the coefficients in $L^\infty$ by convergence
two orders higher. Integrate in time and repeat on each
differentiated equation. The time-independent cutoff introduces
no new terms. This proves convergence of all fixed mixed
derivatives through both faces, using the fixed smooth datum.
Passing $R'\to\infty$ in (A6) also proves the claimed rate
against $q$.

The mixed rows give $F=F_0+\int_0^t q_{\rm t}(s)\,ds$, $dF=q$.
The trace of the top row is precisely the physical equation.
For Limit §5 the auxiliary height
$J_R F_0+\int_0^tJ_R^2(v_R)_{\rm t}(s)\,ds$ has initial
velocity $J_R^3F_1$ and spatial gradient $(v_R)_{\rm sp}$.
It converges after subtracting $F$ in every $C(J_*,H^j)$.
Indeed $F_0$ grows at most linearly, and away from zero frequency
one recovers its Fourier transform from the gradient, giving
$\|(I-J_R)F_0\|_{H^j}\lesssim R^{-1}\|\partial_xF_0\|_{H^j}$.
The additive constant survives.

A timelike $C^2$ competitor at the same plane with slopes
continuous in global $H^3$ on compact time intervals starts
inside the ball. There the solved rows give a continuous $L^2$
time derivative and bounded coefficient derivatives. Thus (A4)
applies. Equality up to a first exit contradicts that exit by
the $3r/4$ bound. Recover the height by integration. This works
from either face and gives uniqueness on the connected overlap.
The argument supplies no local comparison for a competitor
having only local spatial regularity.

## Sharpness and the additional tests

1. With transition patches where $1/4<\chi<3/4$ take
   $F_1=A w(Rx)$, $F_0=0$ as in §5. Evenness supplies the
   opposite patch. The three relevant symbols are $1-\chi$,
   $\mathrm iR\xi(\chi^2-1)\chi$ in rescaled variables, and
   $\chi-1$. The respective norms at zero are comparable to
   $A,AR^{-1/2},AR^{-3/2}$. Since
   $\|q_*\|_{\dot H^a}\simeq_a AR^{a-3/2}$ these attain all
   three powers, also for $A=\eta R^{-3/2}$ with fixed small
   $\eta$. Both cutoff thresholds hold. This verifies Flow's
   transition test and Limit (9).

2. For $F_0=\eta w$, $F_1=0$ the horizontal-plane cubic near
   $3\xi_0$ has symbol $-(\xi\cdot\zeta)(\xi'\cdot\zeta)$ on
   the three positive inputs. The linear term there vanishes
   and the next term costs $O_{R,w}(\eta^5)$ in $L^2$. The
   generalization in Limit §4 is valid. For
   $\omega\perp\ell_{\rm sp}$ and $v=(0,b\omega)$ the block
   complementary to $\omega$ stays flat. Its Schur complement
   is $1+(1+\ell_0^2-|\ell_{\rm sp}|^2)b^2$, giving
   $-H^{\omega\omega}/H^{00}=(1+(1-|\ell_{\rm sp}|^2)b^2)^{-1}$.
   Here $1-|\ell_{\rm sp}|^2=(1+|p'|^2)^{-1}>0$. The quadratic
   term misses $3\xi_0$ and the cubic sign persists on narrow
   patches by continuity, now with $O_{R,w}(\eta^4)$ remainder.
   Fix $R$ large, choose the patches with support below
   $\theta R$, $\theta^2+R^{-2}<1$, and then take $\eta$
   sufficiently small for admissibility and nonvanishing.
   The two time derivatives differ at zero. Thus zero input
   tail above $R$ cannot force identical solutions. Sending
   $a\to\infty$ with these fixed data excludes an order-independent
   constant even with the inhomogeneous trace.

3. For the temporal tilt of §5, put $b_*=\ell_0$ and $q=(w,a)$.
   Inversion gives $H^{00}=-1-2b_*w+O(|q|^2)$,
   $H^{0i}=b_*a_i+O(|q|^2)$ and $H^{ij}=\delta_{ij}+O(|q|^2)$.
   Thus the quadratic correction to $\partial_t w$ is
   $2b_*(a\cdot\partial_x w-w\operatorname{div}a)$. In (A2)
   with $J=I$ the cubic contributions at order zero cancel.
   At order one the transport term cancels the derivative of
   the time block after integration by parts, leaving
   $4b_*\int(\partial_i w\,\partial_i a_l\,\partial_l w-
   |\partial_x w|^2\operatorname{div}a)\,dx$. On the support
   of the velocity derivatives $\partial_i a_l=\eta\delta_{il}$.
   This gives $-8b_*\eta^3\|\partial_x h_1\|_2^2+O(\eta^4)$,
   against $B(0)^2E_1(0)=O(\eta^4)$. The smooth existence
   just proved realizes these compact data as exact solutions.

4. In Flow's outer commutator test let $W=(1,1,0,0)^T$ and
   $\Phi=R\theta x^1$. The high term in $\partial_1^3v_R(0)$ is
   $\theta^3\chi_0\psi\sin\Phi\,W$ up to $o_{L^2}(1)$.
   Taylor expansion of $\chi(\pm\theta e_1+D_x/R)$ has
   $O(R^{-2}\|h\|_{H^2})$ remainder on fixed smooth $h$.
   The leading commutator on the sine gives
   $-R^{-1}\chi_1(\partial_1\mathsf S)W\cos\Phi$ times its
   amplitude. The differentiated input gives
   $R\theta^4\chi_0^2\psi\cos\Phi\,W$ in direction one.
   The spare $R$ cancels against the moment bound for any
   $o_{L^2}(1)$ error. The coefficients converge in
   $W^{1,\infty}$ and the low input is fixed smooth. The
   factor two in (A2) cancels the cosine-square mean, giving
   exactly $-\theta^7\chi_0^3\chi_1$ times the stated integral.
   Its integrand is $\psi^2\,2f\partial_1 f/(1-f^2)$, proving
   nonvanishing.

5. I checked the three period means in Flow's tilt tests.
   The spatial tilt uses the first two harmonics of
   $ff'/\delta^2$, with coefficients $-1/2,1/2$. Thus the
   cubic mean is $b(4^j-1)\delta^3$. The temporal tilt uses
   $(g_1 f'-f g_1')/\delta^2=(3\sin x-\sin3x)/2$, giving
   $a(3-(-1)^j-2^{j+1})\delta^3$ after the two time-block
   terms. At the zero plane the nonlinear row gives $-3/2$
   and the time and space blocks together give $2+(-1)^j$
   in units of $\delta^4$. All sums through $k\ge2$ are
   nonzero for the indicated tilts. The compactification of
   the height primitive and velocity in three dimensions
   loses a factor $L^{-1}$ whenever a derivative hits the
   cutoff. Nonconstant harmonics also gain that factor by
   integration by parts. The quadratic integral is exactly
   zero. Fix $L$ large before taking $\delta$ small. Only
   initial jets are needed and the argument uses genuine
   compact data. The exact-graph frame comparison in Flow
   applies under the small $H^{1+\gamma}$ hypothesis of L13
   Lemma 1. Codazzi indeed leaves both full connection terms
   in the stated curl.

Limit §4 uses the cap volume bound $O(R^3\theta^2)$ and
$O(\theta^{-2})$ caps of bounded overlap. The positive sum
there gives no aperture gain. One can also test (2) there
on a spatial tilt with $\ell_1\ne0$. Take
$F_1=A\psi(x)\cos(\theta_0 R x^1)$, $F_0=0$,
$A=\eta R^{-3/2}$ with nonzero real Schwartz $\psi$ of
fixed bounded Fourier support and $0<\chi(\theta_0 e_1)<1$,
$1<\theta_0<2$. Then $M_3\simeq\eta R^{3/2}$, $R,2R$ are
admissible for small fixed $\eta$, and $RT_*\to0$.
At zero the two time inputs are
$\chi(\theta_0 e_1)F_1+O_{L^2\cap L^\infty}(A/R)$ and $F_1$.
The coefficient difference in the time-time entry at direction
one starts with $2\ell_1$ times their difference. Multiplying
by $\partial_1 F_1$ gives $L^2$ size comparable to $RA^2$
by cosine-sine averaging. The other directions cost $O(A^2)$.
By the cutoff equation $\|\partial_t v\|_b\lesssim R\|v\|_b$
for $b=2,\infty$ at either cutoff. Thus changes on $J_*$
are $o(A)$ in both norms, and $o(RA)$ after one derivative.
Both sides of (2) have size comparable to $T_*RA^2$ even
though the two input patches have aperture $O(R^{-1})$.
This test concerns that absolute product alone.

## Common interval and physical return

Set $\gamma=\min(s-2,3/4)$ for $s>8/3$, or $\gamma=2/3$
in the weighted case. Write $\Delta=\gamma-2/3$,
$e=\|q_*\|_{H^{1+\gamma}}$ and
$Z_*=\|(\sqrt{1+j}\,2^{5j/3}\|P_jq_*\|_2)_j\|_{\ell^6}$.
For $\Delta>0$ take $e\le c\sqrt\Delta$. At zero take
$e+Z_*\le c$. The embedding $H^{5/3}\subset L^\infty$
starts the local construction uniformly. On each existing
closed half from zero of length at most one, L25 Lemma 3
at $\sigma=1/2$ has $\beta=2/3$, $\rho_*=2\gamma-1$,
$r_\sigma=6$. Its trace weight is exactly $Z_*$.
It gives $Q\ge3Q_p/4$ and
$$
 \begin{aligned}
 E+\|q\|_{X_{1+\gamma}}+\|\partial_{t,x}q\|_{X_\gamma}
 &\lesssim e,\qquad E=\sup\|q(t)\|_{H^{1+\gamma}},\\
 \mathcal I(K)&\lesssim h^{2\gamma-1}e^2+
 \begin{cases}
  \Delta^{-3}h^{1+6\Delta}e^6&\Delta>0,\\
  hZ_*^6&\Delta=0
 \end{cases}
 \end{aligned}                                                     \tag{A7}
$$
for each closed subinterval of length $h>0$. The block
suprema are supplied directly by $H_\gamma$ including the
ball. An exchange of supremum and sum would be invalid in
general, as seen by $N$ unit weighted blocks on disjoint
time windows giving $\sqrt N$ instead of one.
The strict extra term costs at most $c^6$. Relative to
$h^{2\gamma-1}e^2$ it costs at most $\Delta^{-3} e^4$,
uniform for $e\le c\Delta^{3/4}$. Take one $c$ small enough
for $\mathcal I\le1/2$, the L26 threshold and
$\|q\|_\infty\le r/4$. L26 Lemma 3 applies at every integer
order with no further smallness. Orders zero and three give
$\sup\|q\|_{H^3}\le C_3M_3$.

Restart with the actual height and time derivative from any
existing slice for at least $c_* /(1+C_3M_3)$. Uniqueness
glues the overlap in either direction. Half this length per
step gives at most $\lceil2(1+C_3M_3)/c_*\rceil$ steps per
half, shortening the last. Apply (A7) each time from zero.
There is no loss per restart and no weighted assumption at a
new face. This also provides local existence at the limiting
trace of L26 §7. None of L25 or L26 enters the cutoff estimates.

For $F_0\in L^2$ integrate the time component in the ball,
and use $\mu_j\|P_jF\|_2\le2\|P_j q_{\rm sp}\|_2$ for
$j\ge1$. This gives both estimates of §6 including the
integer $H^{k+1}$ bound. Constants of height illustrate the
freedom in the general class. Within $L^2$ itself, take
$F_0=\eta L^{-1/2}\psi(x/L)$, $F_1=0$, $L\ge1$ and nonzero
real Schwartz $\psi$ supported in Fourier space in the half
ball. Then $\|P_0F_0\|_2=\eta L\|\psi\|_2$ while every
fixed slope norm stays $O_k(\eta)$ and both low hypotheses
allow small $\eta$ at a fixed gap or at equality.

The inverse chart gives $F_0=f_0\circ D_p^{-1}$,
$F_1=n_p^{-1}(f_1-\beta_p\cdot\partial_z f_0)\circ D_p^{-1}$
and $d_X f=C_p^T q\circ C_p$. With physical lapse and shift
$n_X^2=Q/(1+|P_{\rm sp}|^2)$,
$\beta_X=P_\tau P_{\rm sp}/(1+|P_{\rm sp}|^2)$, one obtains
$n=n_X/n_p$, $\beta_{\rm sh}=D_p(\beta_X-\beta_p)/n_p$ and
$d\mu_g=\sqrt{1+|P_{\rm sp}|^2}\,dz$. The two physical
half lengths are $T_*/n_p$ and $1/n_p$. At $\tau_0$ the
old spatial argument is the new one plus $D_p\beta_p\tau_0$.
The affine constant changes by $p_0\tau_0$. On each slice
$dx=(\det D_p)\,dz$ and $\xi_z=D_p^T\xi_x$. Thus either
output meets only $|j-l|\le C$ in the other chart, including
the ball. Use the kernel bound on each input before the time
supremum. Finite overlap transfers the square sums and the
weighted $\ell^6$ trace with comparable weights. For the mass
use the pointwise block comparison followed by $dt=n_p\,d\tau$.
This verifies the physical bounds for the perturbation, with
fixed changes of threshold permitted.

## Scope and first missing estimate

For two smooth graphs at one plane satisfying the trace
conditions of (A7), the uncontrolled implication is
$$
 \sup_{|t|\le1}\|q^1(t)-q^0(t)\|_2
 \stackrel{?}{\lesssim}\|q_*^1-q_*^0\|_2                          \tag{A8}
$$
with no higher norm in the constant. Formula (A4) can charge
$C\exp(C(M_3^1+M_3^0))$. In the transition test take dyadic
$R$, $A=\eta R^{1/2-\gamma}$, dividing also by
$\sqrt{1+\log R}$ at equality. Finite overlap gives the
required small traces while $M_3\simeq AR^{3/2}\to\infty$,
$U(q)(0)\simeq RA$ and $B(0)^2\lesssim RA^2$.
Continuity rules out $U\lesssim B^2$ even after integration
on all short intervals. The tilted energy test rules out
that shortcut directly in (A2). Both leave (A8) open here.

A concrete sufficient next test is to justify differentiation
along the segment of the two smooth traces and prove
$\sup_{|t|\le1}\|d_y Z(t)\|_2\lesssim\|d_y Z(0)\|_2$
for each vertical variation with
$\partial_\alpha(Q(P_q)^{-1/2}H_q^{\alpha\beta}\partial_\beta Z)=0$.
The constant chart has constant Jacobian, so the displayed
density follows from the flux derivative in §1. Convexity
preserves the low hypotheses on the segment. Integration of
the variation would give (A8). The variation estimate and
path justification require separate arguments, as do rough
limits, localization and the unweighted endpoint.

## Local versions checked

| Text | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L27.md) | (L27.1)–(L27.2), limit and common time | 8A076E171F34 |
| [Notation](../notes/notation.md) | Chart and spatial blocks | F19C3033D2F3 |
| [Frame](../tex/frame.tex) | §1, frame-chart through frame-solved, Lemma 1 only for the frame remark | B24472725A08 |
| [Counting](../tex/counting.tex) | §1, cnt-sizes, cnt-data, Lemma 3, cnt-trace and cnt-gap | 4B6C648D4DDB |
| [Higher](../tex/higher.tex) | §1, hi-goal, Lemma 3, §7 | A0BFF4CCCF0C |
| [Manuscript](../tex/construction.tex) | §§1–7, Lemmas 1–4 and both tests in §5 | CF0679C22C1B |
| [Flow](L27-01-flow.md) | (1)–(15), stress tests and scope | 1A8A10B705A4 |
| [Limit](L27-02-limit.md) | §§1–7, (1)–(13) and physical return | 401D6E1D6CE5 |

Only elementary analysis and the indicated reviewed statements
enter this audit. L9 and the endpoint investigations supply no
input to the proof.
