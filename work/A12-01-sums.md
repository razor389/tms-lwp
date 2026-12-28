# A12-01 · Spacetime sums with the available block bounds

21 December 2026 · [Synthesis](A12-01-synthesis.md) · [Sharpness](A12-01-packets.md) · [Result](A12-01.md)

This calculation applies to arrays. Take $R=2^{-J}$,
$J\ge0$ integral, the cutoff of (S1), and the data of
[D1–D8](A12-01-data.md). Set
$$
 B=\|q[D]\|_{H^s},\qquad
 e_i=\|(F_{i,1},\partial_zF_{i,0})\|_{H^s},\qquad s=7/4 .
$$
Then
$$
 \|p\|_{\ell^\infty_i}\lesssim B,\qquad
 \|e\|_{\ell^2_i}\lesssim R^{-1/2} B,\qquad
 \|e\|_{\ell^3_i}\lesssim B,\qquad
 \|e\|_{\ell^4_i}\lesssim R^{1/4} B . \tag{B1}
$$
Here $p_i=q[D]\big(Ri\big)$ is the plane slope. For arrays
$U_i,V_i$ on the unit time interval suppose
$$
 \begin{aligned}
 \|P_j^z U_i\|_{L^2_\tau L^\infty_z}
    &\lesssim (1+j)^{1/2}2^{-73j/116} e_i,\\
 \|P_j^z V_i\|_{L^3_\tau L^6_z}
    &\lesssim 2^{-j/348} e_i .
 \end{aligned} \tag{B2}
$$
For the improved bounds below assume also
$$
 \|U_i\|_{X_s}+\|V_i\|_{X_{s-1}}\lesssim e_i . \tag{B3}
$$
Constants in these assumptions are uniform over cells and blocks.
These are the [A10 individual block sizes](A10-01-background.md)
and [A10 (2)](A10-01.md) for $U_i=df_i$, $V_i=\Theta_i$ whenever
that result applies. There is no solution or matching hypothesis
on general arrays here. For a graph,
$\Theta_i=Q_i^{-1/2}\partial^2_{\tau,z} f_i$ in the local variables.
An affine part contributes no Hessian. A physical graph of height
$R$ times the local height at $(t/R,x/R-i)$ has the same slope and
$Q$, and second form components $R^{-1}\Theta_i$ at those arguments.
This explains the two array expressions we estimate,
$$
 U=\mathcal T_R(p_i+U_i),\qquad V=R^{-1}\mathcal T_R(V_i).
$$
We leave their identification with one global graph to the
patching argument. Write
$$
 \mathcal U_\sigma=\sum_{k\ge0}2^{\sigma k}
                 \|P_k^x U\|_{L^2_t L^\infty_x},\qquad
 \mathcal V_\nu=\sum_{k\ge0}2^{\nu k}
                 \|P_k^x V\|_{L^3_t L^6_x}.
$$

## Sufficient summation for L3

Under (B2) alone, for $0<\sigma<73/116$, $0\le\nu<1/348$,
$$
 \begin{aligned}
 \mathcal U_\sigma
     &\lesssim_\sigma R^{1/2-\sigma}
        \big(\|p\|_{\ell^2}+\|e\|_{\ell^2}\big),\\
 \mathcal V_\nu
     &\lesssim_\nu R^{-1/6-\nu}\|e\|_{\ell^3}
       \ \le\ C_\nu R^{-1/6-\nu}\|e\|_{\ell^2}.
 \end{aligned} \tag{B4}
$$
For the first line take $(p,b_1,c,d)=(2,\infty,2,1)$ in
(S5), where the first index is the time exponent. The planes
enter only at $j=0$. For the second line take $(3,6,3,1)$.
Here $\gamma=1/2$, so even zero output weight is allowed.
The power is $-1+1/3+3/6-\nu$. The decays in (B2) are used
before summing $j$, in $\ell^1_j\ell^c_i$ order. Taking
$\sigma=11/18$, $\nu=1/696$ as in [L3 (12)](L3-01.md) leaves
the respective positive input gaps $19/1044,1/696$.
In particular the first sum controls $L^2_t B^{11/18}_{\infty,2}$
by the triangle inequality, and dropping the positive second
weight gives the required unweighted sum. Each sign of time uses
one interval. Reflection preserves the absolute component bounds
and the two estimates add. All time and space measures are Lebesgue.

