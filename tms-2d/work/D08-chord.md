# D08b · Differentiating the immersion chord

22 December 2026 · [Frame bounds](D08-frame.md) · [Original kernel](D01-forms.md)

## 1. Two endpoint estimates

Use D08a. We work at the spatial output scale
$r=\lambda^{-1}=2^{-j}$. Let $J\subset I$ be a closed interval,
$r\le c_*|J|$, and take $P=(t,x)$, $R=(t',y)$ in
$J\times\mathbb R^2$. Put $h=R-P=(\tau,z)$.
Fix $C_0\ge1$ and take $C_0c_*\le1/4$. Define
$$
 W=J\cap[t-C_0 r,t+C_0 r],\qquad
 \mathcal A_r f(t)=\frac1r\int_W f(l)\,dl,\qquad D=\mathcal A_r B(t).
$$
Set $B_P=B(t)$ and $B_R=B(t')$. Use the partial slope and frame
at $P$,
$$
 v=s_j(P),\quad \widehat e=e^{(j)}(P),\quad
 \pi=m^{-1}(\bar e^{(j)}(P))^T\bar m,\qquad
 r\theta=\pi(X(R)-X(P)).
$$
The vector $\theta$ gives three frame components of the projected
chord. We have $\pi E_v=\widehat e^{-1}$, $\pi\nu_v=0$ and
$\pi\bar e^{(j)}(P)=I_3$. The scale $j$ stays fixed as $P$ varies.

**Claim.** For every $|h|\le C_0r$ and $b=0,1,2$,
with $\mathbf u_b$ the $b$th standard column of $I_3$,
$$
\begin{aligned}
 |e_b^P(r\theta)+\mathbf u_b|
     &\lesssim\min(\varepsilon^2r^{2/3},\,rD B_P),\\
 |e_b^R(r\theta)-\mathbf u_b|
     &\lesssim\min(\varepsilon^2r^{2/3},\,rD(D+B_R)).
\end{aligned} \tag{1}
$$
These derivatives use the **full** frame at the two points.
The first differentiates the projection as well as the chord.
The estimates apply even at equal times. The constants may
depend on $C_0$.

## 2. A bound on a time window

The first improvement in (1) comes from a truncated square sum.
For $l\in W$ define
$$
 B_{\le j}(l)=
 \left(\sum_{k=0}^j\mu_k\|q_k(l)\|_\infty^2\right)^{1/2}.
$$
Since $C_0r\le |W|\le2C_0r$, choose $\sigma\in W$ with
$B(\sigma)\le C D$. D08a (2) gives
$\|\partial_t q_k\|_\infty\lesssim\sqrt{\mu_k} B$ by subtracting
two consecutive partial sums. Thus at every $l\in W$
$$
 B_{\le j}(l)
 \le B(\sigma)+C\left(\sum_{k\le j}\mu_k^2\right)^{1/2}
                 \int_W B
 \lesssim D . \tag{2}
$$
In the sum giving D08a (6) apply Cauchy–Schwarz over just
$k\le j$ on the undifferentiated factors. The normalized
derivatives have square sum bounded by $C B(l)^2$ by D08a (2).
The same estimate passes through the Gram derivative. With
$A_j$ the connection matrix of $e^{(j)}$ for $\mathbf g_{s_j}$,
$$
 \|A_j(l)\|_\infty
 \lesssim\min(\varepsilon^2 r^{-1/3},\, B_{\le j}(l)B(l))
 \lesssim\min(\varepsilon^2 r^{-1/3},\,D B(l)).
 \tag{3}
$$

There is an analogous improvement for the upper tail. For
$k=j+n$, $n>0$, use the size on the slice and also integrate
the time derivative from $\sigma$. This gives
$$
 \|q_k(l)\|_\infty
 \lesssim\sqrt r\min(2^{-n/2}B(l),\,2^{n/2}D).
$$
Summing first below and then above $2^n=B(l)/D$ gives
$$
 \mathcal R_j(l)=\sum_{k>j}\|q_k(l)\|_\infty
 \lesssim\min\big(\varepsilon r^{1/3},\,\sqrt r B(l),
                                      \sqrt{r D B(l)}\big) . \tag{4}
$$
If $B(l)\le D$ use the first branch of the block estimate
throughout. For $D=0$ the slope vanishes on $W$. The bound
in $\varepsilon$ is the usual spatial tail from D08a §5.

One can obtain the mixed estimate of (4) directly by dual
weights. With $d_k(l)=\|q_k(l)\|_\infty$, D08a (2) and
Minkowski from $\sigma$ give
$$
 \|(\mu_k^{-1/2}d_k(l))_{k>j}\|_{\ell^2}
 \lesssim rB(\sigma)+\int_W B\lesssim rD .
$$
In $\mathcal R_j(l)^2$ sum first over $j<k\le m$ and use
symmetry. The product of $\mu_k^{-1/2}d_k$ and
$\mu_m^{1/2}d_m$ has remaining factor $2^{(k-m)/2}$, summable
in $m-k$. Cauchy–Schwarz gives the same bound $CrD B(l)$.

## 3. A path through a selected time

Use the coordinate path
$$
 (t,x)\ \longrightarrow\ (\sigma,x)\
 \longrightarrow\ (\sigma,y)\ \longrightarrow\ (t',y).
$$
It has length at most $Cr$. The integral of $B$ against
coordinate length is bounded by
$2\int_W B+|z| B(\sigma)\lesssim rD$.
At each point $A$ on this path use D08a (9) and integrate
$\partial s_j$ from $P$ to $A$. Putting
$\epsilon_F=F(R)-F(P)-v(h)$, we obtain
$$
 \sup_{\rm path}|s_j(A)-v|+r^{-1}|\epsilon_F|
       \lesssim\min(\varepsilon r^{1/3},\,\sqrt r D). \tag{5}
$$
Indeed $\epsilon_F$ is the integral of $q-v$ along the path.
For its upper part use $|q-s_j|\lesssim\sqrt r B$ and the
integral just proved. The other bound follows from
$|\partial s_j|\lesssim\varepsilon r^{-2/3}$ and the uniform
tail. On the one-sided profile support of §5 the straight segment
also works, since $|\tau|\gtrsim r$ there. The path above avoids
division by the time difference.

## 4. Separate differentiation

The chord has the exact resolution
$$
 \Delta X=X(R)-X(P)=E_v(h+U_v\epsilon_F)+a_v\nu_v\epsilon_F .
$$
Write $\partial_Y$ for a coordinate directional derivative.
Since $m A_j(Y)$ is skew, the derivative of the projection at
$P$ in direction $Y$ has the following action on the chord,
$$
 (\partial_Y\pi)\Delta X
   =-A_j(Y)\,r\theta+
      a_v^2 m^{-1}\widehat e^T(\partial_Y s_j)^T\epsilon_F . \tag{6}
$$
Indeed
$\partial_Y\bar e^{(j)}=\bar e^{(j)} A_j(Y)+
a_{s_j}\nu_{s_j}\otimes((\partial_Ys_j)e^{(j)})$.
For the normal term use $\bar m(\nu_v,\Delta X)=a_v\epsilon_F$.
By (3), (5), $|\Delta X|\lesssim r$ and D08a (9), (6) costs
at most $C\min(\varepsilon^2 r^{2/3},rD B_P)$ for $Y=e_b(P)$.

It remains to project the derivatives of the two endpoints,
$$
 e_b^P(r\theta)=(\partial_{e_b(P)}\pi)\Delta X-\pi\bar e_b(P),
 \qquad e_b^R(r\theta)=\pi\bar e_b(R).
$$
In what follows $\pi$ is fixed at the center. For any nearby
slope $w$,
$$
 \pi\nu_w=-a_w m^{-1}\widehat e^T(w-v)^T .
$$
This follows by writing $E_v=E_w-Z\otimes(w-v)$. Therefore,
along the selected path,
$$
 |\pi\partial\bar e^{(j)}(A)|
 \lesssim |A_j(A)|+|s_j(A)-v|\,|\partial s_j(A)|
 \lesssim\min(\varepsilon^2r^{-1/3},D B(t_A)).
$$
Here $t_A$ denotes the time of $A$. Integrate to get
$$
 |\pi\bar e^{(j)}(R)-I_3|
       \lesssim\min(\varepsilon^2 r^{2/3},rD^2).
$$

For either endpoint $A=P,R$ apply $\pi$ to D08a (8) at all
levels $k>j$. Each term costs
$C(|s_k(A)-v|\,|q_k(A)|+|q_k(A)|^2)$. With (4) the sum is
bounded by
$$
 C\big(|s_j(A)-v|\,\mathcal R_j(t_A)+\mathcal R_j(t_A)^2\big).
$$
At $P$ the first term vanishes and the second is at most
$C\min(\varepsilon^2 r^{2/3},rD B_P)$. At $R$ use (5)
on the first factor and $\mathcal R_j(t')\lesssim\sqrt r B_R$ on
the second. The square term uses $\mathcal R_j(t')^2\lesssim rD B_R$.
Both also cost $O(\varepsilon^2 r^{2/3})$. This proves (1).
The gain in the projected upper tail is essential. Its
unprojected size from (4) alone need only be of order $\sqrt r B$.

## 5. Support and density

Take $J'$ to be either closed half of $J$, with $\iota=1$
on the first half and $\iota=-1$ on the second. Work separately
on the two halves including their common endpoint.
Fix a profile box $|\theta|\le H$, $\iota\theta^0\ge c>0$
with nonempty interior. Take $C_0$ sufficiently large depending
on the box, then $c_*$ sufficiently small as in §1. For small
$\varepsilon$ the map at fixed $P$, $t\in J'$, covers the
whole box once. Indeed with $\zeta=q(R)-v$ the chord formula gives
$$
 r\widehat e\theta=h+U_v\epsilon_F,\qquad
 r\partial_R\theta=\widehat e^{-1}(I_3+U_v\otimes\zeta).
 \tag{7}
$$
The error $h\mapsto U_v\epsilon_F$ vanishes at zero and has
Lipschitz constant $L\lesssim\varepsilon$ on the allowed time
slab. Every preimage therefore has $|h|\le C_0r$ and
$|h-r\theta|\lesssim\varepsilon Hr$. Conversely the map
$h\mapsto r\widehat e\theta-U_v\epsilon_F$ is a contraction
on the closed ball about $r\widehat e\theta$ of radius
$Lr\|\widehat e\| H/(1-L)$. That ball lies in $|h|\le C_0 r$
and $\iota\tau\ge cr/2$. Hence $R$ is strictly inside the
time interval $J$ even when $P$ lies on a face, since
$C_0r\le |J|/4$. This also eliminates time boundary terms
when integrating by parts in $R$.

Put $M_\zeta=I_3+U_v\otimes\zeta$. Its determinant
$1+\zeta(U_v)$ is positive, and
$E_{q(R)}=E_v M_\zeta+a_v\nu_v\otimes\zeta$.
Taking the signed Gram matrix and its determinant gives
$$
\begin{aligned}
 r^{-3}dV_{\mathbf g}(R)&=\mathcal J(P,R)\,d\theta,\\
 \mathcal J(P,R)&=\frac{\varrho_{q(R)}}{\varrho_v(1+\zeta(U_v))}
   =\left(1+\frac{a_v^2 H_v(\zeta,\zeta)}
                       {(1+\zeta(U_v))^2}\right)^{1/2}.
\end{aligned} \tag{8}
$$
Indeed $\mathbf g_{q(R)}=M_\zeta^T\mathbf g_v M_\zeta+
a_v^2\zeta^T\zeta$ and $\zeta M_\zeta^{-1}=\zeta/(1+\zeta(U_v))$.
Use the rank-one determinant identity and
$\det\widehat e=\varrho_v^{-1}$. The sign of the Lorentzian
contraction is unrestricted. A null increment gives exactly
$\mathcal J=1$. By (4)–(5),
$$
 |\mathcal J-1|\lesssim |\zeta|^2
 \lesssim\min(\varepsilon^2 r^{2/3},\,rD(D+B_R)).
 \tag{9}
$$
In particular the linear term in the density ratio cancels.

## 6. Fixed kernels

For a fixed smooth profile $K_1$ in the box write
$k_{K_1}=r^{-3}K_1(\theta)$ and
$\mathcal B_r(h)=r^{-3}\mathbf1_{|h|\le C_0r}$.
By (1) the two leading derivatives
$\mp r^{-4}(\partial_b K_1)(\theta)$ cancel. We conclude
$$
\begin{aligned}
 |(e_b^P+e_b^R)k_{K_1}|
 &\lesssim \|K_1\|_{C^1}\mathcal B_r(h)
       \min(\varepsilon^2 r^{-1/3},\,D(D+B_P+B_R))\\
 &\lesssim \|K_1\|_{C^1}\mathcal B_r(h)
       \big(B_P^2+B_R^2+\mathcal A_r(B^2)(t)\big) .
\end{aligned} \tag{10}
$$
Here $D^2\le2C_0\mathcal A_r(B^2)(t)$. The last line is
D01b (7). The first line distinguishes a large endpoint value
from a burst supported inside the time window.

For example, if $0\le B\le M_1$ and $\int_W B\le r\eta M_1$
for $0<\eta<1$, the partial frame at $R$ after projection
differs from identity by at most $Cr\eta^2 M_1^2$. Either
endpoint tail after projection costs at most $Cr\eta M_1^2$.
If $B_P,B_R\le\eta M_1$ the latter bounds improve to
$Cr\eta^2 M_1^2$ as well. No number of components of the
concentration set enters.

## 7. An exact sign check

Take $p=0$, $u=x^1-t$, $\kappa=du$, $K=m^{-1}\kappa$ and
$F=f(u)$. This solves the graph equation as $H_q(\kappa,\kappa)=0$.
Put $\rho=f'(u)$ and $s_j=\sigma(u)\kappa$. The endomorphism
$K\otimes\kappa$ has square zero. The product for $Y_j$ in
D08a (4) has coefficient
$-\tfrac12(\sigma^2+\sum_{k\le j}(P_k\rho)^2)$ on this
endomorphism. The Gram normalization adds back half the sum
of squares. Thus $e^{(j)}=I_3-\tfrac12\sigma^2 K\otimes\kappa$,
with $\rho$ replacing $\sigma$ in the full frame. We get
$\mathcal J=1$ identically, and, using values of $\sigma$
and $\sigma'$ at $P$ and differences from $P$ to $R$,
$$
\begin{aligned}
 r\theta&=h+K\left(\sigma\Delta f-\tfrac12\sigma^2\Delta u\right),\\
 (e_b^P+e_b^R)(r\theta)
  &=K\kappa_b\left(\sigma'(\Delta f-\sigma\Delta u)
       -\tfrac12\big((\rho_R-\sigma)^2-(\rho_P-\sigma)^2\big)\right).
\end{aligned}
$$
Here $e_b u=\kappa_b$ at both ends. The derivative of the
projection sees the height remainder, and the remaining
terms are differences of squares. This plane wave calculation
checks the algebra only. A nonconstant smooth periodic $f$
has infinite slope norm on the full spatial plane.
