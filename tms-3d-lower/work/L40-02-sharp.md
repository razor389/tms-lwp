# L40-02 · The higher factor and the output order

26 December 2026 · [Card](L40.md) · [Earlier tests](L39-02-sharp.md)
· [Review](L39-03a-sharp.md)

**Conclusion for review.** In (L40.1) one needs at least linear
growth in the higher size, even on a single fixed smooth velocity
direction. With bounded higher size, increasing the output order
above $A-1$ fails on the same direction. The tests work for the
physical flow and for the homogeneous vertical linearization on
a small exact graph. They are consistent with (L40.1).

Fix $A=s-1>r=7/4$, $M>0$, $0<q_0\le1$, $J=[-R/2,R/2]$
as in L40, $R\le1$, and $0<|\tau_*|\le R/2$. Constants in
lower bounds allow this time. For $q_0>1$ the class is empty by
decay of $G$, while $M=0$ gives zero slopes. Use $X=(\tau,z)$,
$P=d_X\phi$, $G=P(0)$, $Q=1+m^{-1}(P,P)$,
$\mathbf g=m+P\otimes P$, $H=\mathbf g^{-1}$, $T=-nH\,d\tau$,
$n^2=Q/(1+|P_{\rm sp}|^2)$,
$\partial_\tau=nT+P_0^{\rm time}P_{\rm sp}/(1+|P_{\rm sp}|^2)$,
$n\,d\tau\,d\mu_g=\sqrt Q\,d\tau\,dz$. Here $P_0^{\rm time}$
denotes the time component, $P_j$ the physical spatial projection
including the ball. Take positive norms in $dz,d\tau$ and separate
block suprema as in L35.

## 1. One carrier with variable amplitude

Take $\lambda=2^j$ large and $\epsilon>0$ fixed small. Vary the
slope amplitude $d$ over
$$
 \epsilon\lambda^{-A}\le d\le\epsilon\lambda^{-r}.
$$
Choose small $c>0$, $A_0=1+c^2$, $|h|\ll c$. On the affine
region put
$$
 v(h)=\frac{\sqrt{A_0-h^2}-ch}{A_0},\quad u_h=z_1-v(h)\tau,\quad
 f(y)=d\lambda^{-1}\sin(\lambda y),\quad
 \Phi_h=c z_1+h\tau+f(u_h).
