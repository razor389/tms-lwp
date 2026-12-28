# L15-04 · Translations of the fields and sources

24 December 2026 · [Card](L15.md) · [Manuscript](../tex/translations.tex)
· [Offline copy](../review/2026-12-24-translations.html)
· [Main audit](L15-03-audit.md)

## Verdict on the manuscript

**Both (L15.1) and (L15.2) hold.** This is a calculation on
a given smooth graph. In particular the integrated estimate
on the source differences uses no earlier propagation of a
frequency envelope. The exact graph test shows why the weight
restrictions for these differences matter.

Use Sections 1–2 of the manuscript, with the fixed graph
foliation, $y=C_pX=(t,x)$, $|p|\le A_1$, $Q_p\ge q_1>0$,
$2/3\le\gamma\le3/4$, $q=dF\in C(J,H^\infty)$ from the
exact smooth equation on $0<|J|\le1$ closed, and
$E_t=\|q(t)\|_{H^{1+\gamma}}$ uniformly small.
All constants are independent of higher norms, frequencies,
plane in the family, subinterval, time orientation and $\gamma$
in this range. Allow the fixed spatial cutoff and plane bounds.
Take positive norms in $dx,dt$. For either $F_{\rm src}=\mathcal S$
or $\varrho_q\mathcal S$ use the approximants following
[the source formula (1.7)](../tex/source.tex).
The density is relative to $dV_{\mathbf g}=\varrho_q\,dt\,dx
=n\,dt\,d\mu_g$. At each time set
$$
 \alpha_l=\mu_l\|P_l q\|_2,\quad
 \beta_l=\alpha_l+\sum_{\alpha=0}^3\|\partial_\alpha P_lq\|_2,
 \quad B^2=\sum_l\mu_l\|P_lq\|_\infty^2,\qquad \mu_l=2^l.
$$
The index zero is the ball. Use the scaled bracket
$[U]_{l,2}=\|U\|_2+\mu_l^{-1}\sum_\alpha\|\partial_\alpha U\|_2$
and omit only the outer time derivative for the superscript $x$.

## Translations before summation

For $w_{ab}=\Theta(e_a,e_b)$ and its solved approximants take
$V_l=A^i(s_l)\partial_i s_l$ as the parallel calculation for
the time component of $\partial q$. Both arrays have the form
$C^i(s_l,Y_l)\partial_i s_l$. For $r_l=\beta_l$ in full brackets
and $\alpha_l$ in spatial brackets the final transition
$\Delta_lY=-(U_{s_l}\otimes q_l)Y_{l-1}$ costs $Cr_l/\mu_l$
in scaled $L^2$. The coefficient difference obeys the same
estimate. Thus by [the energy derivation](L15-01-energy.md)
and [independent calculation](L15-02-weights.md),
$$
 [\Delta_l w]_{l,2}+[V_l-V_{l-1}]_{l,2}
 \lesssim r_l(1+\Lambda_l/\mu_l)\lesssim r_l                    \tag{1}
$$
in the respective brackets. Use the actual projected time
derivative on the cutoff and $\lim_l V_l=\partial_t q$ at
the end. In general $V_l\ne\partial_t s_l$. For the
[time tilt in the frame estimate, Section 3.2](../tex/frame.tex),
$s_0=0$ on the face but $\partial_t(s_0)_{\rm t}\ne0$ in $L^2$.
Thus $\partial_t w^{[0]}_{i0}=Q_p^{-1/2}\partial_i
\partial_t(s_0)_{\rm t}$ is nonzero for some $i$. Replacing
$\beta_l$ by $\alpha_l$ in the full field estimate fails.

