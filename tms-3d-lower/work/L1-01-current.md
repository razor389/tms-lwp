# L1-01 · The one-form current and the slope ball

24 December 2026 · Geometry derivation for [L1.A](L1.md) and the ball in (L1.3)

**Result.** (L1.1) holds from either face. The four Codazzi columns
cost one exponential. The slope itself has a conserved coercive integral,
so the undifferentiated ball costs only $C\|q(t_0)\|_2$. A second
argument for that ball uses $W_\gamma$ and the length of $J$.

## Setting and orientation

Use the [fixed graph slices](../notes/notation.md) in $y=C_p X$,
renamed $(t,x)$. Take $|p|\le A_1$, $Q_p\ge q_1>0$, $0<|J|\le1$,
$J$ closed, $q=dF\in C(J,H^\infty(\mathbb R^3))$ from a smooth
exact minimal graph, $E=\sup_J\|q\|_{H^{1+\gamma}}\le\varepsilon$
and $2/3\le\gamma\le3/4$. Use the upward graph normal,
$\Theta=a_q\partial q$, $\mathbf g=\mathbf g_q$, $H=H_q$ and
$\varrho=\varrho_q$. The oriented orthonormal columns $e_a$ of
[L0-01, (G10)](L0-01-geometry.md) have future $Y=e_0$. Write
$$
 T=-nH\,dt,\qquad n^{-2}=-H^{00},\qquad
 \partial_t=nT+\beta_{\rm sh},\qquad
 \beta_{\rm sh}^i=g^{ij}\mathbf g_{0j}.
$$
The second frame is $(T,E_1,E_2,E_3)$, with $E_i$ spatial orthonormal.
Write $Y=\tau T+V$ with $\tau=nY^0>0$, $\tau^2-|V|_g^2=1$.
The volume and future face density are
$$
 dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g,\qquad
 -\mathbf g(T,\mathfrak j)\,d\mu_g=\varrho\mathfrak j^0\,dx .
$$
On regular optical levels of the future branch use
$L'=Hdu$, $b^{-1}=-T(u)=|\nabla u|_g$, $L=bL'=T+N$,
$N=\nabla u/|\nabla u|_g$, $\underline L=T-N$ and
$dV_{\mathbf g}=nb\,dt\,d\mu_\gamma\,du$.

By [L0-04, (1) and the coefficient bounds](L0-04-result.md),
$Q(p+C_p^Tq)\ge Q_p/2$, $\mathbf g=m+O(E)$, $e=I_4+O(E)$,
$\|\mathbf D e(t)\|_\infty\lesssim B(t)^2$. In particular
$n,\varrho,a_q\simeq1$, $\tau+|V|_g\lesssim1$ and
$|\beta_{\rm sh}|\lesssim E$ in this chart. All comparisons of positive
component norms in either frame and coordinates are uniform. Constants
and the smallness threshold depend on $A_1,q_1$ and the fixed cutoffs,
uniformly over the stated range of $\gamma$, times, truncations and
higher norms. No size bound on $\mathcal I(J)=\int_J B^2dt$ enters.

## Divergence, coercivity and spatial infinity

Let $G$ be a smooth real coordinate one-form in $C(J,L^2_x)$ with
$\mathcal LG=(f,K)=(\mathbf D^\alpha G_\alpha,dG)\in L^1_JL^2_x$.
Use $G^\alpha=H^{\alpha\beta}G_\beta$ and
$K_{\alpha\beta}=\partial_\alpha G_\beta-\partial_\beta G_\alpha$.
For $S_{\alpha\beta}=G_\alpha G_\beta-\frac12\mathbf g_{\alpha\beta}H(G,G)$
and $\mathfrak j^\alpha=-S^\alpha{}_\beta Y^\beta$ one has
$$
 \begin{aligned}
 \mathbf D^\alpha S_{\alpha\beta}
   &=fG_\beta+G^\alpha K_{\alpha\beta},\\
 \varrho^{-1}\partial_\alpha(\varrho\mathfrak j^\alpha)
   &=-G(Y)f-G^\alpha Y^\beta K_{\alpha\beta}
     -\tfrac12 S^{\alpha\beta}\,{}^{(Y)}\pi_{\alpha\beta}
     =:\mathcal D_G .
 \end{aligned}                                                    \tag{C1}
