# D10c · Comparison at a trace and strict absorption

22 December 2026 · [Fixed profiles](D10-profiles.md) · [Signed traces](D05-trace.md) · [Current](D08-current.md)

## 1. Comparison with a flat convolution

Fix a long piece $J$ and either half $J'$ in D10b.
Thus $r=\lambda^{-1}\le c_*|J|$. Let $K_*=K_{I_3}$ be
the identity profile of D09a for this half. It acts in
$G_*$ on the projected chord with the actual variable
coframe. Introduce a separate flat convolution acting on
the coordinate entries of the input,
$$
 Z_*(t,x)=\int K_*(\sigma,z)
                         G(t+r\sigma,x+rz)\,d\sigma\,dz .
$$
For $t\in J'$ both kernels use only input times in $J$.
We claim
$$
 \sup_{J'}\|G_*-Z_*\|_2\le C\varepsilon E_* . \tag{1}
$$
Indeed in the graph kernel $r\theta=\widehat e^{-1}
(h+U_v\epsilon_F)$ at fixed displacement $h$, with
$\widehat e=e^{(j)}(P)$, $v=S_jq(P)$ as in D08b (7).
The union of both supports has $|h|\le C_0r$.
There $|\theta-h/r|\lesssim\varepsilon$ by D08a §5 and
D08b (5). The density $\varrho(P+h)$ differs from one by
$O(\varepsilon)$ and $e(P)^{-T} e(P+h)^T=I_3+O(\varepsilon)$.
The ratio of masses in the subtraction costs
$O(\varepsilon^2r^{2/3})$ by D08c (4) since $\int K_*=0$.
The kernel difference with respect to $dh$ is therefore
bounded by $C\varepsilon r^{-3}\mathbf1_{|h|\le C_0r}$.
Take the spatial norm at fixed $h$ and integrate to get (1).

Set $k_\sigma(\zeta)=\int e^{iz\cdot\zeta}K_*(\sigma,z)\,dz$.
For each $\sigma$ the profile is spatially even with zero
spatial integral. By Taylor expansion at zero and integration
by parts at infinity,
$$
 |k_\sigma(\zeta)|\le C_N\mathbf1_{\{1\le\iota\sigma\le2\}}
                    \min(|\zeta|^2,|\zeta|^{-N})
 \tag{2}
$$
for any fixed positive integer $N$. Fix $0<a_0<1<A_0<\infty$,
and let $\Pi$ be the sharp orthogonal spatial projection onto
$a_0\lambda\le|\xi|\le A_0\lambda$. By Plancherel on each
time translate, (1)–(2) imply
$$
 \sup_{J'}\|(1-\Pi)G_*\|_2
     \le C(\varepsilon+a_0^2+A_0^{-2})E_* . \tag{3}
$$
This is D01b (16). The low part includes the entire ball at
zero. We have taken $N=2$ so $C$ is fixed before the band.

## 2. Two bounds for the transverse part

Write $\mathsf P^\perp(\xi)=I_2-\xi\xi^T/|\xi|^2$ for
$\xi\ne0$, with any bounded value at zero. For a spatial
one-form $V\in L^2_x$ with curl in $L^2_x$,
$$
 |\mathsf P^\perp(\xi)\widehat V(\xi)|^2
   =\frac{|\widehat{(d_x V)_{12}}(\xi)|^2}{|\xi|^2}
 \quad\text{almost everywhere}. \tag{4}
$$
The identity uses spatial Fourier coordinates, the Euclidean
projection and exterior differentiation.

**The original selection.** By D10b (6) there exists
$s_1$ in the interior of $J'$ for which
$$
 \|d_xG_{*,{\rm sp}}(s_1)\|_2
          \le C(\eta_J+\mathcal I(J))E_*/|J'| .
$$
Indeed the spatial curl is a component of $dG_*$. Use at
most twice its average, choosing a good time also when the
integral vanishes. For $H=G_*(s_1)$, (4) gives
$$
 \|\Pi\mathsf P^\perp H_{\rm sp}\|_2
      \le C\frac{\eta_J+\mathcal I(J)}{a_0\lambda |J'|}E_*.
$$
When $\lambda|J|\ge 2/a_0$, the coefficient of $\eta_J$ is
independent of both band edges. The shorter pieces can be
estimated as in D10b §2.

**A bound at every trace.** One can remove even the condition
$a_0\lambda|J'|\ge1$. Use (4) on the original $G_{\rm sp}$
inside the flat convolution. By (2) the multiplier
$k_\sigma(r\xi)/|\xi|$ is bounded by $C r$. For every
$s_1\in J'$, including its faces, this gives
$$
\begin{aligned}
 \|\mathsf P^\perp Z_{*,{\rm sp}}(s_1)\|_2
  &\le Cr\int_{1\le\iota\sigma\le2}
                 \|(dG)_{12}(s_1+r\sigma)\|_2\,d\sigma\\
  &\le C\eta_J E_* .
\end{aligned} \tag{5}
$$
For fixed $s_1$ the affine time change pulls back the
exceptional set of input times to a null set. The convolution
itself is defined at every $s_1$ by continuity in $L^2$.
Together (1) and (5) bound the full spatial transverse part
of $G_*(s_1)$ by $C(\eta_J+\varepsilon)E_*$ before the band
projection. We use this version from here on.

## 3. The signed data

For any such $s_1$ set $H=G_*(s_1)$ and define band data
$$
 w_1=\Pi H_0,\qquad
 \widehat w_0(\xi)=-i\mathbf1_{\rm band}(\xi)
                         |\xi|^{-2}\xi^i\widehat H_i(\xi).
$$
Then $\partial_xw_0=\Pi(I_2-\mathsf P^\perp)H_{\rm sp}$,
$\|w_1\|_2+\lambda\|w_0\|_2\le C(1+a_0^{-1})E_*$, and
(3), (5) imply
$$
 \|H-(w_1,\partial_xw_0)\|_2
    \le C(\eta_J+a_0^2+A_0^{-2}+\varepsilon)E_* . \tag{6}
$$
The constant in (6) has no band dependence.

Fix a real smooth radial annular $\chi$ equal to one on the
rescaled band. Denote by $C_{\rm band}$ constants allowed
to depend on $a_0,A_0,\chi$ as well as the fixed choices in
D10b. Use D01a (1) on $I$ with the common phase anchor
$t_*$ of D06. The background cutoff for the phase is
$M=2^{\lfloor2j/3\rfloor}$, with angular scale
$\min(1,(\lambda|I|)^{-1/2})$ and transverse radius
$\max(r,\sqrt{r|I|})\lesssim M^{-1}$. The two signed phases
are $\Phi_\sigma=\sigma|\xi|\widetilde u(t,x,\sigma\xi/|\xi|)$.
For $\sigma=+1$ the flat phase is
$x\cdot\xi-(t-t_*)|\xi|$. The scalar operator and trace rows are
$$
\begin{aligned}
 \psi_f(t,x)&=\frac{1}{2\pi\lambda}\sum_{\sigma=\pm1}
       \int e^{i\Phi_\sigma(t,x,\xi)}\chi(\xi/\lambda)f_\sigma(\xi)\,d\xi,\\
 \mathcal A_t f&=(\lambda\psi_f,i\partial_t\psi_f)(t),\qquad
 \mathcal B_t f=(\mathcal A_t f,\partial_x\psi_f(t)).
\end{aligned}
$$
The sign in $i\partial_t$ makes the two flat velocity entries
$\sigma|\xi|/\lambda$. D05b (5) compares each equal-sign
pair before summing. The odd entries cancel. With
$\zeta=\xi/\lambda$ the comparison matrix is
$$
 \mathcal M(\zeta)=2\chi(\zeta)^2
        \begin{pmatrix}1&0\\0&|\zeta|^2\\i\zeta&0\end{pmatrix},
 \qquad
 \|\mathcal B_t\mathcal A_t^*-\mathcal M(D_x/\lambda)\|_{2\to2}
            \le C_{\rm band}(\varepsilon+\delta).
$$
Use $D_0=\operatorname{diag}(1,|D_x|/\lambda)$ on the band
and choose
$$
 f=\mathcal A_{s_1}^*(2D_0^2)^{-1}(\lambda w_0,iw_1).
$$
The band inverse followed by $\mathcal M(D_x/\lambda)$ gives
$(\lambda w_0,iw_1,\partial_xw_0)$ exactly. D05b §§3–5
and D06c therefore give
$$
\begin{aligned}
 \|f\|_2&\le C_{\rm band} E_*,\\
 \|d\psi_f(s_1)-(w_1,\partial_xw_0)\|_2
    +\|\square_{\mathbf g}\psi_f\|_{L^1_I L^2_x}
        &\le C_{\rm band}(\varepsilon+\delta)E_* .
\end{aligned} \tag{7}
$$
The sharp projection acts only on the prescribed trace data.
There is no projection of the error in (7). In particular
no inverse is asserted at frequencies approaching zero.
Both $f$ and $s_1$ may depend on $G$. The scalar bounds
were uniform in the trace time on the original slab.

## 4. Current on the residual

Let $R_*=G_*-d\psi_f$. The first term is locally $C^1$
through both time faces by the fixed-profile construction
of D08c. The second has the same regularity since the
annular input $\chi f_\sigma$ is integrable and, for this
smooth graph and fixed frequency, the differentiated integrand
through order two has locally bounded coefficients on the
compact frequency support, as in D05b §5. The uniform
$L^2$ bound on all gradient rows ensures finite slice energy.
By exterior exactness,
$$
 \mathcal L R_*=\mathcal L G_*-(\square_{\mathbf g}\psi_f,0).
$$
Use D08c (1) forward and backward from $s_1$. Its mass is
$\int S[R_*] (T,e_0)\,d\mu_g$ for a real residual, with
$T=n^{-1}(\partial_t-\beta^i\partial_i)$ and
$dV_{\mathbf g}=n\,dt\,d\mu_g$. Real and imaginary parts
can be estimated separately. The exponential is at most
$\exp(C\mathcal I(J'))$. By D10b (6), (6)–(7) above and
$\mathcal I(J')\le\mathcal I(I)\le\delta$, we have
$$
 \mathcal E_{J'}(R_*)\le
   \big(C(\eta_J+a_0^2+A_0^{-2})
               +C_{\rm band}(\varepsilon+\delta)\big)E_* .
 \tag{8}
$$
Only the last term requires control of the band constants.

## 5. The order of choices

For the residual use the defining inequality for
$\mathfrak S$ on $J'$. For the wave use the spatial $L^1$
kernel norm of $Q_\lambda$, D10a §3 and (7). Substituting
in D10b (9) and then (1) of D10b gives
$$
 \frac{\mathcal N_{J'}(Q_\lambda G)}{E_*}
 \le C_{\rm band}+
 \big(C(\eta_J+a_0^2+A_0^{-2})
                +C_{\rm band}(\varepsilon+\delta)\big)\mathfrak S .
$$
The same bound holds on short halves by enlarging the
constant term. Neither the coefficient of $\eta_J$ nor
that of $a_0^2+A_0^{-2}$ depends on the band.

Use D10a (5) over at most $N_*=2(1+\kappa^{-1})$ halves,
and take the sequence $\ell^4$ triangle inequality. The
mass term is bounded by $\sum_J 2\eta_J^4\le2\kappa^3$
before taking its fourth root. Take the supremum to get
$$
\begin{aligned}
 \mathfrak S
 &\le N_*^{1/4}C_{\rm band}+\mathfrak b\,\mathfrak S,\\
 \mathfrak b&=2^{1/4}C\kappa^{3/4}
       +N_*^{1/4}C(a_0^2+A_0^{-2})
       +N_*^{1/4}C_{\rm band}(\varepsilon+\delta).
\end{aligned} \tag{9}
$$
Choose $\kappa$ so that the first term in $\mathfrak b$
is below $1/6$. With $N_*$ now fixed choose $a_0,A_0$
so the second term is below $1/6$. Fix the smooth scalar
cutoff and all constants for that band. Finally decrease
$\varepsilon,\delta$ to meet the earlier thresholds and
make the last term below $1/6$. Since $\mathfrak S$ was
finite, $\mathfrak b<1/2$ gives a uniform bound for it.
Take the more restrictive of the two sets of thresholds.

This proves D10a (2)–(4) under the stated smooth graph
hypotheses. We summed independent estimates on restrictions
of a single form. No product of approximate trace inverses
or control by initial graph data was used.
