# L38-01 · A one-form for vertical variations

26 December 2026 · [Question](L38.md) · Independent calculation for review

In the strict range the calculation below gives (L38.1) with
the stronger $X_\gamma$ on the left. The constants are uniform
at the card's smallness scale. At equality it gives the analogous
estimate with a weight on **both** traces and paths, and all
unweighted orders strictly between zero and $\gamma$. The
unweighted estimate at $\gamma=2/3$ remains unresolved here.

## 1. Slopes, derivatives and the target

Use L38's plane and exact graph, $|p|\le A_1$, $Q_p\ge q_1>0$,
$Q(p+C_p^T q)\ge3Q_p/4$, in the L13 plane chart with unchanged
slices. Put $\gamma=r-1\in[2/3,3/4]$, $\Delta=\gamma-2/3$,
$\varepsilon_*=1$ at equality and $\sqrt\Delta$ otherwise.
Use $I=[-1,1]$, $J=[0,1]$ or $[-1,0]$ with data face zero, positive
$dt,dx$ norms and $\partial=\partial_{t,x}$ in increasing time.
Here $H=\mathbf g^{-1}$, $T=-nHdt$, $\partial_t=nT+n^2H^{0i}\partial_i$
and $dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g$,
$\varrho=a_0/a_q$, $a_0=Q_p^{-1/2}$.

Use the spatial multipliers $\mathsf S_j=\chi(-\mathrm i\partial_x/\mu_j)$,
$\mu_j=2^j$, $P_j=\mathsf S_j-\mathsf S_{j-1}$ with the L13 cutoff,
$\mathsf S_{-1}=0$ and ball $j=0$. For nonnegative sequences set
$$
 \begin{aligned}
 \mathcal N(f)&=\|(\mu_j^\gamma f_j)_j\|_2+
      1_{\{\Delta=0\}}\|(\sqrt{1+j}\,\mu_j^\gamma f_j)_j\|_6,\\
 D_j(f)&=\sum_{l\ge0}\min(1,\mu_l/\mu_j)f_l,\qquad
 |z|_J=\mathcal N((\sup_J\|P_j z\|_2)_j).
 \end{aligned}                                                     \tag{1}
$$
The first two norms are sequence norms. A singleton uses the same
definition. We seek
$$
 |z|_J\lesssim |z|_{\{0\}},\qquad z=dv\quad\text{or}\quad z=q^1-q^0 .
                                                                    \tag{2}
$$
All constants below are uniform in $\gamma$, higher smooth norms,
both time directions and cutoffs unless indicated. Use a sufficiently
small fixed $c$ in $A_r(q(0))\le c\varepsilon_*$. For
$q_l=P_lq$, $s_l=\mathsf S_lq$, $d_l=\|q_l(t)\|_\infty$ write
$$
 \begin{aligned}
 b_l&=\mu_l\sup_J\|q_l\|_2+\sum_\alpha\sup_J\|\partial_\alpha q_l\|_2,
 &B^2&=\sum_l\mu_l d_l^2,\qquad \Lambda_j=\sum_l\min(\mu_j,\mu_l)d_l,\\
 E_*&=\mathcal N(b)\lesssim c\varepsilon_*,
 &b_*&=\|B\|_{L^2(J)}\lesssim c+c^3 .
 \end{aligned}                                                     \tag{3}
$$
Indeed L27 and L25 eq:cnt-prop apply on each half, since the
mass bound is $O(c^2+c^6)$. For the weighted bound use
$b_j\le D_j(b)$ in that equation and convolve the squared
weighted envelopes in $\ell^3$. Throughout, $\mathcal N(D(f))\lesssim
\mathcal N(f)$ by Young with $2^{-(1-\gamma)(j-l)}$ for $l\le j$,
$2^{-\gamma(l-j)}$ for $l>j$, and at most $\sqrt{1+|j-l|}$
extra. No exchange of a supremum and square sum is used.

### A raw commutator

First take the homogeneous vertical equation. Put
$A=a_q H$, $\pi=-A^{0\beta}z_\beta$. Then
$\partial_t\pi=\partial_i(A^{i\beta}z_\beta)$,
$\partial_t z_i=\partial_i z_{\rm t}$. With
$[P_j,A]z=P_j(Az)-A P_jz$,
$$
 \begin{aligned}
 L_q P_j v&=-\partial_t ([P_j,A^{0\beta}]z_\beta)
             -\partial_i([P_j,A^{i\beta}]z_\beta),\\
 P_j\pi&=-A^{0\beta}P_jz_\beta-[P_j,A^{0\beta}]z_\beta,\\
 \partial_t ([P_j,A]z)&=[P_j,dA_q[\partial_tq]]z+[P_j,A]\partial_t z .
 \end{aligned}                                                     \tag{4}
$$
Here $\partial_t z=\mathsf A^i(q)\partial_i z+
d\mathsf A^i_q[z]\partial_i q$ by differentiating L14 eq:src-solved,
including the mixed shift. In (4) the derivative with respect to
the slope is
$$
 dA_q[h]=-a_q\big(h(U_q)H+(Hh)\otimes U_q+U_q\otimes(Hh)\big),
 \qquad U_q=H(\ell+q),\qquad \ell=C_p^{-T}p .