For a closed subinterval $I$ of positive length let $b_l(I)$
take a separate time supremum on each term of $\beta_l$ and
$d_v(a)=\sum_l\min(1,a\mu_l)v_l$. For $0<a\le1$, $C_0>0$,
$h=(\tau,z)$, $I_\tau=I\cap(I-\tau)$, put
$\delta_h U(t,x)=U(t+\tau,x+z)-U(t,x)$. With empty costs zero,
$$
 \begin{aligned}
 \sup_{|h|\le C_0a}\sup_{t\in I_\tau}\|\delta_h w(t)\|_2
      &\lesssim_{C_0}d_{b(I)}(a),\\
 \mathcal D_I(a)=\sup_{|h|\le C_0a}
    \int_{I_\tau}\|\delta_h F_{\rm src}(t)\|_2\,dt
      &\lesssim_{C_0}\int_I B^2 d_{\beta(t)}(a)\,dt\\
      &\le\mathcal I(I)d_{b(I)}(a).
 \end{aligned}                                                       \tag{2}
$$
Apply (1) and [Lemma 2 of the source estimate](../tex/source.tex)
along the segment on $a\mu_l\le1$, at both ends otherwise.
For fixed $h$ each $t\mapsto t+s\tau$ maps $I_\tau$ into $I$
with unit Jacobian for $0\le s\le1$, including negative $\tau$.
Only then take the displacement supremum. For chord averages
the displacement integration also comes after this step.
The kernel estimate and cancellation are separate inputs.
Moving the supremum inside the source integral can already fail
for abstract narrow time pulses as in L15-01.

## Which weights are sharp

Let $g_j=\omega_j\mu_j^\gamma$, $0<\omega_j\le1$,
$\omega_j/\omega_l\le 2^{\nu_+(j-l)_++\nu_-(l-j)_+}$,
$\nu_\pm\ge0$, $\sigma=1-\gamma-\nu_+$, $r=\gamma-\nu_-$.
Set $\|v\|_{\gamma,\omega}=\|g v\|_{\ell^2}$ and
$E_{\gamma,\omega}=\|\alpha\|_{\gamma,\omega}$.
First take $\sigma,r>0$ and $0<\theta\le1$. The numerical
map $v\mapsto (d_v(\theta/\mu_j))_j$ in this norm costs
sharply $\asymp\theta/\sigma+\theta^r/r$ uniformly over
allowed weights. The conjugated kernel is bounded at $n=l-j$ by
$$
 \theta 2^{\sigma n}\quad(n\le0),\qquad
 \min(1,\theta2^n)2^{-rn}\quad(n>0).                              \tag{3}
$$
Sum on either side of $\log_2(1/\theta)$. Constant conjugated
data on long index intervals with a capped increasing ramp
or exponential decrease of the weights realize the two sums.
For projected increments the spatial bracket gives the factor
$\min(1,\mu_l/\mu_j)$ by the value at $j\le l$ and one
derivative at $j>l$. This allows all return to low output
and all high output leakage. Apply (3) with $\theta=1$
to the field, solved row and source, then with general
$\theta$ inside the time integral in (2), using Minkowski.
This proves the card statements with constants depending on
the minimum gap and the indicated $C_0$.

## Stronger estimate from the actual products

[The supplement to the weight calculation](L15-02-weights.md),
[the alternative proof](L15-02b-square.md) and
[the separate fresh audit](L15-03b-audit.md) sharpen the constants.
These results are recorded separately from the two manuscript
lemmas. For $\sigma,r\ge0$, including simultaneous equality,
$$
 \begin{aligned}
 \|\beta\|_{\gamma,\omega}
    +\|(\|P_jw\|_2)_j\|_{\gamma,\omega}&\lesssim E_{\gamma,\omega},\\
 \|(\|P_j F_{\rm src}\|_2)_j\|_{\gamma,\omega}
    &\lesssim B^2 E_{\gamma,\omega}.                               \tag{4}
 \end{aligned}
