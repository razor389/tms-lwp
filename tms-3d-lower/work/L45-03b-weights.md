# L45-03b · Propagation from a face and the weighted sum

Independent review, 26 December 2026

Reviewed `publication/sections/propagation.tex` lines 31–45 and 381–651 at SHA-256
`BD7FA9EEAB30A5E31D5A6319B3A873A166FD4D5ADB7F04B163D496FD7A13D508`.
All file and line references below are to `publication/sections/`.
I used the paper through §6, the shared `krs.sty` and elementary estimates.
I take Lemma 16, lines 315–329, as the input from the preceding part of §6.

**Verdict.** Both estimates of Proposition 13 are supported under the stated
hypotheses. I found no unsupported implication in the assigned lines.
The large mass estimate requires the stated smallness depending on the weight
gaps. The conclusion concerns a given smooth exact graph.

Fix either face of a closed slab $0<|J|\le1$ and keep its original slices in
the linear chart of `geometry.tex` 34–78. Assume $|p|\le A_1$, $Q_p\ge q_1>0$,
$q=dF\in C(J,H^\infty)$,
$5/3\le r=1+\gamma\le7/4$, $E=\sup_J\|q(t)\|_{H^r}\le\varepsilon$.
Use $\delta_p=(|p|+E)E$, $\mathcal I(q,I)=\int_I B^2dt$ and positive component
norms in $dx$. All constants below are uniform in the planes, the slab, the
higher norms and the allowed weights, apart from displayed dependencies and
fixed plane bounds and profiles. The spatial blocks are those of
`theorem.tex` 28–45. The input sizes $b_l$ take separate time suprema
on each block, including $\partial_t q_l$ (`sources.tex` 294–302).

## Lemma 17, lines 389–481 · Supported

Write $d=\operatorname{div}_x q_{\rm sp}$. By closedness
and the solved system in `geometry.tex` 103–115,
$$
 W^0=\begin{pmatrix}d&(\partial_xq_{\rm t})^T\\
       \partial_xq_{\rm t}&(\partial_i q_j^{\rm sp})_{ij}\end{pmatrix},
 \qquad
 \rho=-\frac{2H^{0i}}{H^{00}}\partial_i q_{\rm t}
      -\left(\frac{H^{ij}}{H^{00}}+\delta^{ij}\right)\partial_iq_j^{\rm sp}.
$$
In $(\partial_t-\mathsf D)W^0$ the $00$ entry is $\partial_t d-\Delta_xq_{\rm t}=0$.
The $i0$ entry is $\partial_i(\partial_t q_{\rm t}-d)$ and the $0j$ entry is
$\partial_j\partial_t q_{\rm t}-\Delta_xq_j^{\rm sp}=\partial_j\rho$.
The $ij$ entries vanish by $\partial_tq_j^{\rm sp}=\partial_jq_{\rm t}$.
In particular the mixed entries have the same sign.

For $w-a_0W^0$ the coefficient is $\mathsf F(q,e)-\mathsf F(0,I_4)$
by `reconstruction.tex` 48–61. The factor $a_0=Q_p^{-1/2}$ is essential
at a tilt. Both this coefficient and those of $\rho$ satisfy
$\|C\|_\infty+\|\partial_{t,x}C\|_3\lesssim\delta_p$.
Indeed $dH_v=-H_v(d\mathbf g_v)H_v$ and
$d\log a_v[h]=-h(U_v)$ give cost $O(|p|+E)$ per slope differential
on the slope ball actually reached. Use `geometry.tex` 51–65, 89–91,
208–216, 221–246 and 327–353 for the $L^3$ derivatives of $q,e$,
including time. This costs $O(E^2)$ at $p=0$. No pointwise upper bound
on $B$ in terms of $E$ is needed.

Set $M=\mu_j$, $\lambda=\mu_l$. For either output kernel $K$ in Lemma 17,
$\|K\|_1\lesssim1$ and $\|\partial_xK\|_1+\|K\|_{3/2}\lesssim M$
by scaling, including the ball. First use Hölder on each slice.
For $\lambda\le M$, pair $\partial_\alpha C$ in $L^3$ with
$\partial_iq_l$ in $L^6$ at cost $\lambda b_l(J)$ for the latter.
The other term costs $\|C\|_\infty\lambda b_l(J)$ by spatial Bernstein
on $\partial_\alpha q_l$. For $\lambda>M$, move $\partial_i$ outside,
$$
 \partial_\alpha(C\partial_iq_l)
 =\partial_i(C\partial_\alpha q_l)
   +(\partial_\alpha C)\partial_i q_l-(\partial_i C)\partial_\alpha q_l .
