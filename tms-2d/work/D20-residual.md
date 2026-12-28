# D20d · Stability with a residual in the graph equation

23 December 2026 · [Comparison](D20-comparison.md) · [Solution norms](D19-construction.md) · [Stability](D19-dependence.md)

## 1. A comparison requiring only bounded top traces

Let $J$ be a closed time segment of positive length from
zero to $T\in[-1,1]$, in either direction. Take
$1/6<b<5/6$. Suppose a distributional height $G$ and
its distributional time derivative satisfy
$$
\begin{aligned}
 (G,G_t)&\in L^\infty(J,\mathcal H^{7/3}),\qquad q=dG,\\
 E&=\operatorname*{ess\,sup}_{J}\|q(t)\|_{H^{4/3}}\le d_0,\\
 \partial_\alpha\mathcal J^\alpha(q)&=\mathfrak f,\qquad
                       \mathfrak f\in L^1(J,H^{b-1}).
\end{aligned} \tag{1}
$$
Use $d_0$ from D20c §1. The source is the divergence
density in the normalized coordinates. Use $dt,dx$
for its norm.

**Proposition.** There are canonical traces continuous
into $\mathcal H^{7/3-\eta}$ for every $\eta>0$ and
weakly continuous into $\mathcal H^{7/3}$. For the
D19a solution $F$ from any admissible data $D$,
$$
 \|G-F\|_{\mathcal W^b(J)}
    \lesssim_b \|G[0]-D\|_{\mathcal H^b}
                     +\|\mathfrak f\|_{L^1_J H^{b-1}} . \tag{2}
$$
At $b=1/2$ one may add on the left
$$
 \sup_{K\subset J}\left(h^{-1/20}\|G-F\|_{L^{20/3}_K L^5_x}
             +h^{-3/56}\|G-F\|_{L^8_K L^{14/3}_x}\right),
 \qquad h=|K|>0 ,
$$
using closed intervals. The norm in (2) is D19a §2
restricted to $J$ as detailed below. In particular if
$\mathfrak f=0$ and $G[0]=D$, then $G$ equals $F$.
Here the small bound is required on all of $J$.
Weak continuity at the top order alone would not give
the first-contact argument of D20c §4.

## 2. Traces and the sign of the source

Put $M=\mathcal M(q)$. By D20a §3 this belongs to
$L^\infty_J H^{4/3}$. In distributions,
$$
 \partial_t M=(\partial_i\mathcal J^i(q)-\mathfrak f,
                    \partial_1 q_{\rm t},\partial_2 q_{\rm t})
              \in L^1_J H^{b-1}.
$$
Subtract its time primitive as in D20a. This gives an
absolutely continuous representative into $H^{b-1}$
on the closed segment. It takes values in the same
closed $H^{4/3}$ ball at every time. Indeed approach
any time from the full measure set and extract a weak
limit at order $4/3$. The lower trace identifies that
limit. This also proves weak continuity at the top order
by uniqueness of every subsequential weak limit.
Interpolation gives strong continuity into $H^r$ for
$r<4/3$.

In particular take $r=7/6$. Apply the inverse in D20a §2
to this representative. It has small range in $L^\infty_x$
and the composition gives $q\in C_J H^{7/6}$, equal to
the original slope almost everywhere. The preceding weak
limit argument and interpolation apply to $q$ too, giving
$\sup_J\|q\|_{H^{4/3}}\le E$. For $G$ itself use
$G_t=q_{\rm t}$ and the same argument starting with the
time primitive in $L^2$. This gives the claimed ordinary
traces, still satisfying $q_{\rm sp}=\partial_xG$.

The inverse is absolutely continuous along $M$ in
$H^{b-1}$ by the averaged derivative formula of D20a §3
and (4) there with $\delta=1/6$. Its difference quotient
converges at almost every time since the primitive is
differentiable there in $H^{b-1}$ and its multiplier
converges in $\mathcal B_{1/6}$. The same reasoning
applies to $\mathcal J(q)-\mathcal J(0)$.
Thus (5) of D20a has right
hand side $\mathfrak f$ in the first line. Solving gives
$$
 \partial_t(G[t])=V(q)+(0,r),\qquad
 r=(\varrho_q a_q^2 H_q^{00})^{-1}\mathfrak f,\qquad
 \|r\|_{L^1_J H^{b-1}}\lesssim_b \|\mathfrak f\|_{L^1_J H^{b-1}} .
 \tag{3}
$$
The multiplier in (3) is negative. The spatial rows
of the slope system are unchanged.

## 3. A uniform bound for all the steps

For $X_j=S_j G[\,\cdot\,]$ we have
$$
       X_j'=V(S_j q)+(0,R_j+S_j r)
$$
almost everywhere. For fixed $j$ this is an absolutely
continuous path into each integer trace space. Indeed
project (3) before separating the two terms. The defect
$R_j$ is the expression in D20b (1) at the given time.

On a partition from $0$ to $T$ use the states
$A_l,B_l$ of D20c §3. Then
$$
\begin{aligned}
 \sum_l\|B_l-A_l\|_{\mathcal H^b}
 &\le \|R_j+S_jr\|_{L^1_J H^{b-1}}
          + C_b|T|\big(\omega(\delta)+E\delta^\alpha\big),\\
 \omega(\delta)&=\sup_{t,s\in J,\ |t-s|\le\delta}
                            \|q(s)-q(t)\|_{H^b},\\
 \alpha&=\min(1,4/3-b),
