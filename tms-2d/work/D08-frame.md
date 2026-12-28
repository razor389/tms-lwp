# D08a · A frame with a bounded covariant derivative

22 December 2026 · [Question](D08.md) · [Graph bounds](D06-graph.md) · [Original construction](D01-forms.md)

## 1. Statement

Use the normalized coordinates and conventions at the end of the note.
The base plane has $|p|\le A_1$, $Q(p)\ge q_1>0$. Fix a smooth exact
graph with perturbation $F$, slope $q=dF\in C_I H^\infty$ and metric
$\mathbf g=\mathbf g_q$ on a closed interval $I$ of positive length.
Use the following assumptions of D06a (1) at height order $7/3$,
$$
\begin{aligned}
 \sup_I\|q\|_{H^{4/3}(\mathbb R^2)}&\le\varepsilon,\qquad
 \max(|I|,\mathcal I(I))\le\delta\lambda^{-1/3},\\
 B(t)^2&=\sum_{l\ge0}2^l\|P_l q(t)\|_\infty^2,\qquad
 \mathcal I(J)=\int_J B^2\,dt,\qquad
 \lambda=2^j,\quad j\ge1 .
\end{aligned}
$$
Smallness of $\varepsilon,\delta$ is uniform on the plane family.
Constants may depend on the family and fixed smooth cutoffs. All
bounds are independent of higher norms and the scales. Use $dt\,dx$
for the norms, with time outermost, and a positive component norm
for tensors. The first estimates are at each time and require no
bound on the time integral.

**Claim.** There is a smooth orthonormal frame $e=(e_0,e_1,e_2)$
on the whole slab, $e_0$ future pointing, with
$$
 |e-I_3|\lesssim\varepsilon,\qquad
 \|\mathbf D e(t)\|_{L^\infty_x}\lesssim B(t)^2 . \tag{1}
$$
Here $e$ is a matrix with the vectors as columns. We prove the
bound for all entries, including the skew connection used in
the curl equation. The same construction supplies the partial
frames at all dyadic scales.

## 2. The time derivative before summation

Let $q_l=P_lq$, $s_l=S_lq$, $s_{-1}=0$, $\mu_l=2^l$,
$d_l=\|q_l(t)\|_\infty$ and $c_l=\mu_l^{1/2}d_l$. The sum
is at one time, so $\|c\|_{\ell^2}=B(t)$. By Bernstein
$d_l\lesssim\varepsilon\mu_l^{-1/3}$.
For any coordinate derivative $\partial$, including time,
$$
 \mu_l^{-1/2}\|\partial s_l\|_\infty
 \lesssim\sum_{k\ge0}2^{-|l-k|/2}c_k . \tag{2}
$$
Write $\partial_t q=J^i(q)\partial_iq$ using the exact equation
as in D06a §2. For $k\le l$ use the integrable kernel on
$J^i(q)\partial_i q_k$ and the frequency $\mu_k$ on $q_k$.
For $k>l$ write
$$
 S_l(J^i\partial_i q_k)
 =\partial_i S_l(J^i q_k)-S_l((\partial_i J^i)q_k).
$$
The first term costs $C\mu_l d_k$. For the second,
$\|\partial_i J^i\|_2\lesssim\varepsilon$ and the kernel of
$S_l$ has $L^2$ norm $O(\mu_l)$ in dimension two. This gives
(2) including returns to the unit ball. Spatial derivatives
use the same argument with constant coefficients.

For the sharper upper tail in D01b (3), when $k>l+4$ only
coefficient frequencies at least $\mu_k/4$ can contribute.
D06a §2 gives $\|J^i(q)-J^i(0)\|_{H^{4/3}}\lesssim\varepsilon$.
Putting the high coefficient in $L^2$ and $\partial_i q_k$ in
$L^\infty$ bounds the normalized output by
$C\mu_l^{1/2}\varepsilon\mu_k^{-4/3}\mu_k d_k
=C\varepsilon 2^{l/2-5k/6}c_k$.
For $k\le l+4$ the lower input argument gives $C2^{(k-l)/2}c_k$.
This reproduces D01b (3). The wider summable kernel in (2)
suffices below.

With $\partial$ denoting the coordinate array, (2) gives
$$
 \sum_{l\ge0}d_l
 \big(\|\partial s_l\|_\infty+\|\partial s_{l-1}\|_\infty\big)
 \lesssim B^2 . \tag{3}
$$
Use Cauchy–Schwarz in $l$ and summability of the convolution
kernel. There is no time supremum inside this sum.
For future use put
$$
 \Lambda_l^0=\min(\mu_l^{1/2} B,\varepsilon\mu_l^{2/3}),\qquad
 \Lambda_l=\min(\mu_l^{1/2}(B+\varepsilon),\varepsilon\mu_l^{2/3}).
