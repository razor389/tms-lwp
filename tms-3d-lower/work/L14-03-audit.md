# L14-03 · Independent review of the differentiated source

24 December 2026 · [Card](L14.md) · [Manuscript reviewed](../tex/source.tex)
· [Frame input](../tex/frame.tex)

## Findings

| Assertion | Verdict under the card hypotheses | Check |
|---|---|---|
| Signed trace, curl and two prescriptions for time | Supported for every column and either density | (R1)–(R2) |
| (L14.1) including its isolated residual | Supported at both ends of the exponent range | (R3)–(R5) |
| The mixed estimate eq:src-mixed | Supported with both tails restricted to indices strictly above $j$ | (R6)–(R7) |
| Spatial and full brackets (L14.2) | Supported for both densities, including $j=0$ and arbitrarily large $B$ | (R8)–(R10) |
| Absolute convergence through one derivative | Supported on each fixed smooth graph | After (R10) |
| Sharp powers in §4 | Supported for every admissible plane with $\ell_0\ne0$ | (R11)–(R12) |
| Dropping the extra term from the cutoff estimate | False on every fixed plane with $\ell_0\ne0$ | (R12) |
| Replacing $\beta_j$ by $\alpha_j$ in the full source estimate | False already at $j=1$ on every fixed plane with $\ell_0\ne0$ | (R13)–(R15) |

I found no unsupported line in the two manuscript lemmas. The last
two rows test stronger inferences. In particular the distinction
between the two brackets persists in the contracted source itself.
This review concerns the given smooth graph. It supplies no
propagation of block suprema or unweighted endpoint theorem.

I first computed the differentiated rows, signs, frequency bounds
of (L14.1) and frame increments from the card, conventions and
frame module. I then checked the mixed refinement and manuscript
proof, followed by the two working notes. The revised manuscript
supersedes the first reading with SHA-256 prefix 2DF79564C658.
I rechecked §4, which extends the test to mixed tilts.

| Local file | Locator | SHA-256 prefix |
|---|---|---|
| [L14](L14.md) | Objective, (L14.1), (L14.2) | B1DC47916EF9 |
| [Conventions](../notes/notation.md) | Physical and normalized slopes, Frames and signs, Spatial blocks | F19C3033D2F3 |
| [Frame](../tex/frame.tex) | (1.2)–(1.6), Lemma 1, (2.8)–(2.10), §§3.1–3.2 | B24472725A08 |
| [Source](../tex/source.tex) | Revised lines 26–169, 173–326, 330–474, 476–569 | 002E316EA05A |
| [Geometry](L14-01-geometry.md) | (G1)–(G15), convergence after (G15) | 8C1C9DDE5B88 |
| [Time](L14-02-time.md) | (T1)–(T17), low test after (T17) | 00E8F7639617 |

Use the original slices in $y=C_p X=(t,x)$, $|p|\le A_1$,
$Q_p\ge q_1>0$, $\ell=C_p^{-T}p=(\kappa,h)$. Take
$q=dF\in C(J,H^\infty)$ from a smooth exact graph on a closed
interval $0<|J|\le1$, $2/3\le\gamma\le3/4$,
$\delta=\gamma-1/2$, $\sup_J E_t=\sup_J\|q(t)\|_{H^{1+\gamma}}$
sufficiently small. The threshold and upper constants use only
$A_1,q_1,\chi$. They are independent of the time, $J$, $j$,
plane, exponent and higher norms. All inequalities are on one
slice with positive component norms in $dx$. Time derivatives use
increasing $t$, including their interior limits at both faces.
Examples may use short intervals. No mass, optical or external
paper estimate enters.

## 1. Contractions and signs

