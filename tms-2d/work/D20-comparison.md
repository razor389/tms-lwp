# D20c · Comparison at a common terminal time

23 December 2026 · [Statement](D20-uniqueness.md) · [Error](D20-defect.md) · [Smooth stability](D18-segment.md)

## 1. Which evolutions are used

Let $\Phi_\tau(X)$ denote the ordinary trace at time
$\tau$ of the smooth solution from smooth Sobolev data
$X$ at zero. Only D14a solutions enter this notation.
We prove on the small segment of D20a, for either
orientation from zero to $t_*$,
$$
 \|X_j(t_*)-\Phi_{t_*}(S_j D)\|_{\mathcal H^{1/2}}
       \le C\int_{[0,t_*]_{\rm seg}}\|R_j(t)\|_{H^{-1/2}}\,dt .
 \tag{1}
$$
Here $[a,b]_{\rm seg}$ always means the closed segment
with these endpoints in increasing order. Recall that
$X_j(t)=S_j G[t]$ and $R_j$ is D20b (1). Both the
constant and the admissible slope size are uniform in
the frequency and the location of the terminal time.

Choose $C_S\ge1$ bounding all $S_j$ in $H^{4/3}$.
Let $C_{14}\ge1$ bound the slope in $C_I H^{4/3}$
from the data by D14a (2), and let $c_{\rm sm}$ be
a common slope threshold for D14a, D18a and D19b.
Decrease $c_{\rm sm}$ if needed to satisfy the coefficient
bounds of D20a. With $c_{19}$ the final domain threshold
in D19a, choose $d_0$ sufficiently small that
$$
                C_{14} C_S d_0<\min(c_{\rm sm},c_{19}).
$$
Thus $X_j(t)$ has slope at most $C_S E$, and every
smooth evolution from it of duration at most one has
slope at most $C_{14}C_S E$. Both may be used as data
for the final comparison. Only the initial states of
the short evolutions come from the competitor.

All these data are smooth in space in every Sobolev
order by the cutoff or by D14a. Their higher norms can
be arbitrarily large. No bound on them is used in (1).
The smallness requirements allow arbitrary $L^2$ height.

## 2. A single step

Take a step from $t$ to $t+h$ on the oriented segment
to $t_*$. On this step compare the slopes
$$
     v(s)=S_jq(s),\qquad
     w(s)=q[\Phi_{s-t}(X_j(t))] .
$$
Both slopes start at the same
value. By D20a (6)–(7) on $q$ and on the smooth restart,
$$
 \|v(s)-w(s)\|_{H^{1/3}}\lesssim E |s-t|,\qquad
 \|v(s)-w(s)\|_{H^{4/3}}\lesssim E .
$$
Indeed the derivative of $v$ is the projection of the
original derivative. We do not use the solved equation
on $v$. Interpolation at $1/2=(5/6)(1/3)+(1/6)(4/3)$
gives
$$
         \|v(s)-w(s)\|_{H^{1/2}}\lesssim E|s-t|^{5/6}.
$$
The difference of the ordinary states at the end of
the step is exactly
$$
\begin{aligned}
 X_j(t+h)-\Phi_h(X_j(t))
 &=\int_t^{t+h}\big(V(v(s))-V(w(s))\big)\,ds\\
 &\quad+\int_t^{t+h}(0,R_j(s))\,ds .
\end{aligned}
$$
Use (7) of D20a at $b=1/2$. Writing $\|\cdot\|_*$ for
the $\mathcal H^{1/2}$ norm in this part gives
$$
 \|X_j(t+h)-\Phi_h(X_j(t))\|_*
 \le\int_{[t,t+h]_{\rm seg}}\|R_j(s)\|_{H^{-1/2}}\,ds
                            + C E |h|^{11/6}. \tag{2}
$$
This estimate is uniform before either limiting process.
In particular the term involving the actual defect has
coefficient one and is integrated over the step.

## 3. Transport before summing

Choose any monotone partition $0=t_0,\ldots,t_m=t_*$,
put $h_l=t_{l+1}-t_l$ and $\delta=\max_l|h_l|$. Compare
the terminal traces
$$
             Y_l=\Phi_{t_*-t_l}(X_j(t_l)).
$$
Set $A_l=\Phi_{h_l}(X_j(t_l))$, $B_l=X_j(t_{l+1})$,
$\tau_l=t_*-t_{l+1}$. Time translation and uniqueness
of smooth D14a solutions on the overlap imply
$$
        Y_l=\Phi_{\tau_l}(A_l),\qquad
        Y_{l+1}=\Phi_{\tau_l}(B_l).
$$
Indeed the first solution started at $t_l$ already
exists on the whole segment to $t_*$. Its restriction
after $t_{l+1}$ agrees with the smooth solution from
$A_l$. The same reasoning applies in decreasing time.
The chart, plane and initial time coordinate direction
are unchanged.

By D18a (1), each difference costs at most
$C_{18}\|B_l-A_l\|_*$. All differences are measured at
$t_*$. Thus
$$
\begin{aligned}
 \|X_j(t_*)-\Phi_{t_*}(S_jD)\|_*
   &\le\sum_{l=0}^{m-1}\|Y_{l+1}-Y_l\|_*\\
   &\le C_{18}\int_{[0,t_*]_{\rm seg}}\|R_j(s)\|_{H^{-1/2}}\,ds\\
   &\quad+C E |t_*|\delta^{5/6}.
\end{aligned}
$$
Here $\sum_l |h_l|^{11/6}\le|t_*|\delta^{5/6}$. There
is no iteration of the Lipschitz constant or of the
admissible slope size. Let $\delta\downarrow0$ for
fixed $j$. This proves (1), including $t_*=0$ trivially.
In particular a chain rule for the rough solution map
is unnecessary.

## 4. Identification and the smallness interval

Combine (1) with D20b (2). Uniformly for terminal times
on the small segment,
$$
 \|S_j G[t_*]-\Phi_{t_*}(S_jD)\|_{\mathcal H^{1/2}}
                  \lesssim E |t_*|\,2^{-5j/6}. \tag{3}
$$
By D20b (3) one can replace the right side by
$C(|p|+E)E^2|t_*|\,2^{-7j/6}$. The assertion uses
only that the bound tends to zero. Since $S_jD\to D$
in $\mathcal H^{7/3}$, the smooth outputs converge to
$F[t_*]$ by D19d §§3–4. The projected competitor tends
to $G[t_*]$ by its trace hypothesis. Equality in
$\mathcal H^{1/2}$ identifies both entries of the
original states, including the height at low frequency.

Let $C_{19}\ge1$ bound $\sup_I\|dF(t)\|_{H^{4/3}}$
by $C_{19}E_0$ from D19a (3). Decrease the data
constant $c$ of D20a so that it lies inside the D19
domain and
$$
                         C_{19}c<d_0/2.
$$
By continuity there is a segment from zero with
$\|q\|_{H^{4/3}}\le d_0$. On every such closed
segment equality gives $\|q\|_{H^{4/3}}<d_0/2$.
A first contact with $d_0$ is impossible. Apply this
argument on each side of zero in $J$. This proves
D20a (1) implies equality on $J$.

In particular the spacetime bounds and stability of D19
now hold for every solution in this trace class with
admissible data. Higher regularity follows by comparison
with the same constructed solution at the higher order.
No upper bound on the higher data norm is needed to
choose the common interval.
