# A7-01 · Commuted Codazzi current

21 December 2026 · [Card](A7.md) · [Graph derivatives](A7-01-jets.md) · [Tests](A7-01-tests.md) · [Result](A7-01.md)

## Exact graph and conventions

Let $\phi=p_0t+p_{\rm sp}\cdot x+f$ be an exact smooth timelike
minimal graph on $[0,t_1]$, $0<t_1\le1$, $|p|\le A_1$,
$Q_p=1+m^{-1}(p,p)\ge q_1>0$, $m=\operatorname{diag}(-1,1,1,1)$.
Assume $df\in C_tH^\infty_x$ with $\sup_t\|df\|_{H^{7/4}}$
sufficiently small for the plane bounds and fixed profiles.
Use the slice-preserving chart of [A5-01 (C1)–(C5)](A5-01-coordinates.md),
$$
 y=(\tau,z)=C(t,x)=(n_pt,D_p(x+\beta_pt)),\quad F=f\circ C^{-1},
 \quad q=d_yF,\quad \ell=C^{-T}p,\quad I=[0,n_pt_1].
$$
Below $\mathbf g$ denotes the spacetime metric in $y$.
Use the upward normal, $Q=Q(p+C^Tq)$,
$\gamma_p=Q_p^{-1/2}$, $\varrho=\sqrt{Q/Q_p}$ and $a_Z=\gamma_p/\varrho$.
Then
$$
 \begin{aligned}
 \mathbf g&=m+\ell\otimes q+q\otimes\ell+q\otimes q,\qquad
 h_{\alpha\delta}=\partial_\alpha q_\delta,\qquad
 \mathbf g^{\alpha\delta}h_{\alpha\delta}=0,\\
 \Theta&=a_Z h,\qquad
 \mathbf\Gamma^\sigma_{\alpha\delta}=U^\sigma h_{\alpha\delta},
 \qquad U=\mathbf g^{-1}(\ell+q).
 \end{aligned} \tag{C1}
$$
Positive sizes use the metric $\mathbf g+2T^\flat\otimes T^\flat$
or uniformly equivalent Euclidean component norms. Use $dz$ in
spatial $L^a$ norms. Set $e_\tau=\|q(\tau)\|_{H^{7/4}}$ and
$B^2=\sum_{j\ge0}2^j\|P_j^z q\|_\infty^2$ with the inhomogeneous
spatial cutoffs of A2. Coefficients in (C1) and their derivatives
in $q$ are bounded on the fixed ball of [A6 (E1)](A6-01-energy.md).
The solved time equation there gives $|\partial q|\lesssim|\partial_z q|$.
By successive time substitution, smooth Sobolev regularity gives
finite continuous spatial $L^2$ norms of every $\mathbf D^k\Theta$
and its derivatives. The metric coefficients enter as bounded
multipliers. No bound in terms of initial higher derivatives is assumed.

## Divergence and curl

