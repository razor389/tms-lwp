# L16-02 · One finite trace, tilted faces and Codazzi slots

25 December 2026 · [Card](L16.md) · [Conventions](../notes/notation.md)

**Conclusion.** (L16.1)–(L16.3) hold. The face error $E(|p|+E)$
is sharp uniformly down to $p=0$. Dropping a bracket can reverse
the curl sign. Derivatives alone cannot bound the slope ball.

## Frame, orientation and measures

Use $y=C_pX=(t,x)$ of [the frame module](../tex/frame.tex), retaining
the physical slices, $|p|\le A_1$, $Q_p\ge q_1>0$, $\ell=C_p^{-T}p$,
$q=dF\in C(J,H^\infty)$ on a smooth exact graph. Here $J$ is closed,
$0<|J|\le1$, $2/3\le\gamma\le3/4$, $E=\sup_J\|q\|_{H^{1+\gamma}}$
small, $\delta_p=E(|p|+E)$, $B^2=\sum_{j\ge0}2^j\|P_j q\|_\infty^2$,
$\mathcal I(I)=\int_I B^2dt$. Include the spatial ball $P_0$.
Constants depend only on plane bounds and cutoff, uniformly in
$\gamma$, times, interval, array length and higher norms. Use positive
component norms in $dt,dx$ except for stated contractions and measures.

Take the upward normal, $\Theta=a_q\partial q$, $\mathbf g=\mathbf g_q$,
$H=H_q$, $\varrho=\varrho_q$. The oriented projection frame $e_a$
has future $Y=e_0$. Use $T=-nHdt$, $n=(-H^{00})^{-1/2}$,
$\partial_t=nT+\beta_{\rm sh}$, $\beta_{\rm sh}^i=g^{ij}\mathbf g_{0j}$,
$$
 dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g,\qquad
 d\mu_g=\sqrt{\det g}\,dx,\qquad
 -\mathbf g(T,\mathfrak j)d\mu_g=\varrho\mathfrak j^0dx .
$$
For $T(u)=-|\nabla u|_g<0$, take $L'=Hdu$, $b^{-1}=-T(u)$,
$L=bL'=T+N$, $N=\nabla u/|\nabla u|_g$, $\underline L=T-N$,
$dV_{\mathbf g}=nb\,dt\,d\mu_\gamma\,du$.

The frame estimate gives $\|\mathbf D e(t)\|_\infty\lesssim B(t)^2$
and $\sum_j\|q_j\|_\infty\lesssim E$ for $q_j=P_jq$.
Since $U_{s_j}=m^{-1}\ell+O(E)$ and $Y_{j-1}=I+O(E)$, telescoping
$Y_j-Y_{j-1}=-U_{s_j}\otimes(q_j\circ Y_{j-1})$ gives
$Y_j=I-m^{-1}\ell\otimes s_j+O(E^2)$ for $s_j=\mathsf S_j q$.
Linear terms cancel in $Y_j^T\mathbf g_{s_j}Y_j-m$, so normalization
costs $O(E^2)$. As $|\ell|\simeq |p|$,
$$
 e=I-m^{-1}\ell\otimes q+O(E^2),\qquad
 |\mathbf g-m|+|H-m^{-1}|+|n-1|+|\beta_{\rm sh}|+
 |\varrho-1|+|e-I|\lesssim\delta_p .                         \tag{G1}
$$
Here $Q(p+C_p^Tq)\ge Q_p/2$ and $a_q,n,\varrho\simeq1$.

## Divergence and a single trace

Take a real locally $C^1$ form through both faces with
$(f,K)=\mathcal LG=(\mathbf D^\alpha G_\alpha,dG)$,
$K_{\alpha\beta}=\partial_\alpha G_\beta-\partial_\beta G_\alpha$.
Write $S=G\otimes G-\mathbf g H(G,G)/2$,
$\mathfrak j^\alpha=-S^\alpha{}_\beta Y^\beta$.
Differentiating the signed contraction gives
$\mathbf D^\alpha S_{\alpha\beta}=fG_\beta+G^\alpha K_{\alpha\beta}$,
$G^\alpha=H^{\alpha\beta}G_\beta$. Thus
$$
 \mathcal D=\varrho^{-1}\partial_\alpha(\varrho\mathfrak j^\alpha)
 =-G(Y)f-G^\alpha Y^\beta K_{\alpha\beta}
 -\tfrac12S^{\alpha\beta}(\mathbf D_\alpha Y_\beta+
                             \mathbf D_\beta Y_\alpha).           \tag{G2}
