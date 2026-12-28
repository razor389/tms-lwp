# L43-03b · Correction review of §4

26 December 2026

**Verdict.** Supported for the revised scope, both acceleration bounds and the identification of the limits. I derived the needed hypotheses from the article before comparing the submitted text and the first objection in L43-03. No open point remains in this assignment.

SHA-256 of the reviewed files

- publication/sections/sources.tex
  F56409F9D2C002F9A96A6D311FF1BB7F76259C1EA343E0382B8FD8D294E517E8
- review/2026-12-26-publication-02-submitted/sections/sources.tex
  9E98DD24708F29902EB629890EC19B0F3B20169914B0C639A3EA0945588535A5
- work/L43-03-article.md
  1F6AA8DF8F3B071B1A019A9366CF9F877ACEE7C8A1F35B2F9DE4E0D4C2E234AC

**Scope.** The submitted lines 11–12 cite a regularity display. The exactness clause in geometry.tex 156–168 ends at §3. The first unsupported step under the display alone is differentiating the solved evolution at submitted line 51 to obtain line 33. Indeed take $p=0$, $J=[0,1]$, $F=\epsilon(t-1/2)^3\psi(x)$ with nonzero real Schwartz $\psi$ supported in Fourier space inside the unit ball. For small $\epsilon$ this is timelike and satisfies the display. At $1/2$ both $q$ and $\partial_t q$ vanish but $\partial_t^2s_0=(6\epsilon\psi,0)$, contradicting both bounds. Revised lines 11–19 require a smooth exact graph, excluding this test.

**Acceleration (29–119).** In the fixed plane chart, closedness and $H^{\alpha\beta}\partial_\alpha q_\beta=0$ give $\partial_t q=A^i(q)\partial_i q$ (geometry.tex 34–65, 92–115). Moving $\partial_i$ outside $A^i\partial_i\partial_t q$ gives the ordered product $A^i A^h$ and the negative term in $\mathcal R$. The positive term comes from $\partial_t A^i$. The divergence costs $CM\Lambda_j$ by geometry.tex 248–261 with $A^i A^h$ as coefficient. Spatial Bernstein gives this cost also for mixed derivatives.

Use $f_k$ of line 71 and order the two spatial inputs of the residual by $n\le k$, in either placement. For $k\le j$ use $\Lambda_j^2$ and (73–78). For $k>j$, putting the kernel and higher block derivative in $L^2(dx)$ costs at most
$$
 C M^{3/2}\sum_{k>j}\mu_k^{-\gamma} f_k
             \sum_{n\le k}\mu_n d_n
 \lesssim M^{3/2-\delta}E_t B
$$
since the inner sum is $O(\sqrt{\mu_k}B)$. Alternatively, for $E_t>0$ split at $K=M^{3/2}E_t^{-3}$. For $\mu_n\le K$ the inner sum costs at most $\min(K,\mu_k)\Lambda_j/M$. Geometric summation using $\gamma\ge2/3$ gives $CM^{1/2}E_t K^{1/3}\Lambda_j=CM\Lambda_j$. For both inputs above $K$, two $L^2$ factors cost $CM^3 E_t^2K^{-4/3}=CM E_t^6$. This includes $M=1$, uniformly for $5/3\le r\le7/4$ and the stated plane family. The zero slice follows from the evolution.

**Limits (123–188, 285–289).** Closedness survives spatial truncation. The connection uses $\partial_t s_j=\mathsf S_j\partial_t q$, whereas $V^{[j]}=A^i(s_j)\partial_i s_j$ tends to $\partial_t q$ by the untruncated equation. Thus $\Theta^{[j]}\to a_q\partial q=\Theta$. Smooth frame convergence gives $K_j\to\mathbf D e$ and $w^{[j]}\to w$. In the scalar derivative both frame terms survive. Codazzi removes the tensor derivative in the curl and minimality gives its vanishing contraction (geometry.tex 124–133, energy.tex 153–160). This identifies $\mathcal F$ for either density. On each fixed smooth graph, geometry.tex 342–353 gives bounded $B$ and rapid decay of $\sup_J\beta_j$, so the full brackets at 177–185 yield absolute summability through one derivative in $C(J,L^2_x)$ by summing $(1+\mu_j)(1+\sup_J B^2)\sup_J\beta_j$. This step uses higher norms only for convergence.
