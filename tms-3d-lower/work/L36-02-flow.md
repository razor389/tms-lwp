# L36-02 · From the smooth estimates to the physical flow

26 December 2026 · [Card](L36.md) · [Conventions](../notes/notation.md)
· [Claim](../tex/flow.tex), lines 84–166

**Result of the second calculation.** The downstream implication to
L35 Lemma 1 closes at every finite $s>8/3$ and at $s=8/3$ with the
specified trace weight. The inputs include several estimates before
the final summation in (L36.1). They are present in the standalone
modules. The first input lost by retaining only (L36.1) is the full
frame estimate (1) below. The Jacobi comparison and local uniqueness
also require the projected estimates (2)–(3). This calculation checks
the implications of those inputs, leaving their upstream proof and
fresh independent review to the other passes on L36. I found no
additional unsupported implication through physical restart. The
unweighted endpoint remains separate.

## Versions and scope

SHA-256 prefixes of the files used on [L36](L36.md) at
$\mathtt{C6002FF74329}$. Line numbers and TeX equation labels below
refer to these versions. The middle optical modules enter here through
the indicated transfer and counting statements. No earlier work
file or external theorem supplies a graph estimate.

| Module | SHA-256 prefix | Use in this calculation |
|---|---|---|
| [L13](../tex/frame.tex) | B24472725A08 | §1 and Lemma 1 |
| [L14](../tex/source.tex) | 002E316EA05A | via L19 and L24 |
| [L15](../tex/translations.tex) | 1738BD775796 | via L19 and L24 |
| [L16](../tex/current.tex) | 726E074326D3 | §1.1 and Lemmas 1–2 |
| [L17](../tex/reconstruction.tex) | A3C6ECB7473C | via L19 |
| [L18](../tex/chords.tex) | B8FFB05CA7B9 | via L19 and L24 |
| [L19](../tex/propagation.tex) | 38C7D1A39BB5 | Lemma 3 |
| [L20](../tex/rays.tex) | 652A7846F055 | via L24–25 |
| [L21](../tex/fixedtime.tex) | D1B68587F49D | via L24–25 |
| [L22](../tex/error.tex) | 8433DCA10741 | via L24–25 |
| [L23](../tex/dispersion.tex) | DB6E57711D97 | via L24–25 |
| [L24](../tex/transfer.tex) | CD946C94DD26 | Lemmas 2–3 and §5 |
| [L25](../tex/counting.tex) | 4B6C648D4DDB | Lemmas 1–3 and §3.1 |
| [L26](../tex/higher.tex) | A0BFF4CCCF0C | Lemmas 1–3 |
| [L27](../tex/construction.tex) | CF0679C22C1B | Lemmas 1–4 |
| [L28](../tex/jacobi.tex) | 6EC8BB96984C | Lemmas 1–3 |
| [L29](../tex/comparison.tex) | 55FF8359763C | Lemmas 1–3 |
| [L30](../tex/balls.tex) | 349BA2C1F077 | Lemmas 1–3 |
| [L31](../tex/completion.tex) | 7E3A111AEA50 | Lemmas 1–3 |
| [L32](../tex/uniqueness.tex) | 6963A4D21C4D | especially Lemma 3 and §6 |
| [L33](../tex/local.tex) | 3336B178A42D | Lemmas 1–3 and 5–7 |
| [L34](../tex/assembly.tex) | A0A8C1491A0F | Lemmas 1–4 and §7 |
| [L35](../tex/flow.tex) | 7D2DE3FFE08C | Lemmas 1–3 and §§4–5, 7 |

## 1. Inputs on a given graph

Use $X=(\tau,z)$, $P=d_X\phi$, $Q=1+m^{-1}(P,P)$ and
$|p|\le A_1$, $Q_p\ge q_1>0$. In the chart of L13 lines 49–138,
$y=(t,x)=C_pX$, $q=d_y F$, $P=p+C_p^Tq$,
$H=\mathbf g^{-1}$, $a_q=Q^{-1/2}$, $\varrho=a_0/a_q$,
$a_0=Q_p^{-1/2}$. Use $dx,dt$ and positive component lengths.
The geometric volume is $\varrho\,dt\,dx=n\,dt\,d\mu_g$,
$T=-nHdt$, $\partial_t=nT+\beta_{\rm sh}$. The chart has
$dt=n_p\,d\tau$, $dx=\det D_p\,dz$ on slices and
$0<c\le n_p\le1$. The change $\xi_z=D_p^T\xi_x$ has bounded
condition number, so spatial blocks meet a uniformly finite
number of neighbors in either direction, also at the ball.
Translations preserve the slice norms. All thresholds below can
be chosen on the enlarged family needed by L30.

Take smooth exact graphs with $q\in C(J,H^\infty)$ on either
oriented closed segment of length at most one. Use L25
eq:cnt-sizes with $\sigma=1/2$, $r=1+\gamma\in[5/3,7/4]$,
$\Delta=r-5/3$, $\vartheta=2r-3$. Let $e=\|q(t_0)\|_{H^r}$,
$d_l^b(V)=2^{bl}\|P_lV\|_2$ on a face and use a **separate**
time supremum for each block on an interval. Write
$w_l=\sqrt{1+l}$, $Z(V)=\|(w_ld_l^{5/3}(V))_l\|_6$ in sequence
norm. The spatial quantization is $P_l=\mathsf S_l-\mathsf S_{l-1}$,
$\mathsf S_l=\chi(-\mathrm i\partial_x/2^l)$ with the real even
profile of L13 and $\mathsf S_{-1}=0$. No time cutoff is used.

For $E=\sup_J\|q\|_{H^r}\le\varepsilon_0$, L13 lines 161–205,
229–257, 277–355 and L16 lines 89–121 give the four columns
$e_a$ with $e_0$ future, $e,e^{-1}$ bounded and
$$
 \|\mathbf D e\|_\infty\lesssim B^2,\qquad
 \|e-I_4\|_\infty+\|H-m^{-1}\|_\infty
      +\|\varrho-1\|_\infty\lesssim (|p|+E)E .                 \tag{1}
$$
In fact the unnormalized update for $v=s_j=\mathsf S_jq$ is
$Y_j=(I-U_v\otimes q_j)Y_{j-1}=R_jY_{j-1}$.
For $\partial=\partial_\alpha$ and
$D_j'=\partial Y_j+(U_v\otimes\partial v)Y_j$, the difference
$D'_j-R_j D'_{j-1}$ equals
$$
 [a_{s_{j-1}}^2(H_v q_j)\otimes\partial s_{j-1}
 -a_v^2(H_v\partial v)\otimes q_j]Y_{j-1}.
$$
The Gram correction is smooth near $m$. The time row uses
$\mathsf S_j(\mathsf A^i(q)\partial_iq)$ from the exact equation.
For an input $l>j$ put the derivative on the kernel or on
$\mathsf A^i(q)$ in $L^3$, giving
$C2^j(1+\|\partial_xq\|_3)\|q_l\|_\infty$. Thus all rows cost
$\sum_{j,l} 2^{-|j-l|/2}x_jx_l\lesssim B^2$ with
$x_j=2^{j/2}\|q_j\|_\infty$. For the scalar stress only the
symmetric part of $\mathbf D e_0$ enters. The curl terms below
use the full derivative of every column.

