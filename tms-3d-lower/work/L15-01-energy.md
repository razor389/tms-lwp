# L15-01 · Field increments, translations and a sharp source test

24 December 2026 · [Card](L15.md) · [Conventions](../notes/notation.md)
· [Frame](../tex/frame.tex) · [Sources](../tex/source.tex)

Both (L15.1) and (L15.2) hold on a given smooth graph. The optimal
power for the positive sequence operator is $\theta^{\gamma-\nu_-}$.
For $C_0>0$ the integrated source estimate itself attains this power.
The examples in (E14)–(E17) below test that estimate on exact graphs.
All estimates concern the fixed foliation and either choice of density.

## Setting and quantization

Let $X=(\tau_{\rm phys},z_{\rm phys})$, $m=\operatorname{diag}(-1,1,1,1)$,
$Q(P)=1+m^{-1}(P,P)$. Use a smooth exact solution
$$
 \partial_{X^\alpha}\big(Q(d_X\phi)^{-1/2}m^{\alpha\beta}
                \partial_{X^\beta}\phi\big)=0,\qquad Q(d_X\phi)>0 .
$$
Take $\phi=c_0+p\cdot X+F(C_pX)$, $|p|\le A_1$, $Q_p=Q(p)\ge q_1>0$,
with the slice-preserving chart $y=C_p X=(t,x)$ of frame (1.2).
Set $q=d_yF$, $\ell=C_p^{-T}p$, $P(v)=p+C_p^Tv$ and
$$
 \mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v,\quad
 H_v=\mathbf g_v^{-1},\quad U_v=H_v(\ell+v),\quad
 a_v=Q(P(v))^{-1/2},\quad \varrho_v=Q_p^{-1/2}/a_v .
$$
Write $\mathbf g=\mathbf g_q$, $\mathbf D$ for its connection,
$T=-nH_q\,dt$, $n=(-H_q^{00})^{-1/2}$ and
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$.
Use $dx,dt$ and positive component norms. Suppose
$q\in C(J,H^\infty(\mathbb R^3))$ on a closed $0<|J|\le1$,
$2/3\le\gamma\le3/4$ and $\sup_J E_t\le\varepsilon$,
$E_t=\|q(t)\|_{H^{1+\gamma}}$. Take the common small threshold of
the frame and source modules. All slopes used satisfy
$Q(P(v))\ge Q_p/2$, $-H_v^{00}\ge1/2$.

For $D_x=-\mathrm i\partial_x$, $\mu_l=2^l$, $l\ge0$, put
$\mathsf S_l=\chi(D_x/\mu_l)$, $\mathsf S_{-1}=0$,
$P_l=\mathsf S_l-\mathsf S_{l-1}$, $s_l=\mathsf S_l q$, $q_l=P_lq$.
Here $\chi$ is real, even and smooth, one on the unit ball and
zero outside radius two. Keep $P_0$ on the ball. All products
below are ordinary pointwise products. No paraproduct or
evolution of a modified graph is used. At each time set
$$
 \begin{aligned}
 d_l&=\|q_l\|_\infty,\qquad B^2=\sum_l\mu_l d_l^2,\qquad
 \Lambda_l=\sum_k\min(\mu_l,\mu_k)d_k,\\
 \alpha_l&=\mu_l\|q_l\|_2,\qquad
 \beta_l=\alpha_l+\sum_{\alpha=0}^3\|\partial_\alpha q_l\|_2,\qquad
 [V]_{l,r}=\|V\|_r+\mu_l^{-1}\sum_{\alpha=0}^3\|\partial_\alpha V\|_r .
 \end{aligned}
$$
The superscript $x$ drops the exterior time derivative. All time
derivatives are in increasing graph time, extended by inward limits
at both faces. For a closed $I\subseteq J$, $|I|>0$, set
$$
 b_l(I)=\mu_l\sup_I\|q_l\|_2+
       \sum_{\alpha=0}^3\sup_I\|\partial_\alpha q_l\|_2,\qquad
 \mathcal I(I)=\int_I B^2\,dt,\qquad
 d_v(a)=\sum_{l\ge0}\min(1,a\mu_l)v_l .
