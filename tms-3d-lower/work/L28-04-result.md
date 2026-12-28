# L28-04 · The Jacobi source and vertical energy on one graph

25 December 2026 · [Card](L28.md) · [TeX](../tex/jacobi.tex)
· [Offline copy](../review/2026-12-25-jacobi.html)
· [Products](L28-01-products.md) · [Vertical variations](L28-02-vertical.md)
· [Independent review](L28-03-audit.md) · [Next](L29.md)

## Verdict and hypotheses

Accept (L28.1)–(L28.3) and absolute (M0.3) on the given
smooth graph. These are estimates on **closed subintervals**.
That condition is now explicit in the manuscript. On a union
of separated intervals one could set a free wave to zero on
one interval and to a nonzero free solution on the other,
with a smooth transition in the gap. The initial trace and
the forcing restricted to the union would both vanish.

Use L27 §1 with $|p|\le A_1$, $Q_p\ge q_1>0$,
$Q\ge Q_p/2$ on the normalized original slices,
$q=dF\in C(J,H^\infty)$, $0<|J|\le1$,
$2/3\le\gamma\le3/4$ and $E=\sup_J\|q\|_{H^{1+\gamma}}$
sufficiently small. Fix $K\subseteq J$ of length $h>0$
with $\mathcal I(K)\le1$. Use $H_\gamma(K)$ of L25
with the separate block suprema,
$\kappa=h^{2\gamma-1}H_\gamma(K)^2$, $dx,dt$ and positive
component norms. The signed potential is
$\mathcal V=H^{\alpha\mu}H^{\beta\nu}
\Theta_{\alpha\beta}\Theta_{\mu\nu}$.
All bounds are uniform in the plane family, $\gamma$, both
time directions, higher norms and frequency truncations.
At equality the proof starts with the mass bound on $K$.
For data of L27 Lemma 4 the hypotheses hold separately
on both halves after one fixed threshold reduction.

## Three factors and one derivative trace

Take $Z$ locally $C^2$ through the faces with $L^6_x$
representatives and $\mathcal E_K(dZ)=\sup_K\|dZ\|_2+
\|\square_{\mathbf g} Z\|_{L^1_K L^2_x}<\infty$.
For any two entries of $\partial q,\Theta,\Theta(\cdot,e_b)$
or $\Theta(e_a,e_b)$ we have
$$
 \sum_{i,l,j\ge0}\|(P_i U_1)(P_l U_2)(P_j Z)\|_{L^1_K L^2_x}
          \lesssim \kappa\,\mathcal E_K(dZ).                     \tag{1}
$$
L25 §3.1 supplies each mixed norm with time reciprocal $a$
and space reciprocal $1/2-a$. For $Z$ apply it to $dZ$
and invert the annular spatial gradient. The ball uses
$\|Z\|_6\lesssim\|\partial_x Z\|_2$. Start at $(2,2,3)/7$,
shift $1/28$ from the largest index to the smallest, breaking
ties by position. The last reciprocal stays above $1/3$.
Each graph factor supplies $(\mu h)^{\gamma-2/3}$ from its
minimum. The shifts leave
$2^{-(\max(i,l,j)-\min(i,l,j))/12}$, whose sum in $j$
costs at most $C(1+|i-l|)2^{-|i-l|/12}$. This proves (1)
by convolution, before any output restriction. No
characteristic trace enters.

For $\mathcal J=\square_{\mathbf g}+\mathcal V$ use
$a_q=Q^{-1/2}$ and $\varrho=a_0/a_q$, $a_0=Q_p^{-1/2}$.
The upward normal has vertical component $a_q$. Codazzi and
the zero trace give $\mathcal J a_q=0$. Since $\varrho a_q$
is constant,
$$
 \mathcal J(a_qv)=\partial_\alpha(a_qH^{\alpha\beta}\partial_\beta v)
 =a_q^{-1}\varrho^{-1}\partial_\alpha
         (\varrho a_q^2 H^{\alpha\beta}\partial_\beta v).         \tag{2}
$$
The derivative bound $\|d(a_q^{\pm1})\|_3\lesssim(|p|+E)E$
includes the solved time row. Thus
$\|d(a_qv)\|_2\simeq\|dv\|_2$ on the $L^6$ representative.