In superscripts $k$ counts derivatives. Let
$\mathcal U^0_{\alpha,\delta}=\Theta_{\alpha\delta}$ and
$\mathcal U^{k+1}_{\alpha,\mu I'}=\mathbf D_\mu\mathcal U^k_{\alpha,I'}$.
Here $I'=(i_1,\ldots,i_{k+1})$ includes every previous derivative
slot and the last form slot. Write $I'_r[\sigma]$ for replacement
at position $r$. Define
$$
 P^k_{I'}=\mathbf D^\alpha\mathcal U^k_{\alpha,I'},\qquad
 C^k_{\beta\alpha,I'}=\mathbf D_\beta\mathcal U^k_{\alpha,I'}
                  -\mathbf D_\alpha\mathcal U^k_{\beta,I'} .
$$
In particular $P^k$ is a tensor divergence. Codazzi and minimality
give $P^0=C^0=0$. With the [curvature convention](../notes/notation.md),
the action of $[\mathbf D_\beta,\mathbf D_\mu]$ at a point in a
normal frame on a covariant index $i$ is replacement by $\sigma$
with coefficient $-\mathbf R^\sigma{}_{i\beta\mu}$. Commuting
through the new derivative, using $\mathbf D\mathbf g^{-1}=0$, gives
$$
 \begin{aligned}
 P^{k+1}_{\mu I'}={}&\mathbf D_\mu P^k_{I'}
 +\mathbf{Ric}^\sigma{}_\mu\mathcal U^k_{\sigma,I'}
 -\mathbf g^{\alpha\rho}\sum_r\mathbf R^\sigma{}_{i_r\rho\mu}
                \mathcal U^k_{\alpha,I'_r[\sigma]},\\
 C^{k+1}_{\beta\alpha,\mu I'}={}&\mathbf D_\mu C^k_{\beta\alpha,I'}
 +\mathbf R^\sigma{}_{\mu\alpha\beta}\mathcal U^k_{\sigma,I'}\\
 &-\sum_r\mathbf R^\sigma{}_{i_r\beta\mu}\mathcal U^k_{\alpha,I'_r[\sigma]}
 +\sum_r\mathbf R^\sigma{}_{i_r\alpha\mu}\mathcal U^k_{\beta,I'_r[\sigma]} .
 \end{aligned} \tag{C2}
$$
The first slot contributes with
$\mathbf g^{\alpha\rho}\mathbf R^\sigma{}_{\alpha\rho\mu}
=-\mathbf{Ric}^\sigma{}_\mu$ and
$-\mathbf R^\sigma{}_{\alpha\beta\mu}
+\mathbf R^\sigma{}_{\beta\alpha\mu}=\mathbf R^\sigma{}_{\mu\alpha\beta}$,
respectively. Both identities follow by inserting Gauss
$\mathbf R_{abcd}=\Theta_{ac}\Theta_{bd}-\Theta_{ad}\Theta_{bc}$.

Write $A=\Theta\mathbf g^{-1}\Theta=-\mathbf{Ric}$,
$S_\Theta=\operatorname{tr}_{\mathbf g}A=\Theta:\Theta$ and
$\Theta^3=A\mathbf g^{-1}\Theta$. Then
$$
 \begin{aligned}
 P^1_{\mu\delta}
   &=-(\Theta^3)_{\mu\delta}-S_\Theta\Theta_{\mu\delta}
          +(\Theta^3)_{\mu\delta}=-S_\Theta\Theta_{\mu\delta},\\
 C^1_{\beta\alpha,\mu\delta}
   &=A_{\alpha\delta}\Theta_{\beta\mu}-A_{\beta\delta}\Theta_{\alpha\mu}
     +A_{\alpha\mu}\Theta_{\beta\delta}-A_{\beta\mu}\Theta_{\alpha\delta}.
 \end{aligned} \tag{C3}
$$
The trace of $C^1$ in $\beta,\mu$ equals $P^1_{\alpha\delta}$
also by full symmetry and trace freeness of $\mathbf D\Theta$.
The first cube in $P^1$ comes from Ricci. The contraction $S_\Theta$
can be negative. See [the two signed tests](A7-01-tests.md).

Every component in (C2) is a finite linear combination of metric
contractions of three jets of $\Theta$ for $k+1\ge1$.
Indeed a new curvature term inserts two undifferentiated factors,
and differentiating an earlier contraction increments one derivative
order. This induction is on the tensor identities before taking
absolute values. Thus for $k\ge1$
$$
 |P^k|+|C^k|\lesssim_k
      \sum_{i+j+l=k-1}|\mathcal U^i|\,|\mathcal U^j|\,|\mathcal U^l|.
 \tag{C4}
$$

## Frame contractions and time faces

Let $Y_a$ be the full columns from [A2-01-frame (R10)](A2-01-frame.md).
They form a bounded frame with bounded inverse, $Y_0$ uniformly
future timelike, and $\sum_a\|\mathbf D Y_a\|_\infty\lesssim B^2$.
Their first derivatives are continuous by the full-frame limit there.
For each ordered list $\mathfrak a=(a_1,\ldots,a_{k+1})$
with entries $0,\ldots,3$ take
$G_\alpha=\mathcal U^k(\partial_\alpha,Y_{a_1},\ldots,Y_{a_{k+1}})$.
Use $[Y]$ for these contractions and let $K_{\rho\alpha}$ be the
sum replacing $Y_{a_r}$ by $\mathbf D_\rho Y_{a_r}$ once in
each position $r$. Then
$$
 \begin{aligned}
 \mathbf D^\alpha G_\alpha &=P^k[Y]+\mathbf g^{\alpha\rho}K_{\rho\alpha},\\
 (dG)_{\beta\alpha}&=C^k_{\beta\alpha}[Y]+K_{\beta\alpha}-K_{\alpha\beta},
 \qquad |K|\lesssim_k B^2|\mathcal U^k| .
 \end{aligned} \tag{C5}
$$
This uses all time and skew components. Only one derivative lands
on a frame column. All higher derivatives were taken on the tensor
before contraction. There is no spatial projection on this current.

Set $S[G]=G\otimes G-\tfrac12\mathbf g\,\mathbf g^{-1}(G,G)$
and $J^\alpha=-\sum_G S[G]^\alpha{}_\beta Y_0^\beta$.
Differentiating the stress as in [A4-01 before (W3)](A4-01-oneform.md)
gives
$$
 \varrho^{-1}\partial_\alpha(\varrho J^\alpha)
 =-\sum_G\left((\mathbf D^\alpha G_\alpha)G(Y_0)
      +G^\alpha(dG)_{\alpha\beta}Y_0^\beta+
       \tfrac12 S[G]^{\alpha\beta}{}^{(Y_0)}\pi_{\alpha\beta}\right).
 \tag{C6}
$$
The curl appears by subtracting $G^\alpha\mathbf D_\beta G_\alpha$.
Only the last pairing uses symmetry.

Use $n=(-\mathbf g^{00})^{-1/2}=1+O(e_\tau)$, $T=-n\mathbf g^{-1}d\tau$,
$\partial_\tau=nT+\beta_{\rm sh}$ with $\beta_{\rm sh}=O(e_\tau)$.
Then $dV_{\mathbf g}=\varrho\,d\tau\,dz=n\,d\tau\,d\mu_g=\sqrt Q\,dt\,dx$
and the original lapse is $n_p n$. Write $Y_0=cT+W$ with $W$
spatial. Since $T_\alpha=-n(d\tau)_\alpha$,
$$
 \begin{aligned}
 nJ^0&=\sum_G S[G]\big(T,Y_0\big),\\
 S[G]\big(T,Y_0\big)
 &=\tfrac c2|G_{\rm sp}+c^{-1}G(T)W^\flat|_g^2+
           \tfrac{c^2-|W|_g^2}{2c}|G(T)|^2,\\
 \mathcal E_k^2&:=\int_{\Sigma_\tau} nJ^0\,d\mu_g
              =\int\varrho J^0\,dz\simeq_k\|\mathcal U^k\|_2^2 .
 \end{aligned} \tag{C7}
$$
Indeed $c=1+O(e_\tau)$, $|W|_g=O(e_\tau)$, and the frame inverse
recovers every slot. The only faces used are spacelike time slices.

For $\tau_1<\tau_2$ integrate (C6) against a spatial cutoff at
radius $R$. The boundary error is at most
$C_k R^{-1}(\tau_2-\tau_1)\sup_I\|\mathcal U^k\|_2^2$.
By (C5)–(C7) the absolute spatial integral of the volume source
is bounded by
$$
 C_k\mathcal E_k\big(B^2\mathcal E_k+\|P^k\|_2+\|C^k\|_2\big).
$$
This is integrable by the smooth Sobolev hypothesis. Hence
$\mathcal E_k^2(\tau_2)-\mathcal E_k^2(\tau_1)=
\int_{\tau_1}^{\tau_2}\int\operatorname{div}_{\mathbf g}J\,n\,d\mu_g\,d\tau$.
Take the derivative of $(\mathcal E_k^2+\varepsilon^2)^{1/2}$,
integrate the absolute bound between any two times and let
$\varepsilon\downarrow0$. This proves absolute continuity and
$$
 \boxed{|\mathcal E_k'|\lesssim_k B^2\mathcal E_k+
                    \|P^k\|_2+\|C^k\|_2\quad\text{a.e.}} \tag{C8}
$$
The integrated estimate holds in both directions, including across
zeros. Together (C4) and (C8) verify [the first test (A7)](A7.md).
