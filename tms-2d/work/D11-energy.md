# D11a · Energy at a time face and reconstruction in the frame

22 December 2026 · [Question](D11.md) · [Propagation](D02-01.md) · [Frame](D08-frame.md)

## 1. The first estimates in propagation

Use the normalized harmonic graph coordinates of the conventions
at the end. The affine plane has $|p|\le A_1$ and $Q_p\ge q_1>0$.
Take a given smooth exact graph with $q=dF\in C_JH^\infty$
on a closed interval $0<|J|\le1$, with $t_0$ either time face.
Use $dt,dx$, positive component norms and inhomogeneous spatial
blocks $P_l$, $\mu_l=2^l$, $r_l=\mu_l^{-1}$, $q_l=P_lq$, with
the ball at $l=0$. Put
$$
 E=\sup_J\|q(t)\|_{H^{4/3}}\le e_*,
 \qquad B(t)^2=\sum_{l\ge0}\mu_l\|q_l(t)\|_\infty^2,
 \qquad \mathcal I(J)=\int_J B(t)^2\,dt\le1 . \tag{1}
$$
Here $e_*$ is sufficiently small depending on the plane bounds
and fixed cutoffs. This includes the temporary assumptions D02 (2).
There is no shortness condition involving $\mu_l$.

Write $e_a$ for the orthonormal frame of D08a, $e_0$ future,
$\Theta=a_q\partial q$ and $w_{ab}=\Theta(e_a,e_b)$. For
$1/3\le\sigma\le7/8$ use
$$
\begin{aligned}
 \|v\|_{X_a}^2&=\sum_{l\ge0}\mu_l^{2a}\sup_{t\in J}\|P_lv(t)\|_2^2,
 & E_{\sigma,0}&=\|q(t_0)\|_{H^{1+\sigma}},\\
 h_l&=\mu_l^{1+\sigma}\left(\sup_J\|q_l\|_2+
     r_l\sum_{\alpha=0}^2\sup_J\|\partial_\alpha q_l\|_2\right),
 & H_\sigma&=\|(h_l)\|_{\ell^2},\quad W_\sigma=\|w\|_{X_\sigma}.
\end{aligned}
$$
The block suprema are taken before summation.
Only $E$ is required to be small.

**Proposition.** Uniformly in $\sigma$, the interval, the time
face, higher norms and dyadic scales, one has
$$
\begin{aligned}
 \|w(t_0)\|_{H^\sigma}+\sup_J(\|q\|_2+\|w\|_2)
      &\lesssim E_{\sigma,0},\\
 H_\sigma+\|\Theta\|_{X_\sigma}
      &\lesssim E_{\sigma,0}+W_\sigma .
\end{aligned} \tag{2}
$$
This is D02 (3). D11b–c prove the estimates for translations
in D02 (5)–(7). Propagation of $W_\sigma$ from the initial
data is a further step.

## 2. Bounds on the whole interval

Use $s_l=S_lq$, $S_l=\sum_{k=0}^l P_k$, $s_{-1}=0$, and write
$$
 d_l(t)=\|q_l(t)\|_\infty,\qquad
 L_l(t)=\min(\mu_l^{1/2} B(t), E\mu_l^{2/3}).
$$
At a fixed time spatial Bernstein gives $d_l\lesssim E\mu_l^{-1/3}$.
Thus
$$
 \sum_l d_l\lesssim\min(E,B),\qquad
 \sum_{k\le l}\mu_k d_k\lesssim L_l,\qquad
 \sum_{k\le l}L_k\lesssim L_l .
$$
For the second sum use Cauchy–Schwarz against the weights of $B$
or sum the other geometric bound. Both branches of $L_l$ grow
by at least $\sqrt2$ per step.

Use the successive tangent projections and Gram normalization
of D08a (4) and §4. With $Y_{-1}=I_3$ put
$$
\begin{aligned}
 Y_l&=(I_3-U_{s_l}\otimes q_l)Y_{l-1},\\
 C_l&=(m^{-1}Y_l^T\mathbf g_{s_l}Y_l)^{-1/2},
 &e^{(l)}&=Y_l C_l,\qquad e=\lim_l e^{(l)} .
\end{aligned} \tag{3}
$$
Use the power series near identity. All transition products
are bounded by $\exp(C\sum_l d_l)$. We use
$$
 \|\partial s_l\|_\infty+\|\partial Y_l\|_\infty
   \lesssim L_l,\qquad
 \|e-I_3\|_\infty\lesssim E,\qquad
 \|\mathbf D e\|_\infty\lesssim B^2 . \tag{4}