Write $A=\sup_K\|dZ\|_2$, $P_Z=\||\Theta|^2Z\|_{L^1_K L^2_x}$
and $B_F=\|\mathcal JZ\|_{L^1_K L^2_x}$. With finite
$\|dZ(s_0)\|_2+B_F$ at any $s_0\in K$,
$$
 \begin{aligned}
 P_Z&\lesssim\kappa(A+B_F),\qquad
 A+P_Z\lesssim\|dZ(s_0)\|_2+B_F,\\
 \int_{K\times\mathbb R^3}|\mathcal V Z\,e_0(Z)|\,dV_{\mathbf g}
 &\lesssim\kappa A(A+B_F).
 \end{aligned}                                                     \tag{3}
$$
L16 on shrinking balls, with $|Z-Z(s_0)|^2$ in the density,
first proves finiteness. Indeed $Z(s_0)\in L^6$ suffices
since $Z(t)-Z(s_0)\in H^1$ follows at this step. Then
(1) costs $C\kappa(A+B_F+C'P_Z)$ for $P_Z$, while L16
costs $C''(\|dZ(s_0)\|_2+B_F+P_Z)$ for $A$. L19 on $K$
gives $\kappa\lesssim E^2$, allowing strict absorption.
Use $dV_{\mathbf g}=n\,dt\,d\mu_g=\varrho\,dt\,dx$ and
the bounded frame for the last line. The vertical estimate
applies after subtracting the one constant $c$ making
$v(s_0)-c\in L^6$, then taking $Z=a_q(v-c)$. Dropping
the representative condition on $Z$ fails even on a fixed
smooth graph by [the initial jet test](L28-02-vertical.md)
with $Z=1-t^2\mathcal V(0,x)/(2H^{00}(0,x))$.

## Tests, M0 and the next step

The time power $2\gamma-1$ is sharp even for homogeneous
normal fields. The manuscript uses a spatial translation.
Both independent calculations attain the signed work
on any admissible plane. For example the temporal translation
in L28-02 §7 uses profile data $(f_*,\epsilon_*\Delta f_*)$
times $\eta\lambda^{1/2-\gamma}$. The limiting work at
zero time has positive spatial integral for fixed sufficiently
small $\epsilon_*>0$ and nonzero compactly supported $f_*$.
After dilation to time $h=c_*/\lambda$ the work is at least
$c\eta^2 h^{2\gamma-1}$, with $\mathcal I(K)\lesssim
\eta^2\lambda^{1-2\gamma}$ and $A\simeq1$.

For the separate potential test the [transverse example](L28-01-products.md)
recovers the failure of (M0.2) with lower bound
$c\lambda\sqrt{\log\lambda}$ at unit Hessian energies.
At arbitrarily small amplitude it also rules out a
$C h H_{2/3}(J)^2$ bound on graphs at $h=\lambda^{-1/3}$.
This leaves (M0.1) open. The flat sheet calculation gives
a $\theta^3$ gain for the double null slot at velocity gap
$O(\theta)$. On true graph sheets $L'=Hdu$, $L=bL'=T+N$,
coarea puts weight $nb^{-3}$ on $|\Theta(L,L)|^2$.
The positive current in L28-02 (12)–(13) supplies no such
angular gain for the projected field. The trace in (14)
and the change to corrected phases are open.

For $z=dv=q_{\theta+\delta}-q_\theta$ along a smooth data
segment and $q=q_\theta$, the first missing line in this
manuscript is
$$
 \sup_{0\le\theta\le1-\delta}
 \|\partial_\alpha(\mathcal P(q+z)-\mathcal P(q)-a_qH_qz)^\alpha
                      \|_{L^1_{[-1,1]} L^2_x}
           \stackrel{?}{=}o_{\rm pair}(\delta).                  \tag{4}
$$
The forcing in (2) is the negative of the differentiated
remainder inside this norm.
[L29](L29.md) tests the order-two smooth energy and finite
summation, then the trace tails for positive real slope
orders. No differentiability of the flow, localized comparison
or passage to rough solutions has been used.

The offline copy reproduces all 300 formulas and 28 labels.
Native TeX layout remains unchecked.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Source](../tex/jacobi.tex) | eq:jac-product, eq:jac-vertical, eq:jac-forced, eq:jac-sharp | 6EC8BB96984C |
| [Products](L28-01-products.md) | (1)–(8) | F75A41FD0CAD |
| [Vertical](L28-02-vertical.md) | (1)–(14), §7 | BEFE629B3EA9 |
| [Review](L28-03-audit.md) | Scope, (A10) | B92ADED1AE86 |
| [Current](../tex/current.tex) | eq:cur-div, eq:cur-speed | 726E074326D3 |
| [Counting](../tex/counting.tex) | eq:cnt-fields, eq:cnt-finite, eq:cnt-prop | 4B6C648D4DDB |
| [Construction](../tex/construction.tex) | eq:sm-solved, eq:sm-common | CF0679C22C1B |
