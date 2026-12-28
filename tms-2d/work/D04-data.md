# D04c · The Cauchy problem for general data

22 December 2026 · [Local comparison](D04-cone.md) · [Small data](D03-flow.md) · [Conventions](../notes/notation.md)

## 1. Conditional theorem

Assume D01a–b, D02 and D03. We use their consequences in D04a–b.
In physical graph coordinates on $\mathbb R^{1+2}$ consider
$$
 \partial_\alpha\!\left(\frac{m^{\alpha\beta}\partial_\beta\phi}
      {\sqrt{Q(d\phi)}}\right)=0,\qquad
 Q(P)=1+m^{-1}(P,P),\qquad \phi[0]=D=(\phi_0,\phi_1). \tag{1}
$$
Here $\phi[t]=(\phi(t),\partial_t\phi(t))$.
Let $7/3\le s=2+\gamma\le19/8$, $D\in\mathcal H^s=H^s\times H^{s-1}$.
For $P=(\phi_1,\partial_x\phi_0)$ suppose
$$
 \|P\|_\infty\le A,\qquad \|P\|_{\dot H^{4/3}}\le M,\qquad Q(P)\ge q_*>0 .
$$
There is $0<c=c(A,q_*)\le1$ such that for
$$
 R=c(A,q_*)(1+M)^{-3},\qquad I_R=[-R,R], \tag{2}
$$
there is a solution of (1) with $\phi[\,\cdot\,]\in C_{I_R}\mathcal H^s$ and
$Q(d\phi)\ge q_*/2$. It is unique among pointwise timelike distributional
solutions with continuous local $\mathcal H^{7/3}$ traces and has the
physical domain of dependence D04a (2). The flow is continuous at $D$ in
the displayed top norm on this common interval, including for any sequence
of smooth Sobolev data approaching $D$. Smooth Sobolev data have smooth
solutions there.

There is also a uniform estimate for differences at half a derivative.
Define $\|f\|_{H_R^\alpha}=\|\langle R D_x\rangle^\alpha f\|_2$,
where $D_x=-i\partial_x$, and
$$
 W_R(f,v)=\|f\|_{H_R^{1/2}}+R\|v\|_{H_R^{-1/2}}.
$$
For any two data in the stated family let $\Delta$ denote their difference
and the corresponding difference of solutions. After decreasing $c$ if
needed,
$$
\begin{aligned}
 &\sup_{t\in I_R} W_R(\Delta\phi[t])
       +R^{9/20}\|\Delta\phi\|_{L^{20/3}_{I_R} L^5_x}\\
 &\hspace{25mm}{}+R^{25/56}\|\Delta\phi\|_{L^8_{I_R} L^{14/3}_x}
       \lesssim_{A,q_*} W_R(\Delta D).
\end{aligned} \tag{3}
$$
In particular the map is Lipschitz in the ordinary $\mathcal H^{1/2}$
norm at fixed bounds, since $R\|\cdot\|_{\mathcal H^{1/2}}\lesssim W_R
\lesssim\|\cdot\|_{\mathcal H^{1/2}}$. The proof of (3) is in D04d.
All spacetime norms use $dt,dx$ with time outermost.

## 2. Scale and square sum of the data

Allow also the enlarged bounds $A+1$, $M+1$ and $Q(P)\ge3q_*/4$,
so that every convergent data sequence is eventually covered.
Fix the plane bounds $A_1=A+1$, $q_1=3q_*/4$ in D04a. Use unit variables
$\tau=t/R$, $y=x/R$ and set
$$
 f(y)=R^{-1}\phi_0(Ry),\qquad v(y)=\phi_1(Ry),\qquad
 W=(v,\partial_y f)=P(Ry).
$$
Take the cutoffs $\chi,\psi$ of D04b §4. For $i\in\mathbb Z^2$ work in
the translated coordinate $z=y-i$ and put
$$
\begin{aligned}
 p_i&=W(i),\qquad h_i=\int\psi(z)f(i+z)\,dz,\\
 D_i&=\left(\chi(z)\big(f(i+z)-h_i-p_{i,\rm sp}\cdot z\big),
              \chi(z)\big(v(i+z)-p_{i,0}\big)\right).