$$

## Actual and solved time rows

The trace equation $H_q^{\alpha\beta}\partial_\alpha q_\beta=0$
and $dq=0$ give $\partial_tq=A^i(q)\partial_i q$ with
$$
 A^i_{00}(v)=-2H_v^{0i}/H_v^{00},\quad
 A^i_{0h}(v)=-H_v^{ih}/H_v^{00},\quad
 A^i_{h0}=\delta^i_h,\quad A^i_{hk}=0\quad (h,k=1,2,3).
$$
Thus on a truncation the two expressions differ by
$$
 \partial_t s_l-A^i(s_l)\partial_i s_l
   =[\mathsf S_l,A^i(q)]\partial_i q+
                (A^i(q)-A^i(s_l))\partial_i s_l .                 \tag{E1}
$$
In the commutator, an input $k>l$ and $C=A^i(q)$ give
$$
 [\mathsf S_l,C]\partial_i q_k
   =\partial_i\mathsf S_l(Cq_k)-\mathsf S_l((\partial_i C)q_k)
       -C\partial_i\mathsf S_l q_k .
$$
The three $L^\infty$ costs together are at most
$C_*\mu_l(1+E_t)d_k$. Indeed the differentiated kernel has
$L^1$ norm $O(\mu_l)$, the undifferentiated kernel has
$L^{3/2}$ norm $O(\mu_l)$ and
$$
 \|\partial_x C\|_3+\sum_k d_k
 \lesssim \sum_k\mu_k^{1/2-\gamma}\mu_k^{1+\gamma}\|q_k\|_2
 \lesssim E_t .
$$
This is three-dimensional Bernstein and finite overlap followed
by Cauchy–Schwarz. For $k\le l$ the input derivative costs
$C_*\mu_k d_k$. The last term in (E1) costs
$C_*\sum_{k>l}d_k\sum_{r\le l}\mu_r d_r$. Thus
$\|\partial_{t,x}s_l\|_\infty\lesssim\Lambda_l
\lesssim\min(\mu_l E_t,\sqrt{\mu_l}B)$, including high inputs
returning to the ball. The second bound follows from
$\sum_k\min(\mu_l,\mu_k)^2/\mu_k\lesssim\mu_l$.

Use the full frame of frame Lemma 1. In its notation
$Y_{-1}=I_4$, $Y_l=(I_4-U_{s_l}\otimes q_l)Y_{l-1}$,
$G_l=Y_l^T\mathbf g_{s_l}Y_l$ and $e^{(l)}=Y_l(m^{-1}G_l)^{-1/2}$
with the series at $I_4$. The limit $e$ is future oriented with
$e_0$ allowed to differ from $T$. Use the **actual** time derivative
in $K_{\alpha,l}=\mathbf D_\alpha^{s_l}e^{(l)}$. For a multiplier
$Z$ write $Y=\varrho_q Z$. Then
$$
 \varrho_q^{-1}\mathbf D_\alpha Y
 =\partial_\alpha Z+U_q\,(\partial_\alpha q)(Z)
      +(\partial_\alpha q)(U_q)Z
$$
by differentiation of the determinant. The deformation tensor
retains only the symmetric part after lowering the vector index.
The curl requires all entries of $K$. Frame Lemma 1 supplies
$\|\mathbf D e\|_\infty+\sup_l\|K_l\|_\infty\lesssim B^2$
for every column and hence for every constant combination by
linearity. Its absolute frequency sum uses
$d_l\Lambda_l=c_l\sum_k2^{-|l-k|/2}c_k$ with
$c_k=\sqrt{\mu_k}d_k$. Cauchy–Schwarz on each diagonal gives
$\sum_l d_l\Lambda_l\lesssim B^2$.