$$
With $h_a=G(e_a)$, $\epsilon_0=-1$, $\epsilon_i=1$, $S_{ac}=S(e_a,e_c)$,
$$
 \begin{aligned}
 f&=\sum_a\epsilon_a(e_a h_a-G(\mathbf D_{e_a}e_a)),\\
 K(e_a,e_c)&=e_a h_c-e_c h_a-G([e_a,e_c]),\\
 \mathcal D&=-h_0 f-\sum_a\epsilon_a h_a K(e_a,e_0)
 -\sum_{a,c}\epsilon_a\epsilon_c S_{ac}\mathbf g(\mathbf D_{e_a}Y,e_c).
 \end{aligned}
$$
In particular $|\varrho\mathcal D|\lesssim B^2|G|^2+|G||\mathcal LG|$.

In this frame $\mathfrak j=\tfrac12|h|^2e_0-\sum_i h_0h_i e_i$
is future causal or zero by $2ab\le a^2+b^2$. In an orthonormal
frame $(T,E_i)$ choose $Y=\tau T+rE_1$, $r\ge0$, $\tau=nY^0$,
$\tau^2-r^2=1$. Put $h_T=G(T)$, $z_i=G(E_i)$. Then
$$
 n\mathfrak j^0=S(T,Y)=\tfrac{\tau+r}4(h_T+z_1)^2+
 \tfrac{\tau-r}4(h_T-z_1)^2+\tfrac{\tau}2(z_2^2+z_3^2).
$$
As $\tau-r=1/(\tau+r)\simeq1$, $D=2\varrho\mathfrak j^0\simeq|G|^2$.
The spatial part $W=\mathfrak j-S(T,Y)T$ has
$|W|_g\le S(T,Y)$ and $\mathfrak j^i=W^i-\beta_{\rm sh}^i\mathfrak j^0$.
Thus $P=(2\varrho\mathfrak j^i)_i$ satisfies
$$
 |P|\le(n\sqrt{\lambda_{\max}(g^{-1})}+|\beta_{\rm sh}|)D
       \le c_*D,\qquad c_*=1+C\delta_p .                          \tag{G3}
$$
For spatially compact $\chi(t,x)$, upper and lower signs are
$$
 \int(\chi D)(s_2)\,dx-\int(\chi D)(s_1)\,dx
 =\int_{s_1}^{s_2}\!\!\int
  (2\chi\varrho\mathcal D+\chi_t D+\partial_x\chi\cdot P)\,dx\,dt
 \quad (s_1<s_2).
$$

Assume only $G(s)\in L^2$ and $\mathcal LG\in L^1_JL^2$ on the form.
For $\sigma=\pm1$ put $t=s+\sigma r$, $r\ge0$, $t\in J$.
Choose a smooth nonincreasing cutoff $\psi$ equal to one on
$(-\infty,0]$, zero on $[1,\infty)$, and set
$\chi_R(r,x)=\psi(|x|+c_*r-R)$ for $R>c_*|J|+1$. Its contribution
$\psi'(c_*D+\sigma x\cdot P/|x|)$ is nonpositive by (G3), and zero
near the origin. Thus $M_R(r)=\int\chi_R D(t)\,dx$ satisfies
$$
 M_R'\le CB^2(t)M_R+C\sqrt{M_R}\,\|\mathcal LG(t)\|_2 .
$$
Apply the integrating factor to $(M_R+\zeta^2)^{1/2}$, $\zeta>0$,
then send $\zeta$ to zero. Monotone convergence in $R$ gives
$$
 \sqrt{\mathcal M_G(t)}\le e^{C\mathcal I(I)}
 \left(\sqrt{\mathcal M_G(s)}+C\|\mathcal LG\|_{L^1_I L^2}\right),
 \qquad \mathcal M_G(t)=\int D(t)\,dx,
                                                               \tag{G4}