For the upward normal the vertical vector splits as
$Z=\mathcal E_q U_q+a_q\nu_q$. The Hessian of the immersion
is $Z P_{\alpha\beta}$, where $P_{\alpha\beta}=\partial_\alpha q_\beta$
in this paragraph. Thus $\Theta_{\alpha\beta}=a_q P_{\alpha\beta}$ and
$\mathbf\Gamma^\sigma_{\alpha\beta}=U_q^\sigma P_{\alpha\beta}$.
Differentiating the normal and pairing with $Z$ gives
$\partial_\lambda\log a_q=-P_{\lambda\sigma}U_q^\sigma$.
Consequently
$$
 a_q^{-1}(\mathbf D_\lambda\Theta)_{\alpha\beta}
 =\partial_\lambda P_{\alpha\beta}
 -U_q^\sigma\big(P_{\lambda\sigma}P_{\alpha\beta}
    +P_{\alpha\sigma}P_{\lambda\beta}
    +P_{\beta\sigma}P_{\lambda\alpha}\big).                         \tag{R1}
$$
This checks the ambient curvature computation at lines 125–141.
Full symmetry, metric compatibility and the exact equation give
$m^{ca}(\mathbf D_{e_c}\Theta)(e_a,e_b)
=e_b(\operatorname{tr}_{\mathbf g}\Theta)=0$. Thus for each
$0\le b\le3$, with $M_{ca,b}$ as in eq:src-slots,
$$
 (m^{ca}e_c w_a,\ e_c w_a-e_a w_c)
 =\left(-M_{00,b}+\sum_{i=1}^3 M_{ii,b},\ M_{ca,b}-M_{ac,b}\right).
                                                                    \tag{R2}
$$
The first curl slots give $\Theta([e_c,e_a],e_b)$. The other
two derivatives act on $e_b$. There is no vanishing shift
assumption and $e_0$ need not be $T=-nH_q\,dt$. The conversion
$dV_{\mathbf g}=n\,dt\,d\mu_g=\varrho_q\,dt\,dx$ accounts for the
second choice of weight. Both $\omega=1$ and $\omega=\varrho$
are applied at the current slope before differencing.