$$
Then $\|\partial s_l\|_\infty\lesssim \Lambda_l^0$ by (2) using
$c_k\lesssim\varepsilon\mu_k^{1/6}$ for the second branch, and
$\|\partial^2s_l\|_\infty\lesssim\mu_l\Lambda_l$ by D06a (2)
at cutoff $\mu_l$. The latter includes two time derivatives.

## 3. Differentiating an ambient projection

Write $E_v=E+Z\otimes v$ for the differential of the graph at
slope $v$, with $Z$ the ambient unit vertical. From the
decomposition $Z=E_vU_v+a_v\nu_v$ recall
$U_v=H_v(\ell+v)$ and $H_v=\mathbf g_v^{-1}$. Write
$\Pi_v=I_4-\nu_v\otimes\nu_v^\flat$ for Lorentzian projection
onto the tangent plane, using $\bar m$ for the dual. All these
coefficients are smooth and bounded on a uniform small ball of
slopes by the plane hypothesis and $\sum_l d_l\lesssim\varepsilon$.

Start with $Y_{-1}=I_3$, $V_{-1}=E$. At step $l$ use a minus
subscript for level $l-1$ and put $v=s_l$, $v_-=s_{l-1}$,
$w=q_l=v-v_-$. Define $V_l=\Pi_v V_-=E_v Y_l$.
Since $E_{v_-}=E_v-Z\otimes w$, we have
$$
 Y_l=(I_3-U_v\otimes w)Y_-,\qquad
 V_l-V_-=a_v\nu_v\otimes(wY_-) . \tag{4}
$$
The size of any product of the transition matrices is bounded
by $\exp(C\sum d_l)$. Summing increments gives $Y_l=I_3+O(\varepsilon)$.

For $\alpha=0,1,2$ write
$$
 D_{\alpha,l}=\partial_\alpha Y_l+
              (U_v\otimes\partial_\alpha v)Y_l,\qquad
 \partial_\alpha V_l=E_v D_{\alpha,l}
       +a_v\nu_v\otimes((\partial_\alpha v)Y_l).
$$
Here $s_l=d(S_l F)$ by compatibility. The displayed connection
belongs to the smoothed graph and uses no equation for that graph.

Differentiating normal orthogonality and unit length gives
$\partial_\alpha\nu_v=-a_v E_v H_v\partial_\alpha v$.
Also $\Pi_v\nu_{v_-}=a_{v_-} E_v H_v w$ by pairing $\nu_{v_-}$
with $E_v$. Differentiate the second identity of (4) and project
with $\Pi_v$. The derivative of the entire row $a_v wY_-$ drops
out. The previous normal component projects with a factor $w$.
Removing $E_v$ gives
$$
\begin{aligned}
 D_{\alpha,l}
   &=(I_3-U_v\otimes w)D_{\alpha,-}\\
   &\quad+\big(a_{v_-}^2 (H_v w)\otimes\partial_\alpha v_-
       -a_v^2(H_v\partial_\alpha v)\otimes w\big)Y_- .
\end{aligned} \tag{5}
$$
Here $H_v w$ raises a covector. This verifies D01b (4)
independently of differentiation of the coordinate transition.
In coordinates the two identities giving the same cancellation
by the product rule are
$$
 dU_v[\zeta]=a_v^2 H_v\zeta-\zeta(U_v)U_v,\qquad
 U_v-(I_3-U_v\otimes w)U_{v_-}=a_{v_-}^2 H_v w .
$$
The first follows by differentiating $\mathbf g_v U_v=\ell+v$.
For the second project the two vertical decompositions onto
the new tangent plane.

Since $D_{\alpha,-1}=0$, the product bound and (3) yield
$$
 \|D_{\alpha,l}\|_\infty
 \lesssim\min(B^2,\varepsilon^2\mu_l^{1/3}). \tag{6}
$$
Indeed the partial sum up to $l$ is also bounded by
$C\sum_{k\le l}\varepsilon^2\mu_k^{1/3}$. The unnormalized
construction applies to any constant seed $Y_{-1}z=z$ with a
factor $|z|$ on the right.

## 4. Orthonormalization and the limit

Let $\mathsf G_l=V_l^T\bar m V_l=Y_l^T\mathbf g_v Y_l$.
By projection,
$$
 \mathsf G_l-\mathsf G_-=-a_v^2(wY_-)^T(wY_-).
