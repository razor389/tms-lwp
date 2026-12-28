# L57-03 · Article review of §18 and the closing scope of §1

27 December 2026

**Verdict.** Supported under the stated inputs. I find no unsupported line in the two lemmas or the proposition of §18, or in the closing scope statement in §1. The first further assertion without a proof here is continuous dependence for the physical data in theorem.tex, lines 75–76. The article explicitly defers this assertion, the local flow, persistence and the continuation criterion in introduction.tex, lines 214–218.

I reviewed the frozen article in `review/2026-12-27-publication-16-submitted/`. Section file names below are relative to `sections/`. The mathematical inputs are the earlier article results at their stated hypotheses and elementary analysis. I used the shared style for notation. This is a specialist review of the assembly and the stated scope, with no independent verdict on earlier proofs.

## Claims and dependencies

For real data as in theorem.tex, lines 49–74, take $8/3<s<\infty$, $a=s-1$, $r=\min(a,7/4)$, $\Delta=r-5/3>0$, $\rho=2r-3$. The bound $\|G\|_{H^r}\le M$ and margin $Q(G)\ge q_0>0$ must give one $R_*>0$ for every such datum. The proposition in assembly.tex, lines 9–31, covers every dyadic $0<R\le R_*$ on $J=[-R/2,R/2]$ and every positive length closed $K\subseteq J$. Estimate constants can depend on $M,q_0,r$ and fixed profiles, and on the displayed high order where indicated. The assertion of uniqueness includes the local class in theorem.tex, lines 78–83 and 94–97.

### Compatible traces and the common time

**Lattice lemma supported** (assembly.tex, lines 35–108). The continuous gradient of $\phi_0$ makes the centered primitive legitimate. In cones.tex, lines 191–235, the estimate on a single slice uses only the slope and its spatial primitive. Thus it applies to the initial data before evolution. With $p_i=G(Ri)$ the center error is zero. The small factor is $R^{r-3/2}$ since $r>3/2$. The low Fourier integral in that estimate uses $\int_0^1 \lambda^{4-2r}\,d\lambda<\infty$, and the high frequency evaluation needs $r>3/2$.

For $W_l=P_lW$, take $\ell_i^2L^2$ after translation and cutoff. Bounded overlap costs $C\|W_l\|_2$, or $C_d2^{dl}\|W_l\|_2$ for $d$ derivatives. On projecting to $j$ the multiplier bound is the lesser of the undifferentiated bound and the one with $2^{-dj}$ on an annulus. Hence the weighted sequence is bounded by convolution with $\omega_{b,d}$ in assembly.tex, lines 81–84, for $0<b<d$. This includes the low ball by the first bound. The cutoff equal to one near $\overline B_3$ gives $\ell^2$ control of the local suprema by $b>3/2$. In $H_i\partial_y\chi_*$ the undifferentiated primitive costs at most six times the local supremum and the highest differentiated term uses $\lceil b\rceil-1\le b$ derivatives of $V'$. This works at arbitrary finite $a$. Scaling gives
$$
 A_b(\mathbb Z^3)\lesssim_b R^{-3/2}\|G\|_2+R^{b-3/2}\|G\|_{\dot H^b}
 =R^{b-3/2}D_b .
$$
The centered operations are linear at fixed $R$. The difference bound at this point concerns the physical traces before the plane-dependent chart.

**Slab construction supported** (assembly.tex, lines 110–176). The chart in geometry.tex, lines 34–65, gives $C_p$, $C_p^{-1}$ bounded for $|p|\le C(M+1)$, $Q_p\ge q_0$, with $0<c_1\le n_p\le1$. At fixed $x$, the derivative in $t$ is $n_p^{-1}(\partial_\sigma-\beta_p\cdot\partial_y)$, so the prescribed $v_i$ has the required velocity sign and is compatible. Compact support and $\partial_y f_{i,0}\in H^a$ supply the initial height ball. Choose $R_*\le1/2$ using only
$$
 C_0(M+1)R_*^{r-3/2}\le c\Delta^{3/4}.