In the algebraic form put $V_l=A^i(s_l)\partial_i s_l$,
$\Theta^{[l]}_{i\beta}=a_{s_l}\partial_i(s_l)_\beta$,
$\Theta^{[l]}_{0\beta}=a_{s_l}(V_l)_\beta$ and
$w^{[l]}_{ab}=\Theta^{[l]}(e_a^{(l)},e_b^{(l)})$.
Both $V_{-1}$ and $w^{[-1]}$ vanish. The exact limits are
$\partial_t q$ and $w_{ab}=\Theta(e_a,e_b)$ with
$\Theta=a_q\partial q$ for the upward normal.
For the exact sources put
$$
 \begin{aligned}
 M_{ca,b}&=\Theta(\mathbf D_{e_c}e_a,e_b)
             +\Theta(e_a,\mathbf D_{e_c}e_b),\\
 \mathcal S&=\left(-M_{00,b}+\sum_{i=1}^3 M_{ii,b},
                      M_{ca,b}-M_{ac,b}\right),\qquad
 F_{\rm src}\in\{\mathcal S,\varrho_q\mathcal S\}.
 \end{aligned}                                                   \tag{E2}
$$
At cutoff $l$ use $\Theta^{[l]}$, $e^{(l)}$ and
$(e_c^{(l)})^\alpha K_{\alpha,l}$ in (E2), with density $1$ or
$\varrho_{s_l}$ before differencing. Write $\Delta_l$ for successive
differences and set the preceding source to zero at $l=0$.
The differentiated source lemma gives
$[\Delta_l F_{\rm src}]_{l,2}\lesssim B^2\beta_l$ and
$[\Delta_l F_{\rm src}]^x_{l,2}\lesssim B^2\alpha_l$.
Its two time derivatives of $s_l$ occur in differentiating $K_l$.
In the field calculation the exterior time derivative is
$$
 \partial_t V_l=dA^i(s_l)[\mathsf S_l\partial_t q]\,\partial_i s_l
                 +A^i(s_l)\partial_i\mathsf S_l\partial_t q .
$$

## Field increments

Take $W_l$ equal to $w^{[l]}$ or $V_l$. Each has the form
$W_l=C^i(s_l,Y_l)\partial_i s_l$ with smooth bounded coefficients
on the common neighborhood. For the field this follows by
contracting both frame columns into the solved form.
Abbreviate $M=\mu_l$, $r_l=\beta_l$ in full brackets and
$r_l=\alpha_l$ in spatial brackets. For $k=l,l-1$ the pair
estimates of the source module give
$$
 [s_k]_{l,\infty}+[Y_k]_{l,\infty}\lesssim1,\quad
 [\partial_x s_k]_{l,\infty}\lesssim\Lambda_l,\quad
 [q_l]_{l,2}\lesssim r_l/M,\quad [\partial_x q_l]_{l,2}\lesssim r_l .
$$
For example $\|\partial_i\partial_t q_l\|_2\lesssim M\|\partial_tq_l\|_2$
since the **spatial** cutoff commutes with $\partial_t$. The last
step $\Delta_l Y=-(U_{s_l}\otimes q_l)Y_{l-1}$ gives
$[\Delta_lY]_{l,2}\lesssim r_l/M$. Integrate the differential of
$C^i$ on the segment of the two pairs $(s_k,Y_k)$.
A derivative on that differential costs $O(M)$ in supremum,
and a derivative on the increment is covered by its bracket.
Thus $[\Delta_l C^i]_{l,2}\lesssim r_l/M$ and
$[C^i_l]_{l,\infty}\lesssim1$. Now
$$
 \begin{aligned}
 \Delta_l W&=C^i_l\partial_iq_l+
                      \Delta_l C^i\,\partial_i s_{l-1},\\
 [\Delta_l W]_{l,2}&\lesssim\beta_l(1+\Lambda_l/M)\lesssim\beta_l,
 &[\Delta_l W]^x_{l,2}&\lesssim\alpha_l .
 \end{aligned}                                                   \tag{E3}
$$
On each smooth graph $q$ and $\partial_t q$ belong to
$C(J,H^\infty)$ by the solved equation. Thus $\beta_l$ decays
faster than any power uniformly on $J$ and $B$ is bounded there.
The estimates imply absolute convergence through one derivative
in $C(J,L^2)$, with limits given by smooth frame convergence.
Higher norms enter this justification of convergence alone.