## Improved radius dependence from (B3)

For $1/4+22/87\le\sigma<73/116$ and $0\le\nu<1/348$ put
$$
 \begin{aligned}
 E_U(\sigma)&=3/2-\sigma-\tfrac{87}{22}(\sigma-1/4),
 &D_U(\sigma)&=\tfrac{29}{22}(\sigma-1/4),\\
 E_V(\nu)&=5/6-\nu-\tfrac{87}{22}(\nu+1/4).
 \end{aligned}
$$
Then (B1)–(B3) imply
$$
 \boxed{\begin{aligned}
 \mathcal U_\sigma &\lesssim_\sigma
             B R^{E_U(\sigma)}(1+J)^{D_U(\sigma)},\\
 \mathcal V_\nu &\lesssim_\nu B R^{E_V(\nu)} .
 \end{aligned}} \tag{B5}
$$
In particular
$$
 \mathcal U_{11/18}\lesssim B R^{-427/792}(1+J)^{377/792},
 \qquad \mathcal V_0\lesssim B R^{-41/264}.
$$

For the plane contribution $\sum_i\kappa(y-i)p_i$ all fixed
spatial derivatives in $y$ are $O(B)$ by bounded overlap.
Use the uniform kernel bound through $k=J$ and $M>\sigma$
even derivatives with cost $C_M2^{-M(k-J)}$ above $J$.
Thus its total cost is $O_\sigma(BR^{1/2-\sigma})$.
This is within (B5) since $87(\sigma-1/4)/22\ge1$
on the stated range. The lower endpoint is greater than $51/116$.

For the remaining terms Bernstein in $z$ and (B3) give the
slice bounds $C2^{-j/4}e_i$ in $L^\infty_z$ for $P_j U_i$
and $C2^{j/4}e_i$ in $L^6_z$ for $P_j V_i$, uniformly in time.
Interpolate the time norm to $4$, with respective weights
$1/2,3/4$ on the bounds in (B2). This gives
$$
 \begin{aligned}
 \|P_j U_i\|_{L^4_\tau L^\infty_z}
    &\lesssim (1+j)^{1/4}2^{-51j/116} e_i,\\
 \|P_j V_i\|_{L^4_\tau L^6_z}
    &\lesssim 2^{7j/116} e_i .
 \end{aligned} \tag{B6}
$$
At each input $j$ sum all output $k$ in (S1) using (S5)
with $d=1$ for this single block. Use either the exponents
of (B4), or $(4,\infty,4,1)$ and $(4,6,4,1)$ with (B6).
In the latter case Hölder on the physical time interval gives
$R^{1/2-1/4}$ and $R^{1/3-1/4}$ to recover the requested time
norms. The low-output gain for $(4,6)$ in space, meaning
$c=4,b_1=6$, is $\gamma=1/4>0$. By (B1), the costs for
the two perturbation sums, divided by $B$ when $B>0$, are at most
$$
 \begin{aligned}
 R^{1/2-\sigma}\sum_{j\ge0}2^{\sigma j}
 \min\big\{ R^{-1/2}(1+j)^{1/2}2^{-73j/116},\
             R^{1/4}(1+j)^{1/4}2^{-51j/116}\big\},\\
 R^{-1/6-\nu}\sum_{j\ge0}2^{\nu j}
 \min\big\{2^{-j/348},\ R^{1/4}2^{7j/116}\big\}.
 \end{aligned} \tag{B7}
$$
If $B=0$ the inputs vanish. For the first sum use the second
entry through $j=\lfloor(87J+29\log_2(1+J))/22\rfloor$
and the first thereafter. Indeed $73/116-51/116=11/58$,
so the two entries are comparable at this integer because
$1+j\simeq 1+J$ there. For the second sum the switch is at
$\lfloor87J/22\rfloor$ since $7/116+1/348=11/174$.
On each side geometric summation bounds the sum by a constant
times the weighted term at the switch. For the decaying tail
use $(1+j+n)/(1+j)\le 1+n$. Substitution proves (B5).

The [packet tests](A12-01-packets.md) address the sharpness of
these exponents for the stated array information. No optimality
for actual timelike solutions is inferred.
