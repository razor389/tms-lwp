# A18-01 · Cancellation by the translations of the graph

22 December 2026 · [Card](A18.md) · [Vector fields](A18-01-fields.md) · [Estimate](A18-01-estimate.md) · [Result](A18-01.md)

Use the smooth physical setting of [A17 (1)](A17-01.md).
Write $q=d\phi$, $G=\mathbf g^{-1}$, $a_*=Q^{-1/2}$,
$A=a_*G$, $U=Gq$, $F_{ab}=\partial_a q_b=\sqrt Q\,\Theta_{ab}$.
Slopes and derivatives have ordinary graph coordinate components.
For covectors $j,l$ put $j^\sharp=Gj$, $l^\sharp=Gl$.
Use the signed contractions
$$
 N_{\rm eq}(\phi)=G^{ab}F_{ab},\qquad
 P=G^{ab}\partial_{ab}+C^a\partial_a,\qquad
 C^a=-2G^{ab}F_{bc}U^c .
$$
Here $N_{\rm eq}=0$ and $P$ is the linearization of $N_{\rm eq}$.
Indeed in a direction $f$ with $j=df$,
$$
 \delta_f G=-U\otimes j^\sharp-j^\sharp\otimes U,\qquad
 \delta_f U=a_*^2 j^\sharp-U(f)U,\qquad U(f)=U^b j_b .
$$
These follow by differentiating the inverse metric and using
$1-q(U)=Q^{-1}$. The divergence height equation equals
$a_*N_{\rm eq}=0$, so on this graph
$\mathcal L^\phi=\partial_a(A^{ab}\partial_b)=a_*P$.

## Second derivative and plane test

For $Pf=Pg_1=0$ define $S(f,g_1)=-\delta_f\delta_{g_1}N_{\rm eq}$
with directions held fixed. Since the undifferentiated and first
equations vanish, for $l=dg_1$ we have
$$
 \begin{aligned}
 a_* S(f,g_1)&=-\partial_a\big(D_q A^{ab}(q)[j]\,l_b\big),\\
 -D_q A^{ab}(q)[j]\,l_b
  &=a_*\big(U(f)l^{\sharp a}+U(g_1)j^{\sharp a}+U^a G(j,l)\big),\\
 S(f,g_1)&=2G^{ab}U^c(j_a\partial_{bc}g_1+l_a\partial_{bc} f)
                           +\mathcal C(j,l),\\
 \mathcal C(j,l)&=2\big(a_*^2F(j^\sharp,l^\sharp)-F(U,U)G(j,l)\\
 &\hspace{35mm}-U(g_1)F(U,j^\sharp)-U(f)F(U,l^\sharp)\big).
 \end{aligned} \tag{I1}
$$
For the last two lines differentiate
$Pg_1=G^{ab}\partial_{ab}g_1-2F(U,l^\sharp)$ in direction
$f$, using $\delta_f(l^\sharp)=-U G(j,l)-j^\sharp U(g_1)$,
and negate. All mixed time slots are included.

For the two **vertical** waves $z,w$ the target equation
is $PY=S(z,w)$. On a plane $P(U(zw))=S(z,w)$ by the product
rule. On a variable graph
$$
 \begin{aligned}
 S(z,w)-P(U(zw))
   &=2a_*^2F((dz)^\sharp,(dw)^\sharp)
       -2F(U,U)G(dz,dw)-[P,U]\big(zw\big),\\
 [P,U]&=2a_*^2 F^{ab}\partial_{ab}
                +(P U^c-U(C^c))\partial_c . \tag{I2}
 \end{aligned}
$$
Indeed $P(zw)=2G(dz,dw)$, and $U(G^{ab})$ accounts for
the last two terms of $\mathcal C$. For the commutator
use $\mathbf D_a U^b=a_*^2G^{bc}F_{ac}$ by
[A14 (B1)](A14-01-background.md). The Hessian term includes
$z F^{ab}\partial_{ab} w$, for which the plane cancellation
alone gives no bound at the requested order.