**Exact test for the time input.** If a pure time tilt
$\ell=(\sigma,0,0,0)$, $\sigma\ne0$, is admissible, take the data
of frame §3.2, $F_1=V=A\psi(x)\cos(\lambda x_1)$,
$F_0=V/\lambda$, $\psi(0)=1$ with Fourier support in the ball of
radius $1/4$, $A=c\lambda^{-1-\gamma}$, $c>0$ small.
The frame construction of §3.1 gives a smooth exact graph on either
side. At the face $s_0=0$, yet the time component obeys
$$
 \partial_t(s_0)_{\rm t}
   =2\sigma\lambda A^2\psi^2+O_{L^\infty}(A^2/\lambda+\lambda A^3).
$$
This follows from projecting
$\lambda^{-1}\Delta V+(2\sigma/\lambda)
(|\partial_x V|^2-V\Delta V)+O(\lambda A^3)$.
It is a nonzero $L^2$ function for large $\lambda$. Since the
solved form vanishes and $e^{(0)}=I_4$ there,
$\partial_t w^{[0]}_{i0}=a_{v=0}\partial_i\partial_t(s_0)_{\rm t}$
is nonzero for some $i$. This disproves the full bracket estimate
with $\alpha_0=0$ in place of $\beta_0$.

## Translations and chord averages

For $0<a\le1$, fix $h=(\tau,z)$ with $|h|\le C_0a$.
Write $I_\tau=I\cap(I-\tau)$ and
$\delta_h U(t,x)=U(t+\tau,x+z)-U(t,x)$.
An empty intersection contributes zero. For each increment $U_l$
of a field or source, when $a\mu_l\le1$ use
$$
 \delta_h U_l(t,x)
 =\int_0^1 (\tau\partial_t+z\cdot\partial_x)U_l(t+s\tau,x+sz)\,ds .
$$
For both signs of $\tau$, $I_\tau+s\tau\subset I$ by convexity,
and the change of time variable has Jacobian one. Translation in
$x$ is isometric. When $a\mu_l>1$, bound both endpoint values.
These arguments include singleton intersections for the field
supremum. Apply (E3) with $\beta_l\le b_l(I)$ to the field,
and integrate the source increment at fixed $h$ before summing.
Taking the displacement supremum last gives
$$
 \begin{aligned}
 \sup_{|h|\le C_0 a}\sup_{I_\tau}\|\delta_h w\|_2
 &\lesssim_{C_0}d_{b(I)}(a),\\
 \mathcal D_I(a)=\sup_{|h|\le C_0a}
       \int_{I_\tau}\|\delta_h F_{\rm src}(t)\|_2\,dt
 &\lesssim_{C_0}\int_I B(t)^2 d_{\beta(t)}(a)\,dt
 \le\mathcal I(I)d_{b(I)}(a).
 \end{aligned}                                                    \tag{E4}
$$
One may first use finite telescoping sums and pass by convergence.

For the later chord calculation, consider any kernel averaging
against $\delta_h$ on $I_\tau$ with absolute bound
$C a^{-4}\mathbf1_{|h|\le C_0a}$ in $dh=d\tau\,dz$.
For fixed $h$ use (E4) and then integrate in $h$. The volume
cost is $O_{C_0}(a^4)$, so the source average costs at most
$C'\mathcal D_I(a)$ in $L^1_tL^2_x$. For a commuted kernel with
an additional factor
$$
 B(t)^2+B(t+\tau)^2+
          a^{-1}\int_{I\cap[t-C_0 a,t+C_0 a]} B(s)^2\,ds            \tag{E5}
$$
the field supremum suffices. The integral of (E5) on $I_\tau$
is at most $(2+2C_0)\mathcal I(I)$ by translation and Fubini.
This gives cost $C'\mathcal I(I)d_{b(I)}(a)$. The kernel bounds
and cancellation needed to write these differences remain to
be proved in the chord module. The argument applies separately
to either time orientation without a frequency-dependent partition.