Under the temporary bounds $E\le\varepsilon_0$,
$\mathcal I(J)\le1$, L19 lines 384–475 and L25
lines 405–439 give, from either face and for $K\subseteq J$,
$$
 H_\gamma(J)+W_\gamma(J)\lesssim e,\qquad
 c_j(K)^2=(2^{\gamma j}D_j(K))^2\lesssim
 C_j^2:=\sum_l 2^{-|j-l|/4}d_l^r(q(t_0))^2 .                  \tag{2}
$$
The weights $1,2^{-|l-j|/8}$ have margin at least $1/8$.
There is no extra trace smallness or $Z$ hypothesis in this step.

L24 lines 76–125, Lemmas 2–3 and lines 792–809 feed L25
lines 124–188, 231–317 and 335–345. With $h=|K|$, $\lambda=2^j$,
$j\ge1$, $X_j=\lambda\|P_jq\|_{L^2_KL^\infty_x}^2$,
$X_K=\sum_{j\ge0}X_j\le1$, the needed estimates are
$$
 \begin{aligned}
 X_j&\lesssim\lambda^{-\vartheta}c_j^2 N_j
                  \log(1+\lambda h/N_j),\qquad X_0\lesssim h b_0^2,\\
 N_j&\lesssim 1+\lambda^{1/3}R_j,\qquad
     \|R\|_{\ell^{3/2}}\lesssim h^{1/3}X_K^{2/3},\\
 N_{j,\lfloor2j/3\rfloor}
   &\lesssim 1+\lambda^{1/3}(h+\mathcal J_{\lfloor2j/3\rfloor}),\\
 \|P_jY\|_{L^{1/\delta}_K L^{1/(1/2-\delta)}_x}
   &\lesssim h^{\delta/3}\min(1,(\lambda h)^{2\delta/3})
                  \lambda^{7\delta/3} L_K(Y).
 \end{aligned}                                                  \tag{3}
$$
The first line works for either count. The last uses the
optimized count, $L_K(Y)=D_j(K)$ on the graph entries of
eq:cnt-fields, and
$L_K(G)=\sup_K\|G\|_2+\|(\mathbf D^\alpha G_\alpha,dG)\|_{L^1_KL^2_x}$
on arbitrary locally $C^1$ one-forms through both faces.
The projected output allows unrestricted input support. The
full mass, $M^2|I|/\lambda$ and $(\lambda/M)\mathcal J_k(I)$
are cut together, $M=2^k$. Thus $M(1+M|I|)\le2\lambda$,
$M|I|\mathcal J_k(I)$ is the product of the last two costs
and the restrictions in L24 hold. Both signs, stationary modes
and angular summation are included before adding piece norms.
Use the finite set $28\delta=7,8,9,11,12,13$ and the separate
$L^2_tL^\infty_x$ estimate. The smallness threshold can be
fixed for this list.

For $\Delta>0$ the excess in (3) costs at most
$C\Delta^{-1}h^{1/3+2\Delta} X_K^{2/3}e^2$ by (2) and
$\lambda^{-2\Delta}\log(1+\lambda h)\lesssim\Delta^{-1}h^{2\Delta}$.
At zero gap use $\log(1+\lambda h)\lesssim1+j$ and
$\|(w_jC_j)_j\|_6\lesssim Z(q(t_0))$ by Young on squared blocks.
Absorbing $X_K/2$ recovers the remainder
$C\Delta^{-3}h^{1+6\Delta}e^6$ or $ChZ^6$ added to
$Ch^\vartheta e^2$. Thus $c\sqrt\Delta$ suffices for small mass,
but at that threshold the ratio of the strict remainder to
$h^\vartheta e^2$ can cost $C c^4 h^{2/3+4\Delta}/\Delta$ in
this majorant. The choice $c\Delta^{3/4}$ removes the gap loss.
With $e+Z\le c$ at equality the same continuity argument works.
At the singleton the values are $e,0$. Both moving suprema of
the slope and accumulating masses are continuous on an existing
smooth branch, by uniform Bernstein tails on compact intervals.
Choose $c$ for $E\le\varepsilon_0/2$ and mass at most $1/2$
before any first exit, in either direction. Small $E$ gives
$Q\ge3Q_p/4$ by embedding. This is L25 lines 441–477.

## 2. Exact construction and persistence on one plane

The sequence of uses is L27 Lemmas 1–3, then (1)–(3) and the
bootstrap on **exact** solutions, then L26 Lemmas 1–3 and
L27 Lemma 4. In L27 lines 115–173, 252–328 the cutoff equation is
$$
 \partial_t v=J_D(\mathsf A^i(v)\partial_i J_Dv),\qquad
 v(0)=J_Dq_*,\qquad J_D=\chi(-\mathrm i\partial_x/D).
$$
Here $\mathsf A^i$ has rows $(-2H^{0i},-H^{ij})/H^{00}$
and $(\delta_l^i,0)$. The symmetrizer is
$\mathsf S=\operatorname{diag}(-H^{00},(H^{lj}))$ in the
normalized chart. For $p=(2,2,0,0)$ the physical spatial
inverse has eigenvalue $-3$, whereas $H_0=m^{-1}$ in the chart.
For $w=\partial_x^\alpha v$ the commutator terms in the energy are
$$
 2\langle[J_D,\mathsf S]w,\mathsf A^i\partial_i J_Dw\rangle+
 2\langle J_D(\mathsf S w),[\partial_x^\alpha,\mathsf A^i]
                                    \partial_i J_Dv\rangle .
$$
The first uses the kernel moment $D^{-1}$ against $D$. In the
second, for $b=|\alpha|>1$ and $j\ge1$ derivatives on
$\mathsf A^i$, interpolation of the two gradients uses highest
norm fractions $(j-1)/(b-1),(b-j)/(b-1)$. At $b=1$ use the
coefficient gradient in supremum. Together with
$\partial_t\mathsf S$ the energy coefficient costs
$C_b(|p|+\|v\|_\infty)\|\partial_xv\|_\infty$.
Mixed curl has defect $(J_D^2-1)\partial_l v_{\rm t}$.
Picard iteration at fixed $D$, then the $H^3$ bound and the
$O(D^{-3/2}\|q_*\|_{H^3})$ initial supremum error, give
$|t|\le c_*/(1+\|q_*\|_{H^3})$ for large $D$.
The solved residual is $O_{L^2}(D^{-2}\|q_*\|_{H^3})$.
Already this suffices for the limit by the symmetric difference
estimate with this forcing added and integrated. L27 lines
330–401 give a stronger rate by comparing below both cutoffs.
Interpolate with each higher bound, recover the time equation
and integrate $q_{\rm t}$ from the initial height. The mixed
rows now give $dF=q$ and the first row gives the original
equation (L27 lines 418–464).

On the exact solution set $V_i=\mathbf D^{i-1}\Theta$,
$W=V_{m-1}$ for integer $m\ge2$. For ordered lists of $m$
columns let $G_{A,\nu}=(\mathbf D_\nu W)(e_A)$.
L26 lines 138–214 retain $\mathbf{Ric}=-\Theta H\Theta$
and $\square_{\mathbf g}\Theta=-(\Theta:\Theta)\Theta$
with signed contraction. In particular
$$
 (dG_A)_{\mu\nu}=(\mathcal R_{\mu\nu}W)(e_A)
 +(\mathbf D_\nu W)(\mathbf D_\mu e_A)
 -(\mathbf D_\mu W)(\mathbf D_\nu e_A).