$$
The differentiated kernel costs $M$ on $L^2$. The last two products
are in $L^{6/5}$ by $1/3+1/2=5/6$, with $1/(3/2)+5/6=1+1/2$ for
convolution into $L^2$. Thus even for $\alpha=0$ the sum costs
$$
 C\delta_p\sum_l\min(M,\lambda)b_l(J)=C\delta_p M\mathfrak D_j(J).
$$
Taking $L^1_tL^2_x$ between the two times costs their separation.
The symbol $\mathrm i A(\xi)$ is skew Hermitian, so Duhamel gives
the same bound in either direction after that integration.
Smooth convergence here follows from `geometry.tex` 342–353.

**High inputs returning to low output.** For a test of the product estimate
alone take a nonzero real Schwartz $h$ with Fourier support near zero,
$\lambda\gg M$, and complex scalar factors
$$
 C(x)=\delta_p(M/\lambda)e^{-\mathrm i(\lambda-M)x_1}h(Mx),\qquad
 f_l(t,x)=\lambda^{-1}e^{\mathrm i\lambda(x_1+t)}M^{3/2}h(Mx).
$$
The coefficient obeys the stated bounds and
$\lambda\|f_l\|_2+\|\partial_{t,x}f_l\|_2\simeq1$.
In $\partial_t(C\partial_1f_l)$ the leading profile is
$-\delta_p M e^{\mathrm i(Mx_1+\lambda t)}M^{3/2}h(Mx)^2$
with relative $L^2$ error $O(M/\lambda)$. The multiplier of $P_j$
is one at $M(1,0,0)$ even for $j=0$, hence bounded away from zero
on this support for sufficiently narrow $\widehat h$. The cost $M$ can
be attained. Dropping the final coefficient derivative in the displayed
identity would lose this contribution. This test makes no realization
claim for exact graphs.

## Flat tests and matching, lines 485–559 · Supported

For $j\ge1$, $a=M^{-1}\le|J|$, use Lemma 16 with $I=J^\iota$ and
$I'=I+\iota[0,a/8]\subset J$. The flat average samples $t+\iota as$
with measure $\zeta(s)ds$ in both directions, by evenness of $\psi$ in
space and the absolute time Jacobian. The support in lines 186–195
gives $Mas\le1/16$ even at $a=|J|$. The first line of Lemma 16 and
Lemma 17 with the convolution give the two errors
$O(\delta_p\mathfrak D_j(J))$ in replacing $V^\iota$ by $\mathsf A_j^\iota w$.

For the unitary Fourier transform the convolution multiplier is the
unnormalized integral of the kernel against $e^{-\mathrm ix\cdot\xi}$.
Thus it is $p_*(a\xi)$ with no extra power of $2\pi$ or $a$.
On the two eigenspaces with speeds $\pm1$ and the two stationary
components, the squared output density at $\xi\ne0$ is
$$
 |p_*(a\xi)|^2\left(
 |\pi_0\widehat z|^2+
 |Z_*(a|\xi|)|^2\sum_{\sigma=\pm1}|\pi_\sigma\widehat z|^2\right).
$$
Reality of $\zeta$ makes this independent of $\iota$. On the annulus,
$|az\cdot\xi|\le1/2$ for $z$ in the support of $g_*$ and
$as|\xi|\le1/8$ on the time support. The least singular value is at
least $\cos(1/2)\cos(1/8)/4$. At zero the test vanishes.

As a concentration check, the annulus $[M/2,2M]$ over an angular cap
$\Omega$ has volume $(21/8)M^3|\Omega|$ in $\rho^2d\rho\,d\omega$.
Unit vectors in any of these modes times the reciprocal square root
of this volume on the cap give unit $L^2$ input and the same uniform
lower bound on the output. Disjoint caps sum in squares by Plancherel.
There is no characteristic flux input to this spatial multiplier argument.

The reverse triangle inequality compares $M_j(t)$ to $\|V^\iota(t)\|_2$.
On each half the last line of Lemma 16 then yields
$$
 |M_j(t)-M_j(s)|\lesssim
   (\delta_p+\mathcal I(q,J))\mathfrak D_j(J).