$$
Indeed the trace term differentiates to $-G^\alpha\mathbf D_\beta G_\alpha$.
The deformation is $\mathbf D_\alpha Y_\beta+\mathbf D_\beta Y_\alpha$.
In the $e$ frame put $\epsilon_0=-1$, $\epsilon_i=1$ and
$G_a=G(e_a)$. The same formula reads
$$
 \begin{aligned}
 f&=\sum_a\epsilon_a(e_a G_a-G(\mathbf D_{e_a}e_a)),\\
 K_{ac}&=e_aG_c-e_cG_a-G([e_a,e_c]),\\
 \mathcal D_G
   &=-G_0 f-\sum_a\epsilon_a G_a K_{a0}
      -\sum_{a,c}\epsilon_a\epsilon_c S_{ac}
                       \mathbf g(\mathbf D_{e_a}Y,e_c).
 \end{aligned}                                                    \tag{C2}
$$
The curl term persists even for an exact graph metric.

Write $h=G(T)=n^{-1}(G(\partial_t)-G(\beta_{\rm sh}))$,
$z_i=G(E_i)$. Then $H(G,G)=-h^2+|z|^2$, whereas
$$
 n\mathfrak j^0=S(T,Y)=\tfrac{\tau}{2}(h^2+|z|^2)+h\,z\cdot V .
 \tag{C3}
$$
In a spatial basis with $V=rE_1$ this is
$(\tau+r)(h+z_1)^2/4+(\tau-r)(h-z_1)^2/4+
\tau(z_2^2+z_3^2)/2$. Both factors $\tau\pm r$ are bounded above and
away from zero. Thus $\mathcal E_G(t)=\int S(T,Y)\,d\mu_g\simeq\|G(t)\|_2^2$.
The spatial coordinate current is
$\mathfrak j^i=(\mathfrak j-S(T,Y)T)^i-\beta_{\rm sh}^i\mathfrak j^0$.

Take $\chi_R=\chi_*(x/R)$ with a smooth compactly supported cutoff
equal to one on the unit ball. Write $\mathcal E_{G,R}$ for the same
face integral with $\chi_R$. For $s<t$ the upper face has sign $+$
and the lower sign $-$,
$$
 \mathcal E_{G,R}(t)-\mathcal E_{G,R}(s)
 =\int_{[s,t]\times\mathbb R^3}
         (\chi_R\mathcal D_G+\mathfrak j^i\partial_i\chi_R)\,dV_{\mathbf g}.
 \tag{C4}
$$
The last term costs at most $CR^{-1}\int_s^t\|G\|_2^2\,dt'$.
The other integrand is absolutely integrable by (C1) and L0. Hence
the limit gives an absolutely continuous energy with
$$
 |\mathcal E_G'|
 \lesssim B^2\mathcal E_G+\mathcal E_G^{1/2}\|\mathcal LG\|_2
 \quad\text{a.e.}
$$
Parametrize by $t=t_0+\sigma r$ with $\sigma=1$ from the lower face
or $\sigma=-1$ from the upper. Equivalently the left side of (C4)
for the traversed slab is $\sigma(\mathcal E_{G,R}(t)-\mathcal E_{G,R}(t_0))$.
Apply the integrating factor for $CB^2$ to
$(\mathcal E_G(t_0+\sigma r)+\eta^2)^{1/2}$ and let $\eta\downarrow0$.
This gives
$$
 \sup_J\|G(t)\|_2
 \lesssim e^{C\mathcal I(J)}
       \big(\|G(t_0)\|_2+\|\mathcal LG\|_{L^1_JL^2_x}\big).
 \tag{C5}
$$

## Exact graph applications

Since $dq=0$ and $\mathbf\Gamma^\kappa_{\alpha\beta}
=U_q^\kappa\partial_\alpha q_\beta$,
$\mathbf D^\alpha q_\alpha=(1-q(U_q))H^{\alpha\beta}\partial_\alpha q_\beta=0$.
For $G^{(b)}=\Theta(\cdot,e_b)$, $b=0,\ldots,3$, Codazzi and minimality
give
$$
 \begin{aligned}
 f^{(b)} &= H^{\alpha\beta}\Theta(\partial_\beta,\mathbf D_\alpha e_b),\\
 K_{\alpha\beta}^{(b)}
   &=\Theta(\partial_\beta,\mathbf D_\alpha e_b)
         -\Theta(\partial_\alpha,\mathbf D_\beta e_b).
 \end{aligned}                                                   \tag{C6}