\end{aligned} \tag{4}
$$
These are physical perturbation data. The mixing of time and space
derivatives in D04a (6) is applied to the entire cutoff height.
D04b (7)–(8) give
$$
 \sup_i\left(\|D_i\|_{\mathcal H^{7/3}}
  +\sup_{|z|<5}|W(i+z)-p_i|\right)
 \le C R^{1/3}(M+1)\le \epsilon . \tag{5}
$$
Here $\epsilon$ is a fixed small threshold depending only on $A,q_*$
and the cutoffs. Choose $c$ in (2) with $C c^{1/3}\le\epsilon$ after all
requirements on $\epsilon$ have been imposed.

For summation over cells it is important to use (7) of D04b before its
majorization by (8). Both a point and a pair of points occur in at most
a fixed number of balls $B(i,6)$ and their Cartesian squares. Thus
$$
\begin{aligned}
 \sum_i\|D_i\|_{\mathcal H^s}^2
 &\lesssim \|\partial_y W\|_2^2+\|\partial_y W\|_{\dot H^\gamma}^2\\
 &=\|\partial_x P\|_2^2+R^{2\gamma}\|P\|_{\dot H^{1+\gamma}}^2
   =:\mathcal K_\gamma^2 .
\end{aligned} \tag{6}
$$
The derivative in the first summand has scale zero in two space dimensions.
The mean subtraction keeps the $L^2$ height out of (5) and (6).
To see why both summands matter, take $R=1$ for this scaling test and
$\phi_0=0$, $\phi_1=a\eta(x/L)$ with $\eta$ smooth, compactly supported,
equal to $x^1$ on the unit disk, and $a\|\eta\|_\infty<1/2$.
For large $L$ there are at least $c_0L^2$ cells on which the velocity
remainder is $az^1/L$ throughout $B_4$. Their contribution to the left
side is at least $c_1 a^2$. The homogeneous squared term alone is
$O(a^2 L^{-2\gamma})$.

## 3. Construction on overlapping balls

Choose $\epsilon$ below the threshold in D04a (7) with room for the fixed
norm of $\mathfrak b_{4/3}$. Set $f_i[\tau]=\mathcal P^{p_i}_\tau D_i$,
$|\tau|\le1$, and define
$$
 U_i(\tau,y)=h_i+p_{i,0}\tau+p_{i,\rm sp}\cdot(y-i)+f_i(\tau,y-i).
$$
These graphs solve the equation on the entire plane and match $(f,v)$
at zero for $|y-i|<4$. By the lowest order estimate of D04a and embedding,
$\sup_{i,\tau}\|df_i(\tau)\|_\infty\le C_1\epsilon$, with $d$ now
the full differential on the unit scale. Choose $\epsilon$ so small that
$(2A_1+C_1\epsilon)C_1\epsilon\le q_*/4$. Then $Q(dU_i)\ge q_*/2$.

For $y\in B(i,2)\cap B(j,2)$ the initial traces agree on $B(y,2)$.
D04a (2), proved in D04b, identifies $U_i$ and $U_j$ in a neighborhood
of $y$ for all $|\tau|\le1$. The balls $B(i,2)$ cover the plane.
Let $U$ be the common graph on these cylinders. The local equation
holds by testing on a partition of unity. Setting
$\phi(t,x)=R U(t/R,x/R)$ preserves the slope and gives (1) by changing
variables in the tests as in D04b §5. Comparison on arbitrarily large
balls proves uniqueness in the local class. In particular the result
is independent of the choices made in extending the data.

## 4. Reconstruction in the top norm

We detail the spatial localization facts used here and in D04d.
For any fixed smooth compactly supported cutoff $\lambda$ and its
translates $\lambda_i(y)=\lambda(y-i)$ the two maps
$$
 u\longmapsto\big(\lambda_i u\big)_i,\qquad
 (u_i)_i\longmapsto\sum_i\lambda_i u_i