$$
for the closed interval $I$ between $s,t$. This proves the first
uniform bound. A fixed cutoff with error
$CR^{-1}\int_J\|G(t)\|_2^2dt$ **before** this step would assume an
unproved finite integral.

Now that error tends to zero. Dominated convergence for the integrable
divergence gives $\mathcal M_G'=2\int\varrho\mathcal D\,dx$ a.e.
and absolute continuity through the actual faces. Local continuity
and the uniform bound give weak $L^2$ continuity by approximation
with compact tests. The matrix of $D$ in coordinates is uniformly
coercive and continuous in $L^\infty_x$ in time by smooth frame
convergence and graph bounds. Freezing it at the limit time gives
convergence of the squared norms in that fixed inner product. Weak
convergence and this norm convergence give strong continuity.

Sum the masses of a finite array to obtain $\mathcal M$, treating
real and imaginary parts separately. Cauchy–Schwarz over entries gives
$$
 \begin{aligned}
 |\partial_t\sqrt{\mathcal M+\zeta^2}|&\le
 C(B^2\|G\|_2+\|\mathcal LG\|_2)\quad\text{a.e.},\\
 |\sqrt{\mathcal M(t)}-\sqrt{\mathcal M(s)}|&\le
 C\int_I(B^2\|G\|_2+\|\mathcal LG\|_2)\,dt .
 \end{aligned}                                                  \tag{G5}
$$
The last line follows by integration then $\zeta\downarrow0$.
It includes zero mass and has coefficient one on the starting norm.

## The first variation and its sharpness

The time component of the current in the $e$ frame gives
$$
 \begin{aligned}
 D&=\varrho(e_0^0|h|^2-2e_i^0h_ih_0),\\
 D-|h|^2
 &= (\ell_{\rm sp}\cdot q_{\rm sp})|h|^2
  -2\ell_0 h_0 q_{\rm sp}\cdot h_{\rm sp}+O(E^2)|h|^2.           \tag{G6}
 \end{aligned}
$$
Indeed $\varrho=1+m^{-1}(\ell,q)+O(E^2)$ and
$e_a^0=\delta_a^0+\ell_0q_a+O(E^2)$ by (G1), with $q_a$ here a
coordinate component. The time slope cancels to first order.
After integration and division by the sum of the two norms,
$$
 |\sqrt{\mathcal M}-\|\widehat G\|_2|\lesssim\delta_p\|G\|_2,
 \qquad \widehat G=(G(e_a))_a .
$$
This holds also at zero by coercivity. Thus (G5) applies to the
change in $\|\widehat G\|_2$ at the additional cost
$C\delta_p(\|G(t)\|_2+\|G(s)\|_2)$, retaining coefficient one.

For later use write $c=Q_p^{-1}$, $\ell^\alpha=m^{\alpha\beta}\ell_\beta$,
$A(v)=1+m^{-1}(\ell,v)$. By $C_p^TmC_p=m+p\otimes p$,
$m^{-1}(\ell,\ell)=1-c$. The two-column update of $m$ by columns
$\ell,v$ and rows $v^T,(\ell+v)^T$ gives
$$
 \varrho_v^2=A(v)^2+c\,m^{-1}(v,v),\qquad
 \partial_{v_\alpha}\log\varrho_v=U_v^\alpha .                    \tag{G7}
$$
The derivative follows by differentiating the determinant of
$\mathbf g_v$.

All finite-energy examples below use the convergent series in
[frame §3.1](../tex/frame.tex) with compatible Fourier support
inside the unit ball and small data. Its proof applies to every
admissible plane since the linear matrices at zero are the same
and the rational coefficient expansions are uniform. Take a fixed
interval $[0,(\log 2)/2]$.