$$
The first derivative includes time. D08a (2) uses the exact
solved equation $\partial_t q=J^i(q)\partial_iq$. For $k>l$
move the spatial derivative onto $S_l$ or $J^i$. The latter
term costs $C\mu_l\|\partial_xJ^i\|_2 d_k$ by the spatial
kernel, hence at most $C E\mu_l d_k$. At $k\le l$ use
$C\mu_k d_k$. Summation gives the bound on $\partial s_l$.
Differentiate (3) and sum to obtain the bound for $Y_l$.
The full connection estimate D08a (3)–(7) uses this slice
computation and the summable convolution $2^{-|l-k|/2}$
against $\mu_k^{1/2}d_k$. Smooth convergence in D08a §4
uses qualitative smoothness alone. No short interval from
D10 enters (4).

## 3. Multiplication and a stronger commutator bound

Let $A=A(q,e)$ be any of the fixed smooth matrix coefficients
below and $A_l=A(s_l,e^{(l)})$, $A_{-1}=A(0,I_3)$.
By (3) and the integral mean value formula in $s_l,Y_l$,
$A_l-A_{l-1}$ is a bounded matrix acting on $q_l$.
The matrix has spatial derivatives through order two bounded
by $C_d\mu_l^d$ at order $d$. Indeed this holds for $s_l$
by spatial Bernstein. Each differentiated transition in
(3) at $k\le l$ costs at most $C_d\mu_k^d d_k$, by Bernstein
on $q_k$ and the chain rule on $U_{s_k}$. Summing products
with one or two differentiated factors proves the same
bounds for $Y_l$ and the matrix in the mean value formula.
Consequently
$$
 \|\partial_x^d(A_l-A_{l-1})\|_2
       \lesssim\mu_l^d\|q_l\|_2\qquad (0\le d\le2).
$$
Summing first derivatives gives $\|\partial_x A\|_2\lesssim E$.
For the Hölder seminorm sum
$C\min(1,\mu_l|z|)d_l$ for an increment by $z$.
For an output block use two derivatives when $j>l$.
We obtain
$$
\begin{aligned}
 [A]_{C^{1/3}_x}&\lesssim E,\\
 \|P_j(A-A_{-1})\|_2
 &\lesssim\sum_{l\ge0}\min(1,2^{2(l-j)})\|q_l\|_2
 \lesssim E\mu_j^{-4/3}.
\end{aligned} \tag{5}
$$
The nonlinear functions $A_l$ can have frequencies above
$2\mu_l$. Two spatial derivatives in the proof of (5)
control their upper frequencies.

For $\delta_z A=A(t,x+z)-A(t,x)$ interpolate the $L^2$
bound $CE|z|$ and the Hölder estimate. This gives the
first assertion of D02 (4),
$$
 \|\delta_z A\|_{2/\sigma}\lesssim E|z|^{\beta_\sigma},
 \qquad \beta_\sigma=\sigma+(1-\sigma)/3 .
$$
We prove the commutator assertion with a stronger weight,
$$
 \left(\sum_{j\ge0}\mu_j^{2(\sigma+1/3)}
    \sup_J\|[P_j,A]v\|_2^2\right)^{1/2}
       \lesssim E\|v\|_{X_\sigma}. \tag{6}
$$
The same assertion on a single slice has $\|v(t)\|_{H^\sigma}$
on the right by Plancherel and finite overlap.

For $v_k=P_kv$ the three bounds at each time are
$$
 \|[P_j,A]v_k\|_2\lesssim E\|v_k\|_2
 \begin{cases}
 \mu_j^{-4/3}\mu_k,& k\le j-4,\\
 \mu_j^{-1/3},& |k-j|<4,\\
 \mu_j\mu_k^{-4/3},& k\ge j+4.
 \end{cases} \tag{7}
$$
In both separated cases $P_jv_k=0$. Only frequencies of
$A-A_{-1}$ comparable to the larger scale can contribute,
by the triangle inequalities for the spatial Fourier supports.
For the first line use (5) and $\|v_k\|_\infty\lesssim\mu_k\|v_k\|_2$.
For the third, put the product in $L^1$ and use the output
kernel of $L^2$ norm $C\mu_j$, including $j=0$.
In the middle line use $A(x-z)-A(x)$ under the convolution
and the absolute kernel moment of order $1/3$.
After taking the separate time suprema and applying the weight
in (6), the two tails multiplying $\mu_k^\sigma\sup_J\|v_k\|_2$
are
$$
 2^{-(1-\sigma)(j-k)}\quad(k\le j-4),\qquad
 2^{-(4/3+\sigma)(k-j)}\quad(k\ge j+4).
