# D22a · The physical Cauchy problem

23 December 2026 · [Question](D22.md) · [Charts](D21-chart.md) · [Assembly](D22-assembly.md)

## 1. General data on the plane

Use physical harmonic graph coordinates on $\mathbb R^{1+2}$
with $m=\operatorname{diag}(-1,1,1)$. Write
$\mathcal H^s=H^s_x\times H^{s-1}_x$, $\phi[t]=(\phi,\partial_t\phi)(t)$
and $Q(V)=1+m^{-1}(V,V)$. Use $dt,dx$ throughout.

**Conditional theorem.** Assume the fixed-plane construction
of D19 and the physical comparison of D21 with their stated
dependencies. Let $s\ge7/3$ be real, $D=(\phi_0,\phi_1)\in\mathcal H^s$,
$P=(\phi_1,\partial_x\phi_0)$ and
$$
 \|P\|_\infty\le A,\qquad Q(P)\ge q_*>0,\qquad
                   \|P\|_{\dot H^{4/3}}\le M .
$$
For $R=c(A,q_*)(1+M)^{-3}$, $I_R=[-R,R]$, there is a solution
$$
\begin{aligned}
 &\partial_\alpha\left(Q(d\phi)^{-1/2}m^{\alpha\beta}
                             \partial_\beta\phi\right)=0,\qquad
              \phi[0]=D,\quad Q(d\phi)\ge q_*/2,\\
 &\phi\in C(I_R,H^s)\cap C^1(I_R,H^{s-1})
                        \cap C^2(I_R,H^{s-2}) .
\end{aligned} \tag{1}
$$
The data map is continuous at $D$ in these norms on this
common interval. There is one choice of $c$ for all $s$.
Smooth Sobolev data give smooth solutions.

Uniqueness holds even for distributional competitors with
ordinary pairs locally in $L^\infty_t\mathcal H^{7/3}_x$
up to the faces, $Q>0$ almost everywhere and current locally
integrable in the interior. Use the canonical traces of
D21c. Only the constructed graph needs a uniform margin.

D22a–b prove (1). D22c gives a continuation criterion
and examines the lifespan power. D22d–f sharpen the
slope bounds by adapting the scale to the data. D22g
treats comparison with a smoother reference. The uniform
stability estimate for arbitrary pairs is separate.

## 2. The smallness condition on each ball

For now take any $R>0$. Put $\tau=t/R$, $y=x/R$ and
$$
 f(y)=R^{-1}\phi_0(Ry),\quad v(y)=\phi_1(Ry),\quad
 W=(v,\partial_y f)=P(Ry).
$$
Take a smooth even nonnegative unit mass bump $\psi$ in
$B_1=B(0,1)$ and $\chi\in C_c^\infty(B_5)$ equal to one
on $B_4$. For $i\in\mathbb Z^2$ set
$$
\begin{aligned}
 p_i&=W(i),\qquad h_i=\int\psi(z) f(i+z)\,dz ,\\
 D_i(z)&=\big(\chi(z)(f(i+z)-h_i-p_{i,{\rm sp}}\cdot z),
                 \chi(z)(v(i+z)-p_{i,0})\big).