Choose a unit vector $d$ along $\ell_{\rm sp}$, arbitrary when
zero. On the initial face use $F_1=0$,
$F_0=\alpha(x\cdot d)\eta(x)$, $\eta$ real even Schwartz,
$\eta(0)=1$, Fourier support in $|\xi|<1/2$, $\alpha>0$ small.
Then $E\simeq\alpha$ and $v=\partial_xF_0$ obeys $v\cdot d\ge\alpha/2$
near zero uniformly in $d$. On this face $q=(0,v)$ and only
block zero contributes. Write $A=A(q)$, so $\varrho^2=A^2+c|v|^2$.
From $Y_0=I-U_q\otimes q$ and $1-(\ell+q)(U_q)=a_q^2$ its
Gram matrix is $m-a_q^2 q\otimes q$. Normalization fixes the
time column and multiplies the spatial direction $v$ by
$(1-c|v|^2/\varrho^2)^{-1/2}=\varrho/A$. By (G7),
$U_q^0=-\ell_0 A/\varrho^2$. Hence exactly
$$
 e_0=\partial_t,\qquad e_i^0=\ell_0 v_i/\varrho .
$$
Choose $h=f(1,-\sigma d)/\sqrt2$, $\sigma\ell_0=|\ell_0|$,
$\sigma=\pm1$, with nonzero smooth $f$ compactly supported in that
neighborhood. Take $G=e^{-T}h$ throughout $J$ (inverse transpose).
Then $\mathcal LG$ has finite norm and
$$
 D-|h|^2=\left((|\ell_{\rm sp}|+|\ell_0|)\,v\cdot d+
                 \frac{c|v|^2}{\varrho+A}\right) f^2
          \gtrsim \alpha(|p|+\alpha)f^2.                          \tag{G8}
$$
This proves sharpness for the difference of square roots by dividing
the integrated identity by their sum. Both the spatial volume term
and the mixed time term in (G6) are necessary.

## Codazzi columns

For $b=0,1,2,3$ take $G^{(b)}=\Theta(\cdot,e_b)$,
$w_{ab}=G^{(b)}(e_a)$. Full symmetry of $\mathbf D\Theta$ and
$\operatorname{tr}_{\mathbf g}\Theta=0$ give
$\mathbf D^\alpha\Theta_{\alpha\lambda}=0$. The product rule yields
$$
 \begin{aligned}
 f^{(b)}&=H^{\alpha\beta}\Theta(\partial_\beta,\mathbf D_\alpha e_b),\\
 K^{(b)}_{\alpha\beta}
 &=\Theta(\partial_\beta,\mathbf D_\alpha e_b)
      -\Theta(\partial_\alpha,\mathbf D_\beta e_b).              \tag{G9}
 \end{aligned}
$$
In the scalar trace $\sum_a\epsilon_a e_a w_{ab}$ subtract
$\sum_a\epsilon_a\Theta(\mathbf D_{e_a}e_a,e_b)$ to obtain $f^{(b)}$.
From $e_cw_{ab}-e_aw_{cb}$ subtract $\Theta([e_c,e_a],e_b)$ to
obtain $K^{(b)}(e_c,e_a)$. These are exactly the first-slot terms
of [source (1.6)](../tex/source.tex), leaving both second-slot
contributions to the curl as in (G9). The argument requires the
exact tensor, without any projection of its time row.

By the full frame estimate $\sum_b|\mathcal LG^{(b)}|\lesssim B^2|\Theta|$.
The solved equation gives $|\partial_tq|\lesssim|\partial_xq|$, so
the traces and sources meet (G4)'s assumptions. For the sum
$\mathcal M_*=\sum_b\mathcal M_{G^{(b)}}\simeq\|w\|_2^2\simeq\|\Theta\|_2^2$,
(G2) gives $|\mathcal M_*'|\lesssim B^2\mathcal M_*$. A single
integrating factor in either direction yields
$$
 \sup_J\|w\|_2\lesssim e^{C\mathcal I(J)}\|\partial_xq(s)\|_2 .
$$

**Sign test on an exact graph.** For the horizontal plane when
admissible, take $F_1=0$,
$F_0=\alpha[x_1+(x_1^2+x_2^2)/2]\eta(x)$ with the same cutoff.
At $t=0$ the spatial frame is $(I+vv^T)^{-1/2}$ by the single
projection, where $v=\partial_x F_0$. At the origin $v=\alpha dx^1$,
$\partial_{11}F_0=\partial_{22}F_0=\alpha$, all other second spatial
derivatives zero. Write $a=(1+\alpha^2)^{-1/2}$. Differentiating
$I+(a-1)vv^T/|v|^2$ with $a$ evaluated at the varying $v$ gives
$\partial_2e_1=(a-1)\partial_2$, $\partial_2e_2=(a-1)\partial_1$.
The connection adds $\alpha^2a^2\partial_1$ to the second and zero
to the first. Since $e_1=a\partial_1$ at the point,
$$
 \mathbf D_{e_2}e_1=-(1-a)e_2,\quad
 \mathbf D_{e_2}e_2=(1-a)e_1,\quad \mathbf D_{e_1}e_2=0 .
