# A6-01 · Tilted data and sharp cutoff tests

21 December 2026 · [Energy](A6-01-energy.md) · [Construction](A6-01-limit.md) · [Result](A6-01.md)

Use the notation of (E1)–(E9), (L1)–(L10). All the examples have
compatible real Schwartz data and $f_0=0$. The first calculation
also tests the exact graph after construction. The cutoff estimates
below it concern the auxiliary ODE.

## Can the symmetric energy itself use the geometric coefficient?

Take the plane $p=(4/3,4/3,0,0)$, with $Q_p=1$ and
$\ell=C^{-T}p=(4/5,4/5,0,0)$. At $v=0$ the inverse variation in
direction $h$ is $-\ell^\sharp\otimes h^\sharp-h^\sharp\otimes\ell^\sharp$
with $\sharp$ taken using $m^{-1}$. Thus
$$
 D_v(H^i)_{00}(0)h=2(\ell_0 h_i+\ell_i h_0),\qquad
 D_v\mathsf S_{11}(0)h=-2\ell_1 h_1,\quad
 D_v\mathsf S_{00}(0)h=2\ell_0 h_0 . \tag{T1}
$$
There is a signed test even after integrating the energy derivative.
Fix an integer $m\ge1$. Choose a nonzero nonnegative Schwartz $\chi$
with compact Fourier support, for instance the square of a real
Schwartz function of compact Fourier support. Write
$$
 A(s)=\sin s+\sin 2s,\qquad
 a(z)=\chi(\kappa z)A(z_1),\qquad
 h(z)=\gamma a(\lambda z),\qquad \gamma=\varepsilon\lambda^{-1/4}.
$$
Fix $\kappa>0$ small enough that the Fourier support of $a$ lies
in $1/2\le|\xi|\le3$, with a further choice below. Use
$f_1(x)=n_p h(D_p x)$, $0<\varepsilon\ll1$, $\lambda$ dyadic and large.
Then $q^{\rm in}=(h,0,0,0)$ in $y$ and
$\|q^{\rm in}\|_{H^{7/4}}\simeq_\kappa\varepsilon$.
With $R=4\lambda$, $J_R q^{\rm in}=q^{\rm in}$.
Let $v$ be $q_R$ or the exact slope of (L9)–(L10).
For both cases write $E_m$ for the quadratic expression in (E9).
In the exact evolution replace $J_R$ throughout by the identity.

At time zero $\partial_\tau v_i=\partial_i h$ in both evolutions.
For $v=(h,0,0,0)$ the spatial metric is the identity and the
mixed row is $h\ell_{\rm sp}$. Inverting this block matrix gives
$-\mathbf g^{0i}/\mathbf g^{00}=h\ell_i$ exactly. Thus
$$
 \partial_\tau v_0=2\ell_1 J_R(h\partial_1 h),\qquad
 \|\partial_\tau\mathsf S_{00}\|_\infty\lesssim_\kappa\lambda\gamma^2 .
$$
The second bound uses (T1), $\partial_\tau v_0=O(\lambda\gamma^2)$
and $\partial_\tau v_i=O(\lambda\gamma)$.
All spatial derivative arrays of $v$ at that time have only the time
component in the slope slot. In the term with $\partial_\tau v_0$
we may replace $\mathsf S_{00}=1+O(\gamma)$ by one up to a quartic
error. Indeed $\|\partial_z^l h\|_2\lesssim_{l,\kappa}\gamma\lambda^{l-3/2}$
and $\|\partial_z^l\partial_\tau v_0\|_2\lesssim_{l,\kappa}
\gamma^2\lambda^{l+1-3/2}$. Both matrix errors at order $l$
therefore cost $O_{l,\kappa}(\gamma^4\lambda^{2l-2})$.
Move the outer cutoff in the leading pairing onto
$\partial_z^\alpha h$, where it is the identity, even when the
quadratic product reaches the transition band. For either energy,
$$
 \begin{aligned}
 E_m'(0)&=4\ell_1\gamma^3\lambda^{2m-2}
         \left(I_m+O_{m,\kappa}(\gamma+\lambda^{-2})\right),\\
 I_m&=\sum_{|\alpha|=m}\int
       \partial_z^\alpha a\ \partial_z^\alpha(a\partial_1 a)\,dz .
 \end{aligned} \tag{T2}
