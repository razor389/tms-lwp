# D21f · Loss of the timelike margin at bounded Sobolev norm

23 December 2026 · [Traces](D21-traces.md) · [Comparison](D21-domain.md)

## 1. A local graph with an isolated time of contact

For each $7/3\le s<5/2$ there are local solutions of
D21a (1) with continuous $\mathcal H^s_{\rm loc}$ traces,
smooth and strictly timelike for $t\ne0$, for which
$Q=0$ along $t=x^1=0$. Here is a direct calculation.
The construction uses an auxiliary parameter $\sigma$
to specify a single valued graph in physical coordinates.
The second spatial variable is passive.

Choose an even integer $m_0\ge6$ so large that
$$
       \alpha=m_0-(m_0+1)(s-3/2)>0 . \tag{1}
$$
In particular $m_0=8$ works at $s=19/8$. Take primitives
$F(0)=G(0)=0$ of $\sin(r^{m_0})$ and $\cos(r^{m_0})$,
respectively. For small $|t|,|\sigma|$ put
$$
\begin{aligned}
 X&=\tfrac12(F(\sigma+t)+F(\sigma-t)),\\
 Z&=\tfrac12(G(\sigma+t)-G(\sigma-t)),\\
 a&=\tfrac12((\sigma+t)^{m_0}+(\sigma-t)^{m_0}),\\
 d&=\tfrac12((\sigma+t)^{m_0}-(\sigma-t)^{m_0}).
\end{aligned}
$$
Then
$$
\begin{aligned}
 X_\sigma&=\sin a\cos d,& X_t&=\cos a\sin d,\\
 Z_\sigma&=-\sin a\sin d,& Z_t&=\cos a\cos d .
\end{aligned} \tag{2}
$$
Since $X_\sigma\simeq(|\sigma|+|t|)^{m_0}$, $X$ is strictly
increasing in $\sigma$, with $X(t,0)=0$. Its inverse is
continuous on a fixed smaller physical rectangle about
zero by monotonicity and compactness. Define
$\phi(t,X(t,\sigma),x^2)=Z(t,\sigma)$. Away from the
exceptional line this graph is smooth with
$$
 v=\frac{\cos a}{\cos d},\qquad z=(-\tan d,0),\qquad
                  Q=\frac{\sin^2 a}{\cos^2 d}. \tag{3}
$$
The slopes extend continuously to $(1,0,0)$ there.
They are the distributional derivatives since the height
is continuous and the boundary term on a deleted tube
of radius $\epsilon$ tends to zero with its area on compacts.

## 2. The current through the degenerate set

For the almost everywhere defined momentum and first
spatial current, (3) gives
$$
 M=\frac v{\sqrt Q}=\cot a,\qquad
 j_1=\frac{z_1}{\sqrt Q}=-\frac{\sin d}{\sin a}.
$$
Both are locally integrable. Indeed $dx^1=X_\sigma d\sigma$
cancels the denominator, even on the exceptional time
slice. At $t=0$, $X(0,\sigma)\simeq \sigma^{m_0+1}$
in absolute size, and $M$ has size
$|x^1|^{-m_0/(m_0+1)}$.

For any smooth compactly supported physical test $\psi$
in the rectangle times a transverse interval, put
$\Psi(t,\sigma,x^2)=\psi(t,X(t,\sigma),x^2)$. The two
coefficients after changing variables are exactly
$$
       -M X_\sigma=-Z_t,\qquad M X_t+j_1=Z_\sigma .
$$
The one-dimensional substitution is permitted for a
strictly increasing smooth map even where its derivative
vanishes at one point. Thus
$$
\begin{aligned}
 \int(-M\psi_t+j_1\partial_1\psi)\,dt\,dx
   &=\int(-Z_t\Psi_t+Z_\sigma\Psi_\sigma)\,dt\,d\sigma\,dx^2\\
   &=0 .
\end{aligned} \tag{4}
$$
The last equality uses $Z_{tt}=Z_{\sigma\sigma}$ and
compact support. In particular there is no distributional
source at contact. On the smooth region (4) is equivalent
to minimality of the timelike graph.