$$
The minus sign uses the spacelike normal. Thus
$\mathsf G_l=m+O(\varepsilon^2)$. Define
$$
 C_l=(m^{-1}\mathsf G_l)^{-1/2},\qquad
 e^{(l)}=Y_l C_l,\qquad \bar e^{(l)}=V_l C_l .
$$
The binomial series converges with bounded derivatives on a fixed
smaller ball about identity in matrix norm. The matrix
$m^{-1}\mathsf G_l$ is self-adjoint for $m$, hence $C_l^Tm=m C_l$
and $C_l^T\mathsf G_l C_l=m$. Continuity near identity gives the
future time column and the positive determinant
$\det e^{(l)}=\varrho_v^{-1}$, $\varrho_v=Q_p^{-1/2}/a_v$.

The derivative of the Gram matrix sees only the tangent part,
$$
 \partial_\alpha\mathsf G_l
 =D_{\alpha,l}^T\mathbf g_vY_l+Y_l^T\mathbf g_vD_{\alpha,l}.
$$
Consequently the full array
$\mathbf D^v_\alpha e^{(l)}=D_{\alpha,l} C_l+Y_l\partial_\alpha C_l$
obeys (6), where $\mathbf D^v$ is the connection at slope $v$.
In particular
$$
\begin{aligned}
 \|\Pi_v\partial\bar e^{(l)}\|_\infty
   &\lesssim\min(B^2,\varepsilon^2\mu_l^{1/3}),\\
 \|(I_4-\Pi_v)\partial\bar e^{(l)}\|_\infty&\lesssim \Lambda_l^0 .
\end{aligned} \tag{7}
$$
The second line uses the normal component in §3.

In the smooth class at hand the solved equation and its
differentiated identities imply that $q_l$ decays faster than
any dyadic power in each fixed spacetime derivative, uniformly
up to the time faces. Each transition minus identity therefore
has summable norms at every fixed derivative order. The products
converge smoothly by the product rule, as do the Gram factors
by smooth composition. These higher norms justify passage to
the limit only. We obtain (1) at $v=q$ and
$\bar e=E_q e$. In particular the entire connection matrix
$A_\alpha=e^{-1}\mathbf D_\alpha e$ is bounded by $CB^2$.
The matrix $m A_\alpha$ is skew. A contraction against a
symmetric tensor could not recover those entries.

## 5. Increments and partial frame derivatives

The Gram increment gives $|C_l-C_-|\lesssim |q_l|^2$.
We will use the exact formula
$$
 \bar e^{(l)}-\bar e^{(l-1)}
 =a_v\nu_v\otimes(q_lY_- C_l)+V_-(C_l-C_-). \tag{8}
$$
For $s_l,Y_l,e^{(l)},\bar e^{(l)}$ every increment is
$O(|q_l|)$ and the tail after $l$ costs
$C\min(\mu_l^{-1/2} B,\varepsilon\mu_l^{-1/3})$ by summation.

For the same four arrays denoted by $U_l$ we have
$$
 \|\partial U_l\|_\infty\lesssim \Lambda_l^0,\qquad
 \|\partial^2 U_l\|_\infty\lesssim\mu_l\Lambda_l . \tag{9}
$$
By §2 and the chain rule these bounds hold for the transition at
level $l$. Here $\partial q_l=\partial s_l-\partial s_{l-1}$
and similarly at order two. For products use the bounds on
undifferentiated subproducts and
$$
 \sum_{k\le l} \Lambda_k^0\lesssim \Lambda_l^0,\qquad
 \sum_{k\le l}\mu_k\Lambda_k+
      \left(\sum_{k\le l}\Lambda_k^0\right)^2\lesssim\mu_l\Lambda_l .
$$
Both branches grow by at least $\sqrt2$ per step, and
$\Lambda_l^0\le\Lambda_l\lesssim\mu_l$. The same bounds pass through
the Gram normalization.

At spacetime separation $d\le1$ use a dyadic cutoff comparable
to $d^{-1}$ or the actual cutoff if smaller. The lower part
varies by at most $C\varepsilon d(d^{-1})^{2/3}$ on the straight
segment. Each omitted tail costs at most $C\varepsilon d^{1/3}$.
For $d>1$ use closeness to the constant states. In particular
$$
 [q]_{C^{1/3}_{t,x}}+[e]_{C^{1/3}_{t,x}}
 +\sup_l[e^{(l)}]_{C^{1/3}_{t,x}}+
 [\varrho]_{C^{1/3}_{t,x}}\lesssim\varepsilon .
$$
The density estimate uses smooth composition with $q$.
This proves D01b (5) without differentiating the full frame
in an unweighted coordinate norm.