As a sign check, for $p=0$ and either direction $\pm\omega$ the
local plane profile $F=f(u)$, $u=\pm x\cdot\omega-t$, $|\omega|=1$,
has $Q=1$, $H_q du=m^{-1}du$ and $\Theta=f''du^{\otimes2}$.
Formula (R1) gives $\mathbf D\Theta=f'''du^{\otimes3}$. The trace and
antisymmetrization vanish. The two products in the residual
below cancel exactly by proportionality of all slope derivatives.
This is only an algebra test since a nonconstant plane profile has
infinite transverse norm. The affine graph $q=0$ gives zero in
every row for every tilt.

For $v=s_j$, $dv=0$ by commutation with the spatial cutoff, so
the actual connection uses $\partial_t v=\mathsf S_j\partial_tq$.
The prescribed algebraic form uses $a_v A^i(v)\partial_i v$
in its time row. The latter depends only on spatial derivatives.
The two rows for the derivative of the slope can already differ
at $v=0$ as in frame §3.2. Equation (R2) defines the approximate
contractions by substitution. Its derivation by vanishing trace
applies only to the exact solution here.

## 2. Low output and the mixed term

Write $V=q_{\rm t}$, $z=\partial_x V$,
$W_{il}=\partial_i(q_{\rm sp})_l$, $D=\operatorname{tr}W$.
Differentiate $\partial_tq=A^i\partial_i q$ and subtract
$\partial_i(A^i\partial_t q)$ to obtain
$$
 \partial_t^2q=\partial_i(A^i A^l\partial_l q)+\mathcal R,\qquad
 \mathcal R=dA^i[\partial_tq]\partial_i q-dA^i[\partial_iq]\partial_tq .
                                                                    \tag{R3}
$$
For covectors $r,s$, differentiation of $H_v\mathbf g_v=I$
at zero gives the antisymmetric time row
$$
 (dA^i(0)[r]s-dA^i(0)[s]r)_{\rm t}
 =4\kappa(r_i s_0-s_i r_0)-h_l(r_i s_l-s_i r_l).
$$
The spatial rows of $A^i$ are constant in the slope. Set $r=(D,z)$,
$s=(z_i,W_{i\cdot})$, using $\partial_t V=D+O(|q||\partial_x q|)$.
This proves
$$
 \mathcal R_{\rm sp}=0,\qquad
 \mathcal R_{\rm t}
 =4\kappa(|z|^2-D^2)+h\cdot(Dz-Wz)
     +O(|q|\,|\partial_x q|^2).                                    \tag{R4}
$$
The last expression is a sum of bilinear products of spatial
derivatives with smooth coefficients vanishing at zero.
The spatial tilt equals $\partial_l[Vh_i(\delta_{il}D-W_{il})]$
since $W$ is a Hessian. This uses the compatibility of the slope.

Set $M=\mu_j$, $f_k=\mu_k^{1+\gamma}\|q_k\|_2$,
$c_k=\sqrt{\mu_k}d_k$, so $\|f\|_{\ell^2}\lesssim E_t$ and
$\|c\|_{\ell^2}=B$. The tails $E_{>j},B_{>j}$ are the $\ell^2$
norms of $f,c$ restricted to $k>j$. Spatial Bernstein gives
$d_k+\|\partial_xq_k\|_3\lesssim\mu_k^{-\delta}f_k$.
The cutoff kernel $L_j=M^3 L(Mx)$ has $L^1,L^{3/2},L^2,L^\infty$
costs $1,M,M^{3/2},M^3$ respectively. For $\mathsf S_j(G(q)\partial_iq_k)$
use $\mu_k d_k$ below or at $j$ and integrate by parts above.
The derivative on $L_j$ costs $M d_k$ and that on $G$ costs
$M\|\partial_x q\|_3d_k\lesssim M E_t d_k$. This proves the
single derivative estimate of lines 242–251 for smooth bounded
$G$ with bounded first derivative. Spatial output Bernstein pays
the outer $M$ in both divergences and in all terms with a spatial
derivative on $s_j$. This requires no frequency localization of $G$.

For two derivatives with any bounded coefficient order the inputs
$n\le k$, in either placement. For $n\le j$ use $L^\infty$ on the
lower derivative and $L^3$ on the upper. The projected cost summed
over these pairs is at most
$$
 C M\sum_{n\le j}\mu_n d_n\sum_{k\ge n}\mu_k^{-\delta}f_k
 \lesssim M E_t \sum_{n\le j}\mu_n^{1/2-\delta}c_n
 \lesssim M^{3/2-\delta}E_t B .                                   \tag{R5}
$$
The same first expression is $\lesssim M E_t\Lambda_j$.
For $j<n\le k$ the $L^2$ kernel bound costs
$CM^{3/2}\mu_k^{-\delta}2^{-(k-n)/2}c_nf_k$ per pair.
Cauchy–Schwarz on each diagonal and geometric summation give
$CM^{3/2-\delta}E_{>j}B_{>j}$. This verifies (L14.1), even for
two arbitrarily high inputs returning to the ball. The exponents
in the geometric sums stay separated from zero.

For the mixed refinement, in the high pairs of the $\kappa$
term keep the upper $L^2$ factor and sum on diagonals with
kernel $2^{-\gamma(k-n)}$. The cost is bounded by
$$
 C M^{3/2}|\kappa| E_{>j}
              \|(\mu_n^{1-\gamma}d_n)_{n>j}\|_{\ell^2}
 \lesssim M^{3/2}|\kappa| E_{>j}
                    (\Lambda_j/M)^{2\delta} B_{>j}^{1-2\delta}.     \tag{R6}
$$
Indeed $\mu_n^{1-\gamma}d_n=d_n^{2\delta}c_n^{1-2\delta}$ and
$\sum_{n>j}d_n\le\Lambda_j/M$. With $\vartheta=(1-2\delta)^{-1}$,
the last bound is the product of $(M\Lambda_j)^{2\delta}$ and
$[M^{3/2}(|\kappa|E_{>j}M^{-\delta})^\vartheta B_{>j}]^{1-2\delta}$.
Weighted arithmetic–geometric mean gives the claimed powers and
also covers a vanishing tail.

For the cubic error one can split at $L_*=M^{1/\gamma}$.
When $M<\mu_n\le L_*$ use the first bound in (R6) with coefficient
$O(E_t)$ in place of $|\kappa|$ and the lower sequence bounded by
$L_*^{1-\gamma}\Lambda_j/M$. When both inputs exceed $L_*$
use the $L^\infty$ kernel with both derivatives in $L^2$ and
$\|q\|_\infty\le\Lambda_j$. The two costs are bounded by
$$
 C E_t^2\Lambda_j\big(M^{1/2}L_*^{1-\gamma}+M^3L_*^{-2\gamma}\big)
 \lesssim M E_t^2\Lambda_j .                                      \tag{R7}
$$
The first power uses $(1-\gamma)/\gamma\le1/2$ with equality
allowed. Together with (R5) this controls every ordering. The
manuscript split at $M^\vartheta$ for this error also works since
$\vartheta(1-\gamma)=1/2$ and $\gamma\vartheta\ge1$.
For its time-tilt split at $M^\vartheta a^{-2\vartheta}$,
$a=|\kappa|E_{>j}>0$, one has $aL_*^{1-\gamma}=\sqrt M$ and
$a L_*^{-\delta}=a^\vartheta M^{-\delta\vartheta}$.
These check lines 280–325 independently of any dyadic rounding.
In particular when $\kappa=0$, the bound $CM\Lambda_j$ suffices.

## 3. Differentiating the source

For fixed $j$, write brackets at scale $M$ and use operator norms
on matrices so the scaled supremum bracket is submultiplicative.
For $0\le k\le j$ set
$$
 z_k^*=d_k+M^{-1}\Lambda_k,\qquad
 p_k^*=\Lambda_k+M^{-1}\mu_k^{3/2}B .
$$
The full brackets of $q_k$ and $\partial_{t,x}s_k$ in supremum
are bounded respectively by $C z_k^*$ and $C p_k^*$ by the
frame input and (L14.1). The latter also bounds the corresponding
bracket for $s_{k-1}$ after one derivative. From
$\Lambda_k\lesssim\min(\mu_k E_t,\sqrt{\mu_k}B)$,
$$
 \sum_{k\le j} z_k^*\lesssim E_t,\qquad
 \max_{k\le j}p_k^*\lesssim\sqrt M B,\qquad
 \sum_{k\le j} z_k^*p_k^*\lesssim B^2 .                            \tag{R8}
$$
In the last sum use $\sum d_k\Lambda_k\lesssim B^2$ from the
frame lemma. The three other products cost at most a constant
times $B^2\sum_{k\le j}(\mu_k/M+\mu_k^2/M^2)$.

In frame (2.8), $R_k-I$ costs $C z_k^*$ in this norm and consecutive
products cost $\exp(C\sum z_k^*)$. Thus $Y_k$ has bounded bracket.
Both inhomogeneous terms contain an explicit $q_k$ and cost
$C z_k^*p_k^*$. Iteration bounds $[D_k]_{j,\infty}$ by
$C\min(B^2,E_t\sqrt M B)$, using (R8) in two ways. For the
normalization use
$$
 K_{\alpha,k}=D_{\alpha,k}C(G_k)+Y_k\,dC_{G_k}
 [D_{\alpha,k}^T\mathbf g_{s_k}Y_k+Y_k^T\mathbf g_{s_k}D_{\alpha,k}] .
$$
It is a smooth linear map of $D_{\alpha,k}$ with coefficients
of $(s_k,Y_k)$, giving the same bound for $K_k$. This accounts
for differentiation of the change in the Gram matrix. The
power series has bounded derivatives of each needed order on
a smaller common neighborhood. The manuscript instead obtains
$[D_k]_{j,\infty}\lesssim B^2$ directly, sufficient since its
last product retains $\Lambda_j/M\lesssim E_t$.

Now take $r_j=\alpha_j$ for the spatial bracket and $r_j=\beta_j$
for the full one. The spatial support of $q_j$ and $\partial_tq_j$
gives $[q_j]_{j,2}\lesssim r_j/M$ and
$[\partial_x q_j]_{j,2}\lesssim r_j$. Also
$[\partial_x s_k]_{j,\infty}\lesssim\Lambda_j$ for $k\le j$ by
spatial Bernstein on first derivatives. Since
$\Delta_jY=-(U_{s_j}\otimes q_j)Y_{j-1}$, its scaled $L^2$ cost
is $C r_j/M$. The same applies to the difference of every smooth
coefficient of $(s_k,Y_k)$ by integrating its differential on
the segment and applying the product rule to that differential.
Both endpoints and the segment stay near $(0,I_4)$.

Subtract the preceding $D$ in frame (2.8). In every term put
the explicit $q_j$ in scaled $L^2$. For the full bracket the
two time indices at $k=j-1$ or $j$ cost
$$
 M^{-1}\big(\|q_j\|_2\|\partial_t^2 s_k\|_\infty+
               \|\partial_t q_j\|_2\|\partial_t s_k\|_\infty\big)
 \lesssim (r_j/M)\sqrt M B .                                      \tag{R9}
$$
This keeps the newest block inside $s_j$ when both derivatives
land there. An exterior spatial derivative uses spatial Bernstein
on $q_j$ and on $\partial_\alpha s_k$, also for $\alpha=0$.
In particular the spatial bracket does not charge
$\|\partial_t q_j\|_2$. The factor $(R_j-I)D_{j-1}$ uses the
$E_t\sqrt M B$ bound, giving
$[\Delta_jD]_{j,2}+[\Delta_jK]_{j,2}\lesssim(r_j/M)\sqrt M B$.

The source is bilinear in $K_j,\partial_xs_j$ with smooth
coefficients of $(s_j,Y_j)$ including the density. Differencing
the coefficient, then $K$, then the spatial row costs at most
$$
 C r_j\left(B^2\Lambda_j/M+B\Lambda_j/\sqrt M+B^2\right)
 \lesssim r_j B^2 .                                                \tag{R10}
$$
This checks lines 440–464 for either bracket. The slightly larger
connection bound there adds only a second copy of the first term.
The two uses of $\Lambda_j$ avoid smallness of $B$. At $j=0$
the preceding slope and connection vanish and $Y_{-1}=I_4$.
No support assumption on $\Delta_jF_{\rm src}$ enters.

On the fixed smooth graph the solved system gives
$\partial_tq\in C(J,H^m)$ for each integer $m\ge0$ by the
product rule. Hence $\sum_j\mu_j\sup_J\beta_j<\infty$ and
$\sup_J B<\infty$. The factor $\mu_j$ removes the scaling of
the derivative in (R10), giving absolute convergence through one
derivative in $C(J,L^2)$. The smooth frame convergence and the
exact solved time row identify the limit. No uniform bound on
these higher norms was used in (R10).

## 4. Exact tests on both time faces

For all tests below the finite Fourier radius $R$ allows the
construction in frame §3.1 for small compatible data. The linear
matrices at zero are symmetric for every plane. In the degree
$m'$ term the radius is $Rm'$ and the time integral of
$Rm'e^{Rm'|t|}$ costs at most $e^{Rm'|t|}$. The convolution of
the weights $(m')^{-2}$ is bounded by a constant times the same
weights by splitting at half the index. This verifies the
geometric majorant in eq:frame-series for small initial norm.
On either half of $|t|\le(\log2)/(2R)$ it sums with every fixed
spatial power and keeps $\sup_J E_t\lesssim E_0$. Integration of
the time row recovers the height by the mixed rows. These exact
graphs keep $Q\ge Q_p/2$. No cutoff of a local profile in physical
space or common existence interval is needed.

On the face $F(0)=0$, $\partial_tF(0)=V$ let
$d=1-|h|^2$, $D_*=1-2\kappa V-dV^2$. Before restricting,
$\beta_{\rm sh}=g^{-1}[(\kappa+V)q_{\rm sp}+Vh]$. On the face
$g=I$, $\beta_{\rm sh}=Vh$, $n^2=D_*$ and $\partial_tV=2Vh\cdot z$.
Differentiation uses $\partial_t g=h\otimes z+z\otimes h$ and gives
$\partial_t\beta_{\rm sh}=(\kappa+dV)z+Vh(h\cdot z)$.
Since $A^i_{00}=2\beta_{\rm sh}^i$ and
$A^i_{0l}=n^2g^{il}-\beta_{\rm sh}^i\beta_{\rm sh}^l$, this gives
$$
 \partial_t^2 V
 =\operatorname{div}_x\big(D_*z+3V^2h(h\cdot z)\big)
       +4(\kappa+dV)|z|^2 .                                       \tag{R11}
$$
The flux is exactly the time row of $A^i\partial_tq$.
This independent shift computation agrees with (T16) and
the revised lines 497–525 for every admissible plane.

Take the real even $\psi$ in lines 479–483, with
$\psi(0)=1$, $\Delta\psi(0)=0$, Fourier support inside $1/4$.
The combination there preserves the value and kills the Laplacian.
Use $V=A\psi(Mx)\cos(\lambda x_1)$, $A=\eta M^{3/2}\lambda^{-1-\gamma}$,
$\lambda\ge8M$, $R=2\lambda$. All cubic harmonics miss the cutoff
since even the nearest has distance at least $\lambda-3M/4$
from zero. The linear and doubled harmonics miss it too.
The mean products pass unchanged, giving exactly
$$
 (\partial_t^2s_j)_{\rm t}(0,0)
   =(\mathsf S_j\mathcal R_{\rm t})(0,0)=2\kappa A^2\lambda^2 .
                                                                    \tag{R12}
$$
Finite overlap, the uniform kernel bounds and reconstruction at
zero give $\Lambda_j\simeq MA$, $B=B_{>j}\simeq\sqrt\lambda A$,
$E_{>j}\simeq E_0\simeq\eta$. At $\lambda=8M$ this reaches
$|\kappa|M^{3/2-\delta}E_0 B$ for the isolated residual. At $M=1$
its ratio to $M\Lambda_j$ grows as $|\kappa|\eta\lambda^{1-\gamma}$
for fixed $\kappa\ne0$. In particular on a pure time tilt
$q_0=\partial_t q_0=0$ on this face while
$\|\partial_t^2 q_0\|_2>0$. An estimate by $\mu_j\beta_j$ for the
actual second time derivative fails. This explains the placement
of the solved row in the algebraic form.

Round $\lambda$ up dyadically from
$C_*M^\vartheta(|\kappa|\eta)^{-2\vartheta}$. The ratio to
$M\Lambda_j$ is now comparable to $C_*^{1-\gamma}$.
Choose $C_*$ first against the constant on the first term.
After subtracting that term and dividing by $B$ there remains
at least a fixed multiple of
$C_*^{-\delta}M^{3/2}(|\kappa|\eta M^{-\delta})^\vartheta$.
This checks the separate powers as $M\to\infty$, $\eta\to0$,
or $\kappa\to0$ through admissible nonzero time tilts with the
other parameters fixed. The last limit needs such a family.

For the first term alone take $V=\eta M^{-\delta}\psi_1(Mx)$,
with $\widehat\psi_1$ nonnegative, smooth, even and supported in
$1/16<|\xi|<1/8$, normalized by $\psi_1(0)=1$.
Then $\Delta\psi_1(0)<0$, the tails above $j$ vanish and
all products of (R11) pass the cutoff. At zero the leading value
is $\eta M^{2-\delta}\Delta\psi_1(0)$ with relative error
$O(\eta M^{-\delta})$. Here $\Lambda_j\simeq\eta M^{1-\delta}$
and $B\simeq\eta M^{1/2-\delta}$, unbounded with $E_0\simeq\eta$
fixed and small. This also tests the large-$B$ regime in (R10).

## 5. An absent block with a nonzero time derivative of the source

Consider the proposed strengthening of the full bracket with
$\alpha_j$ in place of $\beta_j$. Fix any admissible $\kappa\ne0$,
$j=1$ and $\lambda\ge16$ fixed. Let $\psi_2(0)=1$ with smooth,
even, nonnegative Fourier transform supported in a sufficiently
small ball about zero. Put
$$
 f=\tfrac12 x_1^2\psi_2(x),\qquad
 v=\psi_2(x)\big(\cos(\lambda x_1)+\cos((\lambda+2)x_1)\big),\qquad
 F(0)=\epsilon(f+v/\lambda),\quad \partial_tF(0)=\epsilon v .
                                                                    \tag{R13}
$$
Choose $\epsilon>0$ small for the fixed frequencies, with
$R=2\lambda$ in frame §3.1. On this face $s_0=s_1=\epsilon(0,\partial_x f)$,
$q_1=P_1q=0$ and $\partial_t(q_1)_{\rm sp}=0$. Nevertheless
at $(0,0)$,
$$
 \rho:=(\partial_t q_1)_{\rm t}
 =\frac{2\kappa\epsilon^2}{\lambda}
       P_1\big(|\partial_x v|^2-v\Delta_xv\big)(0)+O(\epsilon^3)
 \ne0 .                                                           \tag{R14}
$$
Indeed the quadratic time row is
$2\kappa(q_{\rm sp}\cdot z-VD)+2h\cdot(Vz-Wq_{\rm sp})$.
The spatial tilt term is odd and the cutoff is even. Linear
and mixed low and high terms miss $P_1$. The symmetric Fourier
symbol of $|\partial_xv|^2-v\Delta v$ on two inputs $\xi,\zeta$
is $|\xi-\zeta|^2/2$. Their Fourier weights are nonnegative.
Only the pairs near output $\pm2\,\mathbf e_1$ survive, and
$\chi(\xi/2)-\chi(\xi)$ is positive near those points since its
value there is one. Thus the displayed coefficient is nonzero.

At the origin $s_0=s_1=0$, $Y_0=Y_1=e^{(0)}=e^{(1)}=I_4$,
$D_0=D_1=K_0=K_1=0$ by (2.8) of the frame module.
Write $a_0=Q_p^{-1/2}$ and $r=\rho\,dt$. The only nonzero spatial
row of $\partial s_k$ for $k=0,1$ is $\partial_1s_k=\epsilon\,dx^1$.
Both $\partial_t s_k$ are multiples of $dt$. Differentiating the
last step of (2.8) gives
$$
 \partial_t(D_{\alpha,1}-D_{\alpha,0})
  =a_0^2\big[(m^{-1}r)\otimes\partial_\alpha s_0
                  -(m^{-1}\partial_\alpha s_1)\otimes r\big].
$$
At the identity with $D_{\alpha,k}=0$ the derivative of the normalized
connection takes the part $(A-m^{-1}A^Tm)/2$ of this matrix $A$
by $dC_m[B]=-\tfrac12 m^{-1}B$ in frame (2.10).
The time row is symmetric after lowering and disappears. The
only surviving row is
$$
 \partial_t(K_{1,1}-K_{1,0})
  =-a_0^2\epsilon\rho\,
     (\partial_t\otimes dx^1+\partial_1\otimes dt).
$$
Both algebraic forms equal
$a_0\epsilon(dt^{\otimes2}+(dx^1)^{\otimes2})$ at this point.
All differentiated factors except the connection multiply zero.
For column $b=0$, the two slots in $M_{11,0}$ therefore give
$$
 \big(\partial_t\Delta_1 F_{\rm src}\big)_{\rm trace}(0,0)
       =-2a_0^3\epsilon^2\rho\ne0 .                               \tag{R15}
$$
This applies to both densities since $\varrho_0=1$. Smoothness
gives a nonzero $L^2$ norm while $\alpha_1=0$. The spatial
increment vanishes on the face, exactly as (L14.2) requires.
The failed step in the strengthening would be to charge the
exterior time derivative on the explicit $q_j$ in (R9) to
$M\|q_j\|_2$. Retaining $\|\partial_t q_j\|_2$ repairs it.

## Comparison and boundary of the review

Equations (G1)–(G8) agree with (R1)–(R5) and the general tilt
test. In (G9)–(G15) the larger bound on the differentiated
connection suffices by $\Lambda_j/M\lesssim E_t$. The scaled
product version (T8)–(T13) also gives the smaller connection
increment used above. Equations (T14)–(T15) use interpolation
for the cubic coefficient where (R7) uses a frequency split.
In (T17) the extra $-M^2\Delta\psi(0)$ is present for that
choice of envelope and vanishes for the manuscript envelope.
These distinctions do not change the powers. Translations,
reconstruction and evolution remain separate arguments.