The speed of approach is visible at $x^1=0$, where
$Q=\sin^2(t^{m_0})$. On each smaller physical cylinder
about the line the minimum on nearby slices is comparable
to $|t|^{2m_0}$, since $a\simeq(|\sigma|+|t|)^{m_0}$.
The strict margin vanishes even though the first
derivatives have a common limit there.

## 3. Continuity in the ordinary trace norm

Localize $(v-1,z_1)$ by a smooth partition away from the
origin in $(t,\sigma)$ into dyadic regions
$|(t,\sigma)|\simeq\rho$, with $\rho\downarrow0$,
and a regular exterior part. On each piece
$X_\sigma\simeq\rho^{m_0}$. The two slope components
have sizes at most $C\rho^{2m_0}$ and $C\rho^{m_0}$
by (3). Each $\sigma$ derivative costs at most
$C\rho^{-1}$ in these bounds, including derivatives
of the cutoff. In physical space each $\partial_1$
therefore costs $C\rho^{-m_0-1}$ by
$\partial_1=X_\sigma^{-1}\partial_\sigma$, also when
differentiating $X_\sigma^{-1}$. At fixed $t$ the
support length in $x^1$ is at most $C\rho^{m_0+1}$.

For either localized component $f_\rho$ this gives
$$
 \|\partial_1^k f_\rho(t)\|_{L^2(\mathbb R)}
   \lesssim \rho^{m_0+(m_0+1)(1/2-k)},\qquad 0\le k\le2 .
$$
Use smooth cutoffs inside the coordinate neighborhood.
Interpolation between zero and two derivatives gives
$$
        \sup_t\|f_\rho(t)\|_{H^{s-1}(\mathbb R)}
                    \lesssim \rho^\alpha . \tag{5}
$$
A fixed transverse cutoff preserves this bound in two
dimensions by the product Fourier formula. Each piece
is continuous into the indicated space, since its support
avoids the singular parameter point. The series is
uniformly summable by (1). Thus $P\in C_t H^{s-1}_{\rm loc}$.
Integrating the velocity from $\phi(0)=0$ first gives
the same assertion for the height. Localizing its spatial
gradient then gives $\phi\in C_t H^s_{\rm loc}$. This
proves the asserted boundedness and continuity across
contact. The exact threshold is computed in §§5–6.

## 4. What this implies for smooth Cauchy data

Take a closed physical cone in the rectangle starting
at $t=-\tau$ on $B(0,r)$ and ending at $t=0$, with
$0<\tau<r$. The initial data on the slightly larger
ball are smooth and strictly timelike. They can be
extended smoothly with compact support and positive
margin to the whole plane. First multiply the velocity
by a cutoff in $[0,1]$ equal to one on the ball. Keep
the height unchanged on the support of this cutoff and
cut the height off farther out, still in the available
neighborhood. The first operation only increases $Q$.
Where the height changes the velocity is zero and
$Q\ge1$.

No solution from those data in the class of D21a can
remain everywhere strictly timelike on that entire cone
through time zero. Indeed use it as the first graph
in D21a (2) and the explicit local solution as the
second. They agree on the interior up to contact, so
their continuous slopes coincide at the origin, where
$Q=0$. For a smooth candidate, smooth
comparison just through times $t<0$ and continuity
already give the contradiction.

For clarity these compact data have a smooth strict
solution for a short time under the same smooth inputs
as D21b. At each point apply the affine subtraction and
scaling of D21e §1 on the initial slice. Smooth data
make the scaled perturbation arbitrarily small at small
radius. The D21b solutions are smooth for these data.
Use a finite cover of the support and its neighborhood
and the zero solution outside. The balls of agreement
shrunken at speed one still cover the plane for a
sufficiently short interval. At a point of overlap
the closed backward ball lies inside both initial balls,
so D21a §§3–4 give agreement on a neighborhood. This
constructs a smooth germ by gluing.