**Order test.** For an abstract increment on $I=[0,1]$ take
$U_l=\psi_*(\mu_l(t-1/2))f_*(x)$ with $\psi_*$ smooth, supported
in $(-1,1)$ and equal to one at zero, $\|f_*\|_2=1$ and
$f_*$ Schwartz. Then $\int_I[U_l]_{l,2}\,dt\lesssim\mu_l^{-1}$.
For fixed $0<C_0 a<1/4$, taking $\tau=1/2-t$ for each
$\mu_l^{-1}<|t-1/2|<C_0a$ gives
$\int_I\sup_{|h|\le C_0a,\ t\in I_\tau}\|\delta_h U_l(t)\|_2\,dt
\gtrsim C_0a$ for large $l$. Thus the integrated bracket alone
cannot pay for this exchange. This test is a scalar example.

## Spatial outputs and weighted summation

For a spatial output $P_j$, any increment $U_l$ satisfies
$$
 \|P_j U_l\|_2\lesssim
   \min(1,\mu_l/\mu_j)[U_l]^x_{l,2}.                             \tag{E6}
$$
Use $L^2$ boundedness for $j\le l$, including the ball. For
$j>l$ use $|\xi|\ge\mu_j/2$ on the output and Plancherel.
No annular support or orthogonality of the nonlinear increments
is used. Applying (E6) to the two arrays in (E3) and to the
source gives on one slice
$$
 \begin{aligned}
 \beta_j+\|P_jw\|_2&\lesssim d_{\alpha(t)}(1/\mu_j),\\
 \|P_j F_{\rm src}\|_2&\lesssim B^2 d_{\alpha(t)}(1/\mu_j).
 \end{aligned}                                                    \tag{E7}
$$
Indeed $\|\partial_tq_j\|_2=\|P_j\sum_l\Delta_l V\|_2$ and
the spatial derivatives cost $O(\alpha_j)$. This recovers the
full time input after projection without solving at a cutoff.

Take fixed $0<\omega_j\le1$ with
$\omega_j/\omega_l\le 2^{\nu_+(j-l)_++\nu_-(l-j)_+}$,
$\nu_\pm\ge0$. Set $p_+=1-\gamma-\nu_+$, $p_-=\gamma-\nu_-$,
$\kappa=\min(p_+,p_-)>0$ and
$\|v\|_{\gamma,\omega}=\|(\omega_l\mu_l^\gamma v_l)_l\|_{\ell^2}$.
For $0<\theta\le1$ and $v_l\ge0$ the positive matrix for
$d_v(\theta/\mu_j)$ on weighted inputs is bounded by
$$
 \frac{\omega_j\mu_j^\gamma}{\omega_l\mu_l^\gamma}
      \min(1,\theta 2^{l-j})
 \le
 \begin{cases}
   \theta 2^{-p_+(j-l)},& j\ge l,\\
   \min(\theta 2^{(1-p_-)(l-j)},2^{-p_-(l-j)}),& j<l .
 \end{cases}                                                      \tag{E8}
$$
The first row sums over differences to
$\theta/(1-2^{-p_+})$. Split the second row at
$l-j=\log_2(1/\theta)$, using $1-p_-\ge1/4$. The two geometric
sums cost at most $C_\kappa\theta^{p_-}$. Extend inputs by zero
at negative indices and sum the $\ell^2$ norms on diagonals.
Thus
$$
 \|(d_v(\theta/\mu_j))_j\|_{\gamma,\omega}
 \lesssim_\kappa\theta^{p_-}\|v\|_{\gamma,\omega}.                \tag{E9}
$$
No lower bound on the weights enters. With
$E_{\gamma,\omega}(t)=\|\alpha(t)\|_{\gamma,\omega}$, (E7)
and (E9) at $\theta=1$ prove
$$
 \begin{aligned}
 \|\beta(t)\|_{\gamma,\omega}&\lesssim_\kappa E_{\gamma,\omega}(t),\\
 \|(\|P_j F_{\rm src}(t)\|_2)_j\|_{\gamma,\omega}
 &\lesssim_\kappa B(t)^2 E_{\gamma,\omega}(t).
 \end{aligned}                                                    \tag{E10}