$$
The lower orders account for $\lambda^{-2}$. Every differentiated
envelope gives a factor $\kappa$, leaving only $\alpha=(m,0,0)$
at leading order. The nonconstant harmonics integrate to zero
against $\chi^3(\kappa z)$ for sufficiently small $\kappa$ by
Fourier support. Since
$$
 AA'=-\tfrac12\sin s+\tfrac12\sin 2s+\tfrac32\sin 3s+\sin 4s ,
$$
the mean of $A^{(m)}(AA')^{(m)}$ is $(2^{2m}-1)/4$. Hence
$\kappa^3 I_m=(2^{2m}-1)\int\chi^3/4+O_m(\kappa)$ with $\chi$ fixed.
Fix $\kappa$ so this is positive. For large $\lambda$,
$$
 \frac{|E_m'(0)|}{E_m(0)}\simeq_{m,\kappa}\gamma\lambda
       \simeq_{m,\kappa}\|\partial_z v(0)\|_\infty . \tag{T3}
$$
Here $E_m(0)\simeq_{m,\kappa}\gamma^2\lambda^{2m-3}$.
Thus an additional small factor $\|v(0)\|_\infty$ in (E9) fails
even in the signed energy derivative.

On the exact graph let $B^2=\sum_{j\ge0}2^j\|P_j q\|_\infty^2$
in $y$. The fixed annular support gives $B(0)^2\lesssim_\kappa
\gamma^2\lambda$. Also $\Theta_y=Q(d\phi)^{-1/2}\partial_y q$,
so the solved time equation gives
$\|\Theta_y(0)\|_6^2\lesssim\|\partial_z h\|_6^2\lesssim_\kappa
\gamma^2\lambda$. In particular the tempting next line
$$
 |E_m'|\ \lesssim_m\ (B^2+\|\Theta_y\|_6^2) E_m \tag{T4}
$$
is false for this symmetric energy. The ratio grows at least as
$c_{m,\kappa}/\gamma$. By continuity the failure persists on an
interval for any proposed constant. This does not test the
covariant energy of [L2-01 (9)](L2-01.md) or an integrated estimate
with a prefactor.

## Uniformity over data and radii

Take $p=0$, so $y=(t,x)$, and $\varepsilon>0$ uniformly small.
For the residual, comparison and height tests $M_0$ is comparable
to $\varepsilon$. The separate restart test has growing $M_0$.

* **Residual.** Take $f_1=\varepsilon R^{-3/2}\psi(Rx)$ for a
  fixed nonzero real Schwartz $\psi$ with Fourier support in two
  reflected small balls where $1<|\xi|<2$ and
  $|\xi_1\rho(\xi)(1-\rho(\xi)^2)|\ge c_\rho>0$.
  Such balls exist by continuity along the first axis. The first
  spatial component of the equation error at zero is
  $\partial_1(J_R^2-I)J_R f_1$. Plancherel gives norm
  $\simeq_\psi\varepsilon R^{-2}$, attaining (L5). It also equals
  $(dq_R)_{01}(0)$, so exact gradient compatibility at finite
  radius fails.
* **Comparison.** With $R'=4R$ take the same scaling but support
  $\widehat\psi$ in $5/2<|\xi|<3$. The first cutoff kills $f_1$,
  the second preserves it. The initial $H^a$ difference has size
  $\simeq_{\psi,a}\varepsilon R^{a-3}$ for $0\le a\le3$.
  This proves sharpness of (L8) at $m=3$. In particular there
  is no uniform convergence in $C H^3$ over this data ball.
* **Restart.** Separately take $f_1=\varepsilon\lambda^{-1/4}
  \chi_0(\lambda x)$, $\chi_0$ nonzero smooth and compactly supported.
  For $a\ge0$, the $H^a$ norm is comparable to
  $\varepsilon\lambda^{a-7/4}$ by the Fourier change of variables
  and $\|\chi_0\|_{\dot H^a}>0$. The $H^{7/4}$ norm stays small
  while $M_0\simeq\varepsilon\lambda^{5/4}$ grows without bound.
  The guaranteed restart time shrinks. No upper bound on the
  actual smooth lifespan follows.

## The prescribed and modified heights

For $F_R$ of (L9) write $D_{R,i}=q_{R,i}-\partial_i F_R$.
There is a sharper estimate on $I_M$,
$$
 \boxed{\displaystyle
 \|D_R(\tau)\|_2\lesssim M_0
        \min(|\tau|R^{-2},|\tau|^{1/2}R^{-5/2}).} \tag{T5}
$$
The upper bound holds on every plane of the construction.
To avoid dividing by the cutoff near its zeros, put
$$
 v_R=q^{\rm in}+\int_0^\tau H^i(q_R)\partial_i J_Rq_R\,d\sigma .
$$
Then $J_Rv_R=q_R$ and $\partial_\tau v_R=H^i(q_R)\partial_iJ_R^2v_R$.
We have $\sup_{I_M}\|v_R\|_{H^3}\lesssim M_0$. Indeed use (E9)'s
quadratic forms for $v_R$ with matrix $\mathsf S(q_R)$. For
$w=\partial_z^\alpha v_R$ twice the principal pairing equals
$$
 \langle w,[\mathsf S(q_R)H^i(q_R),\partial_i J_R^2]w\rangle
$$
by symmetry and skew adjointness. The first moment of the differentiated
kernel is bounded independently of $R$ by scaling. This costs
$C\|\partial_z q_R\|_\infty\|w\|_2^2$. The terms with derivatives
on $H^i$ are exactly $B_\alpha$ from (E7) on $q_R$, since
$J_R^2v_R=J_R q_R$. Their $L^2$ cost is at most
$C\|\partial_z q_R\|_\infty\|v_R\|_{H^3}$. Use (E6) and Gronwall
as in (L4). These differentiations are legitimate at fixed radius
by the defining integral and smooth data.

Set $W_i=(J_R^2-I)\partial_i\int_0^\tau v_{R,0}\,d\sigma$.
Then $D_{R,i}=J_R W_i$ and by the lower rows for $v_R$,
$$
 \|D_{R,i}\|_2^2
 =\langle W_i,(J_R^2-I)(v_{R,i}(\tau)-v_{R,i}(0))\rangle
 \lesssim (|\tau|R^{-2}M_0)(R^{-3}M_0).
$$
The first bound of (L9) gives the other regime.

For a matching lower bound take $p=0$, $M=5^{3/2}\varepsilon$,
$\delta=d_*/2$, $R\ge1$ and $0<s=|\tau|\le T_M$.
Set $a=\eta(1+sR)^{-1/2}$ with a fixed small $\eta>0$.
Choose real Schwartz $f_1$ with $\|f_1\|_2=\varepsilon R^{-3}$
supported in Fourier space on reflected balls in
$R<|\xi|<2R$ where $a/2\le\rho(\xi/R)\le 2a$ and $|\xi_1|\ge R/2$.
These exist by continuity and evenness. The data may depend on
$s,R$, with $\varepsilon\le M_0\le M$ by the support. Write $\Pi$ for their
sharp Fourier projection, used only in $L^2$.
By (E9) at order zero applied to the actual regularized ODE,
$$
 \|q_R\|_{C L^2}\lesssim\|J_R f_1\|_2\simeq A_0:=a\varepsilon R^{-3},
 \qquad \|q_R\|_\infty\lesssim R^{3/2} A_0\lesssim a .
$$
In the constant part of (E5) both cutoffs are small after projection.
In the remainder use the outer small cutoff and
$|H^i(q_R)-H^i(0)|\lesssim |q_R|$. Thus
$$
 \|\Pi\partial_\tau q_R\|_2
 \lesssim a^2 R A_0+a\|q_R\|_\infty R A_0\lesssim a^2 R A_0 .
$$
It follows that $\int_0^\tau\Pi q_{R,0}$ differs from $\tau J_R f_1$
by at most $C s^2 a^2 R A_0\le C\eta^2 s A_0$ in $L^2$.
Fix $\eta$ so this leaves size at least $s A_0/4$.
On these supports $|\xi_1(1-\rho(\xi/R)^2)|\gtrsim R$.
Equation (L9) gives $\|D_{R,1}(\tau)\|_2\gtrsim s R A_0$,
the asserted order in both regimes of (T5).

If spatial compatibility is preferred, a different primitive
$G_R=J_R F_0+\int_0^\tau J_R^2 q_{R,0}\,d\sigma$ gives
$$
 q_R-d_yG_R=((I-J_R^2)q_{R,0},0),\qquad
 \|q_R-d_yG_R\|_{C L^2}\lesssim M_0R^{-3}. \tag{T6}
$$
This follows from the exact lower rows and (L4). The fixed residual
example attains this power at zero. Thus neither primitive generally
has full gradient $q_R$ before taking the limit.