$$
Here $\mathcal R$ acts by minus curvature on each covariant
slot. Commuting the wave through a derivative also acts on the
derivative index and differentiates curvature. The divergence
and curl therefore cost $C_m B^2|G|$ plus triples of positive
orders summing to $m+1$. For $m=4$ this includes
$|\Theta||\mathbf D\Theta|^2$. After solving time rows, expand
into products of $d\ge3$ spatial factors of total order $m+1$.
On homogeneous inputs $k\ge l\ge n\ge\cdots$ the derivative
cost is at most $2^{(m-1)k+l+n}$. With
$x_l=2^{l/2}\|\dot P_l q\|_\infty$ the $L^2$ cost sums to
$$
 C_m\|\partial_x^m q\|_2 E^{d-3}
       \sum_{k\in\mathbb Z}\left(\sum_{l\le k}2^{-(k-l)/2}x_l\right)^2
 \lesssim_m B^2\|\partial_x^m q\|_2 .                           \tag{4}
$$
Negative indices use $\dot P_l(q_0+q_1)$ with $q_i=P_iq$.
No restriction on the product output is used.

The converse comparison $\|\partial_x^m q\|_2\lesssim_m\|G\|_2$
is essential for a single lower threshold. L26 lines 242–362
avoid absorbing $C_m E$. Normalize $\|\partial_x^m q\|_2=1$
by dilation. The bound
$\sup_x\int |x-y|^{-2}|\partial_xq(y)|dy\lesssim E$
before dilation uses $L^{10/3}$ near zero and
$L^2$ outside. It is invariant under dilation. At least half
the directions from each point have bounded integrated
connection. Integration back along those segments and radial
averaging give for $i<m$, $Y_i=\|V_i\|_{2m/i}$,
$$
 Y_i\lesssim_m d^{-d_i}+d^{1-3/(2m)}Y_{i+1},\qquad
 d_i=3(1/z_i-i/(2m))>0,\quad z_1=3,\quad z_i=2\ (i\ge2).
$$
Here $d>0$ is a length. The first term uses bounded
$\|V_i\|_{z_i}$ by the solved rows and interpolation of orders
$3/2,m$ for $i\ge2$. The second uses the truncated kernel
$|x|^{-2}$ with reciprocal exponent $1-1/(2m)>2/3$.
Optimize in $d$, then express $\partial_x^m q$ by differentiating
$a_q^{-1}(V_1)_{i\nu}$ spatially. Hölder bounds one by a
finite sum of positive powers of $Y_m$, giving the comparison.

Use $S[G]=G\otimes G-\mathbf g H(G,G)/2$ and
$\mathfrak j^\alpha=-S^\alpha{}_\beta e_0^\beta$. The face
$\varrho\mathfrak j^0 dx=S(T,e_0)d\mu_g$ is comparable to
$|G|^2dx$. Its divergence pairs the trace with $G(e_0)$,
the curl with $G^\alpha e_0^\beta$ and the stress with
$\mathbf D e_0$, all with a minus sign. L16 Lemmas 1–2 and
L26 lines 364–418 give $C_m\exp(C_m\mathcal I)$ on every
integer norm, including the slope and Codazzi orders zero
and one. In particular the $H^3$ bound on every existing
segment permits the local construction to restart across
any earlier end, even at distance one (L27 lines 582–641).
This gives both closed halves for each smooth trace. The
local cutoff time may shrink along smooth approximants.
The resulting exact interval and lower bounds are uniform.
Neither the mixed variant in L26 nor L25 Lemma 4 is needed.

## 3. Jacobi forcing and real orders

Use the vertical flux $\mathcal P(q)=C_pa_qm^{-1}P$ and
$A_q=d\mathcal P_q=a_qH$. For a height increment $v$ modulo
one constant let $Z'=a_qv$ with $L^6$ representative. L28
lines 226–309 give
$$
 \begin{aligned}
 \mathcal V&=H^{\alpha\mu}H^{\beta\nu}\Theta_{\alpha\beta}\Theta_{\mu\nu},
 &(\square_{\mathbf g}+\mathcal V)a_q&=0,\\
 (\square_{\mathbf g}+\mathcal V)Z'
   &=\partial_\alpha(A_q^{\alpha\beta}\partial_\beta v)=L_qv,
 &\|dZ'\|_2&\simeq\|dv\|_2 .
 \end{aligned}
$$
Indeed the vertical normal component solves Jacobi by Codazzi
and minimality. In the product rule $\varrho a_q=a_0$ accounts
for the density. Both $d(a_q^{\pm1})$ have $L^3$ size
$O((|p|+E)E)$ including time by the solved rows, so spatial
Sobolev controls the conversion. Subtracting a fixed vertical
constant subtracts its full normal multiple.

In L28 lines 126–224 the two graph inputs at $i,l$ use
$D_i,D_l$ in (3). At $j$ take $G=dZ'$ with curl zero and
trace $\square_{\mathbf g}Z'$, invert its projected spatial
gradient at cost $2^{-j}$, and on the ball use $L^6$ and
Bernstein. Start the time reciprocals at $(8,8,12)/28$.
Add $1/28$ to the lowest frequency, subtract it from the
highest and fix ties by position. They sum to one and the
spatial reciprocals sum to $1/2$. Each graph minimum in (3)
costs at most $(\mu h)^\Delta$, so the projected triple in
$L^1_KL^2_x$ costs at most
$$
 C h^\vartheta c_i c_l
 2^{-(\max(i,l,j)-\min(i,l,j))/12}
 \big(\sup_K\|dZ'\|_2+\|\square_{\mathbf g}Z'\|_{L^1_KL^2_x}\big).
$$
Sum first in $j$, paying $C(1+|i-l|)2^{-|i-l|/12}$, then
use Young on $(c_l)_l$ with $\|c\|_2\lesssim H_\gamma(K)$.
This allows every output. For $P_*=\||\Theta|^2 Z'\|_{L^1_KL^2_x}$,
$A_*=\sup_K\|dZ'\|_2$ and $B_*=\|L_qv\|_{L^1_KL^2_x}$,
the source estimate and L16 give
$$
 P_*\lesssim h^\vartheta H_\gamma(K)^2(A_*+B_*+P_*),
 \qquad A_*\lesssim\|dZ'(t_0)\|_2+B_*+P_*.
$$
Use (2) on $K$ before absorption. The factor is small without
a new weighted trace. The preliminary finiteness step in L28
lines 332–391 uses only a normalized cone of speed two,
face density $2\varrho\mathfrak j^0$ augmented by
$|Z'-Z'(t_0)|^2$, side measure $dS_x\,dt$ with the densities
already included, and
$|2\varrho\mathfrak j^{\rm sp}|\le 2(2\varrho\mathfrak j^0)$
by L16 eq:cur-speed.
Higher norms used for finiteness drop out of the forced bound.