$$
Both are uniformly summable. Discrete Young proves (6),
first for finite input sums, then by convergence of the
block decomposition in $L^2$ on each slice and the same
majorant. In particular the original gain
$\beta_\sigma-\sigma\ge1/24$ is available. Adding $A P_jv$
gives bounded multiplication in $X_\sigma$ and, on a single
slice, in $H^\sigma$. D11d tests the $1/3$ in (6).

## 4. The current and the low frequencies

The solved equation, $\Theta=a_q\partial q$ and the dual
coframe give smooth fixed coefficients with
$$
 w=\mathsf F(q,e)\partial_x q,\qquad
 (\partial q,\Theta)=\mathsf G(q,e)w .
$$
Apply
§3 on the initial slice to the first expression and on $J$
to the second. This gives
$$
 \|w(t_0)\|_{H^\sigma}\lesssim E_{\sigma,0},\qquad
 \|(\partial q,\Theta)\|_{X_\sigma}\lesssim W_\sigma . \tag{8}
$$
These bounds concern the actual graph. The smoothed slope
need not solve the graph equation.

Write $\mathcal L G=(\mathbf D^\alpha G_\alpha,dG)$,
$\mathbf D^\alpha G_\alpha=\varrho^{-1}
\partial_\alpha(\varrho H_q^{\alpha\beta}G_\beta)$.
Exactness and $\square_{\mathbf g}F=0$ give $\mathcal Lq=0$.
For $G_b=\Theta(\cdot,e_b)$, Codazzi and minimality give
$$
\begin{aligned}
 \mathbf D^\alpha(G_b)_\alpha&=\Theta_{\alpha\nu}\mathbf D^\alpha e_b^\nu,\\
 (dG_b)_{\alpha\beta}&=\Theta_{\beta\nu}\mathbf D_\alpha e_b^\nu
                  -\Theta_{\alpha\nu}\mathbf D_\beta e_b^\nu .
\end{aligned} \tag{9}
$$
Indeed $\mathbf D\Theta$ is totally symmetric by the flat
ambient Codazzi equation, obtained by taking the normal component
of the commuted derivatives of $\partial X$. Its contraction
equals the derivative of the zero mean curvature.
Thus $\sum_b|\mathcal LG_b|\lesssim B^2|\Theta|$ by the
full derivative in (4).

For $S[G]=G\otimes G-\mathbf g H_q(G,G)/2$ use
$\mathfrak j^\alpha=-S[G]^\alpha{}_\beta e_0^\beta$.
D08c (2)–(3) give
$$
\begin{aligned}
 \varrho\mathfrak j^0&=\sqrt{\det g}\, S[G] (T,e_0)\simeq |G|^2,\\
 |\partial_\alpha(\varrho\mathfrak j^\alpha)|
   &\lesssim\varrho\big(|\mathcal LG|\,|G|+ B^2|G|^2\big).
\end{aligned}
$$
Here $T=n^{-1}(\partial_t-\beta^i\partial_i)$,
$\beta^i=g^{ij}\mathbf g_{0j}$ and
$dV_{\mathbf g}=\varrho\,dt\,dx=n\,dt\,d\mu_g$.
The deformation term sees just the symmetric derivative.
Equation (9) uses the other entries as well.
The positive norms of $(G_b)_b,\Theta,w$ are uniformly equivalent.

For the sum of the three column energies
$\mathcal H=\sum_b\int S[G_b] (T,e_0)\,d\mu_g$, and separately
for the energy of $q$, this yields $|\mathcal H'|\lesssim B^2\mathcal H$.
The spatial cutoff error tends to zero as in D08c §1 by the
finite slice norms of the given smooth solution. Gronwall
in either direction costs $\exp(C\mathcal I(J))$. By (1)
and (8) this proves the first line of (2), even from an
interior trace.

Finally $\mu_l\|q_l\|_2\lesssim\|\partial_xq_l\|_2$ for
$l\ge1$. Time differentiation commutes with every $P_l$.
The undifferentiated ball uses $\sup_J\|q\|_2$ and all
derivatives use (8). This proves the second line of (2).