$$
For $l<j-4$, $k=j+O(1)$, the spatial
kernel formula for $[P_j,P_l A]\partial_i z_k$ costs
$C\mu_j^{-1}\|\partial_x P_l A\|_\infty\mu_k\|z_k\|_2$.
The raw derivative sum already allows $\sqrt{\mu_j}B$ since
$\|\partial_x P_l A\|_\infty\lesssim\Lambda_l$
by L14's single derivative bound. L28's strong source estimate
does not pay this factor. Likewise, writing $Z=a_qv$,
$\mathcal V=\Theta_{\alpha\beta}\Theta^{\alpha\beta}$ signed,
L28 gives $\square_{\mathbf g} Z=-\mathcal V Z$.
Putting two comparable high factors $\Theta$ in $L^4_tL^4_x$
using L25 eq:cnt-finite and a unit ball $Z$ in $L^\infty_{t,x}$
costs $\mu_j^{7/6-\gamma}(\mu_j^\gamma D_j(b))^2\|P_0Z\|_\infty$
after an output weight $\mu_j^\gamma$ at that scale.
Neither majorant proves failure of (2).

## 2. Removing the potential

Use the fixed ambient metric $\bar m=m+dw^2$ and the tangent
map $\mathcal E_s h=(C_p^{-1}h,(\ell+s)(h))$,
$\ell=C_p^{-T}p$. The upward unit normal is
$\nu_s=a_s(-m^{-1}(p+C_p^Ts),1)$. All products below are
pointwise **after** the displayed spatial projections. Choose
one constant in $v$ so $v(t)\in L^6$ as in L28 §3.
Initially work with smooth $z\in C(J,H^\infty)$. Put $v_j=P_jv$,
$z_j=P_jz$. Define ambient vectors $Y^{[j]}=(C_p^{-1}\xi_j,h_j)$,
starting at zero at index $-1$, by
$$
 \eta_j=a_{s_j}(v_j+q_j(\xi_{j-1})),\qquad
 Y^{[j]}=Y^{[j-1]}+\eta_j\nu_{s_j}.                                  \tag{5}
$$
Then $h_j-(\ell+s_j)(\xi_j)=\mathsf S_jv$ by taking the
new normal component. This is an auxiliary field along the
same immersion. In particular its limit $Y=\mathcal E_q X+Z\nu_q$
has $Z=a_qv$. Define
$$
 \begin{aligned}
 W_\alpha&=\bar m(\partial_\alpha Y,\nu_q)
        =a_q(z_\alpha+\partial_\alpha q(\xi))
        =\partial_\alpha Z+\Theta_{\alpha\beta}X^\beta,\\
 R_{\alpha\beta}^{[j]}&=\bar m(\partial_\alpha Y^{[j]},
                                      \mathcal E_{s_j,\beta}),\qquad
 R_{\alpha\beta}=\mathbf D_\alpha X_\beta-Z\Theta_{\alpha\beta},\\
 \Delta_j R_{\alpha\beta}&=
       q_{j,\beta}\partial_\alpha h_{j-1}
                   -a_{s_j}\eta_j\partial_\alpha s_{j,\beta}.
 \end{aligned}                                                     \tag{6}
$$
Here $\xi=\lim_j\xi_j$, $X$ denotes the tangent component locally,
$\mathcal E_{s,\beta}$ the coordinate column, and $\Delta_j$
differences two successive approximants. The last line follows
by differentiating (5), since $\partial_\alpha\eta_j$ multiplies
a normal and the old tangent column changes vertically.
In this line **both** time rows of $s_j$ and $h_{j-1}$ are actual
derivatives. Smooth convergence at fixed graph and variation follows
by iterating (5) after differentiation. Every increment contains a
rapidly decreasing high block $v_j,q_j$ or one of their derivatives,
and $\prod(1+C d_j)$ is bounded. The ball uses a bounded $v_0$.

By L28 Lemma 2, Codazzi and the trace equation,
$$
 \mathbf D^\alpha W_\alpha=\Theta^{\alpha\beta}R_{\alpha\beta},
 \qquad
 dW_{\alpha\beta}=\Theta_\beta{}^\nu R_{\alpha\nu}
                              -\Theta_\alpha{}^\nu R_{\beta\nu}.      \tag{7}
$$
Indeed the divergence of $\Theta(\cdot,X)$ adds
$\Theta^{\alpha\beta}R_{\alpha\beta}+\mathcal V Z$ and the
two $Z\Theta^2$ terms in the curl cancel. A forced equation
would add $L_qv$ in the first line and change the solved time
row of $z$. We use (7) only for homogeneous waves.

Use the **full** L13 frame $e$ and $w_a=W(e_a)$. The scalar
source $\mathcal S=(m^{ca}e_c w_a,e_c w_a-e_a w_c)$ equals
the trace and curl of (7) in the frame plus, respectively,
$m^{ca}W(\mathbf D_{e_c}e_a)$ and $W([e_c,e_a])$.
The symmetric deformation bound in a multiplier current would
omit skew terms here. The quantization of the frame is L13
eq:frame-definition, including the left factor
$I-U_{s_j}\otimes q_j$ before Gram normalization.