$$
Since $0<\Delta\le1/12$, this implies the $c\sqrt{\Delta}$ condition of completion.tex, lines 11–15 and 190–219, and $\Delta^{-3}e_i^4\le c^4$. In particular neither $\|P_0\phi_0\|_2$ nor a higher norm enters the time.

The pullback has $t=n_p\sigma$, $d_X\phi^{(i)}=p_i+C_p^T q^{(i)}\circ C_p$. In the weak equation the test gradient contributes $R^{-1}C_p^T$, while $d\tau\,dz=R^4(\det C_p)^{-1}dt\,dx$. Multiplying by $\sqrt Q$ gives $R^4\sqrt{Q/Q_p}\,dt\,dx$ for graph volume. The initial height and velocity agree with the data on $B(z_i,2R)$, and the solution has $Q\ge3Q_{p_i}/4$.

For a point in two regions, choose the base radius strictly between $|\tau|$ and $\min_{l=i,i'}(2R-|z-z_l|)$. Both graphs have local $H^r$ slopes, admit the traces of traces.tex, lines 7–19, and solve on a neighborhood of this cone relative to time faces. The proposition in cones.tex, lines 11–24, applies with either sign and fixes the slope. The common base heights remove the additive constant. The cover is locally finite with covering radius $\sqrt3 R/2<3R/2$. On each compact subcylinder the glued slope inherits local $H^r$ bounds by a finite smooth partition. Consequently the same cone proposition compares it to any stated competitor of local order $5/3$, on a cone with base radius greater than the elapsed time. This includes both faces and needs no bound for $\mathcal I$ on the competitor.

### Summation and regularity

**Synthesis lemma supported** (assembly.tex, lines 180–243). Write $R=2^{-k}$ and take an even $d>b>0$. Use $Y=L^{p_t}_K L^{p_x}$ for $(p_t,p_x)=(\infty,2),(2,\infty)$. For one input block $l$ set $\alpha=1/p_t+3/p_x$. Before projection the individual localized products cost $CR^\alpha B_l$ in $\ell_i^2Y$. Their sum costs the same by pointwise overlap and
$$
 \left\|\left(\sum_i f_i^2\right)^{1/2}\right\|_{L^{p_t}}
 \le \left(\sum_i\|f_i\|_{L^{p_t}}^2\right)^{1/2},\qquad p_t=2,\infty ,
$$
where $f_i$ are spatial norms. A constant row costs $(|K|/R)^{1/p_t}|p_i|$ at $l=0$ using the spatial cutoff. Only after overlap apply $P_j$. For $j>k+l$ move $d$ derivatives onto the products using the annular inverse Laplacian power. Either bound, for the sum and for the square sum of separate norms, has weighted factor
$$
 2^{bj}R^\alpha\min(1,2^{d(k+l-j)})
 =R^{\alpha-b}2^{bl}\omega_{b,d}(j-k-l).
$$
At $j=0$ only the undifferentiated estimate is used. The $\ell^1$ kernel acts uniformly on the zero-extended $\ell^2$ sequence after the shift. Also $\sum_l B_l<\infty$ by $b>0$. This justifies reconstruction after cutoff and convergence on exhausting the cells by the same estimate on omitted indices.

**Physical estimates and regularity supported** (assembly.tex, lines 249–342). The shift contributes $+(D_p\beta_p)\cdot\partial_x$ in $\partial_\sigma$, and the spatial change has Jacobian $\det D_p$. The two spatial decompositions have bounded index separation including the ball since $\xi_y=D_p^T\xi_x$. Each input block can therefore be measured in its own time norm before the finite sums. Translation is isometric at fixed time and strongly continuous on each Sobolev space. The observation estimate costs the bounded factor $n_p^{-1}$ on $K_i=n_p K/R$.

Every partition support lies strictly inside agreement since $5/4<3/2$. Derivatives of the partition cancel against the common slope in the full sum. For partial sums the derivative family is estimated separately. In $(\infty,2)$ the two factors are $R^{3/2-b}$ and $R^{-1}R^{3/2-(b-1)}$, equal as required. Both orders are positive. In $(2,\infty)$ at $1/2$ the factor is one. For $H=|K|/R\le1$ the observation from completion.tex, lines 201–209, gives
$$
 n_p^{-1}\mathcal I(q^{(i)},K_i)
 \lesssim H^\rho e_i^2\left(n_p^{\rho-1}
       +c^4 n_p^{6\Delta}H^{2/3+4\Delta}\right).
$$
This uses $1+6\Delta-\rho=2/3+4\Delta$ and includes intervals crossing zero. The plane costs $H|p_i|^2\le H^\rho|p_i|^2$. Summing gives $H^\rho R^{2r-3}D_r^2=|K|^\rho D_r^2$ up to the allowed constants.

Tails in the energy estimate vanish uniformly in $H^a$ and $H^{a-1}$ for the respective families. The full limit of the second family is the distributional derivative by the partition identity, giving $P\in C H^a\cap C^1 H^{a-1}$ including one-sided traces. Integrating the velocity from $\phi_0$ fixes the height in $C^1H^a$ and controls its ball. The continuous gradient gives $C H^{a+1}$ and $2^j\|P_j\phi\|_2\le2\|P_jP'\|_2$ for $j\ge1$. At $R=R_*$, $D_b\le(1+R_*^{-b})\|G\|_{H^b}$ and $r\le a$. These imply both orders of the estimates in theorem.tex, lines 65–74.

## Stress tests

- With $\phi_0=0$, $\phi_1=\varepsilon R^{r-3/2}\psi(z/R)$ for nonzero real $\psi\in C_c^\infty(B_{1/2})$ vanishing at zero, $\|G\|_{\dot H^r}$ is independent of $R$ and $\|E_0\|_{H^r}\simeq\varepsilon R^{r-3/2}$. Small fixed $\varepsilon$ preserves a margin of $1/2$. This attains the radius power even as higher norms grow.
- For $\phi_0=0$ and $\phi_1=\varepsilon \lambda_0^{-3/2}\psi(z/\lambda_0)$ with a fixed smooth compact bump equal to one on $B_1$ and $\lambda_0\gg1$, interior planes alone give $A_b\gtrsim\varepsilon R^{-3/2}$ while $\|G\|_{\dot H^b}\simeq\varepsilon \lambda_0^{-b}$. The $L^2$ term is essential for this lattice estimate. The data again have margin at least $1/2$ for small $\varepsilon$.
- For $N_*$ nonoverlapping unit-height time bursts, $\sum_j\sup_t|f_j(t)|^2=N_*$ while $\sup_t\sum_j|f_j(t)|^2=1$. The proof bounds the sum of the separate suprema by using the same order on the input. This tests the inequality order alone.
- On a tilted plane take $\kappa=C_p^T(-1,\omega)$, $|\omega|=1$, $A=m^{-1}(p,\kappa)$ and $\phi=p\cdot X+\varepsilon f(\kappa\cdot X)$ with $f$ smooth bounded with bounded derivatives. The inverse metric in geometry.tex, lines 21–23 and 38–48, gives $m^{-1}(\kappa,\kappa)=A^2/Q_p$. For $v=\varepsilon f'$ we get $Q=Q_p(1+vA/Q_p)^2$ and the contraction of the physical flux with $\kappa$ equals $A/\sqrt{Q_p}$ when $1+vA/Q_p>0$. Thus the divergence vanishes. The phase derivative is $-n_p+\omega\cdot D_p\beta_p$, testing the shift. Take small $p,\varepsilon$ with $p_0p'\ne0$ and cut off both initial traces by a fixed bump equal to one on $B_2$ and supported in $B_3$. The cutoff slopes cost $O(|p|+\varepsilon)$ in $H^r$ and have margin at least $1/2$. At fixed $r$ one may make them small enough for completion at the zero plane. The cone proposition gives the exact local wave on $|z|\le2-|\tau|$ for $|\tau|\le1/2$ in both directions.

## Scope test

There is no repair required in the reviewed implications. For the first deferred assertion, a concrete test is to fix $R$ and one cell and let $G_n\to G$ in $H^a$ with $p_i^{(n)}\to p_i$. Check convergence of the pulled-back perturbations $U_i^{(n)}\to U_i$ in $X_a$, of the full derivatives in $X_{a-1}$, and $\mathcal I(U_i^{(n)}-U_i,J/R)\to0$. The fixed-plane continuity statement in completion.tex, lines 190–219, alone does not address a moving plane. The estimates on omitted cells in assembly.tex, lines 291–321, and the linear trace difference estimate give uniform tails for such a sequence. This test concerns the later continuity assertion only.

## SHA256 of the submission

The first 22 paths are relative to the frozen article. The style path is relative to the subproject. Digests use the raw file bytes.

| File | SHA256 |
| --- | --- |
| main.tex | 194492AD19B51A7FAA219E48BCE9DFB4FF3B151335CF1DBB0E7798CBCCEE4395 |
| references.tex | 8A60E3F5EC123C01BEB0AC3C776070A633A9C88B291AD20FD6949343D80584E0 |
| sections/assembly.tex | 93D1647589AA722B6B587AA895BA0C0510A25FA0F692E1DB8DA77AA3484BDC31 |
| sections/comparison.tex | 19407752ACB024358FF52361C7BC60EDA18277A39FBFA432448E99E763D5A90D |
| sections/completion.tex | 61C5D58601873A634003940E82D807CFD863CE0D5A2A02EB99B240BC70F832B6 |
| sections/cones.tex | 000FA001E00BC235777CD962EC9F7A33F0D88B1D1506600A515D762775CDF9F9 |
| sections/counting.tex | 740662B9B540B3206A293E6FD5D117EB0E451A1D50A03871DC0193E640C5AAA6 |
| sections/dispersion.tex | 6EC186B244487A32A000A658F0E44891E7530229E7BBF1B348C6C87B1E97F23E |
| sections/energy.tex | 64824FCC7B0689E2A6D83305E36BB3A06B30EA88AB387385FD60EC0198E9A15A |
| sections/geometry.tex | 13622645D6242A7455BA0A327CA405A9AAA0D4B455EBDF43A0B345541A9A6596 |
| sections/introduction.tex | 74CA6B80E26A1A1A3D8B92730706D44888D9A2C85A715F009E0F85AF8ED20E89 |
| sections/operators.tex | 399F9EAFDD490D76B80B4388A11D02298D6B6E64D0443C362E1180435E916DBE |
| sections/propagation.tex | 45392886B5482E7221304B1301B251859432B79A8C92C3499C1AA18DEADAC8F6 |
| sections/rays.tex | BCADC91BEE7B64FC6390B3408F0D78A43C932826E74746F2EF0C29D20C090B77 |
| sections/reconstruction.tex | 49DC7541BDA3ABCC341A08F514CEA27F4C600031BEBF4C3BF44216A98D775C29 |
| sections/short.tex | E49073CD95F25A0D868E16F9D634CF2B81D1DD516014D35C02EE46BB45E5D8AD |
| sections/smooth.tex | 98B7E6FD008C403C1DF9058A04BF7F12148C609ED67A663691FD1EF3440E8F36 |
| sections/sources.tex | F56409F9D2C002F9A96A6D311FF1BB7F76259C1EA343E0382B8FD8D294E517E8 |
| sections/theorem.tex | 7BA10FD038443A8B655A84C0C338331F445CF6FDA581F947D3665A1CFB7576FF |
| sections/traces.tex | 651A0D6CA84714419324AA1BEB1823F8B0DA3C630DC177E7600C29D88F2F89B6 |
| sections/transfer.tex | 5B2DAD19D7183FDFA86AA3ABC11EE41F90B836356F8906D777E6A8EF95E64CCD |
| sections/waves.tex | 5A7BA2934920B33768384B244D898C97BA36753DA349BCD5705078C645662C81 |
| ../tex/krs.sty | 96D39B73944DF059CA36D66E46D170D6D7564A3B3A6DCBE2F4E1A8B660B305F0 |
