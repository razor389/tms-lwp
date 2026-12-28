# L56 · Extension and comparison on shrinking physical balls

27 December 2026 · Independent derivation for [L56](L56.md)

**Result.** The three extension estimates on the card hold simultaneously.
One can approximate the extension by compatible smooth traces agreeing
through a slightly larger ball. The comparison constant in (E9) below
is independent of the higher norms and of the smoothing index.
The application to the rough paths at the end is conditional on
uniformly small local representatives after rescaling.

## Inputs

Only the indicated parts of the 27 December 2026 frozen article and
elementary estimates enter the proof. Digests are raw SHA256 prefixes.

| Input | Locator | SHA256 |
|---|---|---|
| [Theorem](../review/2026-12-27-publication-14-final/sections/theorem.tex) | §1, lines 10–37, graph, scaling and spatial blocks | 7BA10FD03844 |
| [Geometry](../review/2026-12-27-publication-14-final/sections/geometry.tex) | §2, physical geometry, connection and solved equations, lines 19–51 and 90–128 | 13622645D624 |
| [Traces](../review/2026-12-27-publication-14-final/sections/traces.tex) | §2, Lemma 3, lines 7–19 | 651A0D6CA847 |
| [Physical cones](../review/2026-12-27-publication-14-final/sections/completion.tex) | §15, lines 42–93, zero slope difference only, and lines 103–108, ball Poincaré estimate | 61C5D5860187 |
| [Short evolutions](../review/2026-12-27-publication-14-final/sections/short.tex) | §16, lines 15–45, 114–187, 205–211 and 327–343, physical smoothing, weights, short flow and restart | E49073CD95F2 |

Use translated, equally rescaled physical variables $(\sigma,y)$,
height divided by the spatial scale, and $P=d_{\sigma,y}\phi$. Thus
the equation stays $\partial_\alpha(Q(P)^{-1/2}m^{\alpha\beta}P_\beta)=0$.
At elapsed time $a$ the physical time is $\sigma_*+\epsilon a$,
$\epsilon=\pm1$. The velocity row is always $\partial_\sigma\phi$.
Spatial norms use positive component lengths and $dy$. Write $B_b$
for concentric balls, translated to center zero. Here $b$ denotes
a radius, with $1/2\le b\le1$ for extension.

## The local norm

For smooth compatible $V=(f,\partial_y h)$ on a neighborhood of
$\overline B_b$ put
$$
 \nu_b(f)=\sup_{\psi\in C_c^\infty(B_b),\ \|\partial_y\psi\|_2\le1}
          \left|\int_{B_b} f\psi\,dy\right|,\qquad
 N_b(V)=\|h-h_{B_b}\|_{L^2(B_b)}+\nu_b(f),
 \qquad h_{B_b}=|B_b|^{-1}\int_{B_b}h\,dy .
$$
This is a norm on compatible slopes. For any $0<b\le1$,
$$
 \begin{aligned}
 N_b(V)&\le C b\|V\|_{L^2(B_b)},\\
 N_b(W|_{B_b})&\le C_{\rm res}\|W\|_{\dot H^{-1}(\mathbb R^3)},
                      \qquad C_{\rm res}=\sqrt 2
 \end{aligned} \tag{E1}
$$
for global compatible $W$ of finite homogeneous norm in the second line,
with distributional pairing for a rough velocity.
The first uses ball Poincaré and the zero trace inequality for $\psi$,
the latter also following by integration on lines parallel to one axis.
For the second, extend the test by zero. The spatial rows $G$ of $W$
have an $L^2$ primitive with transform
$-{\rm i}\xi\cdot\widehat G(\xi)/|\xi|^2$ off zero and norm
$\|G\|_{\dot H^{-1}}$ by the curl identity. This gives the primitive
distributionally since $\widehat G/|\xi|\in L^2$, so no component
supported at zero occurs. The primitive differs from the local height
by a constant. Subtraction of the local mean minimizes the distance
to constants.

For $b'\le b$, $N_{b'}\le N_b$ on restrictions by this minimization
and inclusion of the test classes. For varying $b$ the two terms are
$$
 b^{3/2}\|h(b\,\cdot)-(h(b\,\cdot))_{B_1}\|_{L^2(B_1)},
 \qquad b^{5/2}\nu_1(f(b\,\cdot)).
