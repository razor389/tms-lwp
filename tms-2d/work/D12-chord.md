# D12a · The projected chord on short time intervals

22 December 2026 · [Question](D12.md) · [Frame](D08-frame.md) · [Original kernel](D08-chord.md)

## 1. The conditional propagation estimate

Use the normalized harmonic graph coordinates of the conventions
at the end. Let $|p|\le A_1$, $Q_p\ge q_1>0$. On a closed
interval $0<|J|\le1$ take a smooth timelike minimal graph
with perturbation slope $q=dF\in C_JH^\infty$. Write $q_l=P_lq$,
$\mu_l=2^l$, $r_l=\mu_l^{-1}$, $s_l=S_lq$, with the spatial
ball at $l=0$. The temporary bounds are
$$
 E=\sup_J\|q(t)\|_{H^{4/3}}\le e_*,
 \qquad \mathcal I(J)=\int_J B^2\,dt\le m_*,
 \qquad B^2=\sum_{l\ge0}\mu_l\|q_l(t)\|_\infty^2 . \tag{1}
$$
Here $E$ denotes a norm and $E_v$ the ambient tangent map
at slope $v$. Use positive component norms, $dt,dx$ and
$1/3\le\sigma\le7/8$. Write $e_a$ for the orthonormal frame
of D08a, $e_0$ future, and $w_{ab}=\Theta(e_a,e_b)$ for
$\Theta=a_q\partial q$.

**Proposition.** For $e_*,m_*$ sufficiently small and either
time face $t_0$,
$$
\begin{aligned}
 \|q\|_{X_{1+\sigma}}+\|(\partial q,\Theta,w)\|_{X_\sigma}
   &\lesssim E_{\sigma,0}=\|q(t_0)\|_{H^{1+\sigma}},\\
 \|V\|_{X_a}^2&=\sum_{l\ge0}\mu_l^{2a}\sup_J\|P_l V(t)\|_2^2 .
\end{aligned} \tag{2}
$$
The derivative includes time. Constants may depend on the
plane bounds and fixed cutoffs. They are uniform in the graph,
higher norms, $\sigma$, $|J|$, both directions and the dyadic
scales. There is no smallness condition on a higher initial norm.

D12a–c give the proof, including D02 (8)–(11). We use
$\mathcal I(J)$ in place of $\int_J(B+E)^2\,dt$.
D12d–e improve the powers of the thickness parameter.
D12f tests the short-interval geometry. Removing (1) from
the hypotheses is a further question.

## 2. A path between the endpoints