$$
Indeed $\mathbf D\Theta$ is fully symmetric and trace free, by
[L0-01, calculation before (G16)](L0-01-geometry.md). In the $e$ frame
the curl $K^{(b)}_{ca}$ is $e_c w_{ab}-e_a w_{cb}-\Theta([e_c,e_a],e_b)$.
The bracket removes precisely the first-slot difference in (G16).
The trace similarly removes $\sum_c\epsilon_c\Theta(\mathbf D_{e_c}e_c,e_b)$.
Only the second slot remains in (C6), with all derivatives controlled
by the full L0 bound.

Now $\sum_b|\mathcal L G^{(b)}|\lesssim B^2|\Theta|$ and
$\sum_b|G^{(b)}|^2\simeq|\Theta|^2\simeq|w|^2$. The solved time row
[L0-01, (G2)](L0-01-geometry.md) gives
$|\partial_t q|\lesssim|\partial_x q|$. Thus the forms have the
continuity and integrability required above. Sum (C4) after taking
the limit for all four columns and $q$. Their total positive energy
$\mathcal E_*$ satisfies $|\mathcal E_*'|\lesssim B^2\mathcal E_*$
and $\mathcal E_*(t_0)^{1/2}\lesssim E_{\gamma,0}$. A single
integration in either direction gives
$$
 \sup_J(\|q\|_2+\|w\|_2)
 \lesssim e^{C\mathcal I(J)}E_{\gamma,0}.
 \tag{C7}
$$
Using the full-interval factor from (C5) on the coupled source at
every time would place an avoidable exponential in the growth coefficient.

## The undifferentiated ball

The graph admits a second, independent calculation. For the flat
dual write $\ell^\alpha=m^{\alpha\beta}\ell_\beta$ and distinguish the
time component $q_{\rm t}=q(\partial_t)$ from the block $P_0q$. Set
$$
 c=Q_p^{-1},\qquad A=1+m^{-1}(\ell,q),\qquad R(q)=\varrho_q-A .
$$
Inverting $C_p^TmC_p=m+p\otimes p$ gives
$m^{-1}(\ell,\ell)=1-c$. The determinant of
$m+\ell\otimes q+q\otimes\ell+q\otimes q$ relative to $m$ is
$$
 \varrho^2=A^2+c\,m^{-1}(q,q).
$$
Indeed the two columns $\ell,q$ of the update pair with the rows
$q,\ell+q$ via $m^{-1}$, giving the two by two determinant
$(1+m^{-1}(q,\ell))(1+m^{-1}(\ell+q,q))
-m^{-1}(q,q)m^{-1}(\ell+q,\ell)$. Consequently
$$
 R=\frac{c\,m^{-1}(q,q)}{\varrho+A},\qquad
 R_{q_\alpha}=\frac{c\,m^{\alpha\beta}q_\beta-\ell^\alpha R}{\varrho}.
 \tag{C8}
$$
The equation in physical graph coordinates with $P=p+C_p^Tq$ yields
$$
 \partial_\alpha R_{q_\alpha}=0,\qquad
 R_{q_\alpha}=\frac{(C_p m^{-1}P)^\alpha}{\sqrt{Q_p}\sqrt{Q(P)}}
                  -\ell^\alpha .
$$
Here $\partial_\alpha$ differentiates in $y$, so $C_p$ in the
numerator converts the divergence to the physical one. The subtraction
eliminates all constant and linear terms from $R$. By $dq=0$ the
coordinate density
$$
 \mathfrak h^\alpha=\delta^\alpha_0 R-q_{\rm t}R_{q_\alpha}
 \quad\text{satisfies}\quad
 \partial_\alpha\mathfrak h^\alpha
   =R_{q_\alpha}(\partial_t q_\alpha-\partial_\alpha q_{\rm t})=0 .
$$
The measure here is $dt\,dx$. Write $Z^\alpha=\varrho^{-1}R_{q_\alpha}$,
$X_0=\partial_t=nT+\beta_{\rm sh}$, and
$J_R=\varrho^{-1}\mathfrak h=(R/\varrho)X_0-q(X_0)Z$.
In the orthonormal frame the same identity and face flux are
$$
 \sum_a\epsilon_a\mathbf g(\mathbf D_{e_a}J_R,e_a)=0,\qquad
 -\mathbf g(T,J_R)=nR/\varrho+q(X_0)\mathbf g(T,Z)
                   =n\mathfrak h^0/\varrho.