The example proves a local loss of strict timelikeness
with bounded local Sobolev norms. It does not locate
the first breakdown anywhere else for the extended
data, establish nonuniqueness through contact or give
a lower regularity barrier for the strictly timelike
Cauchy problem.

## 5. The exact threshold for this family

There is a distinction between bounded and continuous
top traces even for unforced graphs at contact. In
§§1–3 allow the angle profile $\theta(r)=|r|^{m_0}$ for
any integer $m_0\ge5$. Use $\theta(\sigma\pm t)$ in
$a,d$ and $\sin\theta,\cos\theta$ in the two primitives.
At odd orders the profile is only $C^{m_0-1}$.
The identities through (4) and the first two derivative
estimates still hold. For fixed $m_0$ put
$$
 s_c=\frac52-\frac1{m_0+1}.
$$
For $7/3\le s\le5/2$, (1) has
$\alpha=(m_0+1)(s_c-s)$. The same summation as in §3
gives strong continuity for $s<s_c$.

At $s=s_c$ the estimate (5) for the velocity remainder
gains $\rho^{m_0}$ because $v-1$ vanishes to order
$2m_0$. For the spatial slope we gain $|t|/\rho$.
Indeed on the support of each piece, $|t|\lesssim\rho$
and
$$
 |\partial_\sigma^k d|\lesssim |t|\rho^{m_0-1-k},
                            \qquad k=0,1,2
$$
by the mean value formula on the angle profile. This
gain persists in $-\tan d$ and through the cutoff and
chain rules of §3. The sum of $|t|/\rho$ over the
dyadic $\rho\gtrsim |t|$ is uniformly bounded for $t\ne0$,
and $z=0$ at $t=0$. Thus the slopes are bounded at
order $s_c-1$. The height itself is locally bounded at
order $s_c$ by integrating the velocity from zero at
order $s_c-1$ and using the spatial gradient. The top
bound and continuity of the height and slopes on compact
sets identify every subsequential weak limit, also for
$m_0=5$. This gives weak continuity in the top spaces.

## 6. Concentration at the exceptional slice

Let $t>0$, put $\sigma=t y$ and write
$$
 a=t^{m_0}a_*(y),\qquad d=t^{m_0}d_*(y),\qquad
 X(t,t y)=t^{m_0+1}X_*(t,y).
$$
On fixed compact $y$ intervals, $(X_*)_y$ tends uniformly
to $a_*(y)>0$ by (2). Furthermore
$$
     t\,\partial_1 z_1(t,X(t,t y))
        =-\frac{t^{m_0}d_*'(y)}
                  {\sin(t^{m_0}a_*(y))\cos^3(t^{m_0}d_*(y))}
        \longrightarrow -\frac{d_*'(y)}{a_*(y)} . \tag{6}
$$
The limit has values $-m_0$ and $-m_0/2$ at $y=0$ and
$y=1$. Choose disjoint small intervals there.
Their $x^1$ images have lengths and separation comparable
to $L=t^{m_0+1}$. The derivative values on the two images
are separated by at least $c/t$ for small $t$.

Use the fractional difference integral at order
$\gamma=s-2$ on a fixed smaller ball about the origin.
Pair points in the two images with the first point's $x^2$
in a fixed interior interval and the two transverse
coordinates at distance at most $L$. This gives
$$
 [\partial_1 z_1(t)]_{\dot H^\gamma(B)}^2
       \gtrsim t^{-2} L^3 L^{-2-2\gamma}
       = t^{2\alpha} . \tag{7}
$$
Here the seminorm uses both points in $B$ as in D21e §1.
Thus at $s_c$ the spatial slope cannot converge strongly
to its value zero. Above $s_c$ the local norms are
unbounded. The same obstruction holds from negative
times by reflection.

In particular $m_0=5$ gives bounded weakly continuous
$\mathcal H^{7/3}_{\rm loc}$ pairs which fail strong
continuity at the null slice. At $m_0=7$ the corresponding
order is $19/8$. These odd orders illustrate trace
regularity only. The smooth-data examples of §4 use even
orders. The threshold here concerns this family and says
nothing about optimal regularity for timelike local
well-posedness.