$$
With $\Theta(e_1,e_1)=\alpha a^3$, $\Theta(e_2,e_2)=\alpha a$,
$$
 K^{(2)}(e_2,e_1)=\alpha(1-a)a^3>0,\qquad
 e_2w_{12}-e_1w_{22}=\alpha(1-a)(a^3-a)<0 .
$$

## The conserved density and the spatial ball

Define $R(v)=\varrho_v-A(v)$, $A=A(q)$. By (G7),
$$
 \begin{aligned}
 R(q)&=\frac{c\,m^{-1}(q,q)}{\varrho+A},\\
 R_{v_\alpha}(q)&=\frac{c\,m^{\alpha\beta}q_\beta-\ell^\alpha R(q)}
                      {\varrho}
 =\frac{(C_p m^{-1}(p+C_p^Tq))^\alpha}
        {\sqrt{Q_p}\sqrt{Q(p+C_p^Tq)}}-\ell^\alpha .
 \end{aligned}
$$
The last expression follows by differentiating the physical
determinant. Its divergence in $y$ is zero since
$\sum_\alpha(C_p)^\alpha{}_\beta\partial_{y^\alpha}=\partial_{X^\beta}$
and the physical graph solves the equation. With $q_{\rm t}=q(\partial_t)$,
the following is a coordinate density for $dt\,dx$,
$$
 \mathfrak h^\alpha=\delta^\alpha_0R(q)-q_{\rm t}R_{v_\alpha}(q),
 \qquad
 \partial_\alpha\mathfrak h^\alpha
  =R_{v_\alpha}(q)(\partial_tq_\alpha-\partial_\alpha q_{\rm t})=0 .
$$
Equivalently $J_R=\mathfrak h/\varrho$ satisfies
$\sum_a\epsilon_a\mathbf g(\mathbf D_{e_a}J_R,e_a)=0$,
$-\mathbf g(T,J_R)d\mu_g=\mathfrak h^0dx$.
Substitution yields
$$
 \mathfrak h^0=
 \frac{c[(\varrho+\ell^0q_{\rm t})|q_{\rm sp}|^2+
        (1+\ell_{\rm sp}\cdot q_{\rm sp})q_{\rm t}^2]}
      {\varrho(\varrho+A)}
 =\tfrac c2|q|^2+O(|q|^3),\qquad |\mathfrak h^i|\lesssim |q|^2 .
                                                               \tag{G10}
$$
Both weights are positive uniformly, including for temporal tilt.
A smooth spatial cutoff at radius $R_*$ costs at most
$CR_*^{-1}\int_J\|q(t)\|_2^2dt\to0$ by the assumed graph regularity.
Thus $\int\mathfrak h^0dx$ is constant. In particular
$$
 \sup_J\|P_0 q\|_2\lesssim\sup_J\|q\|_2\lesssim\|q(s)\|_2.
$$
Only the second bound uses the full conservation law. The first
uses a bounded spatial multiplier, with no projected conservation
asserted.

**Failed derivative bound.** Take any admissible plane, $F_1=0$,
$F_0=\alpha r^{1/2}\eta(rx)$ for $0<r<1$ and fixed small $\alpha$.
The initial data have $\|P_0q\|_2=\|q\|_2=\alpha\|\partial_x\eta\|_2$
and $\|\partial_{t,x}q\|_2\lesssim\alpha r$ by the solved row.
These are traces of exact graphs by the same series. In fact
$\sup_J\|\partial_{t,x}q\|_2\lesssim\alpha r$ on the fixed interval,
since the series bound at degree $k$ has Fourier radius at most $kr$,
so a further spatial derivative costs $kr$ against geometric decay.
This excludes control even by the unprojected derivative supremum.

## Null checks for the current