$$
For $\sigma,r>0$ the sharp uniform estimate is
$$
 \|(\mathcal D_I(\theta/\mu_j))_j\|_{\gamma,\omega}
  \lesssim_{C_0}\left(\frac{\theta}{\sqrt\sigma}
                   +\frac{\theta^r}{\sqrt r}\right)
        \int_I B^2 E_{\gamma,\omega}\,dt .                          \tag{5}
$$
Let $K_a(v)=(\sum_l\min(1,a\mu_l)^2 v_l^2)^{1/2}$.
There is no inequality $d_v(a)\lesssim K_a(v)$ for arbitrary
sequences. One must return to the product. For $U_m=W_m\partial_x s_m$
representing any of the three partial arrays, the identity
$$
 (\partial W_m)\partial_xs_m=\sum_{l\le m}
  \big((\partial\Delta_l W)\partial_xs_l+
                    (\partial W_{l-1})\partial_x q_l\big)
$$
keeps the two factors at comparable cutoff levels.
For sources the cost of each summand is at most
$C B\sqrt{\mu_l}\Lambda_l\beta_l$ by
[L15-02b (3)](L15-02b-square.md). The sequence
$\Lambda_l/\sqrt{\mu_l}$ has square norm at most $CB$.
For fields and the solved row use $\Lambda_l\beta_l$
and $\|(\Lambda_l/\mu_l)_l\|_{\ell^2}\lesssim E_t$.
Spatial derivatives alone use $\alpha_l$.
For $U-U_m$ split off the actual slope tail and difference
only the coefficient against $\partial_xs_m$.

Choosing $\mu_m\le1/a<2\mu_m$, the segment argument now gives
$\mathcal D_I(a)\lesssim_{C_0}\int_I B^2 K_a(\alpha(t))\,dt$
and the field difference is bounded by
$C_{C_0}\sup_I K_a(\alpha(t))$. The spatial estimates with
output overlap give $K_a(\beta)\lesssim K_a(\alpha)$, also
for projected fields and for projected sources with factor
$B^2$. This suffices for (4) since $g_j^2$ is comparable to
a positive combination of $\min(1,4^{j-m})$ as functions of
$j$. Use consecutive slopes of the concave majorant in
L15-02b after (5). For (5) above use Minkowski followed by
the column square sums of (3). This explains why taking an
absolute sum of increments loses part of the dependence on
the gaps.

## Exact tests and scope of the losses

In fact, for each fixed weight with nonnegative gaps, the
best factor in place of the parenthesis in (5) is comparable
to the following expression, allowing infinity,
$$
 \sup_{k\ge0}
 \left(\sum_{j\ge0}(g_j/g_k)^2\min(1,\theta 2^{k-j})^2\right)^{1/2}.
                                                                    \tag{6}
$$
See [the supplemental audit (R1)](L15-03b-audit.md) and
[the fixed-weight review](L15-03c-column.md).
The upper bound follows by retaining the actual column
ratios in the proof of (5).

For the lower bound take any admissible plane and
$F(0)=0$, $\partial_tF(0)=A V(Mx)$,
$M=2^k$, $A=\eta M^{1/2-\gamma}$, with small fixed $\eta$
and $V$ in Section 4 of the manuscript. Its two input blocks
are $k,k+1$, also at $k=0$ since the lower cutoff there is zero.
The [frame construction, Section 3.1](../tex/frame.tex) gives
the required smooth exact graphs. With $Z=\chi(-\mathrm i\partial_y)V$,
the trace in column zero is
$$
 A^3 M^2\left[Q_p^{-3/2}\partial_y V\cdot
   (V\partial_y V+V\partial_y Z-Z\partial_y V)+O(A)\right]_{y=Mx}.
