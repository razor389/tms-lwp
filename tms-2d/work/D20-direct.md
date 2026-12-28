# D20g · A shorter proof by restarting the constructed solution

23 December 2026 · [Statement and chain rule](D20-uniqueness.md) · [Construction](D19-construction.md)

## 1. Direct comparison in the ordinary trace class

Here is a second proof of D20a after its chain rule.
Write $\Pi_\tau X$ for the D19a trace from $X$ at time
$\tau$, and $\|\cdot\|_*=\|\cdot\|_{\mathcal H^{1/2}}$.
We use no uniqueness for rough solutions.

For $h,\tau,h+\tau\in I$, if $X,\Pi_h X$ are in the
open D19a domain at $s=7/3$, then
$$
                  \Pi_\tau(\Pi_h X)=\Pi_{h+\tau}X. \tag{1}
$$
Indeed approximate $X$ strongly by smooth data. Their
traces at $h$ converge strongly by D19a, so eventually
belong to the same domain. For these data (1) holds by
D14a uniqueness on the overlap, which contains the
segment from $h$ to $h+\tau$. Pass to the limit by D19a
at both starts.

Work on a closed segment from zero with
$\sup\|q(t)\|_{H^{4/3}}\le d$, $q=dG$. Take $d$ so
small that $C_{19}d<c_{19}$ and all slopes used below
lie in the D20a coefficient ball. Here $C_{19}\ge1$
bounds the slope growth by D19a (3) and $c_{19}$ is its
data threshold. For any step in the segment compare
$q(t+s)$ to $w_t(s)=q[\Pi_s G[t]]$, between $0$ and $h$.
They start together. Their difference is $O(d|h|)$ in
$H^{1/3}$ by D20a (6)–(7), and $o(1)$ in $H^{4/3}$
uniformly in $t$ as $|h|\to0$. Indeed the two paths
depend jointly continuously on $(t,s)$ on a compact
set by (1) of D20a and continuity of the D19a map.
Interpolate at $1/2$, then integrate D20a (7), to get
$$
 \|G[t+h]-\Pi_hG[t]\|_*
 \lesssim\int_{[0,h]_{\rm seg}}\|q(t+s)-w_t(s)\|_{H^{1/2}}\,ds
                       =o(|h|^{11/6}). \tag{2}
$$

Partition from zero to $t_*$ into $m$ equal steps $h$.
By (1) and D19f (1) successive values of
$\Pi_{t_*-t}G[t]$ differ by at most a constant times
(2). Their sum of differences tends to zero in norm.
Thus $G[t_*]=\Pi_{t_*}D$ for either sign. Take
$C_{19}E_0<d/2$ to exclude first contact with $d$ by
continuity. This proves uniqueness.

Even a uniform bound $C\|X-Y\|_*^{6/11}$ for differences
of propagated traces at $\|X-Y\|_*\le1$ would suffice here,
retaining the top continuity and other D19a hypotheses.
Each transported error would be $o(|h|)$ by (2). This
observation concerns only the comparison step.