$$
Indeed $v(h)^2+(h+cv(h))^2=1$. At fixed $u_h$ the time tangent
is null. In the coordinates $(\tau,u_h,z_\perp)$ on the same
slices the mixed metric entry is
$D=v(h)+(h+cv(h))(c+f')>0$ and the longitudinal entry is
$E=1+(c+f')^2$. Thus $Q=D^2$, $H(du_h,du_h)=0$,
$L'=Hdu_h$ is future, $b^{-1}=n/D$, $L=bL'=T+N$. The second form
$D^{-1} f''du_h\otimes du_h$ has zero trace, proving the equation.

Use smooth $0\le\eta,\zeta\le1$, respectively one on $B_3,B_5$
and supported in $B_4,B_6$. Take the two launches
$$
 \begin{aligned}
 \phi_0^h&=\widetilde\phi_0^h=cz_1\zeta+\eta f(z_1),\\
 \phi_1^h&=\eta(h-v(0)f'(z_1)),\qquad
 \widetilde\phi_1^h=\eta(h-v(h)f'(z_1)).
 \end{aligned}                                                       \tag{1}
$$
Write $G^h,\widetilde G^h$ in time-first order. On $B_4$ make
the added gradient and each velocity smaller than $c/4$ and
outside $B_4$ use zero velocity. Hence $Q(G)\ge1$ throughout.
For either launch and fixed $b\ge0$,
$$
 \|G\|_{H^b}\lesssim_b c+|h|+d\lambda^b,\qquad
 \|G\|_{H^A}\gtrsim_A d\lambda^A .                                  \tag{2}
$$
Upper bounds follow by translating Fourier transforms of the
cutoffs, with one less power for their derivatives on the wave
height. For the lower bound use $P_j\partial_1\phi_0^h$ on $B_1$.
The symbol equals one at both $\pm\lambda\mathbf e_1$, vanishes at
zero and the Schwartz tails in replacing the cutoff by the model
cost $O_N(\lambda^{-N})$ for any $N$. The local cosine has norm
bounded below by averaging. Choose $c,\epsilon$ for $M$, with
room also for L27 and L29 at plane zero. They can be chosen for
any prescribed positive upper bound at order $A$ in the case
$d=\epsilon\lambda^{-A}$.

The resulting compact solutions are smooth on $[-1,1]$ by L27
and agree with the physical flow on $J$ by L35. The matched one
equals $\Phi_h$ on $B_2$ there, by L30 Lemma 1 with base $B_3$
and both time directions. Apply L29 on plane zero to $G^h$ and
$\widetilde G^h$. Their slope error in global $L^2$ costs at most
$C|h|d$ uniformly. For $h=\lambda^{-1}$ the matched spatial
slope difference from $\Phi_0$ is
$$
 d(\cos(\lambda u_h)-\cos(\lambda u_0)),\qquad
 \lambda (v(h)-v(0))\tau_*\longrightarrow -c\tau_*/A_0 .
$$
The limit has magnitude in $(0,\pi)$. Project on $B_1$ by replacing
the matched solution outside $B_2$ by the bounded model at cost
$O_N(\lambda^{-N})$ using the $L^1,L^2$ kernel tails and the
global $L^2$ bound. Averaging and the mismatch estimate give,
with $W=\phi^h-\phi^0$, $D_*=G^h-G^0$, $M_A=\|G^h\|_{H^A}+\|G^0\|_{H^A}$,
$$
 \begin{aligned}
 D_*&=(h\eta,0),\quad
 \|P_j\partial_1 W(\tau_*)\|_2\gtrsim_* d,\qquad
 \frac{\|d_XW(\tau_*)\|_{H^b}}{|h|}
        \gtrsim_{*,b}d\lambda^{b+1},\\
 M_A&\asymp_{c,\epsilon,A} d\lambda^A .
 \end{aligned}                                                       \tag{3}
$$

At $b=A-1$ the ratio in (3) grows at least linearly in $M_A$,
reaching order at least $\lambda^{A-r}$ for the largest $d$.
Replacing $M_A$ by any $o(M_A)$ at infinity fails, even if
the variation is measured at any higher fixed finite order.
The same example rules out a coefficient using just the order
$A'<A$ in place of $A$. If $d=\epsilon\lambda^{-A}$ the ratio
diverges for $b>A-1$ despite bounded $M_A$, and at $b=A-1$
every positive additional logarithmic power on the output fails.
More generally dividing by $|h|^\beta$ costs at least
$c_*\epsilon\lambda^{b-A+\beta}$ on that bounded set.
These lower bounds apply also to $X_b(J)$ since a single
fixed trace and a single block suffice.

## 2. Vertical and forcing tests

Use the exact background $\phi^0$ of (1) at plane zero.
The derivative field $V$ at $h=0$ for the first launch solves
$$
 L_{P^0}V=\partial_\alpha(Q(P^0)^{-1/2}H^{\alpha\beta}
                  \partial_\beta V)=0,\qquad
 (V,\partial_\tau V)|_0=(0,\eta),\qquad P^0=d_X\phi^0 .
$$
To justify this without assuming a derivative of the rough flow,
fix $\lambda,d$ first. For either launch the derivatives of the
difference quotients are bounded in every fixed spatial $H^k$
on $[-1,1]$. Indeed apply L29 eq:cmp-solved with $k+3$ orders
of the individual slopes bounded by L27, differentiate in space
through order $k$ and integrate by parts with the positive
symmetrizer. Coefficient derivatives in the commutators are
bounded by fixed higher norms using Sobolev embedding, increasing
the reserve by one order if needed. Grönwall bounds the slope
increment by $O_{\lambda,k}(|h|)$, and the solved equation controls
its time derivative with one fewer order. L29 eq:cmp-source then
gives a quotient residual $O_{\lambda,k}(|h|)$ in $L^1 H^k$
by using additional orders for the two factors. The same energy
on the fixed linearization applied to pairs of quotients makes
their derivatives Cauchy in $C H^k$ for every $k$. Indeed the
source enters only the time row divided by $Q^{-1/2}H^{00}$.
This yields smooth limits by the equation, also for the matched
launch. No rate uniform in $\lambda$ is used.

On $B_2$ the matched derivative has spatial component
$-v'(0)\tau f''(u_0)$ in direction one. The global derivative
difference between the launches costs $O(d)$ in slope $L^2$
by L29 divided by $|h|$ before taking the limit. The projection
tail is uniformly rapid since both global derivative slopes
are bounded in $L^2$ by L29 and $\lambda d\lesssim1$.
Consequently
$$
 \|P_j\partial_1 V(\tau_*)\|_2\gtrsim_* \lambda d .                 \tag{4}
$$
In particular the same obstruction holds for homogeneous inputs
to the proposed forced estimate. It persists for zero data with
a source. Take $\chi_*$ smooth, zero up to $1/2$, one from $1$
and use $v_\delta=\chi_*(\operatorname{sgn}(\tau_*)\tau/\delta)V$.
With $s'=\operatorname{sgn}(\tau_*)\tau/\delta$ and
$\mathscr A=Q^{-1/2}H$, on the transition the source equals
$$
 \frac{\operatorname{sgn}(\tau_*)}{\delta}
 (2\chi_*'(s')+s'\chi_*''(s'))\mathscr A^{00}(0)\eta
       +O_{\lambda,k}(1)
$$
in $H^k$. This follows by the product rule and $V(0)=0$.
Off the transition it vanishes. On the support of $\eta$ the
initial coefficients are smooth functions of a constant plus
a cutoff wave of size $d$. Hence for $b\ge0$,
$\|\mathscr A^{00}(0)\eta\|_{H^b}\lesssim_b 1+d\lambda^b$.
Subtract its constant-tilt part times $\eta$ before interpolating
the bounds $O(d)$ and $O_k(d\lambda^k)$ at orders zero and
integer $k>b$. Choose $\delta$ small last. At $3/4$ the source
norm stays bounded, at $A-1$ it costs at most $C(1+d\lambda^{A-1})$.
Thus (4) still requires linear dependence on the background size
in the lower source term when $d=\epsilon\lambda^{-r}$.

## 3. Limits of these tests

The unmultiplied $H^{A-1}$ input order is necessary already at
time zero. Take zero height, velocities zero and
$\epsilon\lambda^{-A}\eta\cos(\lambda z_1)$ with margin
$q_0<1$. The ratio of the output to the second term of (L40.1)
grows like $\lambda^{A-7/4}$ up to fixed constants at this trace.
For $q_0=1$ take a common small height $cz_1\zeta$ to cover
the velocity support. In either case the first order cannot
be reduced. For height, annular differentiation transfers all
lower bounds in (3) and (4) to orders one higher. The separate
initial ball is necessary by the broad height test in L39-02 §5.

No multilinear upper estimate is claimed. The calculation uses
one real carrier with both frequency signs and a fixed slice
comparison. It uses no superposition, characteristic flux
assumption or angular summation. The first unresolved upper
inequality here is
$$
 \|dv\|_{X_{A-1}}\stackrel{?}{\lesssim}_A
 E_{A-1}+\|q(0)\|_{H^A} E_{3/4},\qquad
 E_b=\|dv(0)\|_{H^b}+\|L_q v\|_{L^1 H^b}
$$
on small exact graphs in a fixed common plane. The fixed smooth
direction alone cannot distinguish smaller orders in the lower
factor. Separate fresh review is required.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L40.md) | (L40.1), step 4 | 106394EE7625 |
| [Conventions](../notes/notation.md) | Slopes, signs and spatial blocks | F19C3033D2F3 |
| [Common time](../tex/construction.tex) | Lemma 4, eq:sm-common | CF0679C22C1B |
| [Smooth comparison](../tex/comparison.tex) | Lemma 1, eq:cmp-solved, eq:cmp-source | 55FF8359763C |
| [Cone](../tex/balls.tex) | Lemma 1 | 349BA2C1F077 |
| [Physical flow](../tex/flow.tex) | Lemma 1, eq:fl-flow | 7D2DE3FFE08C |
| [Lower tests](L39-02-sharp.md) | §§1–2, 5 | A1A40C4FF444 |
| [Review](L39-03a-sharp.md) | §§1–3 | 4CB8A045E57B |
| [Supplement](../tex/stability.tex) | eq:st-null, eq:st-launch, eq:st-power | 8EB95FB7CF9D |