$$
Apply Minkowski to the middle bound in (E4) and then (E9)–(E10).
This proves
$$
 \|(\mathcal D_I(\theta/\mu_j))_j\|_{\gamma,\omega}
 \lesssim_{\kappa,C_0}\theta^{p_-}\int_I B(t)^2
                               E_{\gamma,\omega}(t)\,dt .         \tag{E11}
$$
The other route through (E4) costs
$C_{\kappa,C_0}\theta^{p_-}\mathcal I(I)\|b(I)\|_{\gamma,\omega}$.
For the field supremum the analogous bound omits $\mathcal I(I)$.
Separate block suprema cannot be replaced by a single supremum
by sequence calculus. For $1\le l\le K$ let
$v_l(t)=\mu_l^{-\gamma}\psi_l(t)$ with smooth unit-height bumps
on disjoint time windows, zero otherwise. With unit weights the
supremum of the slice norms is one and the norm of the separate
suprema is $\sqrt K$. This is a sequence test. Propagation of
$\|b(I)\|_{\gamma,\omega}$ on a graph is a separate argument.

**Positive sequence tests.** Take $\omega_l=2^{-\nu_- l}$ and a
single unit weighted input at $l=k$. At $j=0$, $\theta=2^{-k}$
the output is exactly $\theta^{p_-}$. At $p_-=0$, $\theta=1$
this input gives one on each $0\le j\le k$. At $p_+=0$ use
$\omega_l=2^{-\nu_+(k-l)_+}$, a single unit weighted input at
$l=0$ and $\theta=1$. Again each $0\le j\le k$ gives one.
Thus either zero gap rules out uniform boundedness of (E9).

## Exact test for the integrated differences

Here assume $C_0>0$ and fix any admissible plane. We test (E11)
independently of the positive sequence matrix. Let $\mathbf u_i$
denote the standard spatial coordinate vectors, $\lambda=2^k$,
$k\ge3$. Take a real even Schwartz function $\psi$ with
$\psi(0)=1$ and Fourier support in $|\xi|<1$. For fixed small
$0<\epsilon<1/8$ set
$$
 \begin{aligned}
 f(y')&=\psi(\epsilon y')(\sin y'_1-\cos y'_2),\qquad
 r=\partial_{y'}f,\qquad W=\partial^2_{y'}f,\qquad y'=\lambda x,\\
 F(0,x)&=A\lambda^{-1} f(\lambda x),\qquad
 \partial_tF(0,x)=0,\qquad A=\eta\lambda^{1/2-\gamma}.
 \end{aligned}                                                    \tag{E12}
$$
The slope has $H^{1+\gamma}$ norm at most $C_\epsilon\eta$
and support in $|\xi|\le2\lambda$ in Fourier space. Choose
$\eta>0$ small after $\epsilon$. Frame §3.1 gives a smooth exact
graph with the required small bound on either side of this face.
Only a positive short interval is needed.