$$
This holds with either density. The leading profile is
nonzero and Schwartz. Its derivative in some fixed spatial
direction has one strict sign on a small ball. The remainder
is $O(A)$ also through one scaled spatial derivative by
the two-step recurrence. Indeed the projected time row comes
from the solved equation and convolution by the two fixed
scaled cutoffs. Every dropped coefficient error and its
scaled derivative are $O(A)$, with all leading profile
derivatives bounded. Thus after fixing $\eta$ small, shifts
of scaled length $c\min(1,aM)$ in this direction give
$\|\delta_h F_{\rm src}(0)\|_2\gtrsim A^3 M^{1/2}\min(1,aM)$
for small fixed $c\le C_0$. Meanwhile $B^2 E_{\gamma,\omega}$
at the face costs at most $C A^3M^{1/2}g_k$.
For every finite set of outputs take the indicated spatial
shifts, divide through by the interval length and pass to
the face by continuity. Increasing the finite sets gives
the full column. Equivalently [the column check](L15-03c-column.md)
moves the difference onto a fixed smooth test, giving the same
factor for arbitrarily small shifts even with only supremum
control on the error. It gives a single time interval for each
column. No fixed lifespan uniform in $k$ is required. An infinite
value of (6) means unbounded ratios over the family. Each fixed
column is finite since $g_j\le2^{\gamma j}$ and $\gamma<1$.

With $\omega_j=2^{-\nu_-j}$ and $k$ large the side
$j\le k-\lceil\log_2(1/\theta)\rceil$ costs
$\gtrsim\theta^r/\sqrt r$. With $\omega_j=2^{-\nu_+(K-j)_+}$
and $k\le j\le K$, increasing $K$ forces
$\gtrsim\theta/\sqrt\sigma$. At either zero gap the
corresponding family defeats every uniform bound at fixed
$\theta>0$. This tests actual integrated source differences.
It preserves (4) and makes no claim about ill-posedness.

## Boundary and next line

The input $\|b(I)\|_{\gamma,\omega}$ for separate block
suprema still needs a propagation proof. Disjoint time
supports give a $\sqrt N$ obstruction for the formal exchange
of $N$ weighted entries and a time supremum. This example
is numerical. The [next manuscript module](L16.md) starts
with the unprojected one-form estimate. From one finite trace
and integrable divergence and curl alone, test
$$
 G\stackrel{?}{\in}C(J,L^2_x),\qquad
 \sup_J\|G(t)\|_2\stackrel{?}{\lesssim}
 e^{C\mathcal I(J)}
 \big(\|G(s)\|_2+\|\mathcal L G\|_{L^1_J L^2_x}\big).
$$
Keep the sharp face norm and conserved slope density separate
from reconstruction. Neither L15 nor its supplement uses any
resolution of the unweighted endpoint.

## Reviewed versions

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Task](L15.md) | (L15.1)–(L15.2) | 6F7706F66371 |
| [Frame](../tex/frame.tex) | eq:frame-recurrence, eq:frame-normalization, sec:frame-series | B24472725A08 |
| [Source](../tex/source.tex) | eq:src-form, eq:src-main, eq:src-pair | 002E316EA05A |
| [Translations](../tex/translations.tex) | eq:tr-increment, eq:tr-difference, eq:tr-weighted, eq:tr-trace | 1738BD775796 |
| [Energy](L15-01-energy.md) | (E1)–(E17) | B5CA3B99F95E |
| [Weights](L15-02-weights.md) | (1)–(13), (S1)–(S8) | DF9151E8A2C3 |
| [Square sums](L15-02b-square.md) | (1)–(6) | 344F5F47912A |
| [Review](L15-03-audit.md) | Revised manuscript and main derivations | C679AF218D04 |
| [Supplement review](L15-03b-audit.md) | (R1)–(R5) and both gaps | 3D8AADAC540E |
| [Column check](L15-03c-column.md) | Fixed weight, ball and small shifts | B59B72B09BE5 |

The manuscript revision clarifies that $I$ is a subinterval
and that $Y_{-1}=I_4$ while the field and source approximants
start at zero. The isolated TeX source governs the two lemmas.
All 258 MathML annotations match the formulas, including 19
numbered equations. Native TeX compilation and box widths
remain unchecked.