This term can persist even at zero signed Jacobi potential.
On the local null graph $\phi=F_0(u)$, $u=x^1-t$,
put $p=F_0'$, $v=x^1+t+\int_0^u p(\xi)^2\,d\xi$.
Here $Q=1$, $U=p(\partial_t+\partial_1)$, $C=0$,
$L'=\partial_t+\partial_1$, $b=n^{-1}=\sqrt{1+p^2}$.
We have $Pv=G(dv,dv)=0$ and $G(du,dv)=2$.
For $z=1$, $w=h(v)$ the source vanishes identically whereas
$P(U(zw))=8p'h''(v)$. This is a local test of the identity.

## Replacement for the plane correction

Given two vector fields $V_z,V_w$ set
$$
 \begin{aligned}
 j_a&=\partial_a z-F_{ac}V_z^c,& l_a&=\partial_a w-F_{ac}V_w^c,\\
 E_{z,a}^c&=\partial_a V_z^c-U^c j_a,&
 E_{w,a}^c&=\partial_a V_w^c-U^c l_a,\\
 \mathcal B&=V_z^c\partial_c w+V_w^d\partial_d z
                        -V_z^c V_w^d F_{cd}.
 \end{aligned} \tag{I3}
$$
In particular $E_{z,a}^c=\mathbf D_a V_z^c-U^c\partial_a z$
controls the **full** derivative error. The last term in
$\mathcal B$ is forced by translating both waves.
At a point freeze the values $v_0=V_z$, $v_1=V_w$ there.
Use $f=z-v_0^c q_c$ and $g_1=w-v_1^d q_d$ with these
values constant when taking their derivatives. Then
$df=j$, $dg_1=l$ at the point. Translation invariance gives
$$
 Pq_c=0,\qquad P(\partial_c w)=S(q_c,w),\qquad
 P F_{cd}=S(q_c,q_d). \tag{I4}
$$
The first identity differentiates $N_{\rm eq}=0$. The
second differentiates $Pw=0$ using $\delta_{q_c}P$,
and the third takes $w=q_d$. Thus $Pf=Pg_1=0$ as well.

Apply $P$ to (I3). Terms leaving both vector fields
undifferentiated sum to $S(z,w)-S(f,g_1)$ by (I4).
The terms with one derivative on a field and one on
a wave or on $F$ include
$2G^{ab}(\partial_a V_z^c)\partial_{bc} g_1$ and
the exchanged term. Their $U^c j_a,U^c l_a$ parts cancel
the two Hessians in (I1). The full residual is
$$
 \boxed{\begin{aligned}
 P(Y-\mathcal B)={}&\mathcal C(j,l)
   -2G^{ab}\big(E_{z,a}^c\partial_{bc} g_1
                          +E_{w,a}^c\partial_{bc} f\big)\\
 &-(P V_z^c)l_c-(P V_w^c)j_c
    +2G^{ab}(\partial_a V_z^c)(\partial_b V_w^d)F_{cd}.
 \end{aligned}} \tag{I5}
$$
Here $P$ acts componentwise. The undifferentiated $V_z,V_w$
in the frozen Hessians are their actual point values.
In particular they need no transport to another slice.
Differentiating $\partial_b V_z=U j_b+E_{z,b}$ and using
$Pz=Pq_c=0$ also gives
$$
 P V_z=G^{ab}\big((\partial_a U)j_b
      -U F_{bc}\partial_a V_z^c+\partial_a E_{z,b}\big)+C^b E_{z,b}.
 \tag{I6}
$$
This removes the unweighted second derivatives completely
from $PV_z$. Interchange $z,w$ for the other field.

The ordinary data of $Y-\mathcal B$ at zero are
$(-\mathcal B,-\partial_t\mathcal B)$ evaluated there, with
$$
 \partial_t\mathcal B=(\partial_t V_z^c)l_c+(\partial_t V_w^d)j_d
       +V_z^c\partial_{tc} w+V_w^d\partial_{td} z
       -V_z^cV_w^d\partial_t F_{cd}. \tag{I7}
$$
In particular the last derivative uses the actual graph
equation. Neither initial trace can be discarded.