## 3. Differentiated increments

Let $\mathfrak z_j=\sup_J\|z_j\|_2$, $M=\mathcal N(\mathfrak z)$, and put
$$
 \begin{aligned}
 C(t)&=\|(\mu_j^{-1/2}\|z_j(t)\|_\infty)_j\|_{\ell^2}
                +(1+B(t))M,\qquad
 f_j=D_j(\mathfrak z)+M b_j,\\
 [V]_{j,p'}&=\|V\|_{p'}+\mu_j^{-1}\sum_\alpha
                                     \|\partial_\alpha V\|_{p'} .
 \end{aligned}
$$
For $w^{[j]}$ use (6)'s first coordinate
expression with $a_{s_j},\mathsf S_j z,\xi_j,e^{(j)}$,
replacing $\partial q$ by $\mathsf P^{[j]}=(\mathsf A^i(s_j)\partial_i s_j,
\partial_x s_j)$ as in L14 eq:src-form. For $\mathcal S^{[j]}$
use (7) and the frame terms with the same replacements,
$R^{[j]}$ as defined, and $K_j=\mathbf D^{s_j}e^{(j)}$.
The connection uses the actual $\partial_t s_j$. Set the field
and sources zero at $-1$. For every fixed smooth coefficient
$G=G(q,e)$ on the small neighborhood, including $1,\varrho$,
we claim
$$
 [\Delta_j w]_{j,2}\lesssim f_j,\qquad
 [\Delta_j(G\mathcal S)]_{j,2}
       \lesssim_G B^2 f_j+BC b_j .                                  \tag{8}
$$

**The time derivatives.** The solved $z$ rows in §1 give
$$
 \mu_j^{-1}\|\partial z_j\|_2\lesssim D_j(\mathfrak z),\qquad
 \|\partial\mathsf S_j z\|_\infty\lesssim \mu_j^{3/2} C .
                                                                    \tag{9}
$$
For the first bound, inputs $z_k$ with $k\le j$ cost $O(\mu_k\mathfrak z_k)$
by $\|\partial_x q\|_3\lesssim E_*$ and Bernstein. Above $j$
write $\mathsf A^i\partial_i z_k=\partial_i(\mathsf A^i z_k)-
(\partial_i\mathsf A^i)z_k$. Projecting the divergence costs
$O(\mu_j\mathfrak z_k)$ and the products cost the same by convolution from
$L^{6/5}$ to $L^2$. This includes $j=0$.
For the second bound, $k\le j+5$ costs
$C' \mu_j\sum_{k\le j+5}\|z_k\|_\infty$ by the $L^3$ coefficient
bound after projection. Above that range only the tails beyond
$\mathsf S_{k-4}$ of the two coefficients
$\mathsf A^i(q),\,d\mathsf A^i_q[\cdot]\partial_i q$ contribute.
Their $L^2$ costs are $O(E_*\mu_k^{-1-\gamma})$ and
$O(E_*\mu_k^{-\gamma})$. Indeed telescope $\mathsf A^i(s_l)$
and the second coefficient evaluated at $s_l$.
Up to two scaled spatial derivatives of the first increment cost
$C'\|q_l\|_2$, by the product rule and Bernstein on $s_l$.
One scaled spatial derivative of the second increment and its
value cost $C' b_l$ by the same rule. Applying the high pass
gives factors $\min(1,(\mu_l/\mu_k)^2)$ and
$\min(1,\mu_l/\mu_k)$, respectively, up to fixed constants.
Thus all high returns together cost
$$
 C' \mu_j^{3/2} E_* \sum_{k>j+5}
     \mu_k^{1/2-\gamma}\mu_k^{-1/2}\|z_k\|_\infty
 \lesssim \mu_j^{3/2} E_* C .
$$
For the graph we use L13 and L14 eq:src-residual,
$\|\partial s_j\|_\infty\lesssim\Lambda_j\lesssim
\min(\mu_j E_*,\sqrt{\mu_j} B)$,
$\|\partial^2 s_j\|_\infty\lesssim \mu_j^{3/2}B$ including $tt$.
The latter uses the solved residual after differentiation,
without imposing a trace equation on $s_j$.

**The ambient recurrence.** By annular gradient inversion for
$j\ge1$ and the ball inequality $\|v_0\|_\infty\lesssim\|v\|_6
\lesssim M$,
$$
 \sum_j\|v_j\|_\infty\lesssim M,\qquad
 \|(\sqrt{\mu_j}\|v_j\|_\infty)_j\|_2\lesssim C .
$$
Thus $\sup_j\|Y^{[j]}\|_\infty\lesssim M$ by (5) and
$\|(\sqrt{\mu_j}\|\eta_j\|_\infty)_j\|_2\lesssim C$.
Differentiating once, the old derivative has factor $1+O(d_j)$
in the inequality for its norm. New costs are
$O(\|z_j\|_\infty+M\Lambda_j)$. Consequently
$$
 \| (\mu_j^{-1/2}\|\partial Y^{[j]}\|_\infty)_j\|_2\lesssim C,
 \qquad \|\partial Y^{[j]}\|_\infty\lesssim \mu_j M .
$$
For the first, $\mu_j^{-1/2}\Lambda_j$ is convolution by
$2^{-|j-l|/2}$ on $\sqrt{\mu_l}d_l$, followed for partial
sums by the one-sided half-power kernel. For the second use
$\|z_l\|_\infty\lesssim\mu_l^{3/2}\mathfrak z_l$ and $\gamma>1/2$.
Differentiating twice costs at most $O(\mu_j^{3/2}C)$ at each
step besides the old second derivative with factor $1+O(d_j)$.
Indeed use (9) for $\partial^2 v_j$, the full second derivative
of $s_j$ above and $\Lambda_j\lesssim \mu_j E_*$ on one factor
of each mixed product. Geometric summation gives
$\|\partial^2Y^{[j]}\|_\infty\lesssim \mu_j^{3/2}C$.
Hence by (6)
$$
 [R^{[j]}]_{j,\infty}\lesssim BC,\qquad
 [\Delta_j R]_{j,2}\lesssim
 \mu_j^{-1/2}(C b_j+B(\mathfrak z_j+M b_j))\quad(j\ge1).               \tag{10}
$$
For the value in supremum, sum $d_l\|\partial h_{l-1}\|_\infty+
C'\|\eta_l\|_\infty\Lambda_l$ by Cauchy–Schwarz. Each differentiated
increment costs $O(\mu_l BC)$ by the preceding estimates, including
$\|\partial\eta_l\|_\infty\lesssim\sqrt{\mu_l}C$.
For the last bound use
$[\eta_j]_{j,2}+[\Delta_jY]_{j,2}\lesssim
\mu_j^{-1}(\mathfrak z_j+M b_j)$ from (5), with $q_j$ in $L^2$
when the derivative hits the old vector. At the ball use the
first bound of (10) alone.

**Fields and sources.** Brackets obey the product rule. L14
eq:src-pair and the formula for the frame give
$$
 [\mathsf P^{[j]}]_{j,\infty}\lesssim\Lambda_j,\quad
 [\Delta_j\mathsf P]_{j,2}\lesssim b_j,\quad
 [\Delta_j G]_{j,2}\lesssim_G b_j/\mu_j
$$
where $\mathsf P^{[j]}$ here denotes the array of solved derivatives.
The last bound applies to all smooth factors depending on
$s_j,e^{(j)}$ and the L13 unnormalized columns.
By (9), $[\mathsf S_j z]_{j,\infty}\lesssim
\min(\sqrt{\mu_j} C,\mu_j M)$. For the latter alternative on the
derivative use Bernstein on $\partial z_k$, $k\le j$, and
$\mathcal N(D(\mathfrak z))\lesssim M$. Thus
$[w^{[j]}]_{j,\infty}\lesssim\min(\sqrt{\mu_j} C,\mu_j M)$.
Difference the expression $e^{(j)T}a_{s_j}
(\mathsf S_j z+\mathsf P^{[j]}\xi_j)$ using the preceding bounds and
$[\xi_j]_{j,\infty}\lesssim M$. This proves the first bound
in (8), using only $\xi_0$ in supremum at $j=0$.

The source terms have the forms smooth coefficient times
$\mathsf P^{[j]}R^{[j]}$ or $K_j w^{[j]}$ with fixed contractions.
L14 eq:src-D and eq:src-Ddiff with normalization give
$$
 [K_j]_{j,\infty}\lesssim B^2,\qquad
 [\Delta_j K]_{j,2}\lesssim
      (b_j/\mu_j)(B^2+\sqrt{\mu_j}B).
$$
For $\Delta_j R$ multiply (10) by $O(\sqrt{\mu_j}B)$.
For $\Delta_j K$ use $\mu_j M$ against $B^2$ and
$\sqrt{\mu_j} C$ against $\sqrt{\mu_j}B$. For differences on
outside coefficients use $\Lambda_j/\mu_j\lesssim E_*$
or $[w^{[j]}]_{j,\infty}/\mu_j\lesssim M$.
The remaining terms cost $BC b_j+B^2 f_j$ directly.
For $j=0$ place $\mathsf P^{[0]}$ or $w^{[0]}$ in the $L^2$ bracket.
This proves (8) without assigning Fourier support to increments.

## 4. Reconstruction

On a slice, multiplication by $D$ with
$\|D\|_\infty+\|\partial_xD\|_3\le L$ sends input $P_l y$
to output $P_j$ at $L^2$ cost
$C' L\min(1,\mu_l/\mu_j)\|P_l y\|_2$ by differentiating the product
for $l<j$. For the weaker spatial norm
$\mathcal C(y)=\|(\mu_j^{-1/2}\|P_j y\|_\infty)_j\|_2$
also require $\|(1-\mathsf S_k)D\|_2\le L\mu_k^{-1-\gamma}$.
Then $\mathcal C(Dy)\lesssim L\mathcal C(y)$.
Indeed $l\le j+5$ gives kernel $O(2^{(l-j)/2})$. For $l>j+5$
retain the coefficient tail beyond $\mathsf S_{l-4}$ and
project from $L^2$ to $L^\infty$. The weighted kernel is
$O(\mu_j\mu_l^{-1/2-\gamma})\lesssim 2^{j-l}$.
Here we take finite sums first on the given smooth fields,
then pass to the limit using their high Sobolev norms.

They apply to $D=a_q^{\pm1},e^{\pm1}$ with $L=O(1)$
by L19 eq:pr-coeff and L24 eq:trf-tails, or by differencing
the frame product with two scaled spatial derivatives as in (9).
For $\xi$ take $L=O(M)$. Indeed for $j\ge1$,
$$
 \sum_{d=0}^2 \mu_j^{-d}\|\partial_x^d\Delta_jY\|_2
 \lesssim \mu_j^{-1}(\mathfrak z_j+M b_j).
$$
Apply the product rule to (5). Scaled spatial derivatives
through order two of $Y^{[j-1]}$ cost $O(M)$ in supremum,
by differentiating (5) with spatial derivatives only.
The new terms at scale $l$ cost at most
$C'\mu_l^d(\|v_l\|_\infty+M d_l)$ for $d=1,2$ by Bernstein,
inductively using the lower derivatives of $Y^{[l-1]}$.
The old highest derivative has factor $1+O(d_l)$.
At $j=0$ the two positive derivative orders in $L^2$ cost
$O(M)$ from $z_0,q_0$ and bounded $v_0$. The high pass of
this term is estimated by the second derivative, even without
an $L^2$ bound on $v_0$. The $L^3$ gradient bound follows by
summing $C'\mu_l^{1/2}(\mathfrak z_l+M b_l)$ for the increments
by spatial Sobolev and interpolation, with the ball treated
by its two positive derivative orders.

Since $\mathcal C(\partial q)\lesssim B$ by the $\Lambda_j$
estimate and $\mathcal N(b)=E_*$, (6) gives
$$
 M\lesssim |w|_J+E_* M,\quad |w|_{\{0\}}\lesssim|z|_{\{0\}},
 \qquad \mathcal C(z)\lesssim\mathcal C(w)+B M .                     \tag{11}
$$
For the initial comparison repeat the multiplier argument on
the singleton. It also shows $|dZ|_J\simeq |z|_J$ since
$da_q=-a_q(\partial q)U_q$, with $v$ itself satisfying
the same multiplier bounds as $\xi$. Absorb the $E_*M$ term
for the reverse inequality. These conversions include the
time component and the chosen representative.

## 5. Propagation of the new column

For the remainder put
$$
 d_j^*=D_j(f),\qquad
 H_j(t)=B^2d_j^*+BC D_j(b),\qquad
 h_j^*=\int_J H_j(t)\,dt .
$$
For any fixed displacement $h=(\tau,y)$ of size at most
$r'=1/\mu_j$ inside the slab, (8) gives
$$
 \sup_{J\cap(J-\tau)}\|\delta_h w\|_2\lesssim d_j^*,\qquad
 \int_{J\cap(J-\tau)}\|\delta_h(G\mathcal S)\|_2\,dt\lesssim_G h_j^* .
                                                                    \tag{12}
$$
Use the straight segment for $l\le j$, integrating in $t$
before displacement as in L15 eq:tr-path, and both values for
$l>j$. Also $\|\Pi_j w\|_2\lesssim d_j^*$ and
$\|\Pi_j(G\mathcal S)\|_2\lesssim H_j(t)$ for any fixed
smooth annular projection at $\mu_j$, by one inverted derivative
on lower increments. The same bounds hold with $P_0$ at $j=0$.

Here are details for adapting L18–19. Inverting the time matrix
of the negative trace and $0i$ scalar curls gives
$$
 (\partial_t-\mathcal D)w=D^i(e)\partial_i w+G(e)\mathcal S,
 \qquad\mathcal D w=(\operatorname{div}_x w_{\rm sp},\partial_x w_0).
$$
The time matrix equals the identity at $e=I_4$ and
$\|D^i\|_\infty+\|\partial_xD^i\|_3\lesssim\delta_p$ with
$\delta_p=(|p|+E_*)E_*$ by L19 eq:pr-coeff.
For $\Pi_j=P_j$ or $\psi_{r'}*$ of L19 use
$$
 \|\Pi_j(\partial_t-\mathcal D)w\|_2
 \lesssim \delta_p\mu_j D_j(d^*)+H_j(t).                             \tag{13}
$$
Use $\int\psi=0$ on the lower source increments. For
$D^i\partial_i P_lw$ with $l>j$ put the derivative outside
and estimate the coefficient error from $L^{6/5}$ to $L^2$
as in (9), giving $C'\delta_p\mu_j d_l^*$. Lower inputs cost
$C'\delta_p\mu_l d_l^*$. Thus (13) includes the two stationary
modes without a spatial curl condition at the face.

For $j\ge1$ take the two L18 scalar chord averages $\mathcal T$
on the closed halves of $J$, $V=\mathcal T w$,
$G_*=e^{-T}V$. The geometric kernels depend only on the graph.
Their zero integrals and (12) give, on either half,
$$
 \sup\|V\|_2\lesssim d_j^*,\quad
 \sup\|V-\mathcal T^0w\|_2\lesssim\delta_p d_j^*,\quad
 \|(\mathbf D^\alpha G_{*,\alpha},dG_*)\|_{L^1L^2}\lesssim h_j^* .
                                                                    \tag{14}
$$
Indeed the kernel of $[e_c,\mathcal T]$ in graph measure
annihilates constants and is bounded by
$C'(r')^{-4}(B(t)^2+B(t+\tau)^2+
(r')^{-1}\int_{[t-r',t+r']\cap J}B^2)$ on $|h|<r'/3$.
Minkowski at fixed $h$ and translation give $O(b_*^2 d_j^*)$.
The averaged source uses (12), and the coframe terms of
L18 eq:ch-coframe cost $O(b_*^2 d_j^*)$ by the full connection.

For $S=G_*\otimes G_*-\mathbf g H(G_*,G_*)/2$, the current
$-2\varrho S^\alpha{}_\beta e_0^\beta$ has time component with
spatial integral $2\int S(T,e_0)d\mu_g$. The upper face is positive.
L16 Lemma 1 and (14) bound the change of $\|V\|_2$ on each
half by $O(\delta_p d_j^*+h_j^*)$. Apply (13) in the flat
time average over shifts $|\tau|\le r'$ using the unitary
group $e^{\tau\mathcal D}$. With $T_j^\pm$ exactly as in
L19 eq:pr-test this bounds $\|V-T_j^\pm w\|_2$ by
$O(\delta_p D_j(d^*)+h_j^*)$. L19 eq:pr-symbol gives equality
of the two test norms on every input, including at the midpoint,
and recovery of $P_j$ there and on either half. Hence
$$
 \sup_J\|P_j w\|_2\lesssim\|T_j^+ w(0)\|_2+
                    \delta_p D_j(d^*)+h_j^* .                      \tag{15}
$$
Use $P_0$ in place of $T_0^+$ by (13) directly on the unit
interval. The initial terms sum by L19 eq:pr-leak and (1).
Combining (11) and (15), with $C_*=\|C\|_{L^2(J)}$, gives
$$
 M\lesssim |z|_{\{0\}}+(\delta_p+b_*^2)M+E_* b_* C_* .              \tag{16}
$$

## 6. Observing this column

We need the following estimate for $j\ge1$, $\lambda=\mu_j$,
$K\subset J$ of length $d$ satisfying L24 eq:trf-budget
with a graph cutoff $M_{\rm c}\le\lambda$ and $C_0=2$,
$$
 \|P_j w\|_{L^2_K L^\infty}
       \lesssim \lambda\sqrt{\log(1+\lambda d)}\, (d_j^*+h_j^*) .
                                                                    \tag{17}
$$
For $d<r'$ this follows by Bernstein. Otherwise use (14) on
$K$ and its two halves **recomputed** there, keeping the global
right sides of (12)–(14). Apply only L24's first estimate in
eq:trf-goal to $G_*$ on each half, using $K$ as its optical
interval and the unrestricted input bound $C'(d_j^*+h_j^*)$.
All six spatial and time curls in (14) are retained.

For clarity, the recovery to $P_j w$ requires the following
modification of L24 §4. On a grid cell $C_b$ of length $r'$
meeting $K$, use $W_b,\omega_{jb}$ and the frozen slope and
frame from eq:trf-local and eq:trf-freeze. Fix $t$ there, let
$w^0=\mathsf S_{j-4}w(t)$ for $j\ge4$, zero otherwise, and
hold $w^0$ constant in time. For $|s-t|\le r'$ in $K$,
$$
 \|w(s)-w^0\|_2+r'\|\partial_x w^0\|_2\lesssim d_j^* .
$$
This uses (8) and (12). For
$C^\alpha y=\varrho(-m^{ca}e_c^\alpha y_a,
e_0^\alpha y_i-e_i^\alpha y_0)$ one has, with $g=w-w^0$,
$$
 \partial_\alpha(C^\alpha g)=\varrho\mathcal S'
                  +(\partial_\alpha C^\alpha)g-C^l\partial_l w^0 ,
$$
where $\mathcal S'$ negates the trace and retains the $0i$ curls.
In particular the projected time row uses $P_j(C^0g)$, as in
L24 eq:trf-conservative. For the first two terms after projection
use $H_j(s)$ and $O(B^2d_j^*)$, respectively, by (12)'s projection
bound and $\operatorname{div}_{\mathbf g}e_c=O(B^2)$.
The frozen spatial term vanishes after projection by support.
The coefficient difference times $\partial_l w^0$ in the
local mean of L24 costs $O((|p|+E_*)\omega_{jb})$ times
$\mathcal A_{r'}(\partial_x w^0)$, integrated for at most $r'$.
The difference of averaging kernels on $w^0$ also gains $r'$
by zero integrals and the spatial segment. Thus L24
eq:trf-average through eq:trf-inverse and eq:trf-gain give
$$
 \|P_j w(t)\|_\infty\lesssim\|P_j G_*(t)\|_\infty+
 \lambda^{3/2}\left((|p|+E_*)\omega_{jb} d_j^*+
                                 \int_{W_b}H_j(s)\,ds\right).
$$
Here freezing $e^T$ in $\mathcal T w=e^T G_*$ uses the same
local mean cost times $\sup\|G_*\|_2\lesssim d_j^*$.
The grid errors sum in $L^2_t$ at cost $C'\lambda(d_j^*+h_j^*)$
since $\sum_b\omega_{jb}^2\lesssim b_*^2$ and $W_b$ have bounded
overlap at fixed $j$. This proves (17). The outside coefficients
for $z$ are handled separately by (11), with unrestricted returns.

Use L25 Lemma 1 with $\sigma=1/2$ on $J$. Its cuts by
$M_{\rm c}^2 |K|/\lambda+(\lambda/M_{\rm c})
\int_K\Lambda_k^2/M_{\rm c}+\int_K B^2$ at fixed small cost,
$M_{\rm c}=\mu_k$, give the above budgets. On each piece
the imported L24 estimate includes both phases
$\pm\rho(u+(F-\mathsf S_k F)(\ell+s_k)(L'))$ with
$\omega=\pm\xi'/|\xi'|$, $d\xi'=\rho^2\,d\rho\,d\omega$,
$L'=H_{s_k}du$, $bL'=T_{s_k}+N_{s_k}$ on the coarse graph.
Its interior anchor is unchanged under restriction. The
aperture is $\min(1,(\lambda d)^{-1/2})$, transverse radius
$\max(\lambda^{-1},\sqrt{d/\lambda})\lesssim M_{\rm c}^{-1}$.
There is no new composition of the wave operators.
The optimized number $N_j$ obeys
$N_j\lesssim1+\lambda^{1/3}R'_j$,
$\|R'\|_{\ell^{3/2}}\lesssim b_*^{4/3}$.
Sum squares of (17) in disjoint interiors and set
$y_j=\mu_j^\gamma(d_j^*+h_j^*)$. Then
$$
 \lambda^{-1/2}\|P_j w\|_{L^2_J L^\infty}
 \lesssim \big(1+\sqrt{1+j}\,\lambda^{-\Delta}\sqrt{R'_j}\big)y_j .
                                                                    \tag{18}
$$
Use $\lambda^{1/2-\gamma}\sqrt{\log(1+\lambda)}\lesssim1$
for the constant count and Bernstein on the ball.
At strict orders $\sup_j\sqrt{1+j}\,2^{-\Delta j}
\lesssim\Delta^{-1/2}$. At equality use
$\|\sqrt{R'}\|_3\|(\sqrt{1+j}\,y_j)_j\|_6$.
In both cases (11), (18) and (1) give
$$
 \varepsilon_* C_*\lesssim M+E_* b_* C_* .
$$
Since $E_*\lesssim c\varepsilon_*$ and $b_*\lesssim c+c^3$,
absorb first here and then in (16). Finiteness before absorption
uses smoothness only. This proves (2) for variations and
$\varepsilon_* C_*\lesssim |z|_{\{0\}}$ independently of higher norms.
The two closed halves combine by the triangle inequality.

## 7. Smooth paths, unweighted orders and limits

To justify the use of homogeneous variations, take any smooth
compatible initial perturbation $d v(0)\in H^\infty$. Reduce the
common smallness constant once so that every background on the
straight trace segment has room in L27 for a small multiple of
this perturbation. For a fixed smooth family the perturbation
step can depend on the family. L29 eq:cmp-solved with its
positive symmetrizer gives, for the two exact slopes,
$$
 \sup_I\|q_{\theta+\delta}-q_\theta\|_{H^m}
 \le C_{m,\mathrm{pair}}|\delta|\qquad(m=0,1,\ldots).
$$
Indeed use the proof of eq:cmp-pre through order $m$,
bounding derivatives of the coefficients and the matrix $B$
there through $m$ by L27 at order $m+4$. This also covers
one-sided comparisons. The quotients solve
$\partial_t z=\mathsf A^i(q_\theta)\partial_i z+
d\mathsf A^i_{q_\theta}[z]\partial_iq_\theta$
up to $O_{m,\mathrm{pair}}(|\delta|)$ in $C(I,H^m)$ by Taylor
and the estimate at higher orders. Subtracting two quotients
with the same trace and repeating the energy estimate gives
a Cauchy family at every order with error
$O_{m,\mathrm{pair}}(|\delta|+|\delta'|)$. The limit is closed,
is integrated to a height by the time component, and solves
$L_{q_\theta}v=0$ by the flux derivative. The energy estimate
also gives linearity and uniqueness. For arbitrary smooth
solutions with compact traces, local uniqueness follows by
the same energy on shrinking balls, with speed exceeding
$\sup_{|\omega|=1}\|\mathsf S^{1/2}\mathsf A^i\omega_i
\mathsf S^{-1/2}\|$ for the L29 symmetrizer $\mathsf S$.
Thus they agree with these smooth Sobolev variations.

At equality retain only the weighted part of (2) on output
and use also L28 Lemmas 2–3 for the unweighted order zero
on the same graph. Apply both to initial blocks $P_k z(0)$.
The $L^6$ representative required by L28 is fixed once per
input by spatial gradient inversion and time integration.
The output block $j$ in $C_I L^2$ costs at most
$$
 C'\min\left(1,\sqrt{(1+k)/(1+j)}\,2^{\gamma(k-j)}\right)
                          \|P_k z(0)\|_2 .
$$
For $0<a<\gamma$, weighting by $2^{a(j-k)}$ gives two summable
geometric tails. Finite sums identify the full field by order
zero convergence. Consequently
$$
 \|z\|_{X_a(I)}
 \lesssim \big(a^{-1}+(\gamma-a)^{-1}\big)\|z(0)\|_{H^a}.
                                                                    \tag{19}
$$
This uses input linearity at a fixed graph.

For finite differences take the straight path of both initial
height and velocity in L29, convex in the required small norms.
Its quotients differ from their homogeneous variations by
$O_{m,\mathrm{pair}}(|\delta|)$ uniformly in $\theta$.
Taking $m=3$ controls both path norms by summing
$\mu_j^{\gamma-3}\sqrt{1+j}$ on annuli. Thus each increment
costs $|\delta|$ times the uniform right side of (2) or (19)
for the full trace difference plus $O_{\mathrm{pair}}(\delta^2)$.
Sum on a uniform mesh and let the mesh tend to zero before
changing the endpoints. This proves both conclusions for
smooth finite differences. L31 Lemma 1 and compatible spatial
truncations give convergence of the traces and solutions in
the required lower norms, including the weights by the spare
derivative. Use fixed room in the smallness constant for the
cutoff. This passes the same comparison to the completed
solutions at the common plane. It gives no differentiability
assertion on rough data or inhomogeneous propagation theorem.

## 8. Checks and remaining line

For an affine background $q=0$, (5) gives $Y=a_0v\nu_0$,
$W=a_0dv$, $R=0$. The two flat energy signs preserve each
projected norm. Even on a tilt no shift was dropped before
the plane normalization.

At $\gamma=2/3$, retaining only the unweighted variation
in (1), the unsupported estimate in this proof is
$$
 \|(\sqrt{1+j}\sqrt{R'_j}\,y_j)_j\|_2
        \ \stackrel{?}{\lesssim}\ \|y\|_2 .                           \tag{20}
$$
The count norm alone fails this test by taking $R'_k$ fixed
positive, $y_k=1$ and all other entries zero as $k\to\infty$.
Even if (10)'s low sum is restricted to scales $\le j$
before multiplying by a high graph block, a positive estimate
with those norms can lose. Take one summand at $k$ of size
$\sqrt k$ in the low sum and $\mu_j^\gamma b_j=k^{-2/3}$
for $2k\le j\le3k$. This graph tail has bounded weighted
$\ell^6$ size and unweighted $\ell^2$ size comparable to
$k^{-1/6}$. Their product costs $k^{1/3}$. These are tests of
sequence bounds only. A remaining test is to estimate the
signed contraction $\Theta^{\alpha\beta}R_{\alpha\beta}$
and corresponding curl in (7) against the propagating high
column before using the two spatial suprema in (10).
No counterexample to (L38.1) is inferred. Physical localization,
higher orders and a sharpness test beyond $\gamma$ are separate.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Card](L38.md) | (L38.1), tests 1–3 | D1300C4EAE11 |
| [Frame](../tex/frame.tex) | Lemma 1, eq:frame-vertical, eq:frame-definition | B24472725A08 |
| [Sources](../tex/source.tex) | Lemmas 1–2, eq:src-solved, eq:src-form, eq:src-residual, eq:src-D through eq:src-Ddiff | 002E316EA05A |
| [Translations](../tex/translations.tex) | Lemma 1, eq:tr-path, eq:tr-output | 1738BD775796 |
| [Current](../tex/current.tex) | Lemma 1, eq:cur-current, eq:cur-energy | 726E074326D3 |
| [Chords](../tex/chords.tex) | Lemma 2, eq:ch-comm through eq:ch-mass | B8FFB05CA7B9 |
| [Propagation](../tex/propagation.tex) | Lemmas 1–3, eq:pr-coeff, eq:pr-test, eq:pr-symbol, eq:pr-leak | 38C7D1A39BB5 |
| [Transfer](../tex/transfer.tex) | Lemmas 1–3, eq:trf-goal, eq:trf-freeze, eq:trf-conservative, eq:trf-w, eq:trf-gain | CD946C94DD26 |
| [Counting](../tex/counting.tex) | Lemmas 1–3, eq:cnt-opt, eq:cnt-finite, eq:cnt-prop | 4B6C648D4DDB |
| [Smooth construction](../tex/construction.tex) | Lemma 4, eq:sm-common | CF0679C22C1B |
| [Jacobi](../tex/jacobi.tex) | Lemmas 1–3, eq:jac-vertical, eq:jac-forced | 6EC8BB96984C |
| [Smooth comparison](../tex/comparison.tex) | §2, eq:cmp-solved, eq:cmp-pre | 55FF8359763C |
| [Completion](../tex/completion.tex) | Lemma 1, eq:lim-small, eq:lim-regularity | 7E3A111AEA50 |
| [Overview](../tex/overview.tex) | §2, eq:ov-small | 8081BFC7CF03 |