L29 lines 129–233 join compatible smooth traces by a segment
in the small convex trace ball. For step $\delta'$ take
$z=dv=q_{\theta+\delta'}-q_\theta$ and $q=q_\theta$.
The symmetric difference estimate through order two gives
$\sup(\|z\|_{H^2}+\|\partial_t z\|_2)\le C_{\rm pair}\delta'$
using L26 at order five on this fixed pair. Thus
$$
 L_qv=-\partial_\alpha
  (\mathcal P(q+z)-\mathcal P(q)-A_q z)^\alpha
          =O_{L^1_t(L^2\cap L^{6/5})}(C_{\rm pair}(\delta')^2).
$$
This differentiates the time flux too. Use one factor of $z$
in $L^\infty$ or $L^3$. Applying the forced bound and summing
over $1/\delta'$ steps removes the pair cost.

For the dual bound (L29 lines 259–373) use
$\pi_q(v)=-A_q^{0\beta}\partial_\beta v$ and the oriented identity
$$
 \left[\int(v\pi_q(w)-w\pi_q(v))\,dx\right]_0^{s_0}
   =\int_0^{s_0}\!\int(w L_q v-v L_q w)\,dx\,dt .
$$
The strong divergence remainder above stays in the bulk.
The entries of $A_q$ and $1/A_q^{00}$ multiply $\dot H^1$
by their $L^\infty$ and gradient $L^3$ bounds, hence multiply
$\dot H^{-1}$. For an initial difference finite there,
$\|dv\|_{\dot H^{-1}}\simeq\|v\|_2+\|\pi_q(v)\|_{\dot H^{-1}}$
using the $L^2$ primitive. Prescribe terminal tests $f,g$,
velocity $-(g+A_q^{0i}\partial_i f)/A_q^{00}$.
Restart on the same plane with a small multiple of these data.
Equation (2) propagates the required $Z$ at equality by
$w_j^2/w_l^2\le1+|j-l|$. The test difference quotient $w$
costs $C(\|\partial_x f\|_2+\|g\|_2)$ in derivative energy
and $L_qw\to0$ in $L^1L^{6/5}$ for fixed tests and background.
Pass to that limit first, then take the two test suprema and
sum the slope increments. This proves the uniform dual estimate
in either direction, using only an initial difference norm.

Compare with the exact graph from $\mathsf S_jq_*$ for each
output $j$. Use the dual gain $2^{j-l}$ on inputs $l>j$,
including $j=0$, and L26 order $m$ on the truncated graph
for $j>0$, order zero at the ball. Bounded input overlap
gives for $b>-1$, $m>\max(0,b)$ integral, on $[-1,1]$,
$$
 d_j^b(q)^2\lesssim_m\sum_l
 2^{-2(m-b)(j-l)_+-2(1+b)(l-j)_+}d_l^b(q_*)^2 .                 \tag{5}
$$
This is L29 lines 383–460. The common threshold covers the
operator norm of $\chi$, the single restart and the initial
segment. It is independent of $m$ and $b$.

## 4. Physical speed and strong completion

For $W=\phi^1-\phi^0$ on a smooth compact physical cone,
$\square_{\mathbf g_0}W=(H_0-H_1)\partial_X^2\phi^1$ with
$H_0-H_1=H_0(d_XW\otimes P^1+P^0\otimes d_XW)H_1$.
Use $\mathfrak j=-S[d_XW]^\sharp T$ with time axis $T$ of
the first graph. L30 lines 94–205 give the face
$\sqrt Q\,\mathfrak j^0 dz=S(T,T)d\mu_g$ and the divergence
$-\sqrt Q((\square_{\mathbf g_0} W)TW+S^{\alpha\beta}\mathbf D_\alpha T_\beta)$
in coordinate measure.
For elapsed time $t'=\epsilon(\tau-\tau_0)$, $\epsilon=\pm1$,
put $r'=|z-z_*|$, $\mathfrak a=d\tau+\epsilon\,dr'$,
$A=\mathfrak a(T)>0$, $D=|\nabla r'|_g$,
$N=-\epsilon\nabla r'/D$. Then
$$
 \begin{aligned}
 -H_0\mathfrak a&=A T+D N,\qquad
 A^2-D^2=Q^{-1}(P^0_{\rm t}-\epsilon P^0_{\rm sp}\cdot\partial_zr')^2,\\
 \mathfrak a(\mathfrak j)&=
 \tfrac{A+D}{4}|(T+N)W|^2+\tfrac{A-D}{4}|(T-N)W|^2+
 \tfrac A2\sum_{A'=1}^2|e_{A'}W|^2 .
 \end{aligned}
$$
Here $e_{A'}$ is orthonormal on the section. The side at
$r'=L-t'$ subtracts $\sqrt Q\,\mathfrak a(\mathfrak j)dS_z\,dt'$
from the energy change, where $dS_z$ is Euclidean. It may
lose the transversal derivative. Gronwall uses the two Hessian
suprema only to propagate zero. In particular this gives speed
one even on the tilted physical graphs.

For unequal smooth traces use L30 lines 210–285, 299–443.
The slope on any launch face obeys the propagated trace bound
from (2), the chart and the initial threshold. For plane
separation $\ge\sqrt{2q_1}$ the full difference is comparable
pointwise to that separation. Otherwise the plane segment
has margin at least $q_1-|p^1-p^0|^2/4\ge q_1/2$.
Interpolate the full physical data, then at each mesh point
add a fraction of a compact extension of the initial difference
on the base ball. Its height is centered, reflected across the
sphere and cut off at scale $L$ at cost $C\|\partial_z W\|_2$
by Poincaré. A collar of width tending to zero keeps the exact
smooth functions through the seam at arbitrarily small extra
gradient and velocity cost. Choose the mesh after this extension
so each added fraction is admissible at its own fixed plane.
Exact cone agreement identifies the next solution on the target.
L29's global $L^2$ estimate at the same plane pays the initial
cost divided by the number of steps. Sum before shrinking the
collar. Two steps in time suffice for durations up to two.
The constant is uniform in both radii, the time sign and all
higher norms.

For completion use the same contractive real even frequency
cutoff on all data rows, with compact support and value one
near zero, as in L31 lines 294–307. This preserves gradients
and the threshold. Equation (5) transfers uniform $\ell^2$
tails for convergent traces, by splitting the input at half
the output tail index. Multiplying the squared bound by
$w_j^2$ transfers $Z$ tails by Young on $\ell^3$. For $b\ge r$
and integer $m>b$, L31 lines 164–204 give
$$
 d_j^{b-1}(\partial_t q)\lesssim_m
 \sum_l 2^{-(m+1-b)(j-l)_+-(b-1)(l-j)_+}d_l^b(q).             \tag{6}
$$
Telescope $\mathsf A^i(s_l)\partial_i s_l$ in $l$. Put
the single difference in $L^2$. Up to $m$ spatial derivatives
cost $C_m2^{(1+m)l}$ at order $m$, and the undifferentiated
difference costs $C2^l$ including all returns to $j=0$.
Use the $L^2$ comparison on finite blocks and (5) for higher
ones. The resulting $C H^b$ convergence implies uniform
spatial and $C H^1$ convergence, hence $C L^2$ convergence of
the solved time row. Apply (6) for its tails. Pass the flux
after subtracting $\mathcal P(0)$, and pass the curl, in
distributions. L31 lines 309–392, 452–471 recover the height
and pass the ball estimates by restriction on each fixed ball.
All these arguments apply with $r$ fixed and arbitrary larger
$b$ on the data by L29 Lemma 3 and L35 lines 215–231, 333–365.
In particular the argument at $b>5/3$ over a weighted lower
trace keeps the original smallness condition.

For sharp interval convergence consider a set of chart
outputs $U$, $h\le1$ in one closed half. At equality let
$g(y)=y^{-1/3}\log(1+y)$, $\ell(h)=1+\log_2(1/h)$,
$z_l=w_l C_l$, $X^*=h^{-1/3}X_K$. Keeping the constant and
excess in (3) separate as in L31 lines 244–281, 491–505 gives
$$
 h^{-1/3}\sum_{l\in U} X_l\lesssim
 \sum_{l\in U}g(2^lh) C_l^2+
 h^{2/9}(X^*)^{2/3}\|z\|_{\ell^6(U)}^2 .                       \tag{7}
$$
Indeed $\ell(h)g(2^lh)/(1+l)$ has uniform summable decay
$C(1+|l-\log_2(1/h)|)^2 2^{-|l-\log_2(1/h)|/3}$ and
$\ell(h)h^{2/9}$ is bounded. The sixth power remainder of
(L36.1) bounds $X^*$ along with the quadratic term. This proves
uniform tails after division of the original sum by
$F_{5/3}(h)=h^{1/3}/\ell(h)$. It would be insufficient just to
multiply the quadratic term in (L36.1) by $\ell(h)$.

For $5/3<b<2$, set $\theta_b=2b-3$ and
$C'_j=\mu_j^{b-1}D_j([-1,1])$ using the full interval only
in the definition of the block list. On $\mu_l^{b-1}b_l$
the kernel exponents are $2-b,b-1>0$. The squared factor
$\lambda^{-\vartheta}c_j(K)^2$ in (3) is at most
$\lambda^{-\theta_b}(C'_j)^2$. Now
$y^{-\theta_b}(1+y^{1/3})\log(1+y)$ is bounded for fixed $b$.
At $b\ge2$ use $X_j\lesssim h\,d_j^2(q)^2$ by Bernstein,
where the superscript on $d_j$ is the order. This gives
uniform tails after dividing by $F_b(h)=h^{\min(2b-3,1)}$
for $b>5/3$ (L31 lines 506–539, L35 lines 403–439).
At finitely many outputs $h/F_b(h)$ is bounded, so $C L^2$
convergence suffices. Split intervals crossing zero and use
monotonicity. These estimates pass by finite sums on each
fixed interval and exhaustion before taking the supremum.

## 5. Unweighted competitors through included faces

Here L33 Lemma 7 is needed. The global continuous competitor
case of L32 Lemma 5 alone would leave the local essential
bounds untreated. L33 lines 99–160 use $P=(v,w)$ in physical
coordinates and the signed flux $\pi=-v/\sqrt Q$. The equation
and curls give
$$
 \partial_\tau(\pi,w)=(-\operatorname{div}(w/\sqrt Q),\partial_zv)
        \in L^\infty_\tau L^2_{\rm loc},\qquad
 v=-\pi\sqrt{1+|w|^2}/\sqrt{1+\pi^2}.
$$
Integration on interior balls and the Lipschitz inverse on
bounded sets give canonical local $L^2$ traces including both
faces. Finite projection bounds give weak continuity at $5/3$
and interpolation gives strong continuity at every smaller
positive order. Above $3/2$ this retains the pointwise margin.
The displayed right side is then continuous into local $L^2$.
The average differential of $(\pi,w)$ between sufficiently
nearby times has first diagonal entry bounded away from zero,
since $\partial_v\pi=-(1+|w|^2)Q^{-3/2}$. This gives $C^1$
in local $L^2$ through the faces with one-sided derivatives and
the solved first row
$$
 \partial_\tau v=
 \frac{2vw_i\partial_i v+(Q\delta^{ij}-w_iw_j)\partial_i w_j}
      {1+|w|^2}.
$$
The height has a $C^1$ representative by local integration.

**Short smooth launches.** Take L32 lines 455–666 with parameters
$16/9<\theta<11/6$, $2/3<a_0<a_1<3\theta/8$ and
$1<b_0<3a_0/2$. For cutoff index $j$, let $h_j=(1+j)^{-1}$,
$$
 \omega_{jl}=\max(1,w_l2^{-(l-a_0j)_+/32},2^{(l-j)_+/32}),
 \quad R_j(V)=\|V\|_{H^{5/3}}+\sup_l\omega_{jl}d_l^{5/3}(V).
$$
Under the temporary bootstrap on $h\le h_j$, (2) bounds
$\|c\|_2+\sup_l\omega_{jl}c_l\lesssim R_j(q_*)$
by the weight ratio $w_{|l-n|}2^{|l-n|/32}$. The fixed count
of (3) with $k_l=\lfloor 2l/3\rfloor$ gives
$$
 X_l\lesssim c_l^2(1+l)(2^{-l/3}+h+\mathcal J_{k_l}),\qquad
 \mathcal J_k\lesssim\sum_n2^{-|n-k|/2}X_n .
$$
For $l\le b_0j$ split at $a_0 j$. Writing
$Y=\max_{l\le a_0j}(1+l)X_l$ gives
$\mathcal J_{k_l}\lesssim Y/(1+l)+2^{-(a_0-2b_0/3)j/2}X_K$.
Consequently $Y\lesssim R_j(q_*)^2(1+Y)$ and
$X_l\lesssim c_l^2(1+Y)$ there. Above $b_0j$ the sum of
$(1+l)2^{-(l-j)/16}$ is uniformly bounded. Small $R_j$ thus
strictly improves the mass and slope bounds. The arguments
in §§2–3 above apply on the resulting interval to every
segment in the convex $R_j$ ball, with one reduction for
terminal test restarts. All surviving constants in $L^2$
and $\dot H^{-1}$ comparison are independent of $j$.
Using the long flow directly here would demand a weight
on the competitor.

**The error on a local ball.** At a common base slope $p$,
rescale height by $1/R$ and space and time by $R$ on a small
physical cylinder. L33 lines 175–250, 703–735 give compatible
extensions $p+V^i(a)$ at elapsed unit time $a$, equal on $B_2$
to the respective physical slopes there. Their $H^{5/3}$
perturbations and the first perturbation's
$Z_\infty=\sup_l w_ld_l^{5/3}$ can be made uniformly small.
Indeed centering gives the kernel
$R^{1/6}2^{-|l-\lfloor\log_2(1/R)\rfloor-i'|/6}$ from input
$l$ to output $i'$, summable also with the weight ratio.
The current central values move by $O(R^{1/6})$ by comparing
with the mean on $B_R$, since
$\|\partial_z P\|_{L^2(B_R)}+\|\partial_\tau P\|_{L^2(B_R)}\lesssim R^{2/3}$.
Add the plane differences by compactly
cutting off the constant velocity and linear spatial height.
No derivative of the selected plane enters.

Let $S$ be spatial convolution at $\eta=2^{-j}$ with the
nonnegative compact unit ball kernel of L33. With brackets
for this average, $\delta=V(\cdot-y')-SV$, and
$\mathcal F(P)=\mathsf A^i(P)\partial_iP$, the first row error is
$$
 \begin{aligned}
 f_j&=S\mathcal F(p+V)-\mathcal F(p+SV)\\
    &=d\mathsf A^i_{p+SV}[\langle\delta\otimes\partial_i\delta\rangle]
       +O(\langle|\delta|^2|\partial V(\cdot-y')|\rangle).
 \end{aligned}
$$
The other rows vanish. L33 lines 311–370 give
$\|f_j\|_{\dot H^{-1}}\lesssim 2^{-11j/6}$ uniformly.
For clarity the coefficient multiplies $\dot H^{-1}$ by the
gradient $L^3$ bound. With $m_k=\min(1,2^{k-j})$,
$$
 \sum_k\|P_k\delta\|_4\lesssim\sum_k m_k2^{-11k/12}
 \|V\|_{H^{5/3}}\lesssim\eta^{11/12}\|V\|_{H^{5/3}} .
$$
This treats the remainder by $4,4,3$ and total derivatives
of products by $4,4$. For $k\le l$ move a derivative on the
higher frequency to the lower one modulo a total derivative.
The remaining $L^{6/5}$ cost from $L^2,L^3$ after division by
$2^{-11j/6}\|V\|_{H^{5/3}}^2$ is bounded by
$$
 C 2^{11j/6} m_km_l 2^{-2k/3-7l/6}
 \lesssim
 \begin{cases}
 2^{-(j-l)/6-(l-k)/3}&l\le j,\\
 2^{-|k-j|/3-7(l-j)/6}&l>j .
 \end{cases}                                                    \tag{8}
$$
Both double sums converge, including arbitrarily low output.
The compact kernel lacks the flat low multiplier of L32
lines 323–339, so that shortcut does not transfer.

**The local distance and restart count.** On $1/2\le b\le1$ use
$$
 N_b(f,\partial_y h)=\|h-h_{B_b}\|_{L^2(B_b)}
 +\|f\|_{(H^1_0(B_b),\|\partial_y\cdot\|_2)^*}.
$$
Restriction costs at most a constant times the global negative
norm by integrating the spatial row. In L33 lines 529–682 the
reverse extension reflects the centered height and velocity
at radii $b-it$ from $b+t$ with coefficients
$(-10,40,-45,16)$. Direct substitution gives
$\sum_i c_i(-i)^k=1$ for $k=-1,0,1,2$. The last three moments
match through two derivatives. The first cancels the velocity
test boundary value $1+\sum_i c_i/i=0$, with the radial
Jacobian ratio one at the seam. The compact collar has bounded
changes of variables, and $\|\psi\|_{L^2(B_2)}\lesssim\|\partial_y\psi\|_2$
for global tests. Hence the extension
costs $C N_b$ in $\dot H^{-1}$. Its $L^2,H^2$ row bounds
give the block kernel $2^{-(l-k)_+/3-5(k-l)_+/3}$ at order
$5/3$, summable with the ratio for $\omega_{jl}$. Smooth collar
approximations agree on the ball and on some outer collar
and converge in $H^2,\dot H^{-1}$ at fixed $j$. Apply this
extension to the difference, add the result to the first
trace and use smooth cone agreement with the second.
Global dual comparison gives the local bound with base $b$
and target $b-$ elapsed duration. No repeated time step is
needed in this bound for durations at most $h_j$.

Set $b(a)=1-\eta-a$ and $D(a)=N_{b(a)}(SV^1(a)-SV^0(a))$.
Then $D(0)=0$ by the support of $S$, and $D$ is continuous by
interior smoothing. While $D\le2^{-\theta j}$, extending the
smoothed rows separately by this same linear reflection gives
weighted difference blocks bounded by
$C\sqrt{1+j}\,2^{(8a_1/3-\theta)j}$ for $l\le a_1 j$, by
$\|P_lV\|_2\lesssim2^l\|V\|_{\dot H^{-1}}$.
Above $a_1 j$ the middle weight is bounded, while the last
weight is paid by smoothing and reflection at $5/3+1/32$.
Thus both smooth launches are admissible even after one restart.

On a step ending at $a_+$ use the slope at that fixed target
of the launch from each $a$. Comparing to the preceding launch
restarted at $a+h$ gives an increment in $N_{b(a_+)}$ bounded
by $C|h|2^{-11j/6}+o_{a,j}(|h|)$ by (8). For negative $h$
the fixed collar of the launch at $a$ contains the slightly
larger base. On it both time tangents are known from the local
smoothed path and the solved system. The error is the restriction
of the global defect at this one time. The upper right derivative
argument in L32 lines 695–733 and L33 lines 777–827 pays the
constant once per step. Indeed subtract the linear bound plus
a positive multiple of elapsed time from the distance to the
initial target value. A positive final value forces a minimum
before the end despite strictly negative upper right derivative.
Applying this to both paths and comparing the two launches at
the start of the step gives
$$
 D(a_+)\le C_4 D(a_-)+C_4(a_+-a_-)2^{-11j/6}.
$$
For $b_*\le1/4$ with $b_*\log_2 C_4<11/6-\theta$ the cost
through $1+(1+j)b_*$ steps is $o(2^{-\theta j})$.
This excludes a first exit. Let $j$ tend to infinity on each
smaller ball, then exhaust and include the side by continuity.
A finite cylinder cover supplies one sufficiently small $R$
for any compact cone. All centers with $B_R$ inside the current
base cover the next target with the balls shrunk by elapsed
time (L33 lines 829–841). This proves equality through both
included faces and in either direction. It uses only the
local unweighted essential $H^{5/3}$ bound and positive margin
on the competitor. Equality of initial heights fixes the
remaining constant.

## 6. Physical summation

Fix $a=s-1$, $r=\min(a,7/4)$, $\rho=r-3/2$, and the data
$G=(\phi_1,\partial_z\phi_0)$ of L35 eq:fl-data. Put
$A_r(G)=\|G\|_{H^r}+\mathbf1_{\{\Delta=0\}}Z(G)$.
For $R=2^{-k}\le1/2$, $\sigma=\tau/R$, $y=z/R-i$,
take $p_i=G(Ri)$ and $E_i$ from L34 eq:asm-height, using
the cutoff of the centered height after subtraction of the
linear spatial part and the cutoff of the centered velocity.
They reproduce the data on $B_4$ in the unit cell. Write
$D_b=\|G\|_{\dot H^b}+R^{-b}\|G\|_2$ and, for a set of cells $D$,
$$
 \begin{aligned}
 \mathcal A_b(D)^2&=\sum_{i\in D}(|p_i|^2+\|E_i\|_{H^b}^2),\\
 B_k(D)&=w_k\|(p_i)_{i\in D}\|_2+
 \left\|\left(w_{k+l}\left(\sum_{i\in D}d_l^{5/3}(E_i)^2\right)^{1/2}
                        \right)_l\right\|_6,\qquad
 T_6(D)=\sum_{i\in D}Z(E_i)^6 .
 \end{aligned}
$$
L34 lines 148–266 give for $b\ge r$ with $G\in H^b$,
$$
 \begin{aligned}
 \sup_i A_r(E_i)&\lesssim R^\rho A_r(G),\qquad
 \mathcal A_b(D)\lesssim_b R^{b-3/2}D_b,\\
 B_k(D)&\lesssim w_kR^{-3/2}\|G\|_2+R^{1/6}Z(G),\qquad
 T_6(D)\lesssim R Z(G)^6\quad(\Delta=0).
 \end{aligned}                                                   \tag{9}
$$
For high unit inputs $n\ge1$ the cost $2^{3n/2}$ for square
summation of samples comes from the absolute reproducing
kernel. Combined with $m_0>b$ even derivatives on outputs
it leaves decay exponents $m_0-b,b-3/2$. This works at every
such $b$ without changing $r$. For physical blocks $j\le k$,
centering gives an $H^2$ cell list bounded in $\ell^\infty$
by $CR^\rho 2^{-(1-\rho)(k-j)}d_j^r(G)$ and in $\ell^2$
by $CR^\rho 2^{(r-1)(k-j)}d_j^r(G)$. Interpolating with
powers $2/3,1/3$ gives decay $2^{-(2-r)(k-j)}$ in $\ell^6$.
The weight costs at most $w_{k-j}$ relative to $w_j$.
This proves the sixth power bound for the low inputs. For
high inputs use $\ell^2_i\subset\ell^6_i$ inside the shifted
block sum. All four estimates hold on input differences by
linearity. They do not imply $\sum_i Z(E_i)^2<\infty$.

Choose $R$ small enough in (9) for the normalized traces
$v_i=C_{p_i}^{-T}E_i\circ D_{p_i}^{-1}$ with the reserve
specified below. L31 gives heights $F_i$ and slopes $q^{(i)}$.
Return to the graph as
$$
 \phi^{(i)}=\phi_0(Ri)+R(p_i\cdot(\sigma,y)+F_i(C_{p_i}(\sigma,y))),
 \qquad P^{(i)}=p_i+U_i,\qquad U_i=C_{p_i}^T q^{(i)}\circ C_{p_i}.
$$
The weak flux integral transforms with $R^3/\det C_{p_i}$
and transformed flux $C_{p_i}Q^{-1/2}m^{-1}P^{(i)}$.
The margin is $3Q_{p_i}/4\ge3q_0/4$. On overlaps of
$|z-Ri|<4R-|\tau|$, a backward or forward ball of radius
greater than $|\tau|$ at the physical spatial point fits
both initial balls. The preceding equality result applies.
At strict order the reference satisfies the local weight
by the positive gap. At equality it follows from the
propagated $Z$, fixed dilation and the compact multiplier
estimate of L33 lines 218–229. Finite partitions preserve this
on every compact subcylinder. This also proves independence
of the radius, and uniqueness on the physical slab against
the stated competitors by arbitrary compact cones (L34 lines
344–446).

For the smooth partition $\zeta$ in $B_2$ write
$\mathcal T_R V=\sum_i\zeta(y)V_i(\sigma,y)$, using the
corresponding $y$ for each term. Then
$P=\mathcal T_R(p+U)$ and
$\partial_X P=R^{-1}\mathcal T_R(\partial_{\sigma,y}U)$.
Only in the full sum do the cutoff derivatives cancel.
The time row in $U_i$ includes
$n_p\partial_t+(D_p\beta_p)\cdot\partial_x$. L34 lines 450–552 give, on
$\ell^2_i L^{p_t}_{K/R} L^{p_x}_y$ of input blocks at $l$
with weight $2^{b'l}$, the kernel for weighted physical output
$j$ in $L^{p_t}_K L^{p_x}_z$,
$$
 C_{m_0}R^{1/p_t+3/p_x-b'}
  2^{-(m_0-b')(j-k-l)_+-b'(k+l-j)_+},\qquad 0<b'<m_0 .
$$
Use spatial overlap before projection, Minkowski for $p_t\ge2$,
and output annular inversion only when $j>k+l$.
In $L^\infty L^2$ at $b,b-1$, the latter with $R^{-1}$,
the common factor is $R^{3/2-b}$. The two square sums commute
after the time suprema. Equations (5), (6), (9) give
$\|P\|_{X_b}+\|\partial_XP\|_{X_{b-1}}\lesssim_b D_b$.
For $Z_J$ use (5) squared first with the cell square sum inside
$\ell^3_l$ and $w_{k+l}^2/w_{k+n}^2\le1+|l-n|$.
Then the displayed kernel with $b'=5/3$ absorbs
$w_j/w_{k+l}\le w_{|j-k-l|}$. This costs
$CR^{-1/6}B_k(D)$ on each subset, as in L34 lines 572–602.

In $L^2L^\infty$ at $b'=1/2$ the scaling factor is one.
Write $H_*=|K|/R$, $h_i=n_{p_i}H_*$. The mass costs
$$
 C H_*\sum_{i\in D}|p_i|^2+C\sum_{i\in D}n_{p_i}^{-1}
 \mathcal I(q^{(i)},n_{p_i} K/R).
$$
For $b>5/3$ this is bounded by
$C_b F_b(H_*)\mathcal A_b(D)^2$. At equality, apply (7)
on one side of zero with all outputs, and absorb half of
$X_i^*=h_i^{-1/3}\mathcal I(q^{(i)},n_{p_i}K/R)$.
The excess after undoing normalization costs $C h_i Z(v_i)^6$.
In the first sum use
$\sup_l w_{k+l}^2\sum_{i\in D} C_{il}^2\lesssim B_k(D)^2$
from (2) on each $v_i$ and finite chart overlaps. Sum in $i$
before $l$ using the uniform decay about
$l=\log_2(1/H_*)$. This gives L34 lines 606–713,
$$
 \mathcal I(\mathcal T_R^D(p+U),K)\lesssim
 \frac{H_*^{1/3}}{1+k+\log_2(1/H_*)}B_k(D)^2+H_*T_6(D).        \tag{10}
$$
Split at zero if necessary. For the full list fix the common
radius and restrict by uniqueness. Use (9),
$\|G\|_{H^{5/3}}\lesssim Z(G)$ by $\sum_lw_l^{-3}<\infty$,
$Z(G)\le M$ and boundedness of $d/F_{5/3}(d)$.
Thus $Z_J(P)+\mathcal M_{5/3}(P;J)\lesssim_{M,q_0} Z(G)$.
The strict estimates for $b=r,a$ follow likewise at fixed
radius, with the allowed dependence on $M,q_0,r,b$.

## 7. Changes of plane, continuity, arbitrary balls and continuation

Fix $|\sigma|\le1/2$ in one physical cell. For admissible data
$E,E'$ with room for two successive restarts and bounded planes
$p,p'$, L35 lines 233–311 give
$$
 \|U(p',E')(\sigma)-U(p,E)(\sigma)\|_2
 \lesssim\|E'-E\|_2+|\sigma|\,|p'-p|\,\|E\|_{H^1}.             \tag{11}
$$
Indeed use $U(p,E)(s)$ as perturbation data on plane $p'$.
Its defect is
$(\mathsf A^i(p+U)-\mathsf A^i(p'+U))\partial_i U$.
The physical solved coefficients extend smoothly on bounded
sets, with denominator $1+|w|^2$, even when the interpolated
slopes leave the timelike set. Equation (5) at $b=1,m=2$
bounds the defect by $C|p-p'|\|E\|_{H^1}$. Launch from each
$s$ toward $\sigma$ at $p'$. Agreement after restart follows
by L33 Lemma 7. Use same-plane $L^2$ comparison and the fixed
target argument of §5, differentiating only at a common starting
value. The time signs are free. Compare $E'$ at the end.
Only perturbations have finite global difference for arbitrary
different planes.

For convergent planes and data on a finite list use (11)
on finite output blocks and (5)–(7) with the sharp interval
bounds for uniform tails, including the shear in the time row.
At fixed blocks apply the physical solved equation after strong
$C H^1$ and uniform convergence. Translation and finite overlap
preserve uniform tails. For the omitted cells the quantities
$\mathcal A_b(D), B_k(D), T_6(D)$ tend uniformly to zero at
fixed $R$ by (9) on differences and approximation of the limiting
lists. Divide (10) by $F_{5/3}(|K|)$ before taking the interval
supremum. On a finite list the corresponding ratio
$F_{5/3}(H_*)/F_{5/3}(|K|)$ is at most
$R^{-1/3}(1+k)$. These arguments give convergence in all
the stated slope norms, including time derivatives. For time
translations split the finite-list synthesis kernel at
$l=(J_0-k)/2$ for output $j\ge J_0>k$. This gives exponential
decay below the split and the normalized input tails above it.
Fixed blocks use time continuity and $d/F_b(d)\lesssim1$.
Finally integrate the height ball from $P_0\phi_0$ and use
$\mu_j\|P_j\phi\|_2\le2\|P_jP_{\rm sp}\|_2$ elsewhere, also
on differences. This gives the $X_s$ bound and
$C H^s\cap C^1 H^a$ convergence. See L35 lines 318–439, 442–589.

For arbitrary $B_L$ between $\tau,\sigma\in J$ put
$d=|\tau-\sigma|<L$, $d'=d/R\le1$ and denote the rescaled
input and output balls by $B,B^-$. In each contributing cell
compare on $B^-\cap B_2$ from $\Omega=B\cap B_{13/4}$.
The exact patches agree there since $4-|\tau/R|\ge7/2$ and
likewise at the start. If plane separation exceeds a small
fixed multiple of the trace threshold, take the perturbations
at most a quarter of this multiple in supremum. The full
difference is then comparable to the separation. Otherwise
use a common plane, cut off inside $B_{13/4}$, equal to one
on $B_3$, and subtract each starting height mean on $\Omega$.
The term with a cutoff derivative has bounded $H^2$ cost
by the gradient supremum and local $H^1$ gradient bound.
For the difference of these terms the variance identity
and integration on segments give
$$
 \|H'-H'_\Omega\|_{L^2(\Omega)}^2
 \le(\operatorname{diam}\Omega)^2
    \int_0^{1/2}(1-t)^{-3}dt\ \|\partial_y H'\|_{L^2(\Omega)}^2
$$
for the initial height difference $H'$ in unit variables.
Exchange endpoints on the second half. No inradius enters.
The new data difference on $B$ now costs the original difference
on $\Omega$. L31 Lemma 2 compares the new launches on $B^-$.
L33 Lemma 7 identifies each with its original on
$B_{3-d'}\supseteq B_2$. Restore $R^{3/2}$ on both sides, square
and sum using the bounded overlap of $B_{13R/4}$ inside the
input ball. Integrate the velocity difference on the final
ball at all intervening times. This proves both lines of
L35 eq:fl-balls with a constant independent of radius, time
direction and higher norms (L35 lines 602–705). Uniform comparison
here concerns two constructed solutions.

For restart use L35 lines 844–904. Local agreement gives the
flow law and gluing through a face uses cancellation of the
continuous flux traces. On a compact interval the state has
bounded lower norm and positive minimum margin by continuity,
including continuity into $Z$ at equality by its tails. Enlarge
the bounds slightly and take a finite mesh shorter than half
the available radius. Iterate the continuity conclusion in
both directions from zero. For each observation interval add
the masses of its pieces and use monotonicity of $F_b$. Equations
(5), (6), (9) and synthesis work at every finite $b\ge a$
on the same mesh with the original lower threshold. Conversely
the higher topology embeds into the lower one, including $Z$
by the strict gap. The maximal intervals coincide. If the lower
norm plus inverse margin failed to diverge at a finite end,
a bounded sequence would admit restarts crossing it. Neither
the initial height ball nor higher norms enter that choice.

## 8. Additional deduction on the physical lifespan

Assume separately $\|G\|_\infty\le A$, $\inf Q(G)\ge q_0>0$
and $M=A_r(G)$. Define
$$
 \epsilon(r)=
 \begin{cases}
 \sqrt\Delta & \Delta>0,\\
 1&\Delta=0.
 \end{cases}
$$
There is $c=c(A,q_0,\text{profiles})>0$ independent of $r,a$
such that **for the conclusions of L35 Lemma 1** one can use the
largest dyadic $R_*$ satisfying
$$
 R_*\le1/2,\qquad R_*^\rho M\le c\,\epsilon(r).
                                                                    \tag{12}
$$
If $M>0$ this gives
$R_*\simeq_{A,q_0}\min\{1,(\epsilon(r)/M)^{1/\rho}\}$.
If $M=0$ take $R_*=1/2$. The two-sided slab has half length
$R_*/2$. This is a sufficient radius, with no claim of optimality.

Indeed the plane samples now belong to the fixed family
determined by $A,q_0$ with room for nearby data. Use (9)
and the chart to meet L27 eq:sm-small, L29 eq:cmp-small
and L31 eq:lim-small with room for the successive restarts
in L30, (11) and the common-plane launches for arbitrary
balls. All losses in these trace reductions are fixed
multiplicative constants. In L35 lines 195–213, 452–460,
620–661 replace $\epsilon_r$ consistently by $\epsilon(r)$,
including the plane separation test. L33 Lemma 7 can choose
its own smaller comparison cylinders. For nearby data when
$M>0$ allow $2M$ by decreasing $c$ beforehand. At zero use
the available strict room in (12). The dyadic rounding costs
at most two and $4\le1/\rho\le6$.

The stricter power in L34 lines 370–380, 625–632 ensures
quadratic mass with a gap-independent constant at the lower
order. At (12) allow the factor $1+C/\Delta$ in that squared
estimate, or use the $b$-dependent estimate in §4. These are
admissible for L35 eq:fl-flow, and the tails for a fixed
$r$ still vanish. The energy bounds and ball comparison
keep their original uniformity. The printed stronger restriction
$R_*^\rho(M+1)\lesssim\Delta^{3/4}$ remains a sufficient
alternative for the stronger mass bound.

At a finite maximal end $\tau_*$ suppose $|P|\le A$ and
$Q(P)\ge q_0$ hold along the approaching times under
consideration. At any such time $\tau$ restart with
$M=A_r(P(\tau))$. The guaranteed half length cannot exceed
$|\tau_*-\tau|$. For $|\tau_*-\tau|<1/4$ the cap $R_*=1/2$
is impossible, so $2R_*$ fails the norm test in (12). Thus
$$
 A_r(P(\tau))> c\,\epsilon(r)(2R_*)^{-\rho}
 \ \gtrsim_{A,q_0}\ \epsilon(r)|\tau_*-\tau|^{-\rho}.
$$
This necessary rate applies in both directions. At equality
the norm here includes $Z$. Without separate pointwise bounds
the constants can degenerate, and this calculation alone
gives only the alternative in L35 eq:fl-restart.

## 9. Limit of the implication

The first missing estimate for the **unrestricted** endpoint
by this route is a uniform replacement for the sixth power
remainder, for example
$$
 \mathcal I(K)\ \stackrel{?}{\lesssim}\ |K|^{1/3}
                  \|q(t_0)\|_{H^{5/3}}^2
$$
on small smooth exact graphs under the temporary bootstrap.
A single annular velocity with fixed order $5/3$ norm makes
the ratio $Z/e$ grow like $\sqrt{1+j}$. This defeats an
unweighted bound for the trace factor in the positive sum
and leaves the graph estimate open. Even a new mass bound
would require revisiting the weighted reference in §5 for
the full uniqueness class. No sharpness supplement enters
the strict or weighted implications above.