$$
Substituting (C8) gives
$$
 \mathfrak h^0=
 \frac{c\big((\varrho+\ell^0 q_{\rm t})|q_{\rm sp}|^2+
                 (1+\ell_{\rm sp}\cdot q_{\rm sp})q_{\rm t}^2\big)}
            {\varrho(\varrho+A)}
 =\tfrac c2|q|^2+O(|q|^3),\qquad
 |\mathfrak h^i|\lesssim |q|^2 .
 \tag{C9}
$$
Both squared terms have uniformly positive coefficients by smallness
and compactness of the plane family, including $\ell_0\ne0$. The cutoff
argument of (C4) now gives equality of $\int\mathfrak h^0\,dx$ at
any two times. Hence
$$
 \sup_J\|P_0q\|_2\lesssim\sup_J\|q\|_2\lesssim\|q(t_0)\|_2.
 \tag{C10}
$$
This estimate uses neither the L0 frame derivative nor $\mathcal I(J)$.

There is an even shorter option if $W_\gamma$ appears on the right.
Use $\partial q=a_q^{-1}(e^{-1})^T w e^{-1}$ and integrate the time
row in either direction to get
$$
 \sup_J\|P_0q\|_2\lesssim\|q(t_0)\|_2+|J|\sup_J\|w\|_2
              \lesssim E_{\gamma,0}+|J|W_\gamma .
 \tag{C11}
$$
Plancherel and finite overlap give the last inequality. Thus
$H_\gamma\lesssim E_{\gamma,0}+\|\partial q\|_{X_\gamma(J)}$
by (C10) and annular inversion
$\mu_l\|P_lq(t)\|_2\lesssim\|\partial_x P_lq(t)\|_2$ for $l\ge1$.
Each derivative in $b_l$ keeps its own time supremum. A zero-order
multiplication bound in $X_\gamma$ for the inverse coefficients
would therefore give $H_\gamma\lesssim E_{\gamma,0}+W_\gamma$.

**Failed shortcut.** On a single slice, replacing (C10) by
$\|P_0q\|_2\lesssim\|\partial q\|_2$ fails already for compatible
jets. Take $p=0$, $F=\eta r^{1/2}\psi(rx)$, $q_{\rm t}=0$ there,
with nonconstant real Schwartz $\psi$ supported in frequency in
$1/2\le|\xi|\le1$, $0<r<1$ and $\eta$ small. Then $P_0q=q$,
$\|q\|_2=\eta\|\partial_x\psi\|_2$ and
$\|\partial q\|_2\lesssim_\psi\eta r$ by the solved row. This tests
the algebra on a slice only.

## Flux sign and point checks

For a regular phase $v$ put $\lambda=-T(v)>0$, $\rho=|\nabla v|_g>0$,
$N=\nabla v/\rho$, $L=T+N$, and let $E_A$ be orthonormal on the sections.
These are proxies when $p_{\mathbf g}(dv)=\rho^2-\lambda^2\ne0$.
Write $V=rN+V^AE_A$, $V^{\rm tan}=(V^A)_A$, $G_L=G(L)$ and
$z_A=G(E_A)$. Pointwise
$$
 \begin{aligned}
 -\mathfrak j(v)&=\rho S(L,Y)-
      \frac{p_{\mathbf g}(dv)}{\lambda+\rho}S(T,Y),\\
 S(L,Y)&=\frac{\tau-r}{2}
       \left|z+\frac{V^{\rm tan}G_L}{\tau-r}\right|^2+
                    \frac{G_L^2}{2(\tau-r)} .
 \end{aligned}                                                   \tag{C12}
$$
Indeed $Hdv=\lambda T+\rho N$,
$S(L,\underline L)=|z|^2$ and $\tau^2-r^2-|V^{\rm tan}|^2=1$.
The positive components are $G_L,G_A$. For all four columns these
give $\Theta(L,\cdot),\Theta(E_A,\cdot)$, leaving
$\Theta(\underline L,\underline L)$ uncontrolled. For $v=u$ the
outward boundary of $\{u\ge u_*\}$ at $u=u_*$ contributes
$n S(L,Y)\,dt\,d\mu_\gamma$, by $dV_{\mathbf g}=n\rho^{-1}dt\,d\mu_\gamma\,dv$.