$$
Indeed $\psi(y)=b^{-1/2}\psi_1(y/b)$ preserves the test constraint.
Dilation is continuous on $L^2$ for positive radii by smooth approximation.
These formulas give joint continuity in the radius and in $L^2$ paths
of heights and velocities on a common ball. Also (E1) controls changes
of slopes in local $L^2$ uniformly in the radius. Lemma 3 supplies the
representatives for these statements, including one-sided faces.

## Reflection and its adjoint

Choose a fixed smooth cutoff $\zeta$ on the half-line equal to one
near zero and zero for arguments at least $1/8$. For a scalar $v$
on $B_b$ let $J_bv=v$ inside and put
$$
 (J_bv)((b+t)\omega)=\zeta(t/b)\sum_{k=1}^4 c_k v((b-kt)\omega),
 \qquad 0<t<b/8,\qquad
 (c_1,c_2,c_3,c_4)=(-10,40,-45,16)
$$
outside, with zero continuation. The four moments are
$$
 \sum_{k=1}^4 c_k(-k)^m=1\qquad(m=-1,0,1,2). \tag{E2}
$$
Indeed $\sum c_k/k=-1$, $\sum c_k=1$, $\sum k c_k=-1$
and $\sum k^2 c_k=1$. Use
$$
 \mathsf E_b V=\big(J_b f,\ \partial_y J_b(h-h_{B_b})\big). \tag{E3}
$$
It is linear in the slope and independent of the additive height constant.
The radial derivatives of orders zero through two match at $b$,
as do their tangential derivatives. Hence the weak derivatives through
order three of the extended height are the piecewise ordinary ones.
The radial maps have stretch $k$ in absolute value and angular
stretches $(b-kt)/(b+t)\ge4/9$. Their derivatives through order three
and those of the cutoff are uniformly bounded on the collar.
Change of variables and the chain rule give
$\|J_bv\|_{H^m}\le C\|v\|_{H^m(B_b)}$ for integers $0\le m\le3$,
using derivative norms on the ball. For the height use also
$\|J_b(h-h_{B_b})\|_2\le C\|h-h_{B_b}\|_{L^2(B_b)}$.
Thus by ball Poincaré
$$
 \|\mathsf E_b V\|_{H^i}\le C\|V\|_{H^i(B_b)}\quad(i=0,2),
 \qquad
 \|\partial_yJ_b(h-h_{B_b})\|_{\dot H^{-1}}
      =\|J_b(h-h_{B_b})\|_2 . \tag{E4}
$$

For $\Psi\in C_c^\infty(\mathbb R^3)$, the pairing of $J_bf$
with $\Psi$ is the pairing of $f$ on $B_b$ with
$$
 \mathsf T_b\Psi(r\omega)
 =\Psi(r\omega)+
 \sum_{k=1}^4\frac{c_k}{k}
   \left(\frac{\rho_k}{r}\right)^2
   \zeta\left(\frac{b-r}{kb}\right)\Psi(\rho_k\omega),
 \qquad \rho_k=b+\frac{b-r}{k}. \tag{E5}
$$
The added terms vanish for $r\le b/2$. The factor $1/k$ is the
absolute radial Jacobian. The boundary value is zero by
$1+\sum c_k/k=0$. The test is smooth up to the boundary and is
admissible by approximation. Cutting it off on a layer of width
$\delta$ inside the boundary costs $O_\Psi(\sqrt\delta)$ in
$H^1$ since it vanishes to first order there.
Bound the coefficients in (E5) and their first derivatives by
$C$ and $C/b$, respectively. The changes of radius have bounded
Jacobian and inverse Jacobian on their supports. Consequently
$$
 \|\partial_y\mathsf T_b\Psi\|_{L^2(B_b)}
 \le C\big(\|\partial_y\Psi\|_2+b^{-1}\|\Psi\|_{L^2(B_{9b/8})}\big)
 \le C'\|\partial_y\Psi\|_2 .
$$
The last step uses $\dot H^1\subset L^6$ in dimension three.
Duality for the unitary Fourier norm, together with (E4), yields
$$
 \|\mathsf E_b V\|_{\dot H^{-1}}\le C_- N_b(V). \tag{E6}
$$
Here $C_-\ge1$ is absolute once $\zeta$ is fixed. In particular
the homogeneous norm is controlled all the way to zero frequency.

## Weighted estimates and exact smooth agreement