$$
Across halves the common scalar $M_j$ at the midpoint cancels before
using ellipticity. This uses no equality of the two graph
averages. For $a>|J|$ or $j=0$, $M|J|\le1$ and Lemma 17 with $P_j$
directly supplies the bound, including both choices of starting face.

## Proposition 13 and changes of weights, lines 561–647 · Supported

Write $\varpi_j=\omega_j\mu_j^\gamma$ and take the two positive gaps
of `sources.tex` 367–384. At fixed initial time the low input multiplier
cost is $O((\mu_l/\mu_j)^2)$, valid also on the input ball. For $l>j$
four integrations by parts on $g_*$ give $O((\mu_j/\mu_l)^2)$ after
the Laplacian. Moving $\varpi_j/\varpi_l$ to the input leaves decay
rates $1+\eta_+$ for $l\le j$ and $2+\eta_-$ for $l>j$.
Both tails sum uniformly. The rows using $P_j$ already belong to the
initial square norm. Proposition 10 (`reconstruction.tex` 11–44, 219–246)
at a single time bounds that norm by $CE_{\gamma,\omega}(t_*)$ with
no gap loss.

For $\mathfrak D_j$ the corresponding kernels are instead
$2^{-\eta_+(j-l)}$ for $l\le j$ and $2^{-\eta_-(l-j)}$ for $l>j$.
Their $\ell^1$ cost is $O(1/\kappa)$. This proves the first inequality
of Proposition 13 after the individual time suprema. Interchanging
the supremum and square sum could lose $\sqrt K$ on $K$ blocks peaking
at disjoint times. The argument never makes this exchange.

The gap cost is real for this sequence estimate. Take
$\varpi_l v_l=1$ for $0\le l\le K$ and zero elsewhere. With
$\omega_l=2^{\nu_+(\min(l,K)-K)}$, the first kernel is attained
on $l\le j\le K$. For $K\gg1/\eta_+$ the outputs on $K/2\le j\le K$
are at least $c/\eta_+$ after weighting. With
$\omega_l=2^{-\nu_-l}$ use $0\le j\le K/2$ for the other tail.
This checks the strict gaps in the displacement sum.

On each piece $I$ starting at $s$, Proposition 10 gives
$H(I)\lesssim E_{\gamma,\omega}(s)+W(I)$ including the ball.
With $A=H+W$ absorb the resulting $A(I)$ term for
$\delta_p,\mathcal I(q,I)\le\kappa/(4C_0)$ separately.
Set $D=\max(1,\lceil4C_0\mathcal I(q,J)/\kappa\rceil)$.
Cut at the first $D-1$ full increments of the continuous mass in
the chosen direction and include the terminal plateau in the last piece.
All pieces have positive length. The outgoing $E_{\gamma,\omega}$
is bounded by the preceding $H(I)$. The triangle inequality gives
$$
 A(J)\le\sum_d A(I_d)
 \le E_{\gamma,\omega}(t_*)\sum_{d=1}^D(2C_0)^d
 \le 4C_0 e^{4C_0\log(2C_0)\mathcal I(q,J)/\kappa} E_{\gamma,\omega}(t_*).
$$
Only the common mass partition is iterated. The comparison operators
can change on each piece.

For the centered weight the squared initial norm is exactly $C_j^2$
of `introduction.tex` 97–104. Use $\omega_j=1$, $\kappa\ge1/8$ and
the displacement sum once more. For $0<\sigma\le\gamma$ the gaps are
$(1-\gamma,\sigma)$. For $\gamma<\sigma<1$ the truncated weights
give $(1-\sigma,\gamma)$ uniformly in $K$. After applying Proposition 13
and multiplying by $2^{(\sigma-\gamma)K}$ the effective weight is
$2^{(\sigma-\gamma)\min(l,K)}\uparrow2^{(\sigma-\gamma)l}$.
Monotone convergence applies to each nonnegative square sum, including
the data. Smallness still concerns the original $H^{1+\gamma}$ slope
and may depend on $\sigma$.

**Editorial and scope check.** I found no sign, power or cross-reference
error in this part. The partition constant $C_0$ at line 592 shares
notation with the envelope at center zero in line 625. Renaming the
partition constant would avoid this local ambiguity. I reviewed the
TeX source only. The independent estimate of $\mathcal I$ required to
improve the temporary assumption in `introduction.tex` 78–80, 169–192
remains outside Proposition 13 and this review.