\end{aligned} \tag{2}
$$
For a ball $B$ write
$$
 [F]_{\gamma,B}^2
 =\iint_{B\times B}\frac{|F(y)-F(y')|^2}{|y-y'|^{2+2\gamma}}\,dy\,dy'.
$$
Define the physical quantity
$$
 \mathcal A_R(P)=\sup_{x_0}
 \big(\|\partial_xP\|_{L^2(B)}^2+
            R^{2/3}[\partial_xP]_{1/3,B}^2\big)^{1/2},
            \qquad B=B(x_0,6R).
$$
D21e (1)–(2) give
$$
\begin{aligned}
 \sup_i\left(\|D_i\|_{\mathcal H^{7/3}}+
               \|W(i+\cdot)-p_i\|_{L^\infty(B_5)}\right)
 &\lesssim\mathcal A_R(P)\\
 &\lesssim R^{1/3}\|P\|_{\dot H^{4/3}} .
\end{aligned} \tag{3}
$$
Indeed the first local term is scale invariant. For the
second line one can also use the global difference integral
and $\|\partial_xP\|_3\lesssim\|P\|_{\dot H^{4/3}}$.
The argument in D21e by splitting frequencies at one in the
$y$ variables needs no bound on $R$.

We will require only $\mathcal A_R(P)\le\epsilon_0(A,q_*)$
for the construction. The global upper bound in (3) suffices
for the specified $R$. In particular the $L^2$ height plays
no role in choosing the interval.

## 3. The square sum in the original range

Let $s=2+\gamma$ with $1/3\le\gamma\le3/8$.
Apply D21e (1) on each translated ball before taking
the supremum over centers. With $B_i=B(i,6)$ this gives
$$
\begin{aligned}
 \sum_i\|D_i\|_{\mathcal H^s}^2
 &\lesssim \sum_i\left(\|\partial_yW\|_{L^2(B_i)}^2+
                                 [\partial_y W]_{\gamma,B_i}^2\right)\\
 &\lesssim \|\partial_y W\|_2^2+\|W\|_{\dot H^{1+\gamma}}^2
          =\mathcal K_s^2 ,\\
 \mathcal K_s^2&=\|\partial_xP\|_2^2+
                  R^{2(s-2)}\|P\|_{\dot H^{s-1}}^2 .
\end{aligned} \tag{4}
$$
Each point and each ordered pair belong to at most a
fixed number of the relevant sets. The identity follows
by scaling both spatial variables. Summing just the
uniform estimate of §2 would give an infinite majorant.

We will also use two spatial maps for any smooth compactly
supported $\lambda$ and $\lambda_i(y)=\lambda(y-i)$,
$$
\begin{aligned}
 H^r&\longrightarrow\ell^2_i H^r,
       &u&\longmapsto(\lambda_i u)_i,\\
 \ell^2_i H^r&\longrightarrow H^r,
       &(u_i)_i&\longmapsto\sum_i\lambda_i u_i .
\end{aligned} \tag{5}
$$
They are bounded for every real $r$. For nonnegative
integers use the product rule and finite overlap. For
$r=k+\theta$, $k\ge0$ integral, $0<\theta<1$, decompose
both the input and output into spatial dyadic blocks.
From input $l$ to output $j$ the two integer bounds give
the smaller of $2^{\theta(j-l)}$ and $2^{-(1-\theta)(j-l)}$
after weighting. Sum this kernel by Young's inequality,
including the ball, using Plancherel also in the direct sum.
Duality gives the negative orders since the maps are
adjoint for real cutoffs. Translations of individual entries
are isometries.

Conversely take a partition in $B(i,2)$. There the
spatial derivatives of $W$ are given by the derivatives
of the cutoff velocity and the spatial Hessian of the
cutoff height. Synthesis at $r=s-2$ recovers $\partial_y W$,
so $\mathcal K_s^2\lesssim_s\sum_i\|D_i\|_{\mathcal H^s}^2$
for every $s>2$.

## 4. Every real order and the low frequencies

The estimate (4) holds for every fixed real $s>2$
with constant depending on $s$. To see this split
$(f,v)$ by the spatial cutoff $S_0$ and its complement.
The operation (2), including the sample and the mean,
is linear in the data.

For the high part we have
$$
       \|(1-S_0)(f,v)\|_{\mathcal H^s}
                       \lesssim_s \|W\|_{\dot H^{s-1}} .
$$
The Fourier support avoids the unit ball, so one
spatial derivative controls the height at this cost.
Apply (5) to the nonsampled terms. For each central
sample insert an interior cutoff equal to one at the
center and use $H^{s-1}\subset C^0$, then sum by (5).
The means are bounded in $\ell^2$ by Cauchy–Schwarz
and finite overlap. Multiplying the resulting scalar
sequences by the fixed smooth profiles in (2) is bounded
into the required square sum.

For the low part take an integer $k\ge s$. On $B(i,5)$
the velocity remainder and the gradient of the height
remainder are bounded by $C\sup_{B(i,5)}|\partial_y S_0W|$.
The height remainder itself satisfies the same bound by
the mean subtraction and $\int z\psi(z)\,dz=0$. Thus the
local $\mathcal H^k$ norm after cutoff costs at most
$$
              C_k\sum_{a=1}^{k-1}
                      \|\partial_y^a S_0W\|_{L^\infty(B(i,5))}.
$$
Each such sequence has $\ell^2$ norm at most
$C_k\|\partial_y W\|_2$ by localizing on a larger ball,
applying $H^2\subset L^\infty$, (5) and the upper frequency
bound. This proves (4).

Both terms in (4) matter for the localized data. At
$R=1$ take $f=0$, $v=a\eta(y/L)$ with $\eta$ smooth
compactly supported and equal to $y^1$ on the unit disk,
$a>0$ small and $L$ large. On $\gtrsim L^2$ cells the
velocity remainder equals $a z^1/L$ on $B_4$. Thus the
sum is at least $c a^2$ while the homogeneous term is
$O_s(a^2 L^{-2(s-2)})$. Conversely a fixed compact
velocity rescaled to radius $1/L$ inside $B_1$ away
from the center can have zero samples. Its contribution
grows relative to the squared gradient by $L^{2(s-2)}$.
One may decrease its amplitude to meet (3).
