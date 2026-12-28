# L51-04 · One trace, all optical partitions and strict improvement

27 December 2026 · [Card](L51.md) · [§12](../publication/sections/counting.tex) · [Edition 10](../review/2026-12-27-publication-10.html) · [Partition](L51-01-partition.md) · [Mass](L51-02-mass.md) · [Paper-only review](L51-03-article.md)

**Verdict.** Accept Proposition 29 and Lemmas 30–31 with (12.1)–(12.16) for the integrated proof. The review covers the deduction from the previous sections and the corresponding overview. No amendment was required.

## Statement and scope

On a smooth exact timelike graph in the original foliation and the normalized chart of §2 let $|p|\le A_1$, $Q_p\ge q_1>0$, $q=dF\in C(J,H^\infty)$ with $0<|J|\le1$. Take $r=1+\gamma\in(5/3,7/4]$, $\Delta=r-5/3$, $\rho=2r-3$ and $e_{\rm in}=\|q(t_0)\|_{H^r}$ at **either** face. For $e_{\rm in}\le c\sqrt{\Delta}$, $Q(p+C_p^T q)\ge3Q_p/4$ and
$$
 E+H_{\gamma,1}(J)+W_{\gamma,1}(J)\lesssim e_{\rm in},\qquad
 \mathcal I(q,K)\lesssim d^\rho e_{\rm in}^2+
                 \Delta^{-3}d^{1+6\Delta}e_{\rm in}^6 .
$$
Here $K$ is any closed subinterval of length $d>0$, with the same original trace for all $K$. Constants allow the plane bounds and profiles. Norms use $dt,dx$, each supremum inside the frequency square sum. The sharper quadratic estimate with a constant uniform in $\Delta$ follows for $e_{\rm in}\le c\Delta^{3/4}$. This calculation assumes a solution and gives estimates independent of its higher norms. It does not assume a solution on an interval determined by the initial lower norm.

## Checks and reconciliation

1. Under the temporary hypotheses (12.3) the energy from §6 applies with unit and centered weights, both margins at least $1/8$. On each piece chosen by (12.4), $U=M^2|I|/\lambda$ and $\mathcal V=(\lambda/M)\mathcal J_k(I)$ have product $D^2$. The scale ratio is $M/\lambda+U\le2$. Fix the numerical bounds of §§8 and 10 first, then the finite list of exponents and the §11 parameters, then the slope and cut thresholds. A plane at $M=\lambda$ tests the length condition independently of the other two costs. The original piece carries one common launch, including both signs and all returns on restrictions.
2. The fixed choice preserves $\mathcal J_{\lfloor 2j/3\rfloor}(K)$ for (12.13). For the optimized count, at positive mass the numbers $A_k=2^{3k}d/\mathcal J_k(K)$ grow by factors between four and sixteen. The interval $[A_k,A_{k+1})$ contains at most two values of $4^j$. In the interior take $R_j=d^{1/3}\mathcal J_k(K)^{2/3}$ and elsewhere zero. Summing $R_j^{3/2}$ costs at most twice $d^{1/2}\sum_k\mathcal J_k(K)$. Zero mass, absence of a crossing and a last index $k=j$ each cost only a bounded number of pieces. The array at the end of L51-01 attains multiplicity two. A change from one burst to several at the same single index preserves its integrated costs.
3. We sum observations of the original fields on the intersections with $S'$ in (12.8). The lengths sum to $|S'|$ up to the null endpoints. Jensen gives the logarithm at two. Above two sum ordinary $p_t$ powers. Only the optimized count on **all** of $K$ gives (12.9) directly. At $1/p_t=8/28$ and $\gamma=2/3$ the fixed differentiated fields need square summation in space before the time triangle inequality. At $1/p_t=1/3$ the remaining power is $1/9$. No bound for the full differentiated slope at this last pair follows at equality.
4. Dividing the squared observation of $\lambda q$ by $\lambda$ gives $\lambda^{1-2\gamma}=\lambda^{-\rho}$. The constant count costs $d^\rho$. In the excess term one retains $\lambda^{-2\Delta}\log(1+\lambda d)\lesssim\Delta^{-1}d^{2\Delta}$ before sequence Hölder. The estimate (12.15) on a subset of outputs uses the entire $X=\mathcal I(q,K)$ on its right. On all outputs use $\ell^2\subset\ell^6$, then absorb $X/2$. The resulting power is $3\rho=1+6\Delta$. From either face take the slope and mass on the same moving interval until both improve by a factor two. Smooth higher bounds ensure continuity only. Rerun from the original face on the whole of $J$ for all restrictions.
5. The two smallness conditions have distinct uses. The remainder on the full interval is at most $C c^6$ for $e_{\rm in}\le c\sqrt\Delta$. Dividing it by the quadratic term costs at most $C\Delta^{-3} e_{\rm in}^4$. The L51-02 scalar arrays explain why the latter expression cannot simply be dropped at the first threshold on the strength of the positive estimates. They give no exact graph obstruction.
6. At equality the excess count is paired with $(\sqrt{1+j}\,C_j)_j$ in $\ell^6$. The convolution in (12.16) has exponential margin at least $1/12$. The referee's compatible horizontal single band with zero displacement and velocity $\epsilon 2^{-l/6}\psi(2^l x)$ has trace cost comparable to $\epsilon$ at $r=5/3$, but weighted cost at least $c\epsilon\sqrt{1+l}$. Hence that step cannot use a uniform unweighted trace bound. The conditional estimates (12.7), (12.10) and (12.13) retain their role for short comparisons. The weighted theorem stays outside the paper.

## First remaining step

[L52](L52.md) must give a common lower threshold for all integer orders and the exact smooth evolution. For $s_0\in K$ the first estimate to supply for $m\ge2$ is
$$
 \sup_{t\in K}\|q(t)\|_{\dot H^m}\lesssim_m
 e^{C_m\mathcal I(q,K)}\|q(s_0)\|_{\dot H^m}.
$$
A cutoff solution cannot be used as the exact graph in Proposition 29. The common interval of the main theorem remains unproved in the partial paper.

## Review record

The submitted and final TeX inputs agree. Edition 10 has sixteen TeX inputs, source prefix 75D78AB26A70, 2519 formulas, 282 labels and seven bibliography entries. Native layout, global audit and external review remain pending.

| Input | Locator | SHA-256 prefix |
|---|---|---|
| [Transfer](L50-04-result.md) | §11 | 184FA8DFFD19 |
| [Count](L25-04-result.md) | Count, observations and mass | E2A2B4F038B6 |
| [Composition](L36-05-result.md) | Thresholds and uses | 896141FDB35D |
| [Partition](L51-01-partition.md) | (1)–(11) | E54F0A40ACD6 |
| [Summation](L51-02-mass.md) | (1)–(8) | E63FF743AB89 |
| [Article referee](L51-03-article.md) | §12 and overview | E7A1E232D2F7 |
| [Submission](../review/2026-12-27-publication-10-submitted/sections/counting.tex) | (12.1)–(12.16) | 740662B9B540 |
| [Introduction](../review/2026-12-27-publication-10-final/sections/introduction.tex) | Overview and scope | 91E838CE4205 |
| [Reading copy](../review/2026-12-27-publication-10.html) | Offline MathML | 00478C3AE9A3 |