For a bounded smooth weight $\zeta(v)$ and traversal sign $\sigma$
as in (C5), multiply (C4) by $\sigma$ after applying it to
$\zeta(v)\mathfrak j$. The term on the left in addition to the weighted
energy difference is $\int\sigma\zeta'(v)(-\mathfrak j(v))\,dV_{\mathbf g}$.
If $\sigma\zeta'\ge0$, $\lambda,\rho\simeq1$ and
$|\zeta'|\lesssim d^{-1}$, its possible negative part costs at most
$$
 C d^{-1}\int_{\min(t,t_0)}^{\max(t,t_0)}
       \|(p_{\mathbf g}(dv))_+\|_\infty\|G\|_2^2\,dt' .
$$
The sign and normalization checks are independent of the slab proof.
No optical construction enters (C5).

* On any plane $q=0$ the normalized $e=I_4$, $T=\partial_t$, $n=b=1$
  for $u=x^1-t$, $L=L'=\partial_t+\partial_1$. The physical shift
  $\beta_p$ can be nonzero. For $G=du$ and $v=u+\eta t$,
  $|\eta|<1/2$, one has $S(L,Y)=0$, $S(T,Y)=1$,
  $p_{\mathbf g}(dv)=2\eta-\eta^2$ and $-\mathfrak j(v)=-\eta$.
  This tests both signs in (C12).
* At a nontrivial null jet take $p=0$, $\xi=dx^1-dt$, $u=x^1-t$,
  $q=\kappa(u)\xi$ with $\kappa\kappa'\ne0$. This local plane wave
  has $\varrho=1$, $\Theta=\kappa'\xi\otimes\xi$,
  $H=m^{-1}-\kappa^2\xi^\sharp\otimes\xi^\sharp$ with flat sharp,
  $n=(1+\kappa^2)^{-1/2}$ and $\beta_{\rm sh}^1=-n^2\kappa^2$.
  Here $N=n\partial_1$, $L'=\xi^\sharp$, $b=n^{-1}$.
  An orthonormal parallel frame is
  $e=I_4-\tfrac12\kappa^2\xi^\sharp\otimes\xi$ since
  $(\xi^\sharp\otimes\xi)^2=0$ and the connection cancels $\partial e$.
  Thus $Y=\tau T+rN$ with $\tau=n(1+\kappa^2/2)$, $r=-n\kappa^2/2$.
  For $q$ the two densities $\varrho\mathfrak j^0$ and $\mathfrak h^0$
  both equal $\kappa^2$. To test the curl independently take
  $G=h(t)\xi$. Then $f=h'$, $K=h'dt\wedge\xi$ and
  $\mathfrak j=h^2\xi^\sharp$. The first two terms in (C1) each equal
  $hh'$, adding to $2hh'$ as required. These are local tests, with no
  finite-energy assertion for plane waves.
* As a tilted check take $p=(1,3/4,0,0)$, $Q_p=9/16$,
  $\ell=(16/15,3/5,0,0)$ and the same small $q=\kappa\xi$.
  Directly $P=(1,3/4+5\kappa/4,0,0)$, $\varrho=1+5\kappa/3$,
  $R=0$ and $\mathfrak h^0=\mathfrak h^1=16\kappa^2/(9\varrho)$.
  Also $H\xi=\xi^\sharp/\varrho$, so the jet obeys minimality.
  Exact rational arithmetic on this plane checked the determinant
  for $q\in\{-3,\ldots,3\}^4/80$ and (C9) against the physical
  derivative for all 85 cases with rational $\varrho$.

## Scope and references

The comparison needed for (L1.3) after (C10) is multiplication by the
inverse coefficients in $X_\gamma$. The unprojected current alone leaves,
for $\mathcal I(J)\le1$, the separate propagation question
$$
 W_\gamma\ \stackrel{?}{\lesssim}\ E_{\gamma,0}
       +\big(E(|p|+E)+\mathcal I(J)\big)H_\gamma .
$$
In particular (C7) places no time supremum inside a frequency sum.
The derivation used the following project sources, with SHA-256 prefixes.
No comparative manuscript or external theorem was used.

| File | Locator | Version |
|---|---|---|
| [L1](L1.md) | A, B, Handoff | `39C853AFA145` |
| [Local notation](../notes/notation.md) | Physical and normalized slopes, frames and signs, spatial blocks | `F19C3033D2F3` |
| [Parent notation](../../notes/notation.md) | Graph, slice, and curvature, optical functions, flux and localization | `CC6E497A2751` |
| [L0](L0.md) | A and B | `134432C285CE` |
| [L0-01](L0-01-geometry.md) | (G1), (G2), (G10), (G16) | `C4F7A45D3F07` |
| [L0-04](L0-04-result.md) | (1), coefficient bounds before (2), (9) | `D3AA92EC7352` |