$$
are bounded respectively from $H^\alpha$ to $\ell^2 H^\alpha$ and
back for every real $\alpha$. For nonnegative integer orders this follows
from the product rule and bounded overlap. For positive intermediate
orders interpolate, or decompose input and output into spatial blocks.
Indeed for either map the bounds at integers $m$ and $m+1$ give, at
order $\alpha=m+\theta$, $0<\theta<1$, the block factors
$2^{\theta(j-k)}$ and $2^{-(1-\theta)(j-k)}$ from input $k$ to output
$j$. Use the smaller and sum by convolution, with Plancherel in the
spatial and sequence Hilbert norms. The maps are adjoint to each other
for real cutoffs, giving negative orders by duality. Translation of
individual entries back to the origin does not change any norm.

Take $\lambda_i$ to be a smooth partition of unity supported in $B(i,2)$.
For example divide translates of a nonnegative bump positive on $B_1$
by their positive periodic sum. On each of these balls the affine slope
cancels in the increment. Hence
$$
 dU(\tau,y)-W(y)
 =\sum_i\lambda_i(y)\big(df_i(\tau,y-i)-df_i(0,y-i)\big).
$$
The sum of the squares of the individual $C_{[-1,1]}H^{1+\gamma}$
norms inside the cutoffs is bounded by $C\mathcal K_\gamma^2$ by D04a
(7) and D04c (6). Synthesis therefore converges in this continuous trace
space, with a uniform tail bound from the tail of (6). Scaling back gives
$$
 \sup_{t\in I_R}\|d\phi(t)-P\|_{H^{1+\gamma}}
 \lesssim_{A,q_*} R^{-\gamma}\mathcal K_\gamma . \tag{7}
$$
Indeed the $L^2$ factor is $R$ and each spatial derivative costs
$R^{-1}$. The low height is recovered by
$\phi(t)=\phi_0+\int_0^t\partial_t\phi(t')\,dt'$ in $L^2$.
Together with the gradient trace this gives $\phi[\,\cdot\,]\in
C_{I_R}\mathcal H^s$.

## 5. Varying the data

Let $D^{(m)}\to D$ in $\mathcal H^s$ and use the same $R$.
The sup norm of the slopes converges by embedding and the homogeneous
$4/3$ norm converges by the assumed topology. Use the enlarged bounds of
§2 for all sufficiently large $m$. Freeze the planes $p_i$ at the limit
datum and recompute the means $h_i^{(m)}$. Write $D_i^{(m)}$ for (4)
with those means and the fixed planes. We have
$$
 \sum_i\|D_i^{(m)}-D_i\|_{\mathcal H^s}^2
 \lesssim\|(f^{(m)}-f,v^{(m)}-v)\|_{\mathcal H^s}^2\longrightarrow0 .
 \tag{8}
$$
Indeed the affine parts cancel. The means are bounded into $\ell^2$ by
Cauchy–Schwarz and overlap, and the remaining cutoff terms by §4.
The fixed dilation is continuous in these norms. In particular the
supremum over cells of the initial $\mathcal H^{7/3}$ norms is at most
$2\epsilon$ eventually. Require the previous smallness and margin choices
also with $2\epsilon$. The constructed graphs for these data coincide
with the ones using their own planes by local comparison.

For any finite set of cells use the continuity in D04a §3 for each
fixed plane. The tail of the square sum of the suprema of the slope
norms is uniformly small by D04c (8), D04c (6) and D04a (7). Thus the slope
increments converge by the same synthesis as in §4. Convergence of the
initial slope and integration of the velocity give convergence in
$C_{I_R}\mathcal H^s$. No uniform continuity on a ball of the top
space is used.

**Smooth data.** If the given datum belongs to all positive integer
$\mathcal H^l$, the input cells have finite $\ell^2\mathcal H^l$ norm
at each $l\ge3$ by (4) and §4. For the samples $p_i$ use point evaluation
on a localized $H^2$ slope, then sum. Apply (6) of D04a in each cell.
The normalized $H^{15/8}$ slope norms at zero are bounded uniformly
in $i$ by this higher data bound. D02 (15) therefore bounds the time
integrals of the spatial Lipschitz norms of the normalized slopes
uniformly over the cells for this fixed smooth datum. At every integer
order $l-1$, D02 (17) now propagates the square sum with a finite
constant depending on the smooth datum. The trace transformation is
bounded in both directions also at these fixed integer orders.
Repeating §4 gives all integer spatial orders, and (6) of D04b supplies
the time derivatives successively by differentiation with the positive
margin. These higher constants play no role in choosing (2) or proving
continuous dependence.