Put $\mathsf U_b V=\mathsf E_b(V|_{B_b})$ on global compatible
traces. Use the spatial Fourier blocks $P_l$ of §1 in $y$, with
$\mu_l=2^l$, $l\ge0$, retaining the ball. Every input $P_lV$ is
compatible by the curl identity. The worst return after localization
is from low input to high output. By the two bounds in (E4),
$$
 \|P_k\mathsf U_b P_l V\|_2
 \le C\min(1,2^{-2(k-l)})\|P_lV\|_2 .
$$
For $k>l$ use annular inversion on the output and the global $H^2$
bound on $P_lV$. For $k\le l$ use the $L^2$ bound. This also controls
$[P_k,\mathsf U_b]P_lV$ since the subtracted term
$\mathsf U_b P_kP_lV$ vanishes outside bounded overlap.
Recombine inputs in $L^2$ by (E4). With $d_k^*(V)=2^{5k/3}\|P_kV\|_2$,
$$
 d_k^*(\mathsf U_b V)
 \le C\left(\sum_{l<k}2^{-(k-l)/3}d_l^*(V)
           +\sum_{l\ge k}2^{-5(l-k)/3}d_l^*(V)\right). \tag{E7}
$$
The kernel is summable for the unweighted $\ell^2$ norm, equivalent
to $H^{5/3}$ by finite overlap and the partition of unity.
The same proof gives uniform $H^\alpha$ bounds for
$5/3\le\alpha\le7/4$, with exponents $2-\alpha$ and $\alpha$.

For $j\ge2$ use §16's fixed gaps and weights
$$
 \omega_{jk}=\max\big(1,\sqrt{1+k}\,2^{-(k-\sigma_0 j)_+/32},
                                  2^{(k-j)_+/32}\big),\qquad
 R_j(V)=\|V\|_{H^{5/3}}+\sup_{k\ge0}\omega_{jk} d_k^*(V).
$$
The ratio $\omega_{jk}/\omega_{jl}$ is at most
$\sqrt{1+|k-l|}\,2^{|k-l|/32}$ by comparing each term separately.
For the weighted supremum the exponents left in (E7) are
$29/96$ and $157/96$. Thus summing with the square root factor gives
$$
 R_j(\mathsf U_b V)\le C_E R_j(V),\qquad C_E\ge1 . \tag{E8}
$$
All estimates here are for a single trace. No time supremum has
been interchanged with a frequency sum.

Suppose now the data are smooth on a neighborhood of $\overline B_b$.
For $v=f$ and $v=h-h_{B_b}$ replace $J_bv$ outside by
$$
 J_bv+\zeta_1(t/\delta)(v-J_bv),\qquad t=|y|-b ,
$$
where $\zeta_1$ is smooth, one on $[0,1/2]$ and zero on $[1,\infty)$,
and $\delta<b/8$ lies in the available collar. Take the gradient
after this operation on the height. The result $\mathsf E_{b,\delta}V$
is smooth compactly supported and agrees with $V$ through
$B_{b+\delta/2}$. By jet matching,
$|\partial_y^m(v-J_bv)|\le C_{v,b} t^{3-m}$ for $0\le m\le3$.
A cutoff derivative of order $i$ costs $O(\delta^{-i})$.
For $m\le3$ the added derivative of order $m$ thus costs
$O_{v,b}(\delta^{3-m+1/2})$ in $L^2$. This proves convergence to
(E3) in $H^2$ of slopes, hence in $R_j$ uniformly in $j$ since
$\sup_{j,k}\omega_{jk}2^{-k/3}<\infty$. There is convergence in
$\dot H^{-1}$ by common bounded support and $L^{6/5}\subset\dot H^{-1}$.
The width may depend on the fixed smooth data and tolerance. The
constants in (E4), (E6), (E8) survive approximation up to arbitrarily
small additive errors.

## A single smooth comparison and its restart

Fix one physical plane $|p|\le A_1$, $Q_p\ge q_1>0$. With §16's
$c_{\rm ph}>0$ and $C_{\rm ph}\ge1$, set
$$
 h_j=(1+j)^{-1},\qquad
 c_{\rm loc}=\frac{c_{\rm ph}}{2(1+2C_E)},\qquad
 c_{\rm launch}=\frac{c_{\rm loc}}{2C_{\rm ph}},\qquad
 C_{\rm loc}=C_{\rm res} C_{\rm ph} C_- .