\end{aligned} \tag{4}
$$
where $\delta$ is the mesh. To check this, on each
step integrate as in D20c §2. The change of $S_jq$
in $H^b$ is at most $C_S\omega(\delta)$. The smooth
restart changes in that space by at most $C_b E\delta^\alpha$
by the $H^{1/3}$ derivative bound and interpolation with
$H^{4/3}$. Use D20a (7) on their difference, which is
zero at the start. Integrating and summing proves (4).
By §2, $\omega(\delta)\to0$.

This argument bounds the sum of the errors made at
the ends of the steps. For use below the error within
a single step has the same bound with $|T|$ replaced
by $\delta$ and the source integral restricted to the
step. Its maximum tends to zero for fixed $j$ by
absolute continuity of the integral. Both claims hold
also for negative $T$.

## 4. Transporting a whole time trace

For an ordinary pair $Y=(Y_0,Y_1)$ let $q[Y]=(Y_1,\partial_xY_0)$
in this section. Define $\mathcal N_b(Y)$ as the spatial
$\ell^2$ norm of
$$
                  Z_{k,b}(Y_0)+Z_{k,b-1}(q[Y]),
$$
where, with $M_k$ from D19a §2,
$$
 Z_{k,a}(z)=\mu_k^a\sup_J\|P_k z\|_2
    +\mu_k^{a-5/6}\sup_{K\subset J}
                M_k(|K|)^{-1}\|P_k z\|_{L^4_KL^\infty_x}.
$$
For $Y=G[\,\cdot\,]$ this is $\|G\|_{\mathcal W^b(J)}$.
For piecewise paths always use the specified second
entry. We never take a time derivative of an indicator.

Given the partition $\pi$, let $Y^\pi(t)$ be the smooth
restart $\Phi_{t-t_l}(X_j(t_l))$ from the last node
reached on the oriented segment to $t$. Use $X_j(t_l)$
at a node itself, including the final node. Smooth
uniqueness on overlaps gives the telescoping identity
$$
\begin{aligned}
 Y^\pi(t)-\Phi_t(X_j(0))
  =\sum_{l:\ t_{l+1}\in[0,t]_{\rm seg}}
     \big(&\Phi_{t-t_{l+1}}(B_l)\\
          &-\Phi_{t-t_{l+1}}(A_l)\big).
\end{aligned} \tag{5}
$$
For each $l$ the difference is used only on
$[t_{l+1},T]_{\rm seg}$, and is zero elsewhere. Its
$\mathcal N_b$ norm is at most $C_b\|B_l-A_l\|_{\mathcal H^b}$
by D19f (2) for the two smooth solutions. The thresholds
of D20c are chosen to allow this use of D19. Indeed
each observation interval meets the support in a
subinterval, and $M_k(h)$ is increasing in $h$.
Intersections of zero length contribute only to the
trace. Translation of the starting time preserves
the norms. At $b=1/2$ the two additional height norms
have the same restriction property by D18a (1).

Take the triangle inequality in (5) and apply (4).
This uses a single stability constant for the whole
partition. In particular it preserves the interval
supremum inside the square sum.

## 5. Both limits and the uniqueness class

First fix $j$. By the last bound of §3, $Y^\pi$ tends
uniformly in $\mathcal H^b$ to $X_j$ as the mesh tends
to zero. At each fixed spatial output the corresponding
norms in §4 converge, by Bernstein and
$h^{1/4}/M_k(h)\le1$. Fatou in $k$ now gives
$$
 \mathcal N_b\big(X_j-\Phi_{\cdot}(S_j G[0])\big)
      \lesssim_b \|R_j\|_{L^1_J H^{b-1}}
                              +\|S_jr\|_{L^1_J H^{b-1}} .
 \tag{6}
$$
For the extra mixed norms at half order, uniform trace
convergence implies $L^2$ convergence of heights on
$J\times\mathbb R^2$. Take a subsequence converging
almost everywhere. Fatou in space, then in time, works
on every $K$ with the same null set. Take the supremum
in $K$ last. This proves the same estimate there.

Now let $j\to\infty$. D20b (3) gives
$\|R_j\|_{L^1_J H^{b-1}}\lesssim_b
 |T|(|p|+E)E^2 2^{-(5/3-b)j}$. The projected source
converges in $L^1_J H^{b-1}$ by strong spatial convergence
and domination. The initial trace belongs to the D19
domain by §2 and the small bound in (1). Thus the smooth
solutions in (6) converge by D19d to the solution from
$G[0]$. Moreover $X_j\to G[\,\cdot\,]$ uniformly in
$\mathcal H^b$ by the bounded top norm. Apply the same
fixed output and Fatou arguments. Finally compare the
solution from $G[0]$ with $F$ by D19f (1)–(2). This and
(3) prove (2).

For zero residual and matching initial data the initially
weak top traces therefore coincide with the continuous
top traces of $F$. This variant assumes a small essential
supremum for the slope. The main uniqueness statement
D20a uses only initial smallness because the competitor
there has continuous top traces. The comparison in (2)
is against an exact unforced solution. It does not assert
well-posedness of a forced equation.