At the face $q=A(0,r)$. In the $y'$ variables the Fourier support
lies in four $\epsilon$-balls around $\pm\mathbf u_1,\pm\mathbf u_2$
and the Fourier $L^1$ norms of $r,W$ are bounded independently of
$\epsilon$. On the unit sphere the scaled $k$ multiplier is one
and the others vanish. Only $k-1,k,k+1$ can occur. The multiplier
mean value bound therefore gives
$$
 q_k=q+O_{C^1_{y'}}(\epsilon A),\qquad
 \sum_{l\ne k}\|q_l\|_{C^1_{y'}}\lesssim\epsilon A,\qquad
 B^2\lesssim\lambda A^2 .
$$
In particular $Y_l,e^{(l)}=I_4+O(A)$ on this face by the finite
products and smooth normalization. Regard spatial vectors as
having zero time component. Write $W_i$ for row $i$ of $W$,
$a_*=a_{v=0}=Q_p^{-1/2}$. For spatial $i$ the unnormalized
connection recurrence of frame (2.8) reads, with $v=s_l$,
$v_-=s_{l-1}$,
$$
 D_{i,l}=(I_4-U_v\otimes q_l)D_{i,l-1}
   +\big[a_{v_-}^2(H_v q_l)\otimes\partial_i v_-
        -a_v^2(H_v\partial_i v)\otimes q_l\big]Y_{l-1}.
$$
The steps other than $k$ cost $O(\epsilon\lambda A^2)$ in
the additive term. At $k$, $\partial_i v_-=O(\epsilon\lambda A)$,
$H_v=m^{-1}+O(A)$ and $\partial_i v=\lambda A W_i+O(\epsilon\lambda A)$.
Taking the limit gives $D_i=-a_*^2\lambda A^2 W_i\otimes r+
O(\lambda A^2(\epsilon+A))$. Metric compatibility and the
differential $dC_m[H]=-\tfrac12m^{-1}H$ of the Gram normalization
give
$$
 \begin{aligned}
 K_i&=D_i-\tfrac12m^{-1}(D_i^Tm+mD_i)+O(\lambda A^3),\\
 \mathbf D_{e_i}e_a
 &=\tfrac12a_*^2\lambda A^2(r W_{ia}-W_i r_a)
                         +O(\lambda A^2(\epsilon+A)),\quad a=1,2,3 .
 \end{aligned}                                                    \tag{E13}
$$
In the second line the mixed contribution
$(e_i)^0 \mathbf D_{\partial_t}e_a$ uses
$\|\mathbf D_{\partial_t} e\|_\infty\lesssim B^2$.
In particular a time or spatial tilt does not affect the
leading skew term beyond $a_*$. The solved equation gives
$|\Theta|\lesssim\lambda A$ and its spatial entries equal
$a_*\lambda A W_{ih}+O(\lambda A^2)$.

At $y'=0$ and $\pi\mathbf u_1$ respectively, evenness gives
$r=\pm\mathbf u_1+O(\epsilon^2)$ and
$W=\mathbf u_2\otimes\mathbf u_2+O(\epsilon^2)$.
In (E13) the leading $\mathbf D_{e_1}e_2$ vanishes, while
$\mathbf D_{e_2}e_1$ has leading value
$\mp a_*^2\lambda A^2\mathbf u_2/2$.
The second slot $\Theta(e_1,\mathbf D_{e_2}e_2)$ vanishes to
leading order there. Consequently
$$
 M_{12,2}-M_{21,2}
   =\pm\tfrac12 a_*^3\lambda^2 A^3+
                   O\big(\lambda^2 A^3(\epsilon+A)\big).         \tag{E14}
$$
The same leading values hold with $\varrho_q=1+O(A)$.
The error estimates above are uniform in $y'$, and $r,W$ are
uniformly Lipschitz there by the Fourier support and $L^1$ bounds.
Choose $\epsilon,\eta$ and then a fixed radius small enough that
the signs and a fixed fraction of each size persist on balls
around the two points. With $h=(0,\pi\mathbf u_1/\lambda)$,
integration on the first rescaled ball gives
$$
 \|\delta_h F_{\rm src}(0)\|_2\gtrsim \lambda^{1/2} A^3 .        \tag{E15}
$$
This uses column $b=2$ or the array of all columns.

Take $\omega_l=2^{-\nu_- l}$ and $0\le p_-=\gamma-\nu_-<1$.
The three occupied blocks give
$B(0)^2E_{\gamma,\omega}(0)\lesssim_\epsilon
 A^3\lambda^{1/2+p_-}$. By continuity the lower bound (E15)
and this upper bound hold up to fixed factors on some closed
$I$ of positive length at the face, possibly shrinking with $k$.
Put $c_*=\max(1,\pi/C_0)$ and $\theta=c_*/\lambda\le1$ for
large $k$. At output $j=0$ this gives
$$
 \mathcal D_I(\theta)\gtrsim |I| A^3\lambda^{1/2}
   \gtrsim_{\epsilon,C_0}\theta^{p_-}
                  \int_I B(t)^2E_{\gamma,\omega}(t)\,dt .       \tag{E16}
$$
Hence (E11) cannot have a larger power. At $p_-=0$ take
$\theta=1$. The same displacement is allowed at every
$0\le j\le k-\lceil\log_2 c_*\rceil$, with weighted factor one
on each. This disproves the corresponding zero-gap version of
(E11) by a factor of order $\sqrt k$.

For $p_+=0$ fix one smooth graph with (E15) and take $\theta=1$,
$\omega_l=2^{-(1-\gamma)(K-l)_+}$. The nonzero translation implies
$\|\partial_1 F_{\rm src}(0)\|_2>0$. Smoothness gives a fixed
interval $I$ on which this norm is bounded below and
$\|\partial_1^2F_{\rm src}\|_2$ is bounded above. Taylor expansion
with shifts $c\,2^{-j}\mathbf u_1$, $0<c\le C_0$ fixed, yields
$\mathcal D_I(2^{-j})\gtrsim |I|\,2^{-j}$ for all $j\ge j_*$.
Now $\omega_j\mu_j^\gamma=2^{-(1-\gamma)K}\mu_j$ for $j\le K$
and the right side majorizes this weight for $j>K$. Therefore
$$
 \begin{aligned}
 \|(\mathcal D_I(2^{-j}))_j\|_{\gamma,\omega}
 &\gtrsim \sqrt{K-j_*+1}\,|I|\,2^{-(1-\gamma)K},\\
 \int_I B^2 E_{\gamma,\omega}\,dt
 &\lesssim 2^{-(1-\gamma)K}\int_I B^2\|q\|_{H^2}\,dt .
 \end{aligned}                                                    \tag{E17}
$$
Sending $K\to\infty$ disproves uniformity in (E11) at that gap.
The higher norms in this last test are finite on one fixed graph.
These examples test translations. They do not determine optimal
weight ranges for the spatial projections in (E10).

## Scope and comparison

The positive estimates are uniform for smooth exact approximants
under the stated bounds, including both endpoints in $\gamma$,
all planes, faces, subintervals and truncation levels. Constants
use $A_1,q_1,\chi$ and where indicated $C_0$ and a positive
lower bound for $\kappa$. There is no smallness requirement on
$\mathcal I(I)$. The estimates impose no propagation assumption.
The first separate task for the current and reconstruction is to
control the sequence of block suprema from a trace, ultimately
$\|b(I)\|_{\gamma,\omega}\lesssim_\kappa
 e^{C_\kappa\mathcal I(I)}E_{\gamma,\omega}(t_0)$ for a face $t_0$.
No construction or endpoint well-posedness follows here.

The derivation uses the frame and source manuscripts. Comparing
afterward, (E3)–(E4) agree with L0-02 and L0-04, (E9) at unit
weights recovers L0-04 (8), and (E5) gives exactly the order
needed for the conditional kernel use in L2-04 (5)–(6).
The kernel of L2-04 before (9) is (E8) at $\theta=1$.
No propagation step of that note is an input. The sharp source
test above is a separate calculation pending independent review.

| Local version | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L15.md) | (L15.1)–(L15.2) | 6F7706F66371 |
| [Frame](../tex/frame.tex) | lem:frame, eq:frame-recurrence, eq:frame-normalization, §§3.1–3.2 | B24472725A08 |
| [Source](../tex/source.tex) | eq:src-solved, eq:src-slots, eq:src-form, eq:src-pair, eq:src-main | 002E316EA05A |
| [Parent energy](../../notes/energy.md) | F0, weighted derivative comparison | A666B27E3CDD |
| [L0 energy](L0-02-energy.md) | (E1), (E11)–(E13) | 69B891CCC577 |
| [L0 result](L0-04-result.md) | (7)–(9) | D3AA92EC7352 |
| [L2 result](L2-04-result.md) | (5)–(6), summation before (9) | D13B131FD99B |