$$
Let $V^i$ be smooth compatible global perturbation traces in $H^\infty$
with $R_j(V^i)\le c_{\rm loc}$ for $i=0,1$. Write $P^i$ for the full
smooth slopes from $p+V^i$ at $\sigma_*$. For either sign,
$0\le d\le h_j$, $1/2\le b\le1$,
$$
 N_{b-d}\big((P^1-P^0)(\sigma_*+\epsilon d)\big)
 \le C_{\rm loc} N_b(V^1-V^0). \tag{E9}
$$
The output radius is positive and may fall below $1/2$.

Indeed, replace $V^1$ by
$V^0+\mathsf E_{b,\delta}(V^1-V^0)$. The limiting $R_j$ norm
is at most $(1+2C_E)c_{\rm loc}=c_{\rm ph}/2$, so use $\delta$
small enough for the norm to be at most $3c_{\rm ph}/4$.
Both the original and modified smooth solutions have
$Q\ge3Q_p/4$. Their slopes agree on $B_b$ at the initial face.
The zero-difference argument of §15 identifies them on the
shrinking cone. To see the role of smoothness, in physical coordinates
$H=(m+P\otimes P)^{-1}$,
$\mathbf\Gamma^\alpha_{\beta\gamma}=H^{\alpha\nu}P_\nu\partial_\beta P_\gamma$.
For $T=-nH\,d\sigma$, the full derivative obeys
$|\mathbf D T|\lesssim|\partial_{\sigma,y}P|$ from this formula and
$n^2=Q/(1+|P'|^2)$. The stress contraction sees only its symmetric
part. In the current with density $\sqrt Q$ the side flux has the
favorable sign for either $\epsilon$ by §15. Its Gronwall coefficient
involves both smooth Hessians and need not be uniform.
This use of the cone argument has zero initial energy.

Now compare the modified solution with the zeroth at the same plane
by §16 in global $\dot H^{-1}$. The initial difference is compactly
supported. Restrict the output by (E1) and let $\delta\downarrow0$
using (E6). The left hand side is independent of $\delta$. This proves
(E9) without a negative norm hypothesis on the original global difference.
For either original launch of size at most $c_{\rm launch}$ the
propagated $R_j$ norm is at most $c_{\rm loc}/2$ over the whole short
interval, leaving room for (E9) from any face for a further duration
at most $h_j$. All constants in (E9) depend only on the plane bounds,
fixed profiles and §16 gaps.

## Use with the smoothed traces

Suppose the two graphs of the card are defined near the closed
rescaled cylinder $0\le a\le1/4$, $|y|\le1$, allowing one-sided
time faces. Suppose their slopes on $B_1$ admit representatives
$p+V^i(a)$ with compatible traces and
global perturbation norms $\|V^0(a)\|_{H^r}+\|V^1(a)\|_{H^{5/3}}\le e$,
$5/3<r\le7/4$, and $p$ fixed as above. Let $S$ be the §16 physical
convolution of radius $\eta=2^{-j}$, $b(a)=1-\eta-a$, and set
$W=S(V^1-V^0)$ at a single face. On $B_{1-\eta}$ this is the
actual smoothed difference. Assume $D(a)=N_{b(a)}(W)\le2^{-\theta j}$.
Choose the reference perturbation $SV^0$ and initially take the
competitor perturbation $SV^0+\mathsf U_{b(a)}W$.
For the reference the middle weight costs
$C\sup_k\sqrt{1+k}\,2^{-(r-5/3)k}e\le C_r e$.
For the difference, (E6) and §16's block support give
$$
 \sup_{k\le\sigma_1j}\sqrt{1+k}\,d_k^*(\mathsf U_{b(a)}W)
 \le C\sqrt{1+j}\,2^{-(\theta-8\sigma_1/3)j}.
$$
Above this range the middle weight is bounded since
$\sigma_1>\sigma_0$. Both the $H^{5/3}$ and
$2^{-j/32}H^{5/3+1/32}$ norms are bounded by $Ce$ on the reference
and extended difference by smoothing and (E7) at the two orders.
These control the first and last weights. In particular the larger
of the two launch norms is bounded by
$$
 C_r e+C\sqrt{1+j}\,2^{-(\theta-8\sigma_1/3)j}.
$$
Take $e$ small enough for §16 and $C_r e\le c_{\rm launch}/4$,
then $j$ large enough for the second term to be at most
$c_{\rm launch}/4$. Use the smooth collar approximation with error
at most $c_{\rm launch}/2$ in $R_j$. At each fixed $a$ the resulting
global traces agree with the prescribed smoothed ones through
$B_{\min(1-\eta,b(a)+\delta(a)/2)}$. No continuity of these choices
is necessary.

Here is a check on the spatial radius for a restart toward a fixed
target $t$, with $s\le a\le t$, $t-s\le h_j$. Suppose the launch
bounds hold throughout $[s,t]$. For each graph write $Z(a;t)$ for
the exact smooth slope at $t$ from the launch at $a$. Advance this
solution to $a+h\in[s,t]$ and compare there with the new launch.
The required base radius is exactly
$$
 b(t)+t-a-h=b(a+h)=b(a)-h .
$$
For $h<0$ it is larger than $b(a)$ and is covered at fixed $a$
for $|h|<\delta(a)/2$. The original restart has $R_j\le c_{\rm loc}/2$,
and smooth uniqueness identifies its evolution to $t$.
On that base the new launch minus the advanced old solution equals
$$
 \epsilon h\big[S\mathcal F(p+V^i(a))
              -\mathcal F(p+SV^i(a))\big]+o_{L^2}(|h|).
$$
Indeed the derivative of the actual local smoothed trace is
$\epsilon S\mathcal F(P^i)$ by Lemma 3 on the fixed interior ball
$B_{1-\eta}$, and the exact solution has derivative
$\epsilon\mathcal F$ of its launch there wherever they initially
agree. Taylor remainders can be restricted from the two fixed domains
at this $a,j$. No time derivative of the extension occurs.
Only the velocity row of the bracket survives by the mixed curls.
By §16 its global $\dot H^{-1}$ norm is at most
$C_f\eta^{11/6}$, $C_f=C(A_1,q_1,\kappa)(|p|+e)e^2$.
Apply (E1) to this bracket and the $L^2$ remainder separately.
Then (E9) gives
$$
 \limsup_{\substack{h\to0\\ a+h\in[s,t]}}
 \frac{N_{b(t)}(Z(a+h;t)-Z(a;t))}{|h|}
 \le C_{\rm loc} C_{\rm res} C_f\eta^{11/6}.
$$
This implies the same Lipschitz bound on the interval. Indeed the
distance from the initial value is continuous and has upper right
derivative at most the displayed constant. Subtract a slightly larger
linear function and minimize on any initial segment. A minimum before
the right endpoint would contradict the strictly negative upper right
derivative. Let the excess tend to zero. Applying this to both graphs
and comparing their launches from $s$ once gives
$$
 D(t)\le C_{\rm loc}D(s)
       +2C_{\rm loc} C_{\rm res} C_f(t-s)\eta^{11/6}.
$$

## Tests and scope

* Omitting the height mean sends a nonzero constant height of zero
  slope to a cutoff with nonzero gradient.
* Three coefficients $(6,-8,3)$ at $k=1,2,3$ match orders zero
  through two but give $1+\sum c_k/k=4$. For
  $f_\delta(r)=\delta^{-1}\varphi((b-r)/\delta)$,
  $\varphi\in C_c^\infty(0,1)$ of integral one, radial integration
  from the boundary gives $\nu_b(f_\delta)\lesssim_b\sqrt\delta$.
  In fact the angular $L^2$ norm of a unit test at $r$ in this layer
  is $O_b(\sqrt\delta)$ by Cauchy–Schwarz. A fixed global test equal
  to one near the sphere pairs with the three-term extension in the
  limit to give $4\cdot4\pi b^2$ by (E5). This defeats (E6).
* If the second moment fails while orders zero and one match, a
  height equal to $(r-b)^2$ near the boundary produces a jump of
  second radial derivatives. Its gradient fails the $H^2$ test.
* An advance to an earlier base using only $B_{b(a)}$ misses a layer
  of width $|h|$. Agreement on the outer collar addresses that loss.

The first input still to justify for the application is the uniform
choice on compact subcylinders of a common initial plane and global
compatible $V^i(a)$ with
$\sup_a(\|V^0(a)\|_{H^r}+\|V^1(a)\|_{H^{5/3}})\le e$
after rescaling. The short estimate above assumes the exit bound
on its interval. Its iteration, removal of the smoothing and coverage
of the full physical cone are separate steps. No independent referee
verdict on this derivation is assumed.