For a regular phase $v$ write $\lambda=-T(v)>0$,
$\rho=|\nabla v|_g>0$, $N=\nabla v/\rho$, $L=T+N$ as a proxy,
$Y=\tau T+rN+V^Ae_A$, $z_A=G(e_A)$. Since $Hdv=\lambda T+\rho N$,
$$
 \begin{aligned}
 -\mathfrak j(v)&=\rho S(L,Y)
    -\frac{H(dv,dv)}{\lambda+\rho}S(T,Y),\\
 S(L,Y)&=\frac{\tau-r}{2}
     \left|z+\frac{VG(L)}{\tau-r}\right|^2+
          \frac{G(L)^2}{2(\tau-r)} .
 \end{aligned}
$$
The square uses $\tau^2-r^2-|V|^2=1$. The outward face of
$\{u\ge u_*\}$ on the exact level contributes
$n S(L,Y)\,dt\,d\mu_\gamma$ by coarea. The positive components
are $G(L),G(e_A)$, leaving $\Theta(\underline L,\underline L)$
uncontrolled across the four columns. With $\lambda,\rho\simeq1$,
a nonnegative normalized level weight of width $d$ and supremum
$O(d^{-1})$ costs at most
$Cd^{-1}\int_I\|H(dv,dv)_+\|_\infty\|G(t)\|_2^2dt$
in negative flux. A negative defect adds a positive term.

On any plane with $q=0$, $u=x^1-t$ gives $L=L'=\partial_t+\partial_1$,
$n=b=1$. For $G=du$ and $v=u+\eta t$, $-\mathfrak j(v)=-\eta$,
$H(dv,dv)=2\eta-\eta^2$, testing both signs.

For a nontrivial local jet in any chart set $\xi=du=dx^1-dt$,
$q=\kappa(u)\xi$, $\kappa\kappa'\ne0$ small, and raise a sharp
by $m^{-1}$. With $A=1+\kappa m^{-1}(\ell,\xi)$, direct multiplication
gives $\varrho=A$, $L'=H\xi=\xi^\sharp/A$, $b=A/n$,
$U_q=\ell^\sharp/A+c\kappa\xi^\sharp/A^2$. The graph is exact since
$\partial q=\kappa'\xi\otimes\xi$. A parallel test frame is
$$
 e=I-Z\otimes\xi,\qquad
 Z=\kappa\ell^\sharp/A+c\kappa^2\xi^\sharp/(2A^2).
$$
Indeed $\xi\circ e=\xi/A$ and $\partial_\kappa Z=U_q/A$ cancel the
connection. Parallel transport from $\kappa=0$ gives orthonormality.
For $G=h(t)\xi$ we have $f=h'/A$, $K=h'dt\wedge\xi$,
$\mathfrak j=h^2\xi^\sharp/A^2$. Both source terms of (G2) contribute
$hh'/A^2$, agreeing with the density divergence.
Here $\mathfrak h=c\kappa^2\xi^\sharp/A$ and
$v=u+\eta t$ gives defect $2\eta/A-\eta^2/n^2$ and
$-\mathfrak j(v)=-\eta h^2/A^2$. This local check makes no assertion
of global square integrability.

## Scope and locators

The first separate issue is an estimate for
$\| (2^{j\gamma}\sup_J\|P_j w\|_2)_{j\ge0}\|_{\ell^2}$ from one
trace. No time supremum passes inside that sum here. No rough
construction, dispersive or endpoint assertion follows. The tests
above are self-checks within this independent derivation.

| Local source | Locator and use | SHA-256 prefix |
|---|---|---|
| [Card](L16.md) | (L16.1)–(L16.3) | 13AADEB1C4D1 |
| [Frame](../tex/frame.tex) | eq:frame-metric through eq:frame-solved, Lemma 1 and its proof, sec:frame-series | B24472725A08 |
| [Source](../tex/source.tex) | sec:src-identity, eq:src-slots and eq:src-form | 002E316EA05A |
| [Current](L1-01-current.md) | (C1)–(C10) tested | 5E965E162F25 |
| [L1](L1-04-result.md) | Energy claims by (1)–(3) tested | C6F2E0B6C6CA |
| [L2](L2-04-result.md) | Face comparison following (6) tested | D13B131FD99B |
| [L6](L6-04-result.md) | Trace argument before (10) tested | 314073B00788 |