Fix $j\ge1$, $r=2^{-j}$. Take $P=(t,x)$ and
$R=(t',y)=P+h$, $h=(\tau,z)$, with $t,t'\in J$,
$|h|\le C_0r$. There is no lower bound on $|J|/r$.
Write $B_P=B(t)$, $B_R=B(t')$ and denote by $[t,t']_*$
the interval between the times in either order. Set
$$
 D_h=B_P+r^{-1}\int_{[t,t']_*} B,\qquad
 W_h=B_P^2+r^{-1}\int_{[t,t']_*} B^2 .
$$
Then $D_h^2\lesssim W_h$. At $P$ freeze
$v=s_j(P)$, $\widehat e=e^{(j)}(P)$,
$\pi=m^{-1}(\bar e^{(j)}(P))^T\bar m$, where
$\bar e^{(j)}=E_{s_j}e^{(j)}$. The chord variable is
$$
\begin{aligned}
 r\vartheta&=\pi\Delta X,\qquad \Delta X=X(R)-X(P),\\
 \epsilon_F&=F(R)-F(P)-v(h),\\
 \Delta X&=E_v(h+U_v\epsilon_F)+a_v\nu_v\epsilon_F,\qquad
 r\widehat e\vartheta=h+U_v\epsilon_F .
\end{aligned} \tag{3}
$$
Here $\pi E_v=\widehat e^{-1}$ and $\pi\nu_v=0$.
The selection in D08b §2 used a window of length comparable
to $r$. Use instead
$$
 P\longrightarrow R_0=(t,y)\longrightarrow R .
$$
In coordinate length along this path the integrals of $B$
and $B^2$ are at most $Cr D_h$ and $Cr W_h$.

By the slice bounds of D08a and D11a §2 we have, at each time,
$$
\begin{aligned}
 \|\partial s_j\|_\infty
   &\lesssim\min(r^{-1/2}B,Er^{-2/3}),\\
 \|A_j\|_\infty
   &\lesssim\min(B^2,E^2r^{-1/3}),\\
 \mathcal R_j&=\sum_{l>j}\|q_l\|_\infty
       \lesssim\min(\sqrt r B, E r^{1/3}).
\end{aligned} \tag{4}
$$
Here $A_j=(e^{(j)})^{-1}\mathbf D^{s_j}e^{(j)}$ is the
partial connection in the frame. D08a (2) and (6)–(7)
are pointwise in time. In particular
$\partial_t s_j=S_j(J^i(q)\partial_i q)$, with high inputs
estimated after moving the derivative onto $S_j$ or onto
$J^i(q)$ as in D11a §2. No equation for a truncated graph
is used. Integrate the first line and then integrate $q-v$,
using also the last line. This gives
$$
 \sup_{\rm path}|s_j-v|+r^{-1}|\epsilon_F|
  \lesssim\min(\sqrt r D_h,E r^{1/3}). \tag{5}
$$

## 3. Differentiation in the full frame

Write $\bar e=E_qe$ and
$\Xi_c=(e_c^P+e_c^R)\vartheta$, differentiating the two
independent endpoints. We claim
$$
 |\Xi_c(P,R)|\lesssim
 \min\left(E^2 r^{-1/3},\,B_P^2+B_R^2+
                     r^{-1}\int_{[t,t']_*}B^2\right),
 \qquad c=0,1,2. \tag{6}
$$
To see this, the immersion and the skewness of $m A_j$
give the identities of D08b §4,
$$
\begin{aligned}
 r\Xi_c&=(\partial_{e_c(P)}\pi)\Delta X+
                         \pi(\bar e_c(R)-\bar e_c(P)),\\
 (\partial_Y\pi)\Delta X&=-A_j(Y)r\vartheta+
         a_v^2m^{-1}\widehat e^T(\partial_Y s_j)^T\epsilon_F,\\
 \pi\nu_{v'}&=-a_{v'}m^{-1}\widehat e^T(v'-v)^T .
\end{aligned} \tag{7}
$$
Indeed the differentiated ambient frame has tangential
component $\bar e^{(j)} A_j(Y)$ and normal component
$a_{s_j}\nu_{s_j}\otimes((\partial_Ys_j)e^{(j)})$.
Also $\bar m(\nu_v,\Delta X)=a_v\epsilon_F$ and
$E_v=E_{v'}-Z\otimes(v'-v)$. These formulas fix both signs
in (7).

For the projection derivative use (4)–(5) at $P$.
Its cost is $Cr W_h$. With $\pi$ fixed at $P$, the
partial frame derivative along the path at time $s$ satisfies
$$
 |\pi\partial\bar e^{(j)}|
 \lesssim B(s)^2+|s_j-v|r^{-1/2}B(s).
$$
Its path integral is bounded by $Cr W_h$. To pass to the
full frame, use D08a (8) at $A=P,R$. At each $l>j$ the
normal term after projection costs $C|s_l(A)-v|\,|q_l(A)|$,
and the Gram increment costs $C|q_l(A)|^2$. Thus
$$
 |\pi(\bar e-\bar e^{(j)})(A)|
 \lesssim |s_j(A)-v|\mathcal R_j(t_A)+\mathcal R_j(t_A)^2 .
 \tag{8}
$$
At $P$ only the square remains. At $R$ the expression is
at most $Cr(D_h B_R+B_R^2)$. This proves the second bound
in (6). The other follows by the $E$ bounds in (4)–(5)
at every step, using path length $O(r)$. In particular
(6) proves D12 (2) with no division by the length of $J$.

## 4. Coverage of a thin profile

Fix $0<\eta<1/16$, $d=\eta r$, and require $8d\le |J|$.
Use $\iota=1$ on the earlier closed half $J^+$ and
$\iota=-1$ on the later closed half $J^-$. At their common
midpoint both constructions are used. It suffices to assume
$$
 \delta_p=E(|p|+E)\le c\eta , \tag{9}
$$
with $c$ small. This follows from $E\le c_1\eta$ for a
suitable fixed $c_1$. In fact $|U_{s_l}|\lesssim |p|+E$,
$\mathbf g_{s_l}-m=O(\delta_p)$ and the transition product
D11a (3) differs from identity by $O((|p|+E)\sum_l\|q_l\|_\infty)$.
The Gram normalization then gives $|\widehat e-I_3|\lesssim\delta_p$.
The full density satisfies $|\varrho-1|\lesssim\delta_p$.

At fixed $P$, $h\mapsto r\vartheta$ fixes zero and has
derivative
$$
 r\partial_R\vartheta=\widehat e^{-1}
          (I_3+U_v\otimes\zeta),\qquad \zeta=q(R)-v . \tag{10}
$$
It differs from identity in derivative by $O(\delta_p)$,
so is injective on the time slab and preserves orientation.
For $1\le\iota\vartheta^0/\eta\le2$, $|\vartheta_{\rm sp}|\le1/4$
the preimage exists and satisfies
$$
 d/2\le\iota\tau\le3d,\qquad |z|\le r . \tag{11}
$$
Indeed solve $h=r\widehat e\vartheta-U_v\epsilon_F$ by
contraction on the closed ball of radius $C\delta_p r$
about $r\widehat e\vartheta$. Its center differs from
$r\vartheta$ by $O(\delta_p r)$. Take $C$ large first
and $c$ in (9) sufficiently small. The whole ball satisfies
(11) and lies strictly inside the time domain since
$3d\le3|J|/8$. If $\delta_p=0$ the map is the identity.
There is no extension through either time face.

The density after the change of variables is
$$
 r^{-3}dV_{\mathbf g}(R)=\mathcal J(P,R)\,d\vartheta,\qquad
 \mathcal J=\frac{\varrho(R)}{\varrho_v(1+\zeta(U_v))}
 =\left(1+\frac{a_v^2 H_v(\zeta,\zeta)}
                    {(1+\zeta(U_v))^2}\right)^{1/2} . \tag{12}
$$
Here $\det\widehat e=\varrho_v^{-1}$, and the last step
is the rank-one determinant identity applied to
$E_{q(R)}=E_v(I_3+U_v\otimes\zeta)+a_v\nu_v\otimes\zeta$.
The contraction can have either sign. Equations (4)–(5)
give $|\mathcal J-1|\lesssim|\zeta|^2\lesssim E^2r^{2/3}$,
uniformly even at $|J|=8d$.
