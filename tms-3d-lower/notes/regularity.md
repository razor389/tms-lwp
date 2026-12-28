# Regularity restrictions

Write $s=2+\gamma$. Keep the optical weight $\sigma$ independent of
$\gamma$. The [parent calculation](../../work/M1-02.md) supplies the
following diagnostics for comparison. Recheck their hypotheses in
each new application.

| Estimate or test | Condition or power | Scope |
|---|---|---|
| Slope scaling | $s=5/2$ | Scaling reference only |
| Slope embedding | $H^{1+\gamma}(\mathbb R^3)\subset L^\infty$ for $\gamma>1/2$ | Small coefficient ball |
| Two nonzero Hessian directions | $\|\mathbf R_{1212}(0)\|_2\simeq_f\eta^2\lambda^{3/2-2\gamma}$ | Fixed-slice obstruction to the old $H^1_x$ connection bound below $\gamma=3/4$ |
| Old short intervals | $\beta=1/(1+\sigma)$ and $\alpha=(1-\sigma)/(1+\sigma)$ | Coarse scale $\lambda^\beta$, interval budget $\lambda^{-\alpha}$ |
| Old absolute summations | $\gamma>\max(\sigma+\alpha/2,2/3+\alpha/3)$ | Conditional on retaining the annular gain, including the strict inequalities |
| L0 frame and source | Uniform for $2/3\le\gamma\le3/4$ | [Audited](../work/L0-03-audit.md) on given graphs, including the time derivative and fixed translations |
| L1 current and reconstruction | Uniform for $2/3\le\gamma\le3/4$ | [Audited](../work/L1-03-audit.md). The geometric commutator gain $\gamma-1/2$ is sharp. |
| L2 propagation | $2/3\le\gamma\le3/4$, all frequencies | [Audited](../work/L2-03-audit.md) on a given smooth graph. The cost is $C e^{C\mathcal I(J)}$. |
| L3 coarse graph and phase | $2/3\le\gamma\le3/4$, including the ball | [Audited](../work/L3-03-audit.md) on one interval. The integrated defects allow $\Lambda_k/\sqrt M$. |
| L4 fixed-time comparison | $2/3\le\gamma\le3/4$, $M(1+M d_I)\le C_0\lambda$ | [Audited](../work/L4-03-audit.md) on the variable L3 scales, with smooth input. |
| M0.B, one-interval observation | $\lambda^{-1/6}\sqrt{1+j}$ at $8/3$ | [Exact test](../work/M0-01-slope.md) and [review](../work/M0-02-audit.md). For the smooth sum see [A-23](../work/M0.A-23-result.md). |
| L5 scalar dispersion | $2/3\le\gamma\le3/4$, including both endpoints | [Audited](../work/L5-03-audit.md) with smooth radial input for the full corrected phase on one interval. |
| M0.A and C, signed product | At $8/3$ and $d=\lambda^{-1/3}$, (M0.2) fails | [Flat test](../work/M0-04-flat.md), [graph examples](../work/M0-06-result.md) and [audit](../work/M0-05-audit.md). Whole-graph bounds remain open. |
| L6 one-forms and Codazzi columns | $2/3\le\gamma\le3/4$ under additional small $\mathcal I(I)$ | [Audited](../work/L6-03-audit.md) on one interval, with $D_j(K)$ for the actual fields. |
| L7 interval count | $\gamma>\sigma+\alpha/2$, hence all $\gamma>2/3$ in range at $\sigma=1/2$ | [Audited](../work/L7-03-audit.md) on given smooth graphs from either face. |
| M0.B, weighted equality | $\gamma=\sigma+\alpha/2$, $r_\sigma=2/(1-\beta)$ | [Weighted estimate](../work/L7-04-result.md) and [adaptive count](../work/L7-02-endpoint.md). For the further unweighted smooth estimate see [A-23](../work/M0.A-23-result.md). |
| M0.3, Jacobi source and pairing | $h^{2\gamma-1}$, $2/3\le\gamma\le3/4$, small $E$ and $\mathcal I(K)\le1$ | [Audited](../work/M0-08-audit.md) on the same smooth graph. The time power is attained. |
| L8 higher energy | $2/3\le\gamma\le3/4$, one smallness threshold for all integer orders | [Audited](../work/L8-03-audit.md). Exact mixed cubic needed at $m=4$. |
| L9 smooth construction | Local $c_* /(1+\|q^{\rm in}\|_{H^3})$, then $[-1,1]$ by L7–L8 | [Audited](../work/L9-03-audit.md) near an admissible plane. |
| L9 smooth comparison | $L^2$ Lipschitz bound, $X_a$ for every $a>0$ | [Global and physical ball estimates](../work/L9-04-result.md) in the strict or weighted class. |
| M0.B1 restricted equality | $h^{1/3}$ under exclusion of significant initial chains | [Audited](../work/M0.B1-03-audit.md) including any fixed number of initial annuli. |
| L10 rough flow near a plane | $s>8/3$ in $X_{s-1}$ for the slope, additional $Z$ at equality | [Audited](../work/L10-03-audit.md), including local cone agreement and strong mass convergence. |
| L11 physical patching | $R^{2a-3}$ for the homogeneous squared norm, $R^{-3}$ for the squared ball bound in unit coordinates | [Audited](../work/L11-03-audit.md) for $s>8/3$ and separately with $Z$ at equality. |
| L12 full proof audit | $e\le c(\gamma-2/3)^{3/4}$ suffices through all higher orders and restarts | [Reviewed](../work/L12-04-audit.md) in the strict range. |
| L13 frame manuscript | Connection $O(B^2)$ including time and absolute tail $O(B B_{>l})$ | [Reviewed](../work/L13-04-result.md) on smooth graphs for $2/3\le\gamma\le3/4$. |
| L14 differentiated sources | $B^2\alpha_j$ spatially and $B^2\beta_j$ in the full bracket | [Audited](../work/L14-03-audit.md) with [exact necessity test](../work/L14-03c-check.md) and [sharper mixed bound](../work/L14-04-result.md). |
| L15 translations | Sharp uniform cost $\theta/\sqrt{1-\gamma-\nu_+}+\theta^{\gamma-\nu_-}/\sqrt{\gamma-\nu_-}$ for the integrated differences | [Reviewed](../work/L15-04-result.md) with a [fixed-weight criterion](../work/L15-03c-column.md). Both zero gaps are allowed on slices. |
| L16 one-form current | One finite trace gives strong continuity. Both face error and excess in slope growth have sharp order $E(|p|+E)$. | [Reviewed](../work/L16-04-result.md) with [supplement](../work/L16-03b-slope.md). |
| L17 reconstruction | Closed weight range and sharp uniform gain $\gamma-1/2$. At $p=0$ and $\omega_j=\mu_j^{-\gamma}$ actual inputs gain $2\gamma-1$. | [Reviewed](../work/L17-04-result.md). The absolute source loses sharply half a derivative at $p=0$. |
| L18 projected chord | Quadratic derivative scale, mean correction $O(E^2)$, half-interval energy without small mass | [Reviewed](../work/L18-04-result.md). The full coordinate kernel has sharp scaled size $\delta_p$. |
| L19 flat comparison | Propagation costs $C\exp(C\mathcal I/\kappa)$ for $\kappa=\min(1-\gamma-\nu_+,\gamma-\nu_-)>0$. | [Reviewed](../work/L19-04-result.md). The positive sum has sharp uniform cost $1/\kappa$. Its fixed-weight criterion is (4). |
| L20 coarse graph and rays | Small $E,D$ suffice. The sharp additive term in the third time derivative is $O(E^6 M)$. | [Reviewed](../work/L20-04-result.md). The term vanishes for $\ell_0=0$. |
| L21 corrected phase | Fixed-time comparison with no upper bound on $\lambda/M$ and $M(1+Md)\le C_0\lambda$ | [Reviewed](../work/L21-04-result.md). Nine amplitude derivatives and ten on the smooth profile suffice. |
| L22 wave and trace | Small $E,D$ and $M(1+Md)\le C_0\lambda$. The smooth plateau covers both sharp data edges. | [Reviewed](../work/L22-04-result.md). Errors $C_\vartheta(E+D)$ for the trace product and $C_\vartheta(D+(\lambda/M)\mathcal J)$ in $L^1_I L^2_x$. |
| L23 observation | Surface area $O(\nu/S_0)$ for $\nu\ge\lambda^{-1}$ with bounded $G^2\mathcal V$. | [Reviewed](../work/L23-04-result.md). Arbitrary finite positive measures, sharp logarithm and failure without a forcing restriction. |
| L24 transfer | Both observation norms for projected one-forms and $V_j$ with small $E,D,\mathcal V,\mathcal I(I)$. | [Reviewed](../work/L24-04-result.md). Low subtraction is needed for the cell argument above time exponent three. |
| L25 mass | Count, positive sum and simultaneous improvement from either face. | [Reviewed](../work/L25-04-result.md). For $\sigma=1/2$ the strict mass and uniform quadratic thresholds have powers $1/2,3/4$ of the gap. |
| L26 higher energy | All integer orders under one lower norm threshold, including mixed cubics. | [Reviewed](../work/L26-04-result.md). The time power $2\gamma-1$ is attained. |
| L27 smooth construction | The solution rate for real $a>0$ gains one cutoff power over the residual at $a\ge1$. Restart works under the L26 §7 hypotheses. | [Reviewed](../work/L27-04-result.md). The local comparison uses spatial Lipschitz integrals. |
| L28 Jacobi forcing | $\mathcal I(K)\le1$ on a closed subinterval gives a sharp $h^{2\gamma-1}$ in the source and absolute work, down to $\gamma=2/3$. | [Reviewed](../work/L28-04-result.md). A normal $L^6_x$ representative is necessary. The potential alone remains open. |
| L29 smooth comparison | $L^2$ and $\dot H^{-1}$ for differences at one plane. Separate block suprema for every $a>-1$. | [Reviewed](../work/L29-04-result.md). The source costs $O_{\rm pair}(\delta^2)$. The tail sum at $-1$ remains open. |
| L30 physical balls | Speed one and a linear time cost for the height increment. The uniform comparison allows different planes. | [Reviewed](../work/L30-04-result.md). The signed pointwise Grönwall coefficient can diverge. |
| L31 strong completion | Uniform normalized tails for every finite $a\ge5/3$, using $Z$ at equality. Sharp time factors (3). | [Reviewed](../work/L31-04-result.md). Comparison for constructed limits. |
| L32 rough paths | Residual cost $2^{-j(2\gamma-1/2)}$ in $L^2$ and $2^{-11j/6}$ in $\dot H^{-1}$. | [Reviewed](../work/L32-04-result.md). Unweighted $C H^{5/3}$ competitors on one plane. |
| L33 local comparison | Sharp $R^{r-3/2}$ with a shifted output weight at equality. Local agreement for equal traces uses only the reference block supremum. | [Reviewed](../work/L33-04-result.md). For unequal traces use both local $A_r$ bounds. |
| L34 physical solutions | Common radius at the lower order. The sharp time power at weighted equality is $|K|^{1/3}/(1+\log_2(1/|K|))$ for the squared mass norm. | [Reviewed](../work/L34-04-result.md). Only intervals. The exchanged weighted cell sum fails. |
| L35 physical flow | Plane changes cost one spatial derivative in $L^2$. The physical flow is continuous in the sharp interval norms. | [Reviewed](../work/L35-04-result.md). The time-slice state map fails uniform continuity even on small balls. The top interval observation has threshold $a=2$ for this failure. |
| L36 standalone composition | $c\sqrt\Delta$ suffices at strict order for comparison. $c\Delta^{3/4}$ gives a uniform quadratic bound. At equality include $Z$. | [Reviewed](../work/L36-05-result.md). The one-scale restart supplies a local lower bound at finite ends with fixed pointwise bounds. |
| L37 physical theorem and local concentration | Unit extension norm on the exact physical ball $B_d(x_*)$ modulo constants. The lower bound on containing balls gains $(H/d)^\rho$ under point bounds at $x_*$. | [Reviewed](../work/L37-04-result.md). At equality keep weighted $\ell^6$, even locally. |
| L38 stability on one plane | The strict $X_{r-1}$ estimate costs one derivative and has uniform constants at the lower threshold. At equality the variation may use the weighted sixth norm. | [Reviewed](../work/L38-04-result.md). Unrestricted $H^{2/3}$ input at equality is open. |
| L39 physical stability | The lower-norm comparison at $r-1$ holds on the physical interval. At equality keep the weight or the weaker inputs of (2). | [Reviewed](../work/L39-04-result.md). The loss and the order of the logarithmic costs are sharp. |
| L40 higher comparison | $s>11/4$, $X_{s-2}$ slopes on the lower interval, linear higher factor times $B^{1/2}_{2,1}$ variation. | [Reviewed](../work/L40-04-result.md). Both the power on higher data and the lower Besov index are sharp. |
| L41 higher supplement | Further tests of (L41.1) are outside the strict paper. | [Deferred](../work/L41.md). |
| L42 article §§1–3 | Strict data, lower slope order $5/3<r\le7/4$, competitor $H^{5/3}$ locally. The full connection and the two slice energies apply on the smooth class down to $r=5/3$. | [Integrated text](../publication/main.tex) and [review](../work/L42-04-result.md). The spacetime bootstrap still needs proof in this text. |
| L43 article §4 | Smooth exact graph, $\gamma\ge2/3$, both density conventions. Displacement sum needs positive weight gaps. | [Reviewed](../work/L43-04-result.md). The full bracket uses $\beta_j$ even when $\alpha_j=0$. |
| L44 article §5 | $0\le\nu_+\le1-\gamma$, $0\le\nu_-\le\gamma$ with both equalities, keeping the initial ball. | [Reviewed](../work/L44-03-result.md). Spatial estimates only. |
| L45 article §6 | $2/3\le\gamma\le3/4$, positive $\kappa$, sufficiently small $E$ depending on $\kappa$. | [Reviewed](../work/L45-04-result.md). No integrated mass improvement assumed. |
| L46 article §7 | $M=2^k$ including the ball, $D^2=M\lvert I\rvert\mathcal J_k(I)$ small for the rays. | [Reviewed](../work/L46-04-result.md). Retain mean curvature, both signs and the exceptional time jet. |
| L47 article §8 | $\lambda\ge\max(2,M)$, $M\mathcal P_M\le C_0\lambda$, $E,D$ small. | [Reviewed](../work/L47-04-result.md). Full output, nine amplitude and ten smooth profile derivatives. |
| L48 article §9 | Same parameters with $\eta_*=C_\vartheta(E+D)\le\min(1,b_0)^2$ for the lift. | [Reviewed](../work/L48-04-result.md). Arbitrary trace, full complement and integrated wave error. |
| L49 article §10 | As in §§7–9, also $(\lambda/M)\mathcal J\le C_1$. | [Reviewed](../work/L49-04-result.md). All five rows on Lebesgue subsets, full spatial output, logarithm at two. |
| L50 article §11 | Also small $E,D,\mathcal V,\mathcal I(q,I)$. | [Reviewed](../work/L50-04-result.md). Both closed halves, arbitrary input, measurable observation, scale condition (8.1), separate ball. |
| L51 article §12 | $5/3<r\le7/4$ for strict improvement on smooth exact solutions. | [L51](../work/L51-04-result.md). The common trace costs $c\sqrt\Delta$ for improvement and $c\Delta^{3/4}$ for the uniform quadratic conclusion. |
| L52 article §13 | All integer orders on exact smooth graphs, $5/3\le r\le7/4$. | [L52](../work/L52-04-result.md). Local existence from $H^\infty$ compatible traces. Common interval at the strict threshold using §12 and exact restart. |
| L53 article §14 | One smooth graph with $\mathcal I(q,K)\le1$ on a closed subinterval for the potential. Smooth small strict data on a common plane for paths. | [L53](../work/L53-04-result.md). Both time orientations, momentum duality, absolute triple sum, real-order and mass tails. |
| L54 article §15 | Strict perturbative data. Cone comparison can use two planes. Complete the solution map at one fixed plane. | [L54](../work/L54-04-result.md). Physical speed one. The tails for the normalized observations use a fixed strict gap and a family with uniformly vanishing trace tails. |
| L55 article §16 | Physical smoothing of small $H^{5/3}$ slopes and smooth compatible launches with small $R_j$ at one plane. | [L55](../work/L55-04-result.md). Negative residual of order $11/6$ including low returns. Uniform comparison on $(1+j)^{-1}$ and physical restart with a smaller trace radius. |
| L56 article §17 | Strict reference slope locally in $H^r$ for $5/3<r\le7/4$, competitor locally in $H^{5/3}$ on a compact physical cone. | [L56](../work/L56-04-result.md). Equal slopes propagate on the full cone and the height difference is constant. The comparison radius may depend on both graphs. |
| L57 article §18 | Physical data of Theorem 1. Choose a common radius from the lower order and margin only. | [L57](../work/L57-04-result.md). Existence, uniqueness and (1.5). All dyadic $R\le R_*$ and every closed time subinterval in (18.1). |
| L58 article §19 | Strict physical data with common lower bound on the margin and upper bound on the lower slope norm. | [Local pass](../work/L58-04-result.md). (19.1) at fixed planes, Lemma 50 with the original threshold, maximal flow and (1.6). |
| L59 joined proof | [Edition 17](../review/2026-12-27-publication-17.html) from Theorem 1 alone with the stated standard inputs. | [Internal pass](../work/L59-06-result.md). One-trace estimate (12.2), improvement and all joins through §19. |
| L60 skeptical review | Preset reciprocal list, $0<a\le3\gamma/7\le9/28$ and $11/6-\theta=1/30$ at $\theta=9/5$. | [Disposition](../work/L60-10-result.md). Interpolate before block summation. Choose the comparison duration after the amplification constant. |
| L61 reader copy | Reviewed strict theorem, edition 18. | [Offline checks](../work/L61-03-result.md) complete. Native typesetting untested. |
| M0.A aggregate | Selected fragments at $\gamma=2/3$, $H^2\lesssim 1+\nu d^{1/3}x^{2/3}$. | [A-03](../work/M0.A-03-result.md). One full loss in $m$ allowed at bounded remaining cost. [A-07 (4)](../work/M0.A-07-result.md) open for the weighted excess of one ordered path over separated rectangles. [D-127 (3)](../work/M0.D-127-result.md) gives the whole-interval alternative. [A-11 (2)](../work/M0.A-11-result.md) allows deleting all pairs incident to a fixed set of $O(n_j)$ children at baseline cost. [D-131 (10)–(13)](../work/M0.D-131-result.md) allow a fixed union at common-launch cost and retain the maps through its gaps. [A-15 (1)–(2), (5)–(6)](../work/M0.A-15-result.md) reduce exact ordered tails to one separated cut and isolate the conditions on intervening maps. [D-135 (7)](../work/M0.D-135-result.md) gives the improved marked price. |
| M0.D2 momentum | $X\asymp d$, $h\asymp m^{-1/4}d$, $\delta\asymp m^{1/4}X$. | [D-120](../work/M0.D-120-result.md). Residual error $O(Xm^{-5/8})$ plus signed high force. |
| M0.D2 curvature | $D=\lambda X$, $\max(2^k,2^b)>D/4$, $\lvert k-b\rvert\le\lceil\log_2m\rceil$ on this window. | [D-123](../work/M0.D-123-result.md) reduces the work to a signed Gauss term. [D-127 (2)](../work/M0.D-127-result.md) improves its positive bound to $C m^{-3/16}p_m^{1/8}\mathcal Y_j+o(\beta_0)$. [D-131 (2)](../work/M0.D-131-result.md) improves this to $C m^{-1/4}p_m\mathcal Y_j+o(\beta_0)$. [D-135 (6)](../work/M0.D-135-result.md) removes the leading logarithm on the full signed product. The remaining signed test (1) is open. |
| M0.D2 current | $R=m^{12}\nu^{-2}$, $\int_K(B^2+\lvert\dot\omega\rvert)\le2$. | [D-131 (4)–(7)](../work/M0.D-131-result.md) give $R^{4/5}$ in the generator square and $m^C\nu^{-1/10}$ per compatible curve. [A-15 (3)–(4)](../work/M0.A-15-result.md) include both sources and a separated sum with weak potentials. [D-135 (9), (11)](../work/M0.D-135-result.md) localize the charge or improve the radius exponent to $(11-\sqrt{13})/9$. The general weighted cut and cover are open. |
| M0.G | Same-source observation at equality. | [G-03 (3)](../work/M0.G-03-result.md) is equivalent up to strict absorption to the smooth mass rate. It retains $(t-r)\mathcal I([r,t])^2>hX^2/m^3$ on the actual translation. [D-127 (3), (5)](../work/M0.D-127-result.md) add a count restriction in a separate test and force repeated lower observations for large ratios. [A-11 (5)](../work/M0.A-11-result.md) puts them in tubes about one causal curve at each fixed depth. Both (6a) and (7) are open. [D-131 §7](../work/M0.D-131-result.md) gives a sufficient marked version of (7). [A-15 (9)–(10)](../work/M0.A-15-result.md) give a restricted equivalent test up to absorption on the gaps and quantified visits. [A-16](../work/M0.A-16-visits.md) tests the mixed terms. |
| M0.B1 length | Large $F_j$ requires $h\gtrsim_P F_j^{3/2}e^{-6}(1+j)^{-9/2}$. | [Reviewed](../work/M0.B1-06-result.md). Adaptive groups at selected crossings remain open. |
| M0.B1 fragments | $O(1+\nu(h^{1/3}+X)/m)$ overall on selected indices. A uniform sibling bound (3) would suffice. | [Reviewed](../work/M0.B1-09-result.md). No per-group mass gain assumed. |
| M0.B1 stability | For arbitrary variation bands, $T_j\lesssim C_*$ under chain exclusion or $T_j\lesssim1+(A^\#)^4$ on unit halves with $e(1+(A^\#)^2)\le c$. | [B1-12](../work/M0.B1-12-result.md). Each trace may pass either test. No general unweighted graph result. |
| M0.D2 mixed work and D3 | Sharp order-one comparison obstruction. Uniform exact scalar observation on one wider band would suffice. | [Reviewed](../work/M0.D-31-result.md). The scalar hypothesis on general pieces is open. |
| M0.D2 energy dual | Cross the cut with the compressed inverse stress and both roots. | [Reviewed](../work/M0.D-34-result.md). The joint observation norm is open. The earlier pointwise test fails for deep interior launches on planes. |
| M0.B2 and D1 paired inputs | The cubic correction and the time estimate give actual output, vertical comparison and signed forcing through $S_*\le C_*\nu^{7/12}$. | [B2 review result](../work/M0.B2-50-result.md) and [D1 scope](../work/M0.D-35-result.md). Only the specified mixed family. |
| M0.B2 and D1 prefix | Simultaneous control through $S_*\le C_*\nu^{3/5}$ on the same family. | [B2](../work/M0.B2-53-result.md) and [D1](../work/M0.D-53-time.md). The projected proof also closes the time estimate. |
| M0.B2 and D1 residuals | At $M\asymp\nu^2/m^2$ both separate projected errors can reach $\lambda\sqrt m$. | [Reviewed](../work/M0.B2-56-result.md) with (3) correcting the sample. |
| M0.B2 and D1 joint observation | The cut costs $O(\lambda^2)$ on the smooth spatially tilted class of B2-59 (1). | [B2](../work/M0.B2-59-result.md) and [D1](../work/M0.D-62-transfer.md). Uniform selected cuts remain open. |
| M0.B2 and D1 trace change | Local $L^2$ size $\lesssim\nu^{-7/2}m^{-6}\sigma_*^{-3}$ with a smooth reference gives $O(\lambda^2(1+m/\sigma_*))$. | [B2](../work/M0.B2-62-result.md) and [D1](../work/M0.D-66-transfer.md). Global smallness excludes B1 selection. |
| M0.B2 and D1 integrated metric | The actual Hessian fails D-66 (2) at $D_*\le\nu^{-10/3}$. A common phase gives $O(\lambda^2)$ under B2-65 (1). | [Joint estimate](../work/M0.B2-65-result.md) and [forcing](../work/M0.D-70-transfer.md). The examples miss selection even on longer admissible parents. |
| M0.B2 and D1 simultaneous balls | The restricted flat norm costs $\lambda\sqrt{\mathscr L}$ with a logarithm of shell incidence. A sufficient signed bound is $\lambda^2(\sqrt{m\mathscr L}+m(E+\mathfrak a))$. | [B2-68](../work/M0.B2-68-result.md), [D-74](../work/M0.D-74-transfer.md). Two distinct times defeat automatic single-focus smallness. |
| M0.D2 two currents | First width $(\lambda r)^{-1/2}$ up to constants, comparable $r\asymp m/\nu$. Both high terms are $o(\lambda^2)$. | [Reviewed](../work/M0.D-52-result.md). The low screen work in (6) is open. |
| M0.D2 transport | At input cutoff $\nu^{9/4}m^{20}$ the high coefficients fit. The inner mixed work (2) remains. | [Reviewed](../work/M0.D-57-result.md). The first-wave product (3) would suffice at $1/(\nu p_m^2)$. |
| M0.D2 signed work | D-57 (3) can cost $m/\nu$ on exact graphs. Separated signed modes with bounded variation give $o(\lambda^2)$. | [Reviewed](../work/M0.D-61-result.md). Mixed work near $K(Y)=0$ remains open. |
| M0.D2 stationary work | On D-60 (R6) mixed work costs $O(\lambda^2m^{3/4}p_m^3)$ at the first width. | [Reviewed](../work/M0.D-65-result.md). An exact graph refutes D-63 (14) at fixed cutoff. General signed work remains open. |
| M0.D2 moving moment | At the first width the inner estimate costs $\exp(C\Gamma_i)$ with $\Gamma_i\lesssim\sqrt{H_i d X}$ after directional averaging. | [D-69](../work/M0.D-69-result.md). A growing output beats the positive test and still fits the signed bound. |
| M0.D2 transverse current | At comparable shells the sufficient projected force and face scale is $(\nu m^{1/4}p_m^{5/2})^{-1}$. | [D-73](../work/M0.D-73-result.md). Three carriers refute this sufficient estimate for the combined $K_i$. |
| M0.D2 screen primitive | In (3) the inner and outer signed averages sufficient for (1) have scales $m/(\nu^2p_m^5)$ and $m^{7/2}/(\nu^2p_m^2)$. | [D-77](../work/M0.D-77-result.md). The gradient reduction holds. Both absolute tests of D-75 fail on one graph. |
| M0.D2 transverse momentum | $\langle\mathfrak C_o\rangle\lesssim m^3p_m/\nu^2$ and sharp worst inner order $m^2/\nu^2$ with $p=0$ admitted. | [D-80](../work/M0.D-80-result.md). First width, comparable shells. Both diagonal tests fail. The mixed estimate (8) stays open. |
| M0.B2 and D1 variable observation | At $p=0$ with bounded charge the latitude estimate recovers $\lambda^2\sqrt{mp_m}$ on the exact two-time circles. | [B2-71](../work/M0.B2-71-result.md), [D-81](../work/M0.D-81-transfer.md). The earlier positive majorant and the full thin Euclidean kernel bound have separate exact obstructions. |
| M0.D2 centered first wave | At the first width and comparable shells, target $\langle A_h^c\rangle\lesssim\sqrt m/(\nu p_m^{5/2})$ with the square root inside the average. | [D-84](../work/M0.D-84-result.md). Sufficient for D-80 (8), open in general. Both tests fit on the specified two-carrier pair. |
| M0.B2 and D1, opposite scalar tests | With B2-72 (1), $p=0$ and $K_q\le K$, any opposite unit tests give $O_K(\lambda^2p_m)$ for the signed pairing and its difference from flat. | [B2-74](../work/M0.B2-74-result.md), [D-85](../work/M0.D-85-transfer.md). One cut. For polynomial charge see B2-77 below. General one-forms remain open. |
| M0.D2 transported momentum | At $1<R_0=2^i/\mu\le m^{3/2}$ the signed stress trace costs $O(\kappa^2)$ on every partial segment for both indicated launches. | [D-88](../work/M0.D-88-result.md). The residual average (3) and the joint mixed fluxes are open. |
| B2/D1 displaced cones | $p=0$, B2-75 §1 window, $K_q\le K_*m^A$ for fixed integer $A\ge1$. | [B2-77](../work/M0.B2-77-result.md) and [D-89](../work/M0.D-89-transfer.md). One cut on scalar gradients. The sibling target holds if $\mathcal O_d\lesssim m/p_m^2$. |
| M0.D2 adjacent momentum | D-90 §1, first width at $1<R_0\le m^{3/2}/2$, one deterministic $i$, $k=i+1\le o$. | [D-92](../work/M0.D-92-result.md). The leakage estimate for the primitive holds before displacement. Conditional transfers require oscillation bounds or stronger averages. |
| B2/D1 central and exterior | B2-77 scope, $r_*=(\nu m^{8A+14})^{-1}$, both supports within $r_*$ for the central pairing. | [B2-80](../work/M0.B2-80-result.md) and [D-93](../work/M0.D-93-transfer.md). Exact central bound and failure of a sufficient charge test. Exterior obstruction only in the model. |
| M0.D2 exact force | D-90 §1, $p=0$, first width, $R_0\asymp c(\log m)^2$ prescribed before choosing the graph and then sufficiently small strength. | [D-96](../work/M0.D-96-result.md). Projected primitive threshold false. Centered and mixed estimates hold on these tests. |
| B2/D1 actual pulses | Horizontal graph, B2-83 (1), full strength, $A>1$ or $A=1$ with $K_*>2K_v$. | [B2-83](../work/M0.B2-83-result.md) and [D-97](../work/M0.D-97-transfer.md). The uniform exterior and unselected sibling estimates fail. Both B1 selection inequalities fail here. |
| M0.D2 transverse growth | D-90 §1, $p=0$, first width, fix small strength then a sufficiently large coefficient in $R_0\asymp C_1(\log m)^2$. | [D-100](../work/M0.D-100-result.md). The adjacent estimate fails for this prescribed output. The diagonal minimum fails throughout the D-88 comparison range with its sufficient exponents. Independent work remains open. |
| M0.B1/B2, D1 selected fragments | Small exact horizontal graphs, $\mathcal I\le1$, B1-09 thresholds and either fixed fresh rule in D-97 (1). | [B2-86](../work/M0.B2-86-result.md), [D-101](../work/M0.D-101-transfer.md). The sibling test implies uniform decay of coarse mass. The witness question is open. |
| M0.D2, two signed frequencies | D-102 §1, original retained first width, independent roots and positions. | [D-104](../work/M0.D-104-result.md). Original normalized work $O(\nu^{-1/32})$ off the $\nu^{-1/3}$ strip. Partial auxiliary primitive and increment at $\nu^{-1/16}$ only. |
| M0.B1/B2 and D1, deep chains | Smooth horizontal graphs, small $E$ and radial height, or extra centered conditions as specified. | [B2-89](../work/M0.B2-89-result.md) and [D-105](../work/M0.D-105-transfer.md). Radial mass from one trace, conditional estimate without angular symmetry. |
| M0.D2 matched strip | D-102 retained events, first width, common sign and $\Delta=\nu^{-1/3}$. | [D-108](../work/M0.D-108-result.md). Conditional estimate from the two transverse widths and whole-segment bound on the two-direction graphs. General mixed work remains open. |
| M0.B1/B2 and D1, quadrupole | Small weighted smooth horizontal data with even scalar height and velocity of angular degrees zero and two. | [B2-92](../work/M0.B2-92-result.md) and [D-109](../work/M0.D-109-transfer.md). Centered derivative control fails. Coarse mass still decays on this family with exterior chains. |
| M0.B1/B2 and D1, overlapping shells | Smooth compatible horizontal traces satisfying B2-95 (1), weighted existence. | [B2-95](../work/M0.B2-95-result.md), [D-113](../work/M0.D-113-transfer.md). Restricted unweighted mass bound on subintervals. High selections excluded even with the derivative peak for the special family. |
| M0.D2 signed annuli | D-102 retained pairs, common sign, first width, matching longitudinal intervals and the full propagated scalar gradients. | [D-112](../work/M0.D-112-result.md). Outer annuli have summable overlap and the target holds at $X\lesssim\beta_0$. The loss near $\delta\asymp X$ remains. |
| M0.D2 terminal mass | D-114 §1 with the same angular inverse for all cubes and both rows. | [D-116](../work/M0.D-116-result.md). Target for short times and $X_h\le(\beta_0/d)^2\delta$. The full signed estimate (2) remains open. |
| M0.B1/B2 and D1, displaced dilates | Horizontal compatible zero-velocity traces with the fixed thin-annular profile of degrees zero and two in B2-96 (1). | [B2-98](../work/M0.B2-98-result.md) and [D-117](../work/M0.D-117-transfer.md). All fixed powers of the index for $\mathcal J_l$, length gain for intervals. The full slope gain fails for shrinking caps. |
| M0.D2 directions | Separate bounds on physical direction pairs at observation and Fourier rows at the cut. The spatial moment uses common-ball tests. | [Reviewed](../work/M0.D-39-result.md). The extension to distant cubes is in D-41. |
| M0.D2 times and angles | The central window costs $O(\lambda^2m/p_m)$ and leaves $O(p_m)$ shells per side, $p_m=\log(2+m)$. Both angular distances must satisfy D-43 (4) on the remaining mask. | [Reviewed](../work/M0.D-43-result.md). The long-pair test (5) is open. |
| M0.D2 asymmetric shell | The parallel coefficient smoothed in spacetime through $\nu^{5/2}/p_m^2$ fits $\lambda^2m/p_m^2$. The screen and high remainder persist. | [Reviewed](../work/M0.D-48-result.md). The cap estimate charges energy and forcing on a closed interval with arbitrary measurable observation. Chord incidence alone fails. |
| M0.D2 | Small real work on the D3 grid, with a separate ordered estimate away from equal directions. | [Reviewed](../work/M0.D-27-result.md). Absolute flux and uniform matched forcing fail at order $(1+j)^3$ on one piece. |
| M0.B2 spectral leakage | Order-one jump at a sharp edge, accumulated jump estimate with an interior gap | [Audited](../work/M0.B2-07-audit.md) with [second check](../work/M0.B2-07b-check.md). The product test follows below. |
| M0.B2 alternating cutoffs | Exponential growth for certain good anchors on a tilt, small errors on a horizontal family | [Reviewed](../work/M0.B2-12-result.md). The adaptive anchor test follows below. |
| M0.B2 adaptive anchors | $\inf_{\rm good}P_*\ge ce^{c\sqrt j}$ on the fixed grid for spatially tilted exact graphs | [Reviewed](../work/M0.B2-16-result.md). The group estimate on graph slopes is open. |
| M0.B2 single shear | Sharp group forcing $\asymp\alpha^2\sqrt\kappa\,m\nu^{-15/32}$ on the tilted train, divergent forcing on a low slope | [Reviewed](../work/M0.B2-20-result.md). The train admits the one-form transfer. The unrestricted graph question remains open. |
| M0.B2 Gaussian spatial freezing | Sharp forcing $\asymp\lambda\varepsilon^2 h^3/\delta^2$ at width $\delta$ in the tested ranges | [Reviewed](../work/M0.B2-24-result.md). Width one and amplitude $\nu^{-1/2}$ pass. At fixed amplitude or width $\nu^{-1/2}$ the tested method can fail. |
| M0.B2 Gaussian phase transport | Sharp forcing $\asymp\lambda\varepsilon^2 h^4/\delta^3$ for the specified comparisons | [Reviewed](../work/M0.B2-28-result.md). At $\varepsilon=\nu^{-1/2}$ the critical width for this forcing is $\kappa^{4/3}m^{4/3}\nu^{-2/3}$. |
| M0.B2 mixed group | Exact L6 piece count $\asymp 1+\kappa a_*^2m$. The isolated train terms gain $\sqrt{W/(\kappa\nu)}$. | [Reviewed](../work/M0.B2-32-result.md) on the stated profiles. General groups and the unweighted endpoint remain open. |
| M0.B2 significant chains | Uniform as $n_D\to\infty$ on narrow pairs. Sharp matched forcing $\asymp\kappa^{3/2}m^2a_*\nu^{-15/32}$. | [Reviewed](../work/M0.B2-36-result.md). See the insertion below. |
| M0.B2 populated output | $D_j\sim6\nu^{-2}/m$, with the same sharp forcing. The old all-orders test fails at order 67. | [Reviewed](../work/M0.B2-40-result.md) on specified data. The ordinary scaled $H^{32}$ bound uses the prescribed width. |
| M0.B2 at fixed radius | $\sup_K E_{16}^\infty(U)=o(a/\nu)$ with small relative phase on the B2-36 family. | [Reviewed](../work/M0.B2-42-result.md) with the frequency split corrected. Ordinary $H^{32}_z$ fails. |
| M0.D1 variation | $d_0\le c_{\rm in}m^{-5/2}\nu^{1-2\eta}$ at fixed $L^2_x$ size. | [Reviewed](../work/M0.D-12-result.md). The output and group bounds survive failure of relative flat accuracy. |
| M0.B2 grouped output | $d_0\le C_*\nu^{1+\alpha}$ with $\alpha\ge0$, $0<\eta\le1/64$ and $\alpha+3\eta<1/2$. | [Reviewed](../work/M0.B2-44-result.md). The old vertical linearization has relative error $O(m^3\nu^{-1/2+\alpha+3\eta})$. |
| M0.D1 forced products | Same range with the prescribed mixed graph. | [Reviewed](../work/M0.D-15-result.md). Two shifts include opposite carriers and give the sharp mixed cost on the specified comparison. |
| M0.B2 transverse localization | $d_0\le C_*\nu^{3/2+\alpha}$ with $\alpha+3\eta<1/2$ or $D_\Sigma\lesssim\nu^{-3\eta-\epsilon}$ | [Reviewed](../work/M0.B2-46-result.md) on the given mixed family. Test the propagated and integrated estimates (6) at $\Delta=M$. |
| M0.D1 transverse flux | For balls at $\nu^{2-\sigma}$ allow $O(\nu^{2\beta})$ pieces when $\beta+3\eta<\sigma/2$, $0<\sigma\le1$. | [Reviewed](../work/M0.D-18-result.md). Both signs, zero speed modes and forced pairs enter the estimate. |
| [M0.D](../work/M0.D.md) geometric multilinear estimates | [Mixed gain, weighted sheets and count](../work/M0.D-04-result.md) · [Review](../work/M0.D-03-audit.md) | Persistent, nonblocking. D1 covers specified profiles. D2 (6) and D3 closure are open. |
| M0.B2 joint observation | Sharp flat squared cost $\lambda^2\log(1+\lambda\theta^2d)$ on a group of length $d$ | [Audited](../work/M0.B2-03-audit.md). The graph transfer remains conditional. |

The curvature example uses $\phi_1=0$ and
$\phi_0(x)=\eta\lambda^{3/2-s}f(\lambda x)$ with a nonzero Hessian
minor. It concerns a spatial estimate on one slice. Time-integrated
estimates and well-posedness remain separate questions.

In the old count the two powers agree when $6\sigma^2+\sigma-3=0$.
This gives the conditional strict requirement
$s>(25-\sqrt{73})/6$. L7 below computes the revised count from
its own inputs. The Jacobi estimate uses three separate fields.

For every new restriction give the formula, the range of indices,
the calculation and audit links, and the status at equality.

## L0 · 24 December 2026

Write $\delta=\gamma-1/2$, $E_t=\|q(t)\|_{H^{1+\gamma}}$,
$d_m=\|q_m(t)\|_\infty$, $c_m=\mu_m^{1/2}d_m$,
$f_m=\mu_m^{1+\gamma}\|q_m(t)\|_2$ and
$\Lambda_k=\sum_{m\ge0}\min(\mu_m,\mu_k)d_m$.
See the [synthesis](../work/L0-04-result.md) and
[independent audit](../work/L0-03-audit.md).
The proofs of the three card estimates extend to each fixed
$1/2<\gamma<1$, with constants and smallness threshold uniform
on compact subintervals. The additional cutoff test below has
a different range.

* **Full frame.** For $m\ge0$ the cost of
  $d_m+\|\partial_xq_m\|_3$ is $C\mu_m^{-\delta}f_m$.
  Absolute summation costs $C(1-2^{-2\delta})^{-1/2}E_t$.
  This step loses summability at $\gamma=1/2$. The time row uses
  $L^3_x$ for the differentiated coefficient and $L^{3/2}_x$ for
  the output kernel. The remaining kernel on $c$ is $2^{-|k-m|/2}$.
  See [G3–G10](../work/L0-01-geometry.md).
* **Spatial source increments.** With $\mu=\mu_l$, the coefficient,
  connection and form costs after removing $\mu\|q_l(t)\|_2$ are
  $C(B^2\Lambda_l/\mu+B\Lambda_l/\sqrt\mu+B^2)$. Use both
  $\Lambda_l\lesssim E_t\mu$ and $\Lambda_l\lesssim\sqrt\mu B$.
  All $l\ge0$ are allowed. See [L0-04, (1)–(2), (6)](../work/L0-04-result.md).
* **Time increments.** For $k<n\le m$ the two high derivatives at
  output $\mathsf S_k$ cost at most
  $C\mu_k^{3/2}2^{-(m-n)/2}\mu_m^{-\delta}c_n f_m$.
  This sum alone is bounded even for $\delta=0$ by Young and
  Cauchy–Schwarz. At $\gamma=2/3$ the gain is $\mu_m^{-1/6}$.
  The scaled source bound uses the same-slice $\beta_l(t)\le b_l$
  and has no extra tail. See [E5–E11](../work/L0-02-energy.md).
* **Translations.** For $j,l\ge0$, $v=l-j$ and $0<\theta\le1$,
  the kernel $\min(\theta 2^{(1-\gamma)v},2^{-\gamma v})$
  sums to $O_\gamma(\theta^\gamma)$ for $0<\gamma<1$.
  Either endpoint leaves a nonsummable tail for this argument.
  See [L0-04, (7)–(9)](../work/L0-04-result.md). No smallness
  assumption on $\mathcal I(J)$ occurs in L0.

### Which estimate detects $2/3$?

The stronger bound $\|\partial_t^2s_k\|_\infty\lesssim\lambda\Lambda_k$
with $\lambda=\mu_k$ is unnecessary for L0.
[Energy, E14–E17](../work/L0-02-energy.md) and the
[review](../work/L0-03-audit.md) give the distinction for $1/2<\gamma<1$.

* If $\ell_0=0$, the remaining cubic term costs
  $CE^2\Lambda_k\lambda^{(3-2\gamma)/(1+\gamma)}$.
  This is acceptable at and above $2/3$. For $1/2<\gamma<2/3$
  the two-band example gives a ratio growing like
  $\eta^2\lambda^{(2-3\gamma)/(1+\gamma)}$ at fixed small amplitude
  $\eta$ as $k\to\infty$.
* For each admissible $\ell_0\ne0$ the ratio is unbounded even at
  $k=0$. At fixed $\lambda$ the lower bound grows as
  $|\ell_0|\eta\lambda^{-1/2}M^{1-\gamma}$ for $M\gg\lambda$.
  Both tests use smooth exact graphs on intervals of order $M^{-1}$.
  Neither is an obstruction to well-posedness.

## L1 · 24 December 2026

Keep $\delta=\gamma-1/2$ and put $\delta_p=E(|p|+E)$.
See the [result](../work/L1-04-result.md) and [audit](../work/L1-03-audit.md).
All positive conclusions below include $\gamma=2/3$ and $\gamma=3/4$.

* **Energy.** The [one-form current](../work/L1-01-current.md),
  (C1)–(C7), uses L0 and costs $e^{C\mathcal I(J)}$ in either time
  direction. The slope mass in (C8)–(C10) is conserved and uniformly
  coercive. Neither estimate introduces a new regularity condition.
* **Coefficients and commutation.** For spatial output $j$ and input
  $k$, the [block proof](../work/L1-02-reconstruction.md), (B3)–(B7),
  gains $\delta$ derivatives with the time supremum inside the sum.
  The coefficient increments use two spatial derivatives, giving
  decay $2^{-(1-\gamma)(j-l)}$ at $j>l$, and the Hölder bound uses
  $\delta>0$. Both geometric sums are strict in the card range.
  The weighted commutator kernels decay with exponents $3/2-\gamma$
  for $k\le j-4$ and $1+2\gamma$ for $k\ge j+4$, including $j=0$.
  A weight ratio at most $2^{\nu|j-k|}$ is allowed for
  $\nu<3/2-\gamma$. At equality the first absolute tail no longer
  sums. Equations (B14)–(B15) give an exact lower bound for each
  geometric map, even on the horizontal plane.
* **Direct spatial propagation.** For
  $D_j=\sum_l\min(1,\mu_l/\mu_j)b_l$, (B9) costs
  $C(\delta_p+\mathcal I(J)+\delta_p|J|\mu_j^{1-\delta})D_j$.
  This square-sums with weight $\mu_j^\gamma$ on
  $|J|\mu_j^{1-\delta}\le1$. The exponents $1-\delta$ are $5/6$
  and $3/4$ at the respective endpoints. In the unrestricted
  absolute majorant, a single $b_l>0$ already makes
  $\mu_j^{\gamma+1-\delta}D_j\ge\mu_j^{1/2}\mu_l b_l$ for $j\ge l$.
  The stronger source bound (5) of L1-04 fails on exact graphs for
  each fixed $p\ne0$ by (9). The signed energy variation and
  propagation by other tests are separate questions.

## L2 · 24 December 2026

See the [result](../work/L2-04-result.md) and the
[independent review](../work/L2-03-audit.md). Propagation holds
for $2/3\le\gamma\le3/4$ including both equalities under the same
smallness of $E$ on the given smooth exact graph.

* **Chord and time integration.** For $r=\mu_j^{-1}$,
  $\sum_{k>j}\|q_k\|_\infty\le\sqrt r B$ and
  $\|\partial s_j\|_\infty\lesssim r^{-1/2}B$.
  The projection and the Gram square in
  [L2-01, (A6)–(A9)](../work/L2-01-chord.md) give a cost after
  division by $r$ of $B(t)^2+B(t')^2+r^{-1}\mathcal I([t,t']_*)$.
  The time window has length $O(r)$, and the $r^{-4}$ kernel
  integrates over $O(r^4)$ in $dt'\,dy$. By
  [L2-02, (M4)–(M8)](../work/L2-02-mass.md) the integrated
  commutator and root variation each cost $C\mathcal I(J)D_j$.
  The shift is fixed before time integration.
* **Spatial frequencies.** For $j\ge1$ and $r\le |J|$ the flat
  test covers the annulus, including $r=|J|$. For $r>|J|$ or
  $j=0$ use (B9) of L1. The flat multiplier vanishes quadratically
  at zero. For $d=j-l\ge0$ the initial test and $D_j$ have
  weighted kernels bounded by $C2^{-(2-\gamma)d}$ and
  $2^{-(1-\gamma)d}$ respectively. For $d<0$ use
  $C2^{(2+\gamma)d}$ and $2^{\gamma d}$ by (M12).
  Thus the weaker two exponents are both at least $1/4$.
* **Additional weights.** If $0<\omega_j\le1$ and
  $\omega_j/\omega_l\le2^{\nu_+d_++\nu_-(-d)_+}$ with
  $\nu_\pm\ge0$, the required gaps are
  $1-\gamma-\nu_+>0$ and $\gamma-\nu_->0$.
  The zero-gap tests after (R9) in the audit give at least a
  square-root loss in the number of indices for the $D_j$
  majorant. The [weighted estimate](../work/L2-04-result.md),
  (10), also propagates any fixed sequence order $0<a<1$
  while keeping the unweighted assumption on $E$ at $1+\gamma$.
* **Time partition.** The linear estimate is valid for all finite
  $\mathcal I(J)$. Absorb on intervals of mass at most a fixed
  $\eta_\kappa$ depending on the allowed gaps and plane bounds.
  With at most $1+\mathcal I(J)/\eta_\kappa$ pieces, (9)–(10)
  give one exponential from either face. To control $\mathcal I$
  itself, spatial Bernstein alone would cost
  $\mu_j^{1+3-2(1+\gamma)}=\mu_j^{2-2\gamma}$ on squared slope
  blocks. This power is positive throughout the range.

## L3 · 24 December 2026

See the [result](../work/L3-04-result.md) and [independent audit](../work/L3-03-audit.md).
Both endpoints $\gamma=2/3,3/4$ are included. Put $M=\mu_k$,
$k\ge0$, $a=\mathsf S_k F$, $v=da$, $h=F-a$, $\delta=\gamma-1/2$.

* **Cutoff.** The [three time derivatives](../work/L3-01-jets.md),
  (J8)–(J12), include the cost $E^2 M^{5/2-\gamma-\delta}
  =E^2 M^{2-2\delta}$ for two high inputs in $L^2$ and $L^3$
  using the $L^6$ output kernel. For the other bound the ordered
  inputs $k<n\le m$ cost
  $M^{3/2}2^{-(m-n)/2}\mu_m^{-\delta}c_n f_m$.
  Keeping the time tilt and absorbing the cubic part uses
  $(3-2\gamma)/(1+\gamma)\le1$, with equality at $\gamma=2/3$.
  The tail with input weight $\mu_n^{-\delta}$ in (J15) allows
  $\nu_-=\delta$ and requires $\nu_+<1/2$ in that summation.
* **Sharp additive correction.** For fixed $\ell_0\ne0$ and
  $E\le e$, in a bound
  $\|\partial_t^3 a\|_\infty\lesssim M\Lambda_k+
  M^{3/2}g(e,M)B$, the optimal order of $g$ is
  $(|\ell_0|e M^{-\delta})^{1/(1-2\delta)}$.
  The decay exponents in $M$ are $1/4$ and $1/2$ at the two
  endpoints. This follows by balancing the exact two-band
  example at carrier $\lambda_h\simeq
  (\sqrt M/(|\ell_0|e))^{1/(1-\gamma)}$ in L3-04, (11)–(12).
  For $\ell_0=0$ the first term suffices.
* **Rays.** On one interval take $A=\Lambda_k$,
  $\mathcal J=\int_I A^2/M$, $D=\sqrt{M d_I\mathcal J}$,
  $K=A(t_*)+M\mathcal J$ with the anchor for $A$.
  Then $\sum_M\mathcal J\lesssim\mathcal I(I)$.
  The [mixed derivative proof](../work/L3-02-rays.md), (R7)–(R13),
  and L3-04, (4)–(7), use $d_I K\le\sqrt2D+D^2$ and
  $Md_I/P_M\le1$. The first unscaled label derivative of
  $d\mathcal C$ costs $C(P_M K+A)$.
  On $|\xi|\simeq\lambda$ one can take further frequency
  derivatives scaled by $\lambda/P_M$, including the scale
  $M$ when $MP_M\le C_0\lambda$.
* **Defects.** With this choice of $A$ the pointwise bound
  $|\partial_t^2 c|\lesssim M(A+K)$ fails for $\ell_0\ne0$.
  Since $\|h\|_\infty\lesssim A/M^2$, the extra high product
  costs $C E^2 M^{-2\delta}A$ in the wave amplitude.
  The integrated costs in L3-04, (2), (8)–(9), are
  $(\lambda/M)\mathcal J$ for the principal term and
  $D+D^2+\mathcal J$ for the wave term. Neither uses an interval
  count, an output projection or a dispersive operator estimate.

## L4 · 24 December 2026

See the [result](../work/L4-04-result.md), (1)–(11), and the
[referee report](../work/L4-03-audit.md), (R1)–(R10).
The comparison holds through both equalities in $2/3\le\gamma\le3/4$
under L3's smaller coefficient budgets. No upper bound on
$\lambda/M$ is needed.

* **Operators.** In [the fixed-time proof](../work/L4-01-fixed.md),
  (F6)–(F9), the weight has integral $\pi^2\lambda^3$. The paired
  operator uses five frequency integrations and ten box derivatives.
  The resulting powers $5>3$ and $10>8$ sum absolutely on the two
  lattices. These bounds use $M^{-1}\partial_{x,y},M\partial_\xi$
  with two independent height parameters. No high spatial derivative
  of the tail $h$ enters.
* **Smooth comparison.** Let $\tau=(2\pi)^{-3/2}
  \|(M+|\zeta|)\widehat h\|_1\lesssim E M^{-\delta}$.
  In the order-$r$ remainder use $m_*=\lambda/P_M$, $P_M=1+Md_I$.
  Plain Schur costs $C_G\tau^r P_M^3$. After keeping one power of
  $\tau$ the remaining power of $M$ is $3-(r-1)\delta$, zero at
  $r=19,\delta=1/6$. At $r=18$ this procedure fails even for
  exact graphs. In (R5)–(R8) take $d_I=1$, $\lambda\simeq M^2$
  and the oscillatory data there. Then $A\lesssim M e^{-5M}$
  whereas $\tau(0)\simeq\varsigma M^{-1/6}$, so the plain cost
  stays of order $\varsigma^{18}$ as $\Delta+\tau(0)\to0$.
  This is a counterexample to the numerical majorant.
  The radial integration of (F13) gains $(1+\lambda|x-y|)^{-1}$,
  leaving $C_G\tau^r P_M^2$. The new exponent $2-(r-1)\delta$
  is zero at $r=13,\delta=1/6$ and at most $-5/6$ for $r=18$.
  These two versions use 27 and 32 profile derivatives respectively.
* **Data and forcing.** The smooth comparison error is
  $O_G(\Delta+\tau)$, while sharp inputs fail in operator norm by
  (F14)–(F15). For a smooth extension and a sharp projection onto
  the data annulus $[b_0,b_1]$ in $|\xi|/\lambda$, the trace Gram
  lower bound is $\min(1,b_0)^2$. In [the energy calculation](../work/L4-02-error.md),
  (B7)–(B10), the term with $h\partial_t^2 c$ still includes
  $E^2 M^{-2\delta}A$ at fixed time. The forcing costs
  $O(\Delta+\mathcal J+(\lambda/M)\mathcal J)$ per unit of input.
  An estimate of the gradient difference from an existing wave
  also uses $e^{C\mathcal I(I)}$.

## M0.B · 24 December 2026

At $\gamma=2/3$ the [single-interval test](../work/M0-01-slope.md)
and [observation estimates](../work/M0-03-result.md) concern the
positive slope mass. See the separate [fresh audit](../work/M0-02-audit.md).

* **Caps and speeds.** For a flat half-wave at $\lambda$ on an
  interval with $R=\lambda|I|$, aperture $0<\theta\le1$, the
  squared norm from $L^2_\xi$ to $L^2_I$ on the worst path of
  speed at most $1+v$, $0\le v\le1$, is comparable to
  $$
   \lambda^2\big(\min(1,R\theta^2)+\log(1+R\min(v,\theta^2))\big).
  $$
  The unrestricted spatial supremum has the order for $v=1$.
  As a separate check of (R2)–(R4), at unit frequency intersect
  the upper bounds from (4) of M0-03 and the integral of
  $\min(\theta^2,(1+h)^{-1})$ in time separation $h$. For
  $R\theta^2\le1$ the latter costs $O(R\theta^2)$, otherwise
  the smaller logarithm gives the displayed cutoff. For the lower
  use the path in (5) with allowance $v_*=\min(v,\theta^2)>0$.
  Its longitudinal speed is one and its transverse speed at most
  $\eta\theta$. For angle $\alpha\ge\theta$ the phase gap is at
  least $h(1-\cos\alpha-\eta\theta\sin\alpha)\gtrsim h\alpha^2$.
  Hence the discarded angles cost at most
  $C h^{-1}(1+h\theta^2)^{-2}$ after three radial integrations.
  This integrates to $O(1)$ above $\theta^{-2}$, and below that
  scale the cap kernel itself integrates to $O(1)$. The lower
  logarithm survives. The coherent subcap covers $Rv_*\lesssim1$,
  including $v=0$. In particular a fixed aperture can still give
  a logarithm.
* **Graphs.** Under the annular data restriction (1) of M0-03,
  the squared cost above for the full angular range translates to
  a factor $\lambda^{-1/3}(\min(1,R)+\log(1+vR))$ relative to
  $H_{2/3}^2$ for the squared weighted slope observation. Causal
  paths cost only the first term. In M0-01, (B6)–(B8), the
  stronger example uses a fixed small $H_{2/3}\simeq a_*$ when
  $p=0$ or $a_*\lambda^{-1/2}$ on general planes. It satisfies
  $\mathcal J\lesssim H_{2/3}^2\lambda^{-2/3}(1+j)$ on
  $|I|=\lambda^{-1/3}$, $M\simeq\lambda^{2/3}$.
* **Causal observations in the larger annular class.** To check
  (R8) of the M0 review independently, put $\nu_\lambda$ as in
  (B6). By (B7)–(B8) the excess speed allowed by the exact metric
  integrates to $O(\nu_\lambda/\lambda)$. Integrating the velocity
  truncated to unit length gives a $1$-Lipschitz path $Y$ within
  that distance. For a flat half-wave $w$ at frequency $\lambda$,
  apply $H^2(B(0,2))\subset L^\infty(B(0,1))$ in $z$ to
  $w(t,Y(t)+z/\lambda)$. This embedding follows by a cutoff and
  Fourier Cauchy–Schwarz since $\langle\xi\rangle^{-2}\in L^2$.
  Integrate in time. Each $z$ derivative has bounded multiplier
  and each fixed translate retains unit speed or less. Thus (4)
  of M0-03 controls the whole tube, also with a restricted interval
  after each source time. Minkowski charges the temporal forcing
  at most $O(\nu_\lambda)$ relative to the free upper bound by
  (R9). A matching cap phased at the first observation time loses
  only $O(\nu_\lambda)$ in phase on slowing down to remain causal.
  The data for this lower test can differ from (B5). These bounds
  are uniform as $\nu_\lambda\to0$, including the fixed small
  horizontal family, with no assertion for general broadband data.
* **Summation.** Both constructions refute the uniform bound
  $\lambda^{1/2}\|P_jq\|_{L^2_I L^\infty_x}
  \lesssim\lambda^{-1/6}H_{2/3}(I)$ on these intervals. For the
  unit-time examples of (B2), $\mathcal I(J)/H_{2/3}(J)^2$
  has order $\lambda^{-1/3}(1+j)\to0$. The larger cost $1+j$
  after summing $\lambda^{1/3}$ independent copies is a test of
  that summation alone. A uniform bound on the mass of a general
  single evolution is still missing at equality.

## L5 · 24 December 2026

See the [result](../work/L5-04-result.md), [angular estimate](../work/L5-01-angular.md),
[operator proof](../work/L5-02-observation.md) and [audit](../work/L5-03-audit.md).
All main estimates hold at both $\gamma=2/3$ and $\gamma=3/4$ with
the L4 budgets and no additional upper bound on $\lambda/M$.

* **Angular area.** Set $\tau=|t-s|$, $S_0=\tau+|x-y|>0$.
  The near-cone error in the first meridian derivative divided
  by $S_0$ costs at most $C\sqrt{\mathcal J([s,t])/(M\tau)}$ for
  $s<t$. The excluded area costs its square. Since $S_0\simeq\tau$
  there, $(\lambda/M)\mathcal J\le\eta_0$ suffices for
  $C\nu/S_0$ at every $\nu\ge1/\lambda$, including equality.
  For $MS_0\ge1$, (A8)–(A11) cover all $\nu>0$ by displacing the
  endpoints. On shorter separations, writing $\Delta=D+D^2$,
  $m_h=M\|h\|_\infty$ and $[h]=h(t,x)-h(s,y)$,
  the proposed smallness of $P_M\Delta m_h|[h]|/S_0$ fails at
  $\gamma=2/3$. The horizontal test (R4)–(R5) uses input scales
  $M,M^{6/5}$ and $\lambda=C_*M^2$. At $S_0=2M^{-3/2}$ its
  lower power in $M$ is $1-1/2-2/5=1/10$ up to a logarithm.
  This leaves the area itself open at unrestricted finer widths
  for $MS_0<1$.
* **Observation.** At angular area $\le4\pi\alpha^2$ take
  $r_\alpha=(\lambda\alpha^2)^{-1}$ and $m_\alpha$ the maximum
  mass in a closed window of that length for a positive measure
  $\sigma$ supported in $I$. The scalar same-sign kernel costs
  $C\lambda^3\min(\alpha^2,(1+\lambda S_0)^{-1})$. Its time
  integral costs $C\lambda^3\alpha^2m_\alpha\log(1+\sigma(I)/m_\alpha)$
  for nonzero $\sigma$. Take the square root for $L^2(d\sigma)L^\infty$.
  For $2<p_t<\infty$, $1/p_t+1/p_x=1/2$ the time kernel power
  $2/p_t<1$ instead gives $(\lambda^3\alpha^2m_\alpha)^{1/p_t}$
  in $L^{p_t,2}(d\sigma)L^{p_x}$. On any measurable subset of
  length $d$, (9) gives $\lambda\sqrt{\log(1+\lambda\alpha^2d)}$
  and $\lambda^{2/p_t}\min(1,(\lambda\alpha^2d)^{1/p_t})$.
  The orders are attained for intervals on planes. The first
  logarithm is necessary even inside a fixed narrow cap. A
  cross-sign decay kernel fails at $t+s=2t_*$ and $x=y$.
  These bounds use a scalar input. No exponent here pays for
  repeated initializations.

## M0.A and C · 24 December 2026

At $\gamma=2/3$ use the [flat calculation](../work/M0-04-flat.md),
[second proof](../work/M0-06-result.md) and [fresh audit](../work/M0-05-audit.md).
Write $\lambda=2^j\ge\mu=2^l\ge1$ for spatial input scales. The
flat costs below are per pair of unit positive Hessian energies.

* **Angular sum and one evolution.** In velocity variables the
  symbol is $|\omega-\omega'|^4/4$ at either sign. In (5) of
  M0-04 the plane flux loses one power of $1-\omega\cdot\omega'$
  to the Jacobian. The square root then gives a third power of
  the angle. The radial representation in a cap of comparable
  diameter gives the fourth. For mixed norms expand the symbol
  on each rectangle and sum the input squares. In $L^1_t L^3_x$
  on one free evolution of length $d\le1$ the $(4,4)$ and
  $(12/5,12)$ bounds give $d^{1/3}\lambda^{1/2}\mu^{5/6}$.
  With weights $\lambda^{2/3},\mu^{2/3}$ this costs
  $d^{1/3}(\mu/\lambda)^{1/6}$, summable through the ball.
* **The failed diagonal estimate.** At $d=\lambda^{-1/3}$ the
  lower bound in (1) of M0-06 is $\lambda\sqrt{\log\lambda}$,
  attained or exceeded in fixed transverse caps at $\mu=\lambda$.
  Repeating independent pieces costs at least $\sqrt{\log\lambda}$
  on weighted energies. The optimal individual loss is open.
  At output $M_{\rm out}\ll\lambda$, $r=M_{\rm out}/\lambda$,
  M0-05 (R3) gives the lower order
  $\lambda\sqrt{\log(\lambda d r^2)}$ times $r^{1/2}$ for equal
  signs or $r^4$ for opposite signs when $\lambda d r^2$ is large.
  The unit output ball costs at most $C d$ before weighting by
  M0-04 (6).
* **Separated inputs.** For $1\le\mu d$ and
  $\mu\le\sqrt{\lambda/d}$ the transverse train of M0-05
  (R5) costs at least $\lambda^{1/3}\mu d^{1/3}$. At equality
  $\mu=\lambda^{2/3}$ on the old lengths this is $\lambda^{8/9}$
  before weighting and $\lambda^{-2/9}$ after weighting. The
  independent count at the high cuts thus loses $\lambda^{1/9}$.
  Separate old grids still lose at least $\lambda^{1/18}$ by (R7).
  This is an obstruction to summing independently initialized
  estimates with those energy inputs.
* **Exact graphs.** Polarization and rescaling the slope in
  M0-06 (5)–(7) give a lower bound relative to $H_{2/3}(J)^2$
  of $c\lambda^{-1/3}\sqrt{\log\lambda}$ on one interval.
  The time and coefficient errors divided by this bound cost
  $O(\lambda^{-1/9}\sqrt{1+j})$. The data size can stay fixed and
  small on the horizontal plane. For separated inputs M0-05
  (R8)–(R10) gives $c\lambda^{-2/9}$ even after $P_j$, by first
  taking amplitudes sufficiently small for each fixed $\lambda$.
  Both lower bounds tend to zero. The global signed potential
  estimate and unweighted positive sum at $8/3$ are still open.
  The Jacobi pairing is addressed after L7 below.

## L6 · 24 December 2026

Use the [synthesis](../work/L6-04-result.md) and
[fresh review](../work/L6-03-audit.md) on $K\subseteq I\subseteq J$
with $2/3\le\gamma\le3/4$. L6.1 and L6.2 require
$r=2^{-j}\le|K|$, $j\ge1$, and small $E$. L6.3 uses the L5
budgets on $I$ with $\mathcal I(I)\le\eta_0$ and allows
$0<|K|<r$ as well. The conclusions include both endpoints
in $\gamma$ and either time direction.

* **Recovery.** For closed cells of length $r$ meeting $K$ take
  $W_m$ enlarged by $4r$ on each side inside $K$. In the range
  $r\le|K|$ the coefficient $\omega_{jm}=r\min_{W_m}\Lambda_j$
  satisfies $\omega_{jm}^2\le 2^{-j}\int_{W_m}\Lambda_j^2$.
  The overlap is at most ten, including cell edges. The kernel
  on $\sqrt{\mu_l}\|q_l\|_\infty$ for $2^{-j/2}\Lambda_j$ is
  $2^{-|j-l|/2}$. Thus (5) gives
  $\sum_{j,m}\omega_{jm}^2\lesssim\mathcal I(K)$ on a common
  $K$. The error in (6) costs $\lambda^{3(1/2-1/z)}$ in $L^z_x$
  from $L^2_x$, $2\le z\le\infty$, $\lambda=2^j$.
  The full recovery error with that factor divided out also
  square-sums for a common form, by projecting the conserved
  source before integrating. The audit (R10) on exact graphs
  disproves both the pointwise slope replacement and the
  bound $\sqrt r\sup_{W_m}B\lesssim\sqrt{\mathcal I(W_m)}$.
* **Source and observation.** The [transfer](../work/L6-02-transfer.md)
  retains all spatial curls, including trace errors of order
  $(a_0\lambda |P|)^{-1}$ times the integrated averaged source
  on a piece $P$ for a lower band radius $a_0\lambda$.
  A bounded value of $\lambda|P|$ depending on the band allows
  direct Bernstein. Equal source cuts give the factor
  $\sqrt{2/N}$ for $N$ pieces with two halves each, while the
  other errors carry $\sqrt{2N}$. Fix $N$ first. These are cuts
  within one comparison interval. The two observation costs for
  a finite positive measure are those of L5 at full aperture.
  The logarithm for $L^2_tL^\infty_x$ persists for gradients
  on the plane, even for a grid of samples.
* **Localized input.** The slope split in (17) costs
  $\mu_l^{3/p_t}$ on $l\le j$ and $\lambda^{3/p_t}$ above,
  for $1/p_t+1/p_x=1/2$. The low gain pays $\mu_l/\lambda$
  directly through equality at $p_t=3$. For $3<p_t<\infty$,
  ordinary observation follows by interpolating (18) and
  $L^3_tL^6_x$. For the Lorentz refinement subtract the low
  part as in [L6-01 (C2)–(C7)](../work/L6-01-recovery.md).
  The coefficient tail $O((|p|+E)rD_j(K))$ pairs with the
  low field of size $O(r^{-1}\sqrt{\mathcal I(W_m)})$.
  The two powers of $r$ cancel also at the ball input.
  This keeps $L^{p_t,2}$ in time for all $2<p_t<\infty$.
  At the output ball, use fixed-scale Bernstein directly.
* **One interval.** For ordinary time restricted to length $d$
  the costs before $D_j(K)$ on $P_j V_j$ are
  $\lambda\sqrt{\log(1+\lambda d)}$ at $(2,\infty)$ and
  $\lambda^{2/3}\min(1,(\lambda d)^{1/3})$ at $(3,6)$.
  On $P_j q$ divide each by $\lambda$.
  The positive contribution at weight $\sigma=1/2$ therefore
  costs at most $C\lambda^{1-2\gamma}\log(1+\lambda d)c_j(K)^2$
  with $c_j(K)=\lambda^\gamma D_j(K)$. At $\gamma=2/3$ the
  power is $-1/3$, at $\gamma=3/4$ it is $-1/2$.
  The actual count and the sum at equality are subjects of
  [L7](../work/L7.md) and [M0.B](../work/M0.md).

## L7 · 24 December 2026

Use [L7-04](../work/L7-04-result.md), the
[independent calculation](../work/L7-01-count.md) and
[fresh review](../work/L7-03-audit.md). Keep $2/3\le\gamma\le3/4$,
$1/2\le\sigma<1$, $\beta=1/(1+\sigma)$, $\alpha=2\beta-1$,
$\gamma_\sigma=\sigma+\alpha/2$, $r_\sigma=2/(1-\beta)$.
Let $K\subseteq J$ have length $h>0$, $X=\mathcal I_\sigma(K)$,
$\lambda=\mu_j\ge2$.

* **Costs.** On each piece $I$ the two costs
  $M^2|I|/\lambda$ and $(\lambda/M)\mathcal J_k(I)$ multiply
  to $D^2$. Add the full mass. Taking $k=\lfloor\beta j\rfloor$
  permits increments $c\lambda^{-\alpha}$ of time plus
  $\mathcal I_\sigma$. For a better count use the crossing
  $2^{3k-2j}h\simeq\mathcal J_k(K)$, with clipping at $0,j$.
  Consecutive ratios increase by factors in $[4,16]$. At most
  two outputs use a given interior choice. Thus for $X\le1$,
  $$
   N_j\lesssim1+\lambda^\alpha R_j,\qquad
   \|R\|_{\ell^{1/\beta}}\lesssim h^{1-\beta}X^\beta,\qquad
   N_j\lesssim1+(\lambda h)^\alpha .
  $$
  At $\sigma=1/2$ [L7-02 (3)–(4)](../work/L7-02-endpoint.md)
  obtains a joint $L^{3/2}(dt\times\text{counting})$ estimate
  after bisection, keeping the local $D_j(I)$.
* **Positive sum.** With $c_j(K)=\lambda^\gamma D_j(K)$,
  the squared cost for $P_j q$ weighted by $\lambda^\sigma$
  is bounded by $C\lambda^{2\sigma-2\gamma}N_j
  \log(1+\lambda h/N_j)c_j(K)^2$. For $\gamma\ge\gamma_\sigma$
  the constant part of the count costs $C h^{2(\gamma-\sigma)}
  H_\gamma(K)^2$ after summation. The excess is bounded by
  $C\sum_j R_j(1+j)\lambda^{-2(\gamma-\gamma_\sigma)}c_j(K)^2$.
  A strict gap beats the logarithm. At equality Hölder with
  $\beta+2/r_\sigma=1$ and Young absorb $X/2$ at cost
  $C h\|(\sqrt{1+j}\,c_j(K))\|_{\ell^{r_\sigma}}^{r_\sigma}$.
  Exponentially decaying weights in L2 propagate this norm
  from the corresponding trace of $q$. At $\sigma=1/2$,
  $\gamma_\sigma=2/3$ and $r_\sigma=6$. The extra data
  requirement is separate from the unweighted strict result.
  For the scalar model, (9) in L7-04 and (6)–(7) in L7-02
  exclude replacing $\ell^{r_\sigma}$ by $\ell^{r_\sigma,v}$
  for $v>r_\sigma$, even under small unweighted energy.
  The sparse example at $8/3$ also defeats every trace
  $\ell^2$ weight $(1+j)^a$ with $a<1/2$. The models do
  not supply exact graphs.
* **Finite time exponents.** Write $1/p_t+1/p_x=1/2$,
  $2<p_t<\infty$. Adding $p_t$-th powers costs
  $\lambda^{2/p_t}\min(N_j,\lambda h)^{1/p_t}$ on $D_j(K)$
  for each projected field. For the time Lorentz norm
  $L^{p_t,2}$ allow the additional factor
  $\min(N_j,1+\log_+(\lambda h/N_j))^{1/2-1/p_t}$.
  At $\gamma=(2+\alpha)/p_t$ the ordinary norm of each
  fixed field follows by spatial square summation. A
  strict larger $\gamma$ suffices for absolute summation.
  At $p_t=3$ the two thresholds meet at
  $\sigma_*=(\sqrt{73}-1)/12$, $\gamma_*=(13-\sqrt{73})/6$.
  At that joint equality the positive sum here needs the
  extra trace norm. At $11/4$ the choice $\sigma=11/18$
  gives gaps $19/1044$ and $1/348$. The estimate of the
  Jacobi forcing below avoids the $p_t=3$ restriction.

## Jacobi forcing at the interval count · 24 December 2026

The [independent proof](../work/M0-07-forcing.md),
[synthesis](../work/M0-09-result.md) and [review](../work/M0-08-audit.md)
use $\sigma=1/2$, $2/3\le\gamma\le3/4$ and $\mathcal I(K)\le1$.
For a scalar $Z$ with the $L^6_x$ representative, the spatial
input blocks of $\Theta,\Theta,Z$ cost
$\lambda^{7a/3-s'}h^{a/3}\min(1,(\lambda h)^{2a/3})$
at reciprocal time $a$ and reciprocal space $1/2-a$.
Here $s'=\gamma,\gamma,1$ respectively and the last field
uses $\mathcal E_K(dZ)$ including the wave source. The ball
for $Z$ uses its gradient via the slice Sobolev inequality.

The base reciprocals $2/7,2/7,3/7$ leave powers
$2/3-\gamma,2/3-\gamma,0$. Transfer $1/28$ from a highest
index to a lowest. The resulting gain $2^{-d/12}$ in the spread
$d$ leaves an $\ell^1$ kernel on the two graph indices after
summing the third, even at $\gamma=2/3$. The two minima pay
$h^{\gamma-2/3}$ each, giving $h^{2\gamma-1}$ overall.
The audit realizes this power with a normal field of an
ambient translation on a rescaled exact graph, for every
admissible plane. This is the forcing and pairing estimate.
The potential on its own in $L^1_tL^3_x$ at $8/3$ is still open.

## L8 · Higher current and mixed sources · 24 December 2026

The [commutation](../work/L8-01-commutation.md),
[independent current proof](../work/L8-02-energy.md),
[synthesis](../work/L8-04-result.md) and [review](../work/L8-03-audit.md)
use the same slope ball throughout $2/3\le\gamma\le3/4$.
With $V_r=\mathbf D^{r-1}\Theta$, $m\ge2$, set $W=V_{m-1}$
and evaluate all but the first slot of $V_m$ on the L0 frame
to obtain $G$. Curl acts on every slot of $W$. The wave
commutator includes both the Ricci term on the derivative and
$\mathbf D\mathbf R$ on the original tensor.

* **Slice estimate.** Spatial slope products for a cubic term
  have $d\ge3$ positive orders $s_i$ of total $m+1$. On
  homogeneous annuli ordered $k_1\ge\cdots\ge k_d$,
  $\prod_i\mu_{k_i}^{s_i}\le\mu_{k_1}^{m-1}\mu_{k_2}\mu_{k_3}$.
  With $L^2$ on the first, the two lower inputs give the
  squared $\ell^2$ norm of the one-sided convolution of
  $\mu_j^{1/2}\|\dot P_jq\|_\infty$ with $2^{-j/2}$ for
  $j\ge0$ in the kernel. It is $O(B^2)$, also below the ball.
  The independent split (E5) uses fractional weight $1/(d-1)$
  at each input. In both proofs the remaining cost is
  $\|q\|_{\dot H^m}\simeq_m\|G\|_2$. For the reverse comparison,
  summing $\mu_j^{8/5}\|P_jq\|_2$ leaves at least $1/15$
  of decay for the spatial segment argument in (8)–(9).
  The current costs $e^{C_m\mathcal I(J)}$.
* **Spacetime estimate.** For $\mathcal I(K)\le1$ the spatial
  derivative of $w=W(e_A)$ has error $Cw$ with
  $\|C\|_\infty\lesssim_m B^2$ and even $\|C\|_3\lesssim_m E^2$
  by (E11). At $a=11/28,12/28,13/28$ the inverted costs
  $\lambda^{3a-1}$ and $\lambda^{3a-2}$ in time supremum
  and time integral give
  $\min(h^a\lambda^{3a-1},\lambda^{2a-1})$ per unit energy.
  This suffices at both lengths for (10). The commutator with
  the inverse frame uses the coefficient increment
  $O_m(\min(1,|y|^{1/2}B))$ and a kernel in reciprocal exponent
  $4/3-a$. Equation (14) transfers the same powers to the top
  spatial slope input. The other two retained inputs use the
  L7 graph bound. The Jacobi sum gives $h^{2\gamma-1}H_\gamma(K)^2$
  per unit energy for every distribution of the derivatives,
  including $(1,2,2)$ on the $V_r$ indices. The concentrated
  graphs in L8-02 attain the time power for $|\Theta|^2|W|$.

These estimates have no extra strictness at $\gamma=2/3$.
L7 uses a weighted trace at equality to supply the mass
bound from data. The separate B1 result below gives a second
sufficient condition for the mass bound.

## L9 · Smooth interval and comparison · 24 December 2026

* **Local construction.** [L9-01 (C1)–(C10)](../work/L9-01-construction.md)
  uses $H^3$ of the slope for local time. The $L^\infty$ tail
  costs $R^{-3/2}\|q^{\rm in}\|_{H^3}$, with $R^{-2}$ in the
  $L^2$ equation error instead. Both powers are attained in
  [L9-03 (R3)](../work/L9-03-audit.md). The $R^{-1}$ outer
  commutator pays for one differentiated cutoff. Keep the
  spatial Lipschitz integral on this local interval. Replacing
  its integrand by $B^2$ in the raw energy fails with temporal
  tilt. After the cutoff limit the L7 mass and L8 order three
  bound permit restart on the common normalized interval.
* **Lower norm and comparison.** For every $s>8/3$ take
  $\gamma=\min(s-2,3/4)$ and small $H^{1+\gamma}$ slope.
  At equality include small
  $\|(\sqrt{1+j}\mu_j^{5/3}\|P_j q^{\rm in}\|_2)_j\|_{\ell^6}$.
  [L9-02 (4)–(6)](../work/L9-02-comparison.md) uses smooth
  $H^2$ increments at pair-dependent cost and the uniform
  M0-09 Jacobi estimate at order zero. The Taylor forcing
  summed over $N$ steps costs $C_{\rm pair}/N$. On spatially
  tilted exact graphs the ratio of its $L^1_t L^2_x$ norm for
  one increment to the squared $L^2$ data distance can grow
  like $R^{3/2}$ by (R8)–(R9). Mesh refinement for a fixed
  smooth pair gives uniform $L^2$ comparison. Smooth extension
  and cone agreement give comparison on physical balls.
* **Real orders.** For $0<a<m$ with $m$ an integer, the
  two tails in [L9-04 (5)](../work/L9-04-result.md) decay
  with exponents $a,m-a$. This gives $X_{s-1}$ even above
  $s=11/4$. At $a=0$ only the ordinary $C_t L^2$ conclusion
  is used. The height needs the ball of $F_0$. [L10](../work/L10.md)
  tests the strong limit and rough uniqueness without assuming
  a mass bound on the competitor.

## M0.B1 · Restricted unweighted endpoint · 24 December 2026

The [shifted count](../work/M0.B1-01-cascade.md),
[optimized descent](../work/M0.B1-02-descent.md) and
[review](../work/M0.B1-03-audit.md) yield
[B1-04 (1)–(4)](../work/M0.B1-04-result.md).
One fixed shift $A$ leaves $2(1+A)+1-2A=3$ after two
transitions. Reoptimizing the count gives exponents
$B_0=0$, $B_{i+1}=3(B_i+1)/2$, $p_i=(B_i+1)/2$.
With $a=3/2$, exclusion of $D$ initial indices $n_i\ge m$
meeting all three tests
$$
 \mu_{n_i}^{5/3}\|P_{n_i}q(t_0)\|_2\ge[2a^i(1+n_i)]^{-p_i},
 \quad \tfrac12\le n_{i+1}/n_i\le\tfrac45,\quad
 |n_{i+1}-2n_i/3|\le C_0 a^{i+1}\log_2(2+n_i)
$$
gives $\mathcal I(K)\lesssim[(D+1)a^{2D}+a^D m]h^{1/3}H_{2/3}(K)^2$
under the mass bootstrap. Use the last two tests only at actual
transitions. For $N$ annuli of index width $w$ including cutoff
overlap take $D=N+1$, $m>5(w+1)$. The threshold for strict
improvement may depend on $D,m$. The time exponent is sharp on
the exact one-annulus examples at $h=\lambda^{-1}$.
Arbitrarily long chains remain possible in the numerical tests.
The unrestricted positive sum and the [joint operator](../work/M0.B2.md)
on general graph backgrounds remain open.

## L10 · Rough completion and local uniqueness · 24 December 2026

Use the [flow calculation](../work/L10-01-flow.md), [physical
comparison](../work/L10-02-local.md), [audit](../work/L10-03-audit.md)
and [verdict](../work/L10-04-result.md). For $a=s-1$ take
$r=1+\gamma=\min(a,7/4)$.

* For $s>8/3$ only the lower $H^r$ perturbation slope must be
  small. At $s=8/3$ also require the small weighted $\ell^6$
  trace $Z$. The L9 tails with exponents $a,m-a>0$ survive a
  polynomial weight ratio. Low blocks converge by comparison.
  This gives continuous dependence in $X_a$ and the natural
  continuous Sobolev class with the initial height ball.
* The derivative residual in (F6) gains $2^{-(2\gamma-1/2)j}$.
  At $\gamma=3/4$ the low-input power becomes zero after taking
  out $2^{-j}$. Sum the kernel in the input difference against
  two square sequences before taking a time supremum. A tilted
  exact graph with annular velocity attains this rate. The
  derivative tail after weighting gains $\gamma-1/2$.
* In the strict case one may raise $\sigma$ from $1/2$ by
  $(\gamma-2/3)/2$ in L7. At equality keep $\sigma=1/2$.
  In both cases (F9) retains the time power $h^{2\gamma-1}$
  in the vanishing tail of the squared mass. At equality use
  weighted convergence of the input. Unweighted convergence
  on a small weighted ball suffices for $X_{5/3}$ alone.
* The physical cone argument works for locally essentially
  bounded $H^r$ slopes with locally uniform timelike margin.
  At equality add local essential boundedness in $Z$. The
  rescaling gain $R^{r-3/2}$ suffices for small compatible
  extensions at every slice. The global $L^2$ stability of
  perturbations on one plane becomes quantitative comparison
  on small physical balls for arbitrary such solutions.
  Agreement extends by covering. The audit shows sharpness of
  speed one and the failure of a weighted inference for
  compatible paths without the equation.

## L11 · Physical patches · 24 December 2026

The [point](../work/L11-01-patching.md) and [mean](../work/L11-02-comparison.md)
plane derivations and [review](../work/L11-03-audit.md) give
[L11-04 (1)–(7)](../work/L11-04-result.md). For
$a=s-1$, $r=1+\gamma=\min(a,7/4)$ and $R=2^{-k}$, set
$G=(\phi_1,\partial_z\phi_0)$ and $D_b=\|G\|_{\dot H^b}+R^{-b}\|G\|_2$.

* The uniform extension smallness is $O(R^{r-3/2}\|G\|_{H^r})$
  for $s>8/3$. The sum of squared plane slopes and unit
  extensions in $H^a$ is $O_a(R^{2a-3}D_a^2)$. From unit
  block $l$ to physical $j$ the kernel after dilation costs
  $R^{1/u+3/v}\min(1,2^{m(l+k-j)})$ in $L^u_t L^v_x$.
  Take even $m$ strictly above the positive output order.
  For $(u,v)=(\infty,2)$ this gives $X_a$ bounded by $C_a D_a$
  and $X_\gamma$ for all derivatives by $C D_r$ after the
  extra $R^{-1}$. The $R^{-a}$ price is forced in the sum
  of individual cut norms by a velocity constant on a ball.
* At $(2,\infty)$ the order $1/2$ cancels the time factor.
  With $h=|K|/R$ the mass payment uses
  $h^{2r-3}R^{2r-3}=|K|^{2r-3}$. At weighted equality use
  $\ell^2$ over patches inside the weighted $\ell^6$ over
  frequency, and keep $\sqrt{1+k+j}$ through unit synthesis
  for $Z_J$. In the mass estimate use the unshifted weight.
  Then $h(R^{1/6})^6=|K|$. The audit gives dispersed compatible
  velocities with finite global $Z$ but divergent $\sum_i Z(E_i)^2$.
* Physical comparison on arbitrary shrinking balls uses
  the convex mean of the height difference before a cutoff.
  Constants remain bounded on thin intersections. A lower
  norm bound and timelike margin along any sequence at a
  finite endpoint give a common restart time. This uses
  $Z$ at equality. The [full proof audit](../work/L12-04-audit.md)
  checks all preceding strict thresholds together.

## L12 · Composition · 24 December 2026

Use [L12-05 (1)–(6)](../work/L12-05-result.md) in the strict
range. The bootstrap starts on the exact smooth limit.

* For $\Delta=\gamma-2/3>0$, $\vartheta=1/3+2\Delta$ and
  $y=\lambda h$, the optimized count leaves
  $h^\vartheta y^{-2\Delta}\log(1+y)$ in the coefficient of
  $\mathcal I(K)^{2/3}$. Its supremum costs $O(h^\vartheta/\Delta)$.
  Young gives $O(h^\vartheta e^2+\Delta^{-3}h^{3\vartheta}e^6)$.
  The sufficient trace size $c\Delta^{3/4}$ makes the normalized
  block bounds uniform. The optimal gap dependence remains open.
* The finite reciprocal time exponents include $1/3$,
  $1/2$, $(8+i)/28$ and $(12+i)/28$ for $i=0,\pm1$.
  Higher orders pay a constant in the integrated energy
  without changing the smallness threshold. A quadratic
  Taylor estimate uniform in the pair fails. Take the mesh
  limit at fixed smooth data. For the collar keep its width
  fixed through the comparison, then shrink it.
* In physical variables the normalized mass row and
  derivative row both cost $R^{3/2-r}$ from unit cells.
  The supremum over subintervals can precede the block
  square sum. Exponential tails of the output from the
  data in L12-05 (6) give continuity in that norm on a
  common interval. Bounded families need no uniform
  tail assumption for existence.

## M0.B2 · A common launch · 24 December 2026

The [flat bound](../work/M0.B2-01-flat.md), [homogeneous
model](../work/M0.B2-02-model.md) and [fresh review](../work/M0.B2-03-audit.md)
yield [B2-04 (1)–(5)](../work/M0.B2-04-result.md).

* At cap aperture $\theta$ the flat Gram operator costs
  $\lambda^2\log(1+\lambda\theta^2d)$ for the whole group of
  length $d$. The strictly off-diagonal blocks cost at most
  $C\lambda^2\lceil\log_2 m\rceil$ for $m$ pieces. Both orders
  are attained. For $m=1+j$, full aperture and equal lengths
  $\lambda^{-1/3}$, independent unit launches give squared
  cost comparable to $\lambda^2(1+j)^2$.
* The joint upper bound holds with smooth time-dependent
  coefficients constant in space and bounded metric variation
  as in B2-02. An isotropic layer of width $2\lambda^{-2}$
  reflects a wave with order-one coefficient, defeating the
  stronger flat two-piece crossing estimate. Separately, the
  rotation test has matching traces and small square sums of
  local wave errors yet exceeds the joint bound. Neither test
  is an exact graph counterexample.
* For actual graphs the conditional cost after grouping is
  $\lambda^{-1/3}(1+j+N_j)c_j^2$ at $\gamma=2/3$.
  The absorption uses launch at any interior time and small
  total errors as in B2-04 (3). The product (4) and outgoing
  complementary traces are tested below. For a large group ratio
  $A_*$, (5) forces $\mathcal J_k\gtrsim A_*^{3/2}/\sqrt{\lambda d}$
  at $2^k\simeq\sqrt{A_*\lambda/d}$. Use this with B1 in the
  two-piece test on a spatially varying background.

## M0.B2 · Changing anchors · 24 December 2026

Use [B2-05](../work/M0.B2-05-transition.md),
[B2-06](../work/M0.B2-06-edge.md), the [referee](../work/M0.B2-07-audit.md)
and [independent check of (R4)](../work/M0.B2-07b-check.md).
The [verdict](../work/M0.B2-08-result.md) separates three effects.

* On two neighboring pieces with a common launch, the
  crossing operator costs $O(\lambda^2)$ at apertures
  $\min(1,(\lambda d_i)^{-1/2})$. The matching lower bound
  uses a smooth exact graph, $d_i\simeq\delta=\lambda^{-1/3}$,
  spatial width $\delta^2$ and radial superposition with
  $L^1_x$ test cost $\delta^{7/2}$. The quotient is
  $\simeq\delta^{-6}$. Full aperture can still cost a logarithm.
* At the upper edge of a sharp data band a smooth exact
  graph gives radial drift of size $\simeq\alpha\lambda^{2/3}$
  in B2-06, larger than the packet width $\lambda^{1/2}$.
  The cubic Taylor term reduces the integrated phase error
  from $O(\lambda c^3)$ to $O(\lambda c^4)$ at
  $c\simeq\lambda^{-1/3}$. Thus the prescribed sharp reset
  can lose order-one energy on actual L4 comparisons.
  This concerns scalar data on the graph.
* With the launch strictly inside the band, put
  $\mathfrak a=\sum_i(\Delta_i+E M_i^{-1/6})$.
  The common exact-metric reference gives a product bound
  $e^{C\mathfrak a}$. Summing actual jumps costs at most
  $C_{\rm gap}e^{C\mathfrak a}\sqrt m\,\mathfrak a$ per unit
  of input. Include the L4 forcing cost separately.
  A matrix test attains the square root for the projection
  algebra alone. On smooth backgrounds with an extra $H^3$
  bound, $m\le1+j$ and $M\simeq\lambda^{2/3}$, the error
  tends to zero. For $\mathcal J_k(K)\gtrsim m\lambda^{-1/3}$
  on length $m\lambda^{-1/3}$ the bound in (6) can cost
  order $m$ in the exponent. The following test uses
  alternating comparable cutoffs and the B1 initial windows.

## M0.B2 · Alternating cutoffs · 24 December 2026

[B2-12](../work/M0.B2-12-result.md) uses $\lambda=N^3$,
$M=N^2$ alternating with $M/2$, $m=1+j$ and
$|I_i|=\kappa/N$. The [review](../work/M0.B2-11-audit.md),
[pulse calculation](../work/M0.B2-11b-review.md) and
[periodic check](../work/M0.B2-11c-resonance.md) separate
the following claims.

* In [B2-09](../work/M0.B2-09-products.md) the tilted train
  has $H^{5/3}$ slope cost $O(m\alpha N^{-7/96})$ at the
  initial face. The trace error through the actual inverses
  costs $O(mN^{-1/256}e^{C\alpha m})$ for small fixed
  $\alpha$. The periodic gain still gives
  $P_*\ge c e^{c\alpha m}$ on interior launches. Vanishing
  total jumps coexist with growing wave error. The added
  initial blocks of size at least $(1+n_d)^{-1}$ in the
  slope norm cover any fixed depth of the B1 windows.
* In the independent pulse example use
  $\nu=N^{19/10}$, $\delta=N/\nu$. The phase parameter
  $N^{1/5}$ times $m^{3/2}\sqrt\delta$ tends to zero.
  The trace Jacobian yields an unbounded supremum by
  taking the frequency limit at fixed depth first.
  The periodic calculation with a ray amplitude in B2-11b
  (1) is only a model test.
* On the [horizontal beam](../work/M0.B2-10-beam.md) of
  slope size $\beta=\alpha/N$ and aperture
  $\theta_b\simeq(mN)^{-1/2}$ the coarse curvature costs
  $O(M^2\beta^2\theta_b^2)$ by cancellation of Gauss
  minors. This power is attained on a spatial component.
  Parallel-plane flux gives $M^{-1/2}$ in spacetime
  $L^2$. The L4 forcing sum costs $O(m/\sqrt N)$ per
  unit input. A single free comparison across the group
  has sharp forcing cost of order $\sqrt{m/N}$ with fixed
  parameters. Its joint observation and one-form transfer
  prove (B2.1) there. No uniform endpoint follows.
* The adaptive choice B2-12 (8) fails as detailed below.

## L13 · Connection tails · 24 December 2026

[Lemma 1](../tex/frame.tex) and its [review](../work/L13-03-audit.md)
require a small $H^{1+\gamma}$ slope, $2/3\le\gamma\le3/4$.
The $L^{3/2}$ cutoff kernel in the time row costs $\mu_j$.
The additional factor in [L13-02 (T5)](../work/L13-02-time.md)
is $E_t\mu_j^{1/2-\gamma}$. The connection increment costs
$d_j\Lambda_j$ on each slice in the full positive component norm.
With $B_{>l}^2=\sum_{j>l}\mu_jd_j^2$, the finer bound is
$$
 \sum_{j>l}d_j\Lambda_j
 \lesssim B_{>l}^2+
  \left(\sum_{k\le l}\mu_kd_k\right)\left(\sum_{j>l}d_j\right)
 \lesssim B B_{>l}.
$$
The temporal high block on a low spatial background in §3.3
gives order $A\epsilon$ against a squared tail of order
$\lambda\epsilon^2$. At time tilt, the separate second derivative
test in L13-03 has ratio of order $|\ell_0|\eta\lambda^{1-\gamma}$
to $\mu_0\Lambda_0$ at fixed small $\eta$.

## L14 · Sharp time input · 24 December 2026

[L14-04 (1)–(3)](../work/L14-04-result.md) uses $\delta=\gamma-1/2$
and $\vartheta=(1-2\delta)^{-1}$. At $M=\mu_j$ the isolated
residual costs $M^{3/2-\delta} E_t B$, sharp for a time tilt.
With the first term $M\Lambda_j$ retained, the additional cost is
$M^{3/2-\delta\vartheta}(|\ell_0|E_{>j})^\vartheta B_{>j}$.
Here $E_{>j},B_{>j}$ use only the strict upper tails at that time.
The power $\delta\vartheta$ ranges from $1/4$ to $1/2$.
The cubic contribution fits $M\Lambda_j$ since
$3-2\gamma\vartheta\le1$. The tilt refinement is unnecessary
for the source estimate. Only $\mu_j^{3/2}B$ is used there.

The [two-carrier test](../work/L14-03b-source.md) produces a
nonzero time derivative of the signed trace at $j=1$ with
$P_1 q=0$ at the face. In the full bracket one needs the
$\|\partial_t P_j q\|_2$ input even with the density.

## L15 · Sharp weights for translations · 24 December 2026

[L15-04 (1)–(2)](../work/L15-04-result.md) keeps each
displacement fixed through the time integral for either source
density. The numerical kernel costs
$\asymp\theta/\sigma+\theta^r/r$ with
$\sigma=1-\gamma-\nu_+>0$ and $r=\gamma-\nu_->0$.
The [square sum of the products](../work/L15-02b-square.md)
replaces these denominators by $\sqrt\sigma,\sqrt r$ for
the actual integrated source estimate. For each weight with
nonnegative gaps let $g_j=\omega_j\mu_j^\gamma$. The sharp
factor is comparable to
$$
 \sup_{k\ge0}
   \left(\sum_{j\ge0}(g_j/g_k)^2\min(1,\theta 2^{k-j})^2\right)^{1/2}.
$$
[The audit](../work/L15-03b-audit.md) and
[additional check](../work/L15-03c-column.md) test this on
exact two-block data, including $k=0$. The trace of column
zero realizes the lower bound on every admissible plane.
The uniform integrated estimate fails at either zero gap.
Projected slice bounds survive even at simultaneous equality.
The separate time suprema used in propagation are stronger
than the slice norm by a numerical disjoint-support test.

## L16 · A single finite trace · 25 December 2026

Under the smooth graph hypotheses in [L16-04](../work/L16-04-result.md)
and $2/3\le\gamma\le3/4$, the two directions of the moving cutoff
give $G\in C(J,L^2_x)$ from local $C^1$ through the faces, one
finite trace and $\mathcal LG\in L^1_JL^2_x$. The integrated
mass inequality has coefficient one. It applies to finite
arrays with no smallness assumption on $\mathcal I(J)$.
The four Codazzi columns cost one $e^{C\mathcal I(J)}$.

Write $\delta_p=E(|p|+E)$. The face comparison costs sharply
$C\delta_p$ by [the exact one-block test](../work/L16-02-geometry.md).
The separate conserved coordinate density gives
$\sup_J\|q\|_2\le(1+C\delta_p)\|q(s)\|_2$. The [growth test](../work/L16-02b-slope.md)
and [independent review](../work/L16-03b-slope.md) attain the
order of the excess even as $p\to0$. Exact low-frequency data
keep the ball trace necessary on a common time interval.
The reconstruction below retains separate time suprema per block.

## L17 · Reconstruction · 25 December 2026

On the given smooth graph the [weighted reconstruction](../work/L17-04-result.md)
allows both $\nu_+=1-\gamma$ and $\nu_-=\gamma$. In the spatial
commutator the unweighted decay rates $3/2-\gamma,1+2\gamma$
leave margins $1/2,1+\gamma$. The sharp uniform gain is
$\delta=\gamma-1/2$ on the actual forward and inverse inputs.
For the single choice $p=0$, $\omega_j=\mu_j^{-\gamma}$,
these inputs admit the sharp gain $2\delta$. Arbitrary test
inputs may still attain only $\delta$. Reconstructing the slope
requires $\omega_0\|P_0q(t_0)\|_2$ in addition to the frame norm.
No interchange of a time supremum with a dyadic sum is used.

For the differentiated divergence commutator $C_j$ in (L17.4),
$$
 \|(\mu_j^{\gamma-1/2}\|C_j\|_{L^1_JL^2_x})_j\|_{\ell^2}
 \lesssim\int_J (|p|+B)B E_t\,dt .
$$
The horizontal example uses a low temporal slope of size
$\alpha$ and velocity of amplitude $\alpha\lambda^{-1/2}$
at envelope width $\lambda^{-(1+2\gamma)/3}$. It forces a
loss of $\sqrt\lambda$ relative to $\mathcal I(J)H_{\gamma,1}$.
For $p\ne0$ even a fixed output fails as amplitude tends to zero.
This is an exact obstruction for an absolute source. The
short estimate with factor $|J|\mu_j^{1-\delta}$ leaves the
long indices for [chord averaging](../work/L18-04-result.md).

## L18 · Chord averages · 25 December 2026

[The chord bound](../work/L18-04-result.md) uses $r=\mu_j^{-1}$
at arbitrary resolution. At $|h|\lesssim r$ its derivative
costs $O(B(t)^2+B(t')^2+r^{-1}\mathcal I([t,t']_*))$. At
scale $r$ compatible velocity of size $d=\alpha r^{\gamma-1/2}$
attains $d^2/r$ on each plane. The full normal difference
can have size $d$. For $j\ge1$, $r\le |J|$ and either sign,
the volume Jacobian has no linear slope error. The mean
coefficient is bounded by
$$
 C\min\{E^2,rB(t)^2+\mathcal I([t,t+\iota r/8]_*)\}.
$$
This attains order $d^2$ on the same data. The [coordinate
kernel test](../work/L18-03-audit.md) gives the larger
$\delta_p$ order after multiplication by $r^4$ at nonzero
tilt. On $I$ inside one closed half the change of the averaged
norm is at most $C(\delta_p+\mathcal I(I^+))D_j(I^+)$ with
$I^+=I+\iota[0,r/8]$. The translation bounds apply at each
fixed displacement. The next [flat residual](../work/L19.md)
must be checked before matching the two signs.

## L20 · Optical family · 25 December 2026

For the cutoff height $A$ of [Lemma 1](../tex/rays.tex) the
extra term beyond $CM\Lambda$ in $\|\partial_t^3 A\|_\infty$
can be taken as $C|\ell_0|^{(1+\gamma)/(1-\gamma)}
e^{2/(1-\gamma)} M^{(3-4\gamma)/(1-\gamma)}$ with $e$ the
slice tail above $k$. It ranges from $C|\ell_0|^5e^6 M$ at
$2/3$ to $C|\ell_0|^7e^8$ at $3/4$. The [exact tests](../work/L20-03-audit.md)
give sharpness after subtracting any fixed $CM\Lambda$.
At nonzero time tilt the signed wave row can also exceed any
fixed multiple of $\Lambda R/M$ at the anchor. The additional
integrated cost from this term after multiplication by the
height tail is $O(E^6D/M)$.

Only the lower derivative bounds enter [Lemma 2](../tex/rays.tex).
Here $D=\sqrt{Md\mathcal J}$, $\mathcal J\lesssim EM^{-\delta}D$
and $P_M K/M\lesssim EM^{-\delta}+D$. A first label derivative
on $d\mathcal C$ costs $P_M K+\Lambda$. The bound on
$d\sup_I\Lambda$ that a cruder angular estimate could require
does not follow from $D$ alone. The [restriction example](../work/L20-01-rays.md)
keeps the original constants even when restricting to shorter pieces.

## L21 · Fixed-time operators · 25 December 2026

For small $E,D$ in (1) of the [verdict](../work/L21-04-result.md),
the [frequency divergence](../work/L21-01-fixed.md) leaves at
most one chord average of the tail gradient, costing
$\tau\lesssim EM^{1/2-\gamma}$. The cube argument uses four
frequency integrations and five derivatives in eight box
variables, summed by Parseval before frequency integration.
Differentiate in $M^{-1}\partial_{x,y},M\partial_\xi,\partial_z,\partial_w$
before substitution. No smallness of $(\lambda/M)\mathcal J$
is required for these bounds. The vertical contraction already
reduces the absolute principal defect to $C\Lambda^2/M^2$.

The [independent multiplier](../work/L21-02-sharp.md) controls
the actual Taylor remainder by $C_{G,r}\tau^r$. For absolute
kernel majorants with costs $\tau^r P_M^a$ at $\gamma=2/3$,
retaining $\tau$ needs $r\ge1+6a$. Directional, separate
and coupled integrations give $a=3,5/2,2$ respectively.
The [audit](../work/L21-03-audit.md) gives exact tests of
the powers on unit time. Sharp annular comparison fails
by a separate example, with failure of compressed coercivity
at the inner edge. A sharp restriction after a smooth
plateau remains possible.

## L22 · Matching and wave error · 25 December 2026

For the [two trace rows](../work/L22-04-result.md), let
$\beta=\min(1,b_0)$ and $\kappa=\eta_*/\beta^2$ with
$\eta_*=C_\vartheta(E+D)$. Inversion holds for $\kappa<2$.
The [complementary estimate](../work/L22-01-traces.md)
has coefficient $\eta_*/\sqrt{4-\kappa^2}$ against
$\|D_0^{-2}d_s\|_2$, including leakage to the ball.
At either sharp incoming edge the uniform lift may fail.
The trace product error also admits
$C_\vartheta((|\ell|+E)(E+D)+D^2)$. Dependence on $D$ alone
has no matching lower bound here.

The [combined wave estimate](../tex/error.tex) uses
$M\|h\|_\infty\lesssim K+\sqrt{(d+M^{-1})K\Lambda}$ from
the original anchor. The principal part costs
$C_\vartheta\lambda\Lambda^2/M^2$. The stronger
[separate wave estimate](../work/L22-02-wave.md) costs
$C_\vartheta(K+\Lambda R/M)$. Dropping $K$ fails in operator
norm, even at zero initial optical Hessian on a time tilt.
The integrated principal order is attained, so small $E,D$
alone do not ensure small forcing. Use the full
$e^{C\mathcal I(I)}$ in comparison from any trace in either
direction. See the [audit](../work/L22-03-audit.md).

## L23 · Angular sublevels and observation · 25 December 2026

The [one-interval estimate](../work/L23-04-result.md) uses
$G=E M^{-\delta}$, $\mathcal V=(\lambda/M)\mathcal J$.
Transport of the label gradient and a shift of the pole
give residual area at most $C G^2\mathcal J/(M S_0)$
near the cone. Here $S_0=|t-s|+|x-y|$. A fixed bound on
$G^2\mathcal V$ suffices for both observation bounds.
The [additional displacement](../work/L23-01-cone.md)
uses only $D^2(M\sup|h|)^2\mathcal V\lesssim1$ and needs
no forcing restriction for $MS_0\ge1$. A value-only
perturbation need not have the required angular decay.

The [rank-one angular test](../work/L23-02b-degenerate.md)
on a fixed smooth tilted graph, cutoff and good anchor defeats
the full scalar kernel and both observation estimates at
unrestricted forcing. This concerns the corrected family.
The [single-interval logarithm](../work/L23-02-observation.md)
also occurs for real exact gradients with small budgets,
while observing on one causal path costs less. Neither
test accumulates over a frequency cascade on a single graph.
See the [referee](../work/L23-03-audit.md) and
[geometry review](../work/L23-03b-check.md).

## M0.B2 · Simultaneous good anchors · 24 December 2026

[B2-16](../work/M0.B2-16-result.md) uses $R=2^{r^2}$, $j=3r^2$,
$m=1+j$, $\nu=R^2 2^{-r}$, $\delta=R/\nu$,
$H=\lfloor c_*r\rfloor$. The graph has a nonzero spatial tilt.
All candidate tuples together cost
$E\lesssim\sqrt m\,2^{r/3} R^{-7/60}$, with
$\mathcal I(J)\lesssim\kappa m\delta$. Pulse spacing $2^{4r}$
gives integrated phase error $O(r^2 2^{-4r})$ before the carrier
factor of order $2^{2r}$. One must retain the common $lF$ at
the cuts and the actual coarse height at each anchor.
The squared adjoint estimate costs $O(r^2 2^{-2r})$, the inverse
$O(r2^{-r})$. With $3c_*\log C<(\log 2)/2$ the larger jump
bound $Cm^2 C^{3H+1}r2^{-r}$ on the beamless family vanishes.
The [two](../work/M0.B2-15-audit.md)
[reviews](../work/M0.B2-15b-check.md) verify forced growth
of a prefix with all interior anchors good, and of the full
product on a separate family for every good choice. This tests
scalar data chosen after the anchors.

## M0.B2 · Single spatial shear · 24 December 2026

[B2-20 (1)–(5)](../work/M0.B2-20-result.md) applies to the
[tilted train](../work/M0.B2-09-products.md) without inserted
blocks, $3\mid j$, $\nu=2^{j/3}$, $m=1+j$, $\lambda=\nu^3$,
$M=\nu^2$, $K=[0,\kappa m/\nu]$. Uniformity in launch time
includes both faces. With $a=\alpha/\nu$ the minimum free
energy lift has sharp gradient leakage of order $a$ at either
edge. A different smooth cutoff lift costs $C_d a\nu^{-d}$
through $d=30$ by the scaled $H^{32}$ approximation.
At scaled pulse width $W=\nu^{1/16}$ and spacing $d_0=\kappa\nu$,
the free null flux gives sharp integrated wave error
$\asymp a^2\nu m\sqrt{d_0 W}=\alpha^2\sqrt\kappa\,m\nu^{-15/32}$
in operator norm. The cap estimate uses free labels. Full
aperture gives the joint squared cost $O(\lambda^2 m)$ and
the transfer gives (B2.1) on the group.

For the [smooth low slopes](../work/M0.B2-19b-test.md) with
initial height $\varepsilon x_1\chi$ or
$\varepsilon x_1 e^{-|x|^2}$, $\varepsilon=\nu^{-1/2}$,
the same shear forces cost $\gtrsim\kappa m\nu$ on selected
interior inputs even for small leakage. This refutes the
general comparison error bound for this prescription. The
general slope estimate is open. The following experiment tests
the constant-slope identity after (7).

## M0.B2 · Gaussian spatial freezing · 24 December 2026

For $h=\kappa m/\nu$, $m=1+j$, $\lambda=\nu^3$, $M=\nu^2$,
$\Gamma=\lambda h$, use the spatial tilt and initial Gaussian
in [B2-24](../work/M0.B2-24-result.md). On the smooth profile
at $\varepsilon=\nu^{-1/2}$ and width one, (3)–(6) give exact
launch on the original sharp band for compact Cauchy data per
patch, or exact projected launch with $O_L(\Gamma^{-L})$
leakage using a wider smooth annulus and sufficiently many
scaled derivatives. The second-order bound $O(\Gamma^{-2})$
only needs the derivative counts of [B2-22](../work/M0.B2-22-traces.md).
The joint squared cost is $O(\lambda^2\log(1+\lambda h))$.
The integrated forcing is sharply $\asymp\kappa^3m^3/\nu$
in operator norm at any launch. The cutoff derivatives are
supported outside the frozen propagation region.

[The edge tests](../work/M0.B2-23b-edges.md) allow order-one
complementary gradient at a cut at least $h/m$ from launch.
At fixed small positive amplitude the sharp forcing grows
like $\varepsilon^2\kappa^3m^3$. At $\varepsilon=\nu^{-1/2}$
and width $C_*h\le\delta\le1$ the
[concentration test](../work/M0.B2-23c-width.md) gives
$\asymp\kappa^3m^3/(\nu\delta^2)$, already divergent when
$\delta=\nu^{-1/2}$. These examples meet the piece budgets.
The graph estimate is preserved on these smooth families.
The comparison does not give a general graph result.
The transported phase below tests both failures.

## M0.B2 · A transported phase correction · 25 December 2026

With the same $K=[0,h]$, $\Gamma=\lambda h$, $\alpha=h/\delta$,
$\beta=\varepsilon\alpha$, [B2-28 (1)–(6)](../work/M0.B2-28-result.md)
give the forcing cost $\Gamma\beta^2\alpha$ in operator norm.
The launch time derivative in (4) costs $O(\beta^2)$ before
the compact velocity solve. Uniformly over $C_*h\le\delta\le1$
at $\varepsilon=\nu^{-1/2}$, $2L+1$ iterations suffice for
leakage $O_L(\Gamma^{-L})$ at launch. The joint observation
retains one logarithm. The [range audit](../work/M0.B2-27c-range.md)
uses the polar Hessian bound since $\Gamma\beta^4$ may grow.

The forcing goes to zero on both proposed profiles. The
[packet test](../work/M0.B2-27b-width.md) gives both the
sharp lower bound and order-one leakage at a specified later
edge. For $\varepsilon=\nu^{-1/2}$ and $\delta=\nu^{-2/3}$
the forcing grows like $\kappa^4m^4$. A separate L6 cutoff
still gives (10) on all these exact graphs. The Taylor and
operator arguments use extra scaled derivatives. They leave
(11) open at $s=8/3$.

## M0.B2 · Exact train through the Gaussian · 25 December 2026

For $M=\nu^2$, $\lambda=\nu^3$, $m=1+j$, $h=\kappa m/\nu$,
$a=a_*/\nu$, take the original B2-09 train through a stationary
point of the Gaussian at $\varepsilon=\delta=\nu^{-1/2}$.
The mixed data have small $H^{5/3}$ slope and small weighted
L9 trace. The full-slice error in scaled $H^{32}$ costs
$O(a\nu^{-3/8})$. The persistent $M$ block forces the
[piece count and positive budget lower bound](../work/M0.B2-32-result.md)
even with variable cutoffs. The actual output at $\lambda$
is small by separation.

For the common comparison with both signs the low jet
transport costs $\Gamma\beta^2(h/\delta+c+\beta^2)+\beta^2$
in the remaining interior terms, where $\Gamma=\lambda h$,
$\beta=h$, $c=h+a$. The sharp isolated train costs on unrestricted
labels are $\Gamma\beta a\sqrt{W/(\kappa\nu)}$ and
$\Gamma a^2\sqrt{W/(\kappa\nu)}$ with $W=\nu^{1/16}$.
The [trace argument](../work/M0.B2-30b-trace.md) uses a
longitudinal weight with squared integral $O(mW/M)$.
The launch leakage is $O(c+\Gamma^{-1}+\beta^2)$ and the
full integrated error tends to zero. The [joint estimate](../work/M0.B2-30c-observation.md)
uses $\Gamma\beta^4=o(1)$ on this family. The [operator audit](../work/M0.B2-31b-trace.md)
checks the transfer. Recheck the weight and low Taylor bounds
for other profiles. The descending insertions are treated below.

## M0.B2 · Significant descending chains · 25 December 2026

The [full trace calculation](../work/M0.B2-36-result.md) takes
$\nu=2^{j/3}$, $n_1=2j/3$, $n_{d+1}=\lfloor2n_d/3\rfloor$,
$r_d=1+n_d$ and velocities of norm $2\mu_{n_d}^{-5/3}/r_d$
on pairs of balls of radius $\nu^{-20}$. For $n_D\to\infty$
every B1 threshold is met and
$$
 e\asymp r_D^{-1},\qquad Z\asymp r_D^{-1/2},\qquad
 Z^6/e^2\lesssim r_D^{-1}.
$$
The weighted theorem therefore still supplies a small mass
on this family. Subtract the free chain and the exact base
solution before estimating the global residual. The new
scaled slope remainder is $O(\nu^{-27}\mu_{n_D}^{-2/3}/r_D)$
in $H^{32}$. The total forcing of the prescribed matched
compact lift has sharp operator norm
$\asymp\kappa^{3/2}m^2a_*\nu^{-15/32}$ by the
[difference flux test](../work/M0.B2-34b-forcing.md).
The positive budgets still force $\asymp1+\kappa m a_*^2$
pieces, but a single lifted comparison gives (B2.1) on
the group. A significant block at $j$ would invalidate
the initial high derivative shortcut in (3) of B2-36.
The [test (9)](../work/M0.B2-36-result.md) is addressed below.

## M0.B2 · Significant output · 25 December 2026

Add a velocity pair centered at $\pm\lambda\mathbf e_1$ of
$L^2_x$ norm $2\nu^{-5}/m$. For $0<\Delta\le\nu^{-5/2}$
the [weighted comparison](../work/M0.B2-40-result.md) costs
$O(\nu^{1/64}\Delta^{3/2})$ through 32 spatial derivatives
scaled by $\nu^{-1}$ in $z$. At radius $\nu^{-40}$ this gives
$O(\nu^{-28+1/64})$ in the ordinary scaled $H^{32}_z$.
The output persists at $(2+o(1))\nu^{-5}/m$ in $L^2_x$.
Fixed rescaled bumps give a lower bound $\nu^{-126}$ up to
constants on the squared ratio (4), contradicting the extension
of B2-36 (3) at order 67. The joint comparison still yields
(B2.1). For retarded observation keep the prescribed launch
term from differentiating the time restriction. The mixed
operator and transfer are reviewed in [B2-39](../work/M0.B2-39-audit.md).

## M0.D · Characteristic flux and the endpoint count · 25 December 2026

On the two reviewed mixed families $M=\nu^2$, $m=1+j$,
$h=\kappa m/\nu$, $\beta=h$, $a=a_*/\nu$, $W=\nu^{1/16}$.
The [current](../work/M0.D-01-flux.md) and [Fourier trace](../work/M0.D-02-fourier.md)
give the same mixed estimate for both signs. A factor $C_{\rm tr}$
in squared flux changes the main cost to
$O(\sqrt{C_{\rm tr}}\,\kappa^{3/2}a_*m^2\nu^{-15/32})$.
Thus any fixed polynomial loss in $m$ preserves smallness.
Sharp order uses a bounded loss and the train polarization
error $o(a\nu^{-15/32})$. For the same output insertion as
B2-36 (9) the [localized calculation](../work/M0.D-08-result.md)
extends polarization, forcing and transfer to shell velocities
with $m\nu^5\|\widehat V_0\|_1\lesssim\nu^{-1/2}$ at fixed
$\|V_0\|_2=2\nu^{-5}/m$. A pair of radius $\nu^{-1/3}$ suffices.
The normalized error is $o(\nu^{-2}/m)$ after splitting at
$m M\delta$ in scaled variables. The direct ratio (4) costs
$C|I|m^2\nu^{-1+2/64}$ there. At fixed radius the
[local shear](../work/M0.B2-42-result.md) with split
$\nu(\nu/P)^{1/20}$ gives $E_{16}^\infty(q^\circ-q)=o(a/\nu)$
and relative phase $O(m^3\nu^{-3/2+1/64})$.

More generally for the same mixed data, real shell velocities
$\big||\xi|-\lambda\big|\le M$ and the same $L^2_x$ size,
write $d_0=m\nu^5\|\widehat V_0\|_1$. The [variation proof](../work/M0.D-12-result.md)
uses $0<\eta\le1/64$, fixed profiles, small $\kappa$, then
sufficiently small $a_*>0$ and $c_{\rm in}>0$. It gives
$$
 d_0\le c_{\rm in}m^{-5/2}\nu^{1-2\eta}
 \quad\Longrightarrow\quad
 \sup_K E_{16}^\infty(q^\circ-q)\lesssim m^2\nu^{-7/2+\eta}d_0 .
$$
Here $E_s^\infty$ uses $\lambda^{-1}\partial_x$. Since two
conjugate balls of radius $\Delta$ give $d_0\lesssim\Delta^{3/2}$,
each $\Delta\lesssim\nu^\theta$, $\theta<2/3$, is allowed with
$\eta$ chosen first for that power. Normalized flat subtraction
is relatively accurate for $d_0\lesssim\nu^\alpha$ with
$\alpha+\eta<3/4$. It fails already in $L^2_z$ at
$d_0\asymp\nu^{3/4}$ for the tilted profile of D-12 (4).
The vertical linearization preserves the output estimate.
On the matched lifts the full signed cost remains
$\asymp\kappa^{3/2}a_*m^2\nu^{-15/32}$. The [review](../work/M0.D-11b-extension.md)
requires factoring out the old phase before estimating
six frequency derivatives of the relative exponential.
At $d_0\asymp\nu$ the factor $C m^{5/2}\nu^{-1+2\eta}d_0$
in (3) grows. The [forced product](../work/M0.D-13-product.md)
uses two shifted derivatives, including at zero output.
The order 20 bootstrap costs $m^{11/7}\nu^{-1/14+\alpha+\eta}$
for $d_0\le C_*\nu^{1+\alpha}$. The
[order 16 proof](../work/M0.B2-43-energy.md) instead controls
high derivatives of the fields in local energy. The
[independent check](../work/M0.D-14-audit.md) uses a weaker
order 20 estimate inside the order 16 bootstrap.
The group result holds for $\alpha\ge0$, $\alpha+3\eta<1/2$,
with $0<\eta\le1/64$. The height costs
$\lambda\|F^\circ-F\|_\infty\lesssim(\nu/m)L_m$,
$L_m=m^2\nu^{-7/2+\eta}d_0$. The ratio after substitution in
[B2-44 (3)](../work/M0.B2-44-result.md) has $m^5$, including
the correction after B2-43 (10). At $\Delta=\nu$ the current
majorants lose $m^2\nu^\eta$ on the slope and $m^3\nu^{3\eta}$
on the vertical error. The next calculation recovers both
margins without changing the graph family.

## M0.B2 and D1 · Transverse flux · 25 December 2026

For the [mixed data](../work/M0.B2-46-result.md) with
$d_0\le C_*\nu^{3/2+\alpha}$, $\alpha+3\eta<1/2$,
[D-16 (9)](../work/M0.D-16-moving.md) gains $\sqrt{m/\nu}$
by paying one unweighted third shift on the homogeneous
column. Spatial curl controls the transverse flux for both
branches and both frozen zero modes. A moving ball with
no contraction has an incoming boundary already on the plane.

[B2-45 (4)–(6)](../work/M0.B2-45-tube.md) instead puts cap
energy on the initial face before multiplying by the variable
field coefficients. For data partitioned into balls of radii
$C_*\Delta_i$, $\nu\le\Delta_i\le M$, use
$s_i=\sqrt{\Delta_i/M}$. The [combination](../work/M0.D-17-audit.md)
with [separate review](../work/M0.D-17b-cap.md) balances
$R s_i^2+m^2/R$ at $R=m/s_i$. The slope supremum uses the
weighted sum $D_\Sigma=\sum_i s_i\|V_i\|_2/\|V_0\|_2$,
the forced pairs the larger unweighted sum
$\le\sqrt\nu D_\Sigma$, and the unshifted physical energy
only the original $L^2$ size. For
$D_\Sigma\lesssim\nu^{-3\eta-\epsilon}$, $\epsilon>0$,
the [slope and height bounds](../work/M0.D-18-result.md)
give a relative vertical error $O(m^{5/2}\nu^{-\epsilon})$.
For common radius $\nu^{2-\sigma}$, $0<\sigma\le1$, the
direct two-shift calculation takes $\beta+4\eta<\sigma/4$,
the combined proof $\beta+3\eta<\sigma/2$, where the sum
of piece norms divided by the original norm is $O(\nu^\beta)$.
These are sufficient conditions for the specified family.
The common lift, count, sharp signed order and actual output
hold under either B2-46 hypothesis.

## M0.B2 and D1 · Full-width velocity · 25 December 2026

At $\Delta=M$ [B2-48](../work/M0.B2-48-result.md) and
[D-21](../work/M0.D-21-result.md) resolve the full-width
cosine tests. In $\tau=Mt$ use $L_0=\nu^{-2}/m$.
The [packet calculation](../work/M0.B2-47-packets.md)
gives $\nu\int_0^{Mh}B'\asymp\log(1+\kappa m)/m$ on the
fixed pair for the physical or homogeneous supremum. The
extra factor $\nu^{2\eta}$ in B2-46 (6) makes the integral
diverge for every fixed $\eta>0$. The [signed comparison](../work/M0.D-19-width.md)
uses both scalar propagators with common initial data and
different shears. It avoids this loss.

For a finite partition of the shell into subsets of balls
of radius $C_* M$ with $S_*=\sum_i\|V_i\|_2/\|V_0\|_2$
bounded by $C_*\nu^\beta$ and $\beta+5\iota<1/2$,
$0<\iota\le\min(\eta,1/128)$, the weighted shear identity
in [D-20 (R9)](../work/M0.D-20-audit.md) preserves the
energy bound. The physical supremum costs $C S_*L_0$,
the direct squared observation ratio $C|I| S_*^2/m$.
The signed orders, minimum count and transfer survive.
See [the independent extension review](../work/M0.D-20b-extension.md).
At $S_*\asymp\sqrt\nu$ the bound
$m^5 S_*\nu^{-1/2+5\iota}$ loses smallness.
[B2-50](../work/M0.B2-50-result.md) resolves D-21 (5) with one more forced iterate.

For the [third-axis example](../work/M0.D-07b-width.md) the
ordinary $H^{32}_z$ tolerance $\nu^{-24}$ requires
$\Delta\lesssim_l m^{2/3}\nu^{-71/2}$ by phase separation.
The [supplement review](../work/M0.D-07c-check.md) checks
both rows. Sufficiency at that width is open. The grouped
estimate still holds on the examples.

For general graphs the [weighted current](../work/M0.D-02b-sheets.md)
controls a good derivative and a positive square in one direction.
Now choose the different [D3 cutoff](../work/M0.D-02c-grid.md)
$M\asymp\nu^2/m^2$. With $(1+B^2)dt$ increments $c_0m/\nu$
and $|J|,\mathcal I(J)\le1$, the count is $O(1+\nu/m)$.
The mass-only majorant $V(J)\lesssim\nu m^2$ loses three
logarithmic powers. A single numerical block attains this order.
On B2-32 itself this partition has bounded count with
$V(K)\gtrsim\kappa m a_*^2$. This defeats uniform small
$V$ on that partition. On each piece the auxiliary frequency
$\lambda'\asymp\lambda/m^3$ gives the unit direction estimates
and $\lambda\sup|h_{\rm tail}|^2\int_I\|dc\|_\infty^2dt
\lesssim E^2m^{11/3}\nu^{-2/3}$.
Test [the remaining signed term (6)](../work/M0.D-04-result.md)
by relative angle.

## M0.D3 · Original frequency · 25 December 2026

The [grid calculation](../work/M0.D-22-grid.md) and
[reviewed conclusion](../work/M0.D-23-result.md) use
$G^a\mathcal V\lesssim c_0 E^a m^{3+a/3}\nu^{-a/3}$,
$a=1,2$. The target frequency has the fixed-time estimates,
lift, full leakage, angular sublevels and observation.
Outside the two leading terms the wave error costs
$C_{\rm band}((G+G^2)\mathcal V+D+\mathcal J)$ per unit
input in $L^1_I L^2_x$. It remains to prove (5) on all
matched launches and band data or to replace the uniform
forcing test. With (5), the internal L6 argument would
absorb on this grid. No unweighted endpoint theorem follows.

## L24 · One-form transfer · 25 December 2026

Under the small L24 budgets, the [reviewed estimates](../work/L24-04-result.md)
give the logarithmic $L^2_tL^\infty_x$ and all finite $p_t>2$
time Lorentz observations for the projected one-forms and
geometric fields on each restriction. The latter use $D_j(K)$.
The slope contribution at weight $1/2$ is bounded by
$\lambda\log(1+\lambda|K|)D_j(K)^2$ before summation.
The relative current and partial frame freeze at the minimum
of $\Lambda_j$ on each enlarged cell. Taking maxima can lose
a logarithm. Conservative projection keeps both time faces.
The source coefficient remains uniform in the data band
because the curl selection is applied for $a\lambda|P|\ge1$,
with $a$ the lower band edge. The fixed low column subtraction
prevents a loss $(\lambda/\mu_l)^{1-3/p_t}$ at $p_t>3$.
See [the review](../work/L24-03-audit.md) for the prescribed
face test and the conditional packing estimate.

## M0.D2 and D3 · Signed stress and angular summation · 25 December 2026

On the D3 grid above, let $\mathfrak e=E M^{-1/6}$.
The two leading signed errors have [integrated real work](../work/M0.D-27-result.md)
on their comparison wave bounded per squared label norm by
$$
 C_{\rm band}\epsilon_j,\qquad
 \epsilon_j=\mathfrak e^2(1+\mathcal I(I))+\mathfrak e\mathcal V+
     \sqrt{\lambda/M}\,\mathcal I(I)+E^6 D/M=o(1).
$$
In [D-26b](../work/M0.D-26b-check.md), the first differentiated
tail costs $O(c_0 m^2\nu^{-1/2})$ after time integration,
and the rough derivative error uses
$\|\partial^2 h\|_3\lesssim\mathfrak e$. For ordered pairs the
opposite signs satisfy the same integrated bound. Same signs
with angular gap $\theta_0\gtrsim M/\lambda$ cost
$C_{\rm band}\epsilon_j/\theta_0$ after summation as checked in
[D-26c](../work/M0.D-26c-gap.md). This can be large at the
smallest gap. The output proof [D-25](../work/M0.D-25-pairing.md)
has an additional absolute-time bound on real same-sign work.

In [D-24](../work/M0.D-24-current.md) the graph inputs have
fixed nonzero angles to the high ray but common restriction
to it. The positive weighted flux test in D-04 (6) and the
uniform matched norm in D-22 (5) both have examples of order
$m^3$ on one full piece. The [audit](../work/M0.D-26-audit.md)
checks projection to the band, arbitrary good anchor, real data
and the failed square sum on pairs of graph caps.
This supersedes the uniform sufficient test above. The relative
slope mass of the example tends to zero. D-31 below addresses
the mixed work question. The total subdivision cost is open.

## L25 · Interval counts, time powers and strict gaps · 25 December 2026

Use [L25 §§1–4](../tex/counting.tex). For $1/2\le\sigma<1$,
$\beta=1/(1+\sigma)$, $\alpha=2\beta-1$,
$\gamma_\sigma=\sigma+\alpha/2$,
$\Delta=\gamma-\gamma_\sigma\ge0$, $r_\sigma=2/(1-\beta)$,
$\gamma\le3/4$ forces $\sigma\le(1+\sqrt{17})/8$.
Each interior crossing serves at most two $j$. In the
[positive sum](../work/L25-04-result.md) the weights
$R_j=h^{1-\beta}A_k(K)^\beta$ are in $\ell^{1/\beta}$,
so $\sqrt{1+j}\,2^{-j\Delta}c_j$ is needed in $\ell^{r_\sigma}$
for this argument. The L19 squared trace envelope still has
decay $2^{-|j-l|/12}$ after paying $2^{2\Delta|j-l|}$.
At equality one can use the same weight on the initial blocks
in $\ell^{r_\sigma}$, including $\ell^6$ when $\sigma=1/2$.

With either initial trace $e=\|q(t_0)\|_{H^{1+\gamma}}$,
$h=|K|$ and $\Delta>0$ the cost is
$$
 \mathcal I_\sigma(K)\lesssim h^{\alpha+2\Delta}e^2+
       \Delta^{-1/(1-\beta)} h^{1+2\Delta/(1-\beta)}e^{r_\sigma}.
$$
Small mass follows for $e\le c\sqrt\Delta$. A quadratic bound
uniform in the gap follows for $e\le c\Delta^{1/(2\beta)}$.
The [referee tests](../work/L25-03-audit.md) distinguish these
sharp powers for the numerical inequalities from the sharp
short time power on an exact graph. For fixed curvature fields
the ordinary time estimate sums when
$\gamma\ge(2+\alpha)/p_t$. The $p_t=3$ case loses $1/9$ at
$\gamma=2/3$, $\sigma=1/2$. Use L25 eq:cnt-times for the
separate Lorentz cost.

## M0.B1 · Length and predecessor · 25 December 2026

In [B1-06](../work/M0.B1-06-result.md) at $\sigma=1/2$,
$\gamma=2/3$, set $R=1+j$, $F_j=X_j/(h^{1/3}c_j^2)$ and
$A_j^{\rm in}=\max_{n\le9j/10}((1+n)/R)^P(a_n^0)^4$ for fixed
$P\ge3$. The power $h^{2/3}R^3A_j^{\rm in}$ controls large
ratios. Thus it suffices to test groups of
$\lceil R\mathcal J_k(K)^{2/3}\rceil$ pieces where this power
exceeds one and $k$ is an interior crossing. The earlier
initial index need not be the first one in the significant
chain. The sharpness array of [B1-05](../work/M0.B1-05-audit.md)
provides no graph realization.

## M0.D2 and D3 · Phase change and one launch · 25 December 2026

The [mixed stress calculation](../work/M0.D-28-mixed.md)
and [review](../work/M0.D-30-audit.md) give a sharp limiting
supremum $2\max(1,b_1^2)$ per squared datum on the fixed band.
Physical difference masks at spatial gap $\lambda\theta$ cost
$O(c_0m^2/\sqrt{\nu\theta})$. A sum of order one survives at
$\theta\simeq M/\lambda$ between the propagated rows.
The examples have bounded $\mathcal V$ and no mass obstruction.

By [D-29](../work/M0.D-29-launch.md) and the
[independent proof](../work/M0.D-30b-check.md), a single launch
on any fixed band enclosing $[1/2,2]$ in its interior suffices
for the conditional transfer. The original
$\lambda\sqrt{\log(1+\lambda |I|)}$ remains on restrictions.
For $h^{1/3}<m/\nu$, new short cuts at $M'\simeq\nu^2m$
cost $O(1+\nu m^2h+\nu\mathcal I(K)/m)$ and
$m^3 h^{2/3}\le m^5/\nu^2\lesssim1$. This recovers the local
time power in [D-31 (4)](../work/M0.D-31-result.md) given its
(2). The hypothesis for general D3 pieces is unproved.
The original cutoff gives a possible $m^{3/2}$ loss by subdivision.
The new count below reduces this upper bound.

## L26 · One threshold for all integer orders · 25 December 2026

Use the [higher energy module](../tex/higher.tex) with L25
at $\sigma=1/2$, $2/3\le\gamma\le3/4$. With small
$E=\sup_J\|q\|_{H^{1+\gamma}}$ the homogeneous order $m$
costs $C_m\exp(C_m\mathcal I(K))$ from any trace on $K$.
The reconstruction avoids absorbing $C_m E$ by normalizing
the order $m$ slope and descending along rays using
$1-3/(2m)>0$ for $m\ge2$. For $m=0,1$ use L16.

Assume also $\mathcal I(J)\le1$. After sorting $k\ge l\ge i$
and extracting $h^{\gamma-2/3}$ on each lower slot, the
time reciprocals $(11,8,9)/28$ leave $2^{-(k-i)/12}$.
Equal thirds leave $2^{-(k-l)/9-(k-i)/9}$. Both give
$h^{2\gamma-1}$ on the triple product, attained by the
rescaled profile of [§6](../tex/higher.tex). At order four a
mixed term of order three in the slope amplitude survives
when the shorter bound is quartic. See the [audit](../work/L26-03-audit.md).
[L27](../work/L27-04-result.md) supplies the smooth restart.

## M0.D2 and D3 · Energy across a time cut · 25 December 2026

The [exact kernel](../work/M0.D-32-joint.md) on the plane
has a reflected term with the D-31 Cauchy norm. The gradient
energy removes it. On the original pieces of length $d$
with $d+\mathcal I(I)\le c_0m/\nu$, $\nu=\lambda^{1/3}$,
$m=1+j$, choose $M'\simeq\nu^2$ for $N\lesssim1+c_0m$
L24 pieces. This reduces the crude observation loss to
$O(\sqrt m)$. In the joint operator, the entire stress error
on any union of child rectangles costs
$O(N\mathcal I(I))=o(1)$ relative to
$\lambda^2\log(1+\lambda d)$. Keep the inverse of the energy
on the gradient space. For $d\le c/(4A^2\nu m^2)$ move to
$M''\simeq A\nu^2m$ and use one child. Otherwise
$\log(1+\lambda d)\gtrsim m$, so
$\lambda^2m/\log(2+m)$ at each cut would suffice by balanced
splitting. See the [review](../work/M0.D-33b-check.md) and
[open pairing](../work/M0.D-34-result.md).

## M0.B2 and D1 · Time before sharp comparison · 25 December 2026

On the [mixed family](../work/M0.B2-50-result.md), the
[third forced column](../work/M0.B2-49-pairs.md) includes the
second differential and antipodal low returns. At
$S_*\asymp\sqrt\nu$ this closes both tests of D-21 (5).
Through $S_*\le C_*\nu^{7/12}$ the [extension](../work/M0.B2-49b-extension.md)
uses the time estimate before sharp comparison. The powers
$71/768>1/11$ and $7/12-1/2-1/11<0$ leave a strict margin.
The [relative error](../work/M0.D-35-result.md) costs
$O(\Pi_*+a_*^{-1}m^{-3/2}\nu^{-1/32})=o(1)$ even though
the pointwise ratio can grow as $\nu^{5/96}/m$ at the trace.
The preliminary time estimate loses its margin at
$S_*\asymp\nu^{3/5}$. This is a limitation of its majorant.
The shared label family, low jet and thin radial test have
no general analogue established here.

## L27 · Local cutoff rates and common time · 25 December 2026

The [smooth construction](../tex/construction.tex) uses compatible
data with small supremum, $M_3=\|q_*\|_{H^3}$ and a cutoff
large enough that $CR^{-3/2}M_3\le r/8$. On the local interval
of half length $c_* /(1+M_3)$ the residual costs
$R^{1-a}\|q_*\|_{\dot H^a}$ for $a\ge1$. Put $D=\min(R,R')$.
The [common output](../work/L27-02-limit.md) at $D/4$ gives
$C_a D^{-a}\|q_*\|_{\dot H^a}$ for the solution difference for
all $a>0$. The [audit](../work/L27-03-audit.md) uses the
geometric factor $\sum_{n\ge0}2^{-na}$ after interpolation of
the powers on neighboring cutoffs. Transition data attain both
powers. A purely subcutoff trace can generate a cubic mode in
the transition annulus.

The exact graph reaches $[-1,1]$ by L25 and L26 with the
same lower thresholds, decreased by fixed factors if needed.
The height ball requires its own input. Uniform comparison
of different slopes on this interval does not follow from
the local Lipschitz integral. See [L28](../work/L28.md).

## M0.D2 · Angular separation and the spatial moment · 25 December 2026

Use D-34 with $X=\mathcal I(I)$, $d=|I|$, $d+X\le c_0m/\nu$,
$\nu=\lambda^{1/3}$ and $m=1+j$. The [signed combination](../work/M0.D-36-cut.md)
uses both contractions of the exact gradient, gaining $X$ on
the $O(m^3)$ forcing. For the joint angular high pass at the
events the errors $mX/\theta+\sqrt X\,\theta^{-3/2}$ give
negligible pairing at $\theta\ge(m/\nu)^{1/3}\log(2+m)$.
The [separate spatial Fourier sum](../work/M0.D-38c-addendum.md)
at the cut costs $CE\lambda^2m^2(\lambda\theta)^{-1/6}$
including the ball. This reaches $M/\lambda$ for $M\simeq\nu^2/m^2$.
The two masks act on different inputs.

At $d\ge c_1/(\nu m^2)$ a [spatial moment](../work/M0.D-37-oriented.md)
with cutoff radius $d\nu^{1/7}$ pays
$O(m^{1/6}\nu^{-1/7})$ in the transported operator.
On tests in one ball of radius $C_0d$, smooth separation of
the normalized displacement from the oriented velocity at
width $\nu^{-1/224}$ costs $\nu^{29/224}$, leaving
$\nu^{-3/224}$. The [sign test](../work/M0.D-38b-check.md)
fails for reversed velocity. Matching directions remain
[open](../work/M0.D-39-result.md).

## L28 · The field inside the Jacobi source · 25 December 2026

Use the [three-factor sum](../tex/jacobi.tex) on a closed
subinterval with $\mathcal I(K)\le1$ and length $h\le1$.
Starting at time reciprocals $(2,2,3)/7$ move $1/28$ from
the largest input index to the smallest. The scalar still
uses $a\ge11/28>1/3$, allowing the $L^6$ ball. On each
graph entry $\gamma-2/3\le1/12\le2a/3$. Thus the product
gets $h^{1/3+2(\gamma-2/3)}$ times
$2^{-(\max-\min)/12}$. The [review](../work/L28-03-audit.md)
checks attainment even in signed work on the original slices.
Translation and dilation give mass $O(\eta^2 h^{2\gamma-1})$
at fixed small $H_\gamma(K)\simeq\eta$.

No logarithmic weight enters once mass is assumed. Keep
the single-slice representative $Z(s_0)\in L^6_x$ and
subtract constants in the vertical variable. The [vertical
test](../work/L28-02-vertical.md) with $dZ(0)=0$ otherwise
has forcing cost $O(h^2)$ and potential action at least $c h$.
The [next requirement](../work/L29.md) is uniform smallness
after summing differentiated remainders along a fixed pair.

## M0.D2 · Time window and displacement at both events · 25 December 2026

Take $p_m=\log(2+m)$ and $K_r=I\cap[s-r,s+r]$.
[D-40](../work/M0.D-40-match.md) controls leakage at launch
by $C\lambda m\nu^{-1/80}$. Comparing the covariance on one
common ball leaves $O(\lambda^2\nu^{-1/100})$. For
$D(r)^4=\lambda r\mathcal I(K_r)^2\le p_m^{-4}$ the short
comparison at $M'\simeq\sqrt{\lambda/r}$ costs
$O(\lambda^2(1+mD(r)))$ by [D-42](../work/M0.D-42-audit.md).
The [two-velocity moment](../work/M0.D-41-distance.md)
costs one factor $\epsilon_r^{-29}$ with
$\epsilon_r=\max(\nu^{-1/224},(\lambda r)^{-1/64})$.
The [largest short radius](../work/M0.D-41b-core.md) is
at least of order $1/(\nu m^2 p_m^4)$.

For each longer pair of dyadic time shells use near cubes
at the larger radius $r$. The joint narrow sector at either
event has width $A=(M/\lambda)\sqrt m/p_m$. The paired
volume estimate pays for both widths up to
$W_r=\sqrt{m/(\lambda r p_m)}$. It also pays for all products
up to $P_r=m/(\lambda r p_m^2)$ after the narrow sector is
removed. The [width sum](../work/M0.D-42c-widths.md) uses
$P_r/A^2\lesssim m^6p_m^4$. These exclusions hold over the
whole split. The remaining [test](../work/M0.D-43-result.md)
allows $\lambda^2m/p_m^2$ on each near rectangle. The general
signed work and the unweighted endpoint remain open.

## L29 · Comparison and separate time suprema · 25 December 2026

Use the [common smooth interval](../tex/construction.tex)
with one fixed smallness reduction at the original and shifted
faces. By [finite increments](../tex/comparison.tex) the
quadratic remainder depends on the two fixed smooth traces.
On a spatial tilt its ratio to squared $L^2$ trace distance
can grow as $R^{3/2}$. Even the step bound $C\delta^2$
fails uniformly for traces tending to zero by
[the coherent phases](../work/L29-01-increments.md) and
[the review](../work/L29-03-audit.md). Summation removes
the pair constant. The second comparison requires only
the **difference** initially in $\dot H^{-1}$. Use $L^3$
for the derivative of the momentum coefficient and $L^6$
for the test. At $\gamma=2/3$ the shifted face uses L25 with
the weighted $\ell^6$ trace.

For $a>-1$ take an integer $k>\max(0,a)$. The squared input
kernels of [L29-04 (3)](../work/L29-04-result.md) on
$l\le j$ and $l>j$ are $2^{-2(k-a)(j-l)}$ and
$2^{-2(1+a)(l-j)}$. This includes the ball. The $H^a$
bound on the initial perturbation slope controls $X_a$,
with a separate $L^2$ initial height ball for $X_{1+a}$.
At $a=-1$ a single block gives a cost growing with its index
in the majorant. No exact graph obstruction follows.
[Mass continuity on smooth sequences](../work/L29-02-orders.md)
uses fixed $\gamma$ and the corresponding small trace norm.
The next [physical test](../work/L30.md) allows different
reference planes. Global $L^2$ of their difference is
generally infinite.

## M0.D2 · One asymmetric angular shell · 25 December 2026

For $r\asymp m/\nu$, first width $(\lambda r)^{-1/2}$,
the first and second face errors in the
[stress calculation](../work/M0.D-44-deficit.md) together
cost $O(\lambda^2m^{3/4}p_m^3)$ with $p_m=\log(2+m)$.
The auxiliary frame width uses both $B(t)$ and $B(t')$.
The [review](../work/M0.D-47-audit.md) tests the jet with
nonzero transverse acceleration. For the scalar coefficient
in [D-48 (3)](../work/M0.D-48-result.md) use spacetime
frequency $K\le\nu^{5/2}/p_m^2$ with real even cutoffs.
In units of $\lambda^2$ the Green identity costs
$C\nu^2p_m^2 X(K^2/\lambda^2+\sqrt{K/r}/\lambda)$ for the
bulk and both faces. Use L24's telescoping estimate in
$L^3$ after differentiating spatial translations to control
the changed time component. The
[remaining integral](../work/M0.D-47e-scalar.md) contains
the screen component and high time or space frequencies.

With the supremum over cap centers inside $L^2_t$ the
[observation estimate](../work/M0.D-45-caps.md) costs
$C\lambda\sqrt{\log(1+\lambda\theta^2|S|)}$ on a child.
Keep the entire closed interval for forcing by the
[disconnected test](../work/M0.D-47b-caps.md). The
[chord sum](../work/M0.D-46-chords.md) uses the second
width $m^2/\nu$. At most $O(m/p_m^5)$ occupied cubes
per first event suffice on the selected shell. The
[incidence test](../work/M0.D-47d-incidence.md) passes
the mass threshold but violates the proposed uniform
count. The signed sum is open.

## L30 · Comparison on physical balls · 26 December 2026

With [L30 §1](../tex/balls.tex)'s uniform strict or weighted
threshold, the [comparison](../work/L30-04-result.md) at any
two faces of $[-1,1]$ uses $R>|\tau-\tau_0|$ and full physical
slopes on the two balls. The radius loss has speed one and
the height increment gains one power of elapsed time.
Both powers are sharp even on compact perturbations.

The [cone current](../work/L30-01-cones.md) gives agreement
for $C^2$ timelike graphs with equal slopes on the base.
Its unequal-data coefficient can diverge even with the signed
positive part taken before the spatial supremum. For plane
distance at least $\sqrt{2q_1}$ compare volumes. Below that
distance interpolate the physical traces. The
[extension](../work/L30-02-paths.md) subtracting the surface
mean has optimal squared coefficients $3,1$ for gradient
and velocity. The volume mean and reflection suffice for
bounded cost. Fix the collar before the mesh, sum the
one-plane estimates and then take the collar limit.
[Review (A7)](../work/L30-03-audit.md) suggests a short
interval tail for [L31](../work/L31.md).

## M0.B2 and D1 · Joint time estimate · 26 December 2026

In [B2-53](../work/M0.B2-53-result.md)'s family the cost
$O(m^{5/2}\nu^{-3/320})$ closes the time estimate through
$S_*\le C_*\nu^{3/5}$ with the two shifts. The
[projected residual](../work/M0.B2-51-time.md) also works
with power at most $-181/640$ before logarithms on the middle
outputs. It still needs the raw thin radial estimate.
[Aligned data](../work/M0.B2-52-audit.md) defeat pointwise
polarization by a factor of order $\nu^{11/160}/m$.
[Signed forcing](../work/M0.D-53-time.md) retains its
integrated sharp order. A common observation on general
graphs is open.

## M0.D2 · Two currents on one time rectangle · 26 December 2026

For the D-44 mask at first width $\alpha$ up to constants,
[D-52 (2)](../work/M0.D-52-result.md) controls both high
components beyond $K=\nu^{5/2}/p_m^2$ with no additional
slope tail hypothesis. The [two currents](../work/M0.D-49b-chord.md)
retain a good derivative in the high connection.
Use input thresholds $\nu^{49/20},\nu^{12/5}$ up to
constants, transverse radius $\nu^{-41/20}$ and $p=256$.
The product cost has a gain $\nu^{-1/200}$ beyond
$\nu^{-1}$ after absorbing logarithms. The [review](../work/M0.D-51d-chord.md)
checks both time faces and all four modes. Its alternative
powers in (R6) remain a separate test.

The [combined estimate](../work/M0.D-51f-outer.md) gives
the mixed integral bound on the smooth frame complement
at $\nu^{-11/20}\sqrt m\,p_m^2$ by using one input cutoff.
At $m^{3/2}p_m^2/\nu$ the [exchange](../work/M0.D-50-screen.md)
suffices under (9) there. An [exact beam](../work/M0.D-51c-pulse.md)
at $\mu\asymp\nu^{5/2}$ violates that sufficient condition
and the absolute [input tail test](../work/M0.D-49-tail.md).
Its [frame cancellation](../work/M0.D-51e-frame.md) gives
small signed work. No lower bound for the endpoint follows.
The unsolved term at this width is the low screen component
of D-52 (6).

## L31 · Strong completion · 26 December 2026

For $a=s-1\ge5/3$, $r=\min(a,7/4)$, $\vartheta=2r-3$,
$\Delta=r-5/3$, fix a plane and take $e=\|v\|_{H^r}$.
Use $e\le c\sqrt\Delta$ for positive gap or $e+Z(v)\le c$
at equality. The [limit](../tex/completion.tex) retains
separate block suprema for the slope in order $a$ and its
time derivative in order $a-1$. The [mass tail](../work/L31-01-mass.md)
is uniform after division by $h^\vartheta$ on intervals
of length $h$. In particular the frame passage uses both
factors of [review (A8)](../work/L31-03-audit.md).

On bounded top balls the sharp factors in
[the verdict (3)](../work/L31-04-result.md) are
$h^{1/3}/(1+\log_2(1/h))$ at weighted equality,
$h^{2a-3}$ for $5/3<a<2$ and $h$ from order two.
On compact families below two there is a little-oh gain.
Weaker implications from whole-half estimates have distinct
thresholds in Mass §5. Their negative examples are gradients.
The [flow comparison](../work/L31-02-flow.md) in the negative
norm requires cancellation at frequency zero on the difference.
Keeping the low height block is necessary for inhomogeneous
height continuity. [L32](../work/L32.md) tests the comparison
with an arbitrary distributional path.

## M0.D2 · Transported direction · 26 December 2026

For the first displacement width $\alpha=(\lambda r)^{-1/2}$
and $r\asymp d\asymp m/\nu$ the [transport](../work/M0.D-54-direction.md)
and [cutoff](../work/M0.D-55-cutoff.md) give
[D-57 (1), (4)–(5)](../work/M0.D-57-result.md) on a D-22
piece. The transverse Sobolev exponent $2m$ costs $O(m)$.
This yields $1/(\nu m^2)$ at the top input split
$\nu^{9/4}m^{20}$, with auxiliary derivative cutoff
$\nu^{9/4}m^{14}$. Using power two for both would cost
$\nu^{-5/6}$ before logarithms. A full-frame change of
direction cannot be treated by a small relative change of
the inverse weight even on an exact horizontal graph.
[Transport review](../work/M0.D-56-direction.md) and
[cutoff review](../work/M0.D-56b-cutoff.md) leave the
signed work (2) and sufficient first-wave test (3) open.

## M0.B1, B2 and D1 · Selected cuts · 26 December 2026

In [B1-09 (1)–(3)](../work/M0.B1-09-result.md), selection
gives $h^{1/3}\gtrsim m^{-3/2}$ and absorbs the remainder
$m^2/\nu$. The total charge $\mathcal I(K)$ is paid once
per frequency before summing against $c_j(K)^2$ and
absorbing. Uniformity in the selected fragments and moving
prefixes is essential. The [numerical burst](../work/M0.B1-08-audit.md)
tests counting only.

The [two projected norms](../work/M0.B2-56-result.md)
are separately sharp at $\lambda\sqrt m$ on a graph
with $E\lesssim\alpha R^{-1/24}$, $R=\sqrt M$. Apply
[B2-56 (3)](../work/M0.B2-56-result.md) for the moving
sample in B2-54 (6). Its graph interval is too short
for the B1 selection. [D1](../work/M0.D-58-transfer.md)
retains the delay from both signed terms. The joint
test B2-56 (5) is unresolved.

## L32 · Uniqueness on a fixed plane · 26 December 2026

For $r=1+\gamma\in[5/3,7/4]$, the
[cutoff error](../work/L32-01-commutator.md) has sharp
$L^2$ power $2\gamma-1/2$, including one at $r=7/4$.
On a weighted endpoint ball the squared envelope gives
$(1+j)^{-1}$ more at high frequency. In $\dot H^{-1}$
low returns cost $2^{-j(7/6+2/3)}$ by two high inputs.
The [short comparison](../work/L32-02-comparison.md)
therefore permits
$$
 16/9<\theta<11/6,\quad 2/3<a<a'<3\theta/8,\quad 1<b<3a/2.
$$
Through $aj$ the reference controls the weighted blocks.
For $l\le bj$ the coarse index stays strictly below $aj$.
The exponential penalty above $j$ controls $l>bj$.
The iteration starts at zero distance and uses
$\tau_*\log_2 C_0<11/6-\theta$. See the
[first audit](../work/L32-03-audit.md), [dual check](../work/L32-03b-dual.md)
and [verdict](../work/L32-04-result.md).
One weighted reference suffices for uniqueness at equality.
A single unweighted annulus need not satisfy that bound.
[L33](../work/L33.md) tests the physical local comparison
without assuming any localized version of this negative norm.

## M0.B2, D1 and D2 · Joint estimates · 26 December 2026

[B2-59](../work/M0.B2-59-result.md) requires spatial tilt,
$R=\sqrt M$, $d\simeq c_0/R$, $E\lesssim R^{-1/24}$
and scaled $C^{30}$ size $O(\alpha/R)$ for small $\alpha$.
The curvature costs $O(\alpha)$ relative to time separation,
the transport residual $O(m^{-3})$ in integrated energy
and its Gram substitution $O(\lambda^2/m)$.
The $O(\lambda^2)$ cut estimate and [D1](../work/M0.D-62-transfer.md)
allow the two separate errors of B2-56 to be large.
The mass budget alone gives no scaled derivative control.

[D-61](../work/M0.D-61-result.md) refutes the positive test
D-57 (3) by order $m/\nu$ at either $2M$ or $\simeq\nu^2$.
For modes with longitudinal separation and polynomial
logarithmic total variation, smoothing at $\nu^{7/4}$
gives $\nu^{-7/24}$ coefficient error. The signed mixed
and skew terms gain at least $\nu^{-1/4}$ and $\nu^{-1/24}$
up to logarithms. The raw skew bound of D-60 (R5)
fits at $2M$ but loses $p_m^4$ at $\nu^2$.
The stationary positive density in (R6) leaves mixed
signed work unresolved. Neither example tests arbitrarily
long selected B1 cascades.

## L33 · Physical cones · 26 December 2026

On compact physical cylinders use $r=\min(s-1,7/4)$,
$5/3\le r\le7/4$, $\rho=r-3/2$ and a uniform margin.
With $k=\lfloor\log_2(1/R)\rfloor$ the
[compatible perturbation](../work/L33-01-extension.md)
costs $C R^\rho$ in the trace norm. At equality the shifted
sixth power weight $\sqrt{1+k+j}$ still fits. The ordinary
Sobolev part then gains $(1+k)^{-1/6}$, and each block
gains $(1+k)^{-1/2}$. These factors are sharp. The full
weighted norm admits no additional uniform gain.

[Compact smoothing](../work/L33-02-target.md) at $\eta=2^{-j}$
costs $\eta^{2r-5/2}$ times the squared envelope in slope energy.
Comparison on shrinking balls requires both local $A_r$ bounds.
For [agreement alone](../work/L33-02b-localdual.md) retain
only the reference weight $\sup_l\sqrt{1+l}\,d_l^{5/3}$
with both slopes locally in $L^\infty H^{5/3}$. Reflection
matches moments $-1,0,1,2$ and makes the adjoint velocity
test vanish on the boundary. This permits the short comparison
with compact error $\eta^{11/6}$ in negative order.
The exact null wave in [§9](../tex/local.tex) rules out
admission of all unweighted references by the same argument.
See the [first audit](../work/L33-03-audit.md),
[dual audit](../work/L33-03b-dual.md) and
[verdict](../work/L33-04-result.md).

## M0.D2, B2 and D1 · Spatial output and local trace size · 26 December 2026

At $r\asymp d\asymp m/\nu$, $M\simeq\nu^2/m^2$ and the
first width $(\lambda r)^{-1/2}$, [D-65 (1)](../work/M0.D-65-result.md)
retains two positive remainders formed with the actual first
wave after spatial projection of the acceleration difference.
The transport uses $2M d X\le2c_0^2$. The time derivative in
the wedge gains $(2M)^{-1/6}$ against the bad component.
The [review](../work/M0.D-64-audit.md) checks both faces and
the independent second gradient on D-60 (R6). For comparable
inputs $\simeq M m^\gamma$, $0<\gamma<1/2$, the $8M$ example
of [D-63 §7](../work/M0.D-63-stationary.md) violates (14) by a
factor at least $c\sigma m^{1/2-\gamma}p_m^{5/2}$. A fixed
cutoff enlargement handles the signed term on that graph.
Growing output multiples lose the uniform transport argument.

[B2-62](../work/M0.B2-62-result.md) uses the spatial tilt
and scaled $C^{30}$ reference of B2-59 on
$c_1/(\nu m^2)\le d$, $d+\mathcal I_i(I)\le c_0m/\nu$.
For $p_m\le\sigma_*\le m$, split at
$L_*\simeq\nu^2m^4\sigma_*^2$. The local difference on
$B_{100d}$ of size $\nu^{-7/2}m^{-6}\sigma_*^{-3}$ at a
single time gives $\beta\lesssim\nu^{-3/2}m^{-3/2}/\sigma_*$
on $B_{50d}$ in $L^2_I L^\infty_x$. The [mixed term](../work/M0.D-66-transfer.md)
then costs $O(1/\sigma_*)$, allowing absorption for all
launches and time restrictions. See [the review](../work/M0.B2-61-audit.md).
For global support above $U=M$ the sufficient test asks for
$H^{5/3}$ difference $O(\nu^{-1/6}m^{-28/3}\sigma_*^{-3})$.
The global test excludes B1-09 crossings. At larger local
size $\nu^{-10/3}$ the optimized scalar bound allows
$m\nu^{1/9}$ in the square term. This numerical loss gives
no obstruction for the actual forced wave.

## L34 · Construction from local solutions · 26 December 2026

For $a=s-1$, $r=\min(a,7/4)$ and $\rho=r-3/2$,
the [cell estimate](../work/L34-01-cells.md) uses
$R^\rho A_r(G)$ for smallness. Take chart sizes at most
$c_{31}(r-5/3)^{3/4}$ at positive gap for a uniform mass
constant. The square root threshold still gives a quadratic
estimate with factor $O(1+(r-5/3)^{-1})$. The high order
does not enter either threshold. See the
[physical review](../work/L34-03b-patch.md).

At weighted equality use $S_k(E)$ from
[the verdict](../work/L34-04-result.md) for the block sum,
and $\sum_i Z(E_i)^6\lesssim R Z(G)^6$ for the nonlinear
term. The [trace review](../work/L34-03-audit.md) checks
sharpness. Even with zero plane samples the weighted cell
norms need not belong to any $\ell^p$ with $0<p<6$.
[Physical synthesis](../work/L34-02-patching.md) yields
the short interval logarithm by summing the linear part
before the frequency weight is removed. Arbitrary disconnected
sets require more information. The disjoint bursts of the
physical review test a norm implication only. The
[manuscript](../tex/assembly.tex) proves construction
and agreement. Continuity with changing planes, comparison
on arbitrary balls and physical continuation pass to
[L35](../work/L35.md).

## M0.D2 · Averaged acceleration and moving direction · 26 December 2026

For $r\asymp d\asymp m/\nu$ and the first width,
[the current](../work/M0.D-67-diagonal.md) retains only the
frozen strip $|\xi_0+V_*\cdot\xi|\le2\nu^{63/32}$ in the
averaged residual before taking its product with the first wave.
[The audit](../work/M0.D-68-audit.md) checks both faces, the
outer mixed work and the exact obstruction to the positive test.
[The moment](../work/M0.D-68b-moment.md) uses the tail height
in the spatial weight to cancel the linear velocity change.
For $H_i/M=o(p_m^2)$ the cost is at most $m^{o(1)}$ by budgets
alone. [The second audit](../work/M0.D-68c-audit.md) checks
that the scalar inequalities allow exponential growth in
$\Gamma_i$. The actual derivative integral at $H_i=2H_b$
in the growing-output example gives bounded $\Gamma_i$.
The general signed estimate [D-69 (2)](../work/M0.D-69-result.md)
still needs both residuals or a further cancellation.

## M0.B2 and D1 · Integrated metric and localized observation · 26 December 2026

[The Hessian experiment](../work/M0.B2-63-hessian.md)
and [graph audit](../work/M0.B2-64-audit.md) realize the two
growth powers at local trace size $\nu^{-10/3}$. The absolute
test D-66 (2) needs any uniform sufficient threshold to be
$O(\nu^{-7/2}m^{-1}p_m^{-3/2})$ or smaller for all spectra.
This restriction concerns [the substitution](../work/M0.D-70-transfer.md).
The older sufficient threshold remains valid.

For one spatially tilted graph, [B2-64b](../work/M0.B2-64b-phase.md)
uses scaled length $D=Ud\ge1$, $D/(\lambda/U)\lesssim1$,
integrated model derivatives through order 20 and the actual
matrix error. The total in [B2-65 (1)](../work/M0.B2-65-result.md)
must be $O(m^{-2})$. This gives a uniform $O(\lambda^2)$
pairing in the first two examples. The third fits by the central
window. In the fourth the phase fits only on the shorter piece
in this argument. [The localization calculation](../work/M0.B2-64c-audit.md)
and [fresh review](../work/M0.B2-64d-audit.md) use a ball of
radius $O(m^4/U)$, $U=\nu^2m h$, $1\le h\le p_m$. Its exterior
observation costs $O(\lambda\sqrt{p_m})$ and the joint pairing
costs $O(\lambda^2\sqrt{m p_m})$. Summability for many balls
and extension to selected groups remain open.

## L35 · Physical flow and observation · 26 December 2026

For $a=s-1$, $r=\min(a,7/4)$, $\rho=r-3/2$ the
[physical flow](../tex/flow.tex) uses $C_0R_*^\rho(M+1)
\le c_0\epsilon_r$ with $\epsilon_r=(r-5/3)^{3/4}$ for
$r>5/3$ and $1$ at weighted equality. Uniform restarts at
this lower threshold give equality of the higher maximal
intervals and the finite endpoint limit in
[the verdict](../work/L35-04-result.md) (3). The plane
estimate (2) costs $H^1$ in general. Tilted waves make the
state map nonuniform even at high orders.

At equality mere ordinary convergence with bounded $Z$
can fail in both $Z_J$ and the sharp interval observation.
On a fixed common local slab the [radial test](../work/L35-03c-focus.md)
and [review](../work/L35-03d-audit.md) exclude a uniform
modulus on small balls for the top $\mathcal M_a$ at
$5/3\le a\le2$, with $Z$ in the equality topology. At $a>2$
the tail has a factor $2^{-2(a-2)N}$ in squared norms.
With $r<a$, (R4)–(R5) recover a factor $2^{-2(b-r)N}$
in the lower observation for each $r<b<\min(a,2)$.
Neither exact test settles the general unweighted endpoint.

## M0.D2 · Transverse variation · 26 December 2026

For one first width and comparable shells,
[the spacelike current](../work/M0.D-71-variation.md)
and [review](../work/M0.D-72-audit.md) give
[D-73 (1)](../work/M0.D-73-result.md). At relative strip
width $\varepsilon=m^{-3/2}$ the complementary norm costs
$\sqrt{p_m/\varepsilon}$. The sufficient test uses
$\mathfrak V_{i,\vartheta}+\mathfrak A
\lesssim1/(\nu m^{1/4}p_m^{5/2})$ and
$\overline{\mathcal R}_o\lesssim1/(\nu p_m^2)$.
At $\mu_b\simeq M m^{7/2}$ the three-carrier test violates
the first condition by at least $c\sigma_0m^{5/4}p_m^{5/2}$
for every transverse component. The bound concerns the
combined force $K_i$ at every cutoff and the force difference
alone at $2^i\ge4\mu_b$. Both short examples miss B1 selection.
D-73 (2) remains open. Test the signed primitive on the
polarized current, including the moving screen and both faces.

## 26 December 2026 · L36 thresholds and concentration

[Composition](../work/L36-05-result.md) · [Smooth review](../work/L36-04-audit.md)
· [Physical review](../work/L36-04b-flow.md)

For $r=\min(s-1,7/4)$, $\Delta=r-5/3>0$ the strict
sixth power on the unit slab has relative size
$O(\Delta^{-3}|K|^{2/3+4\Delta}e^4)$. At $e\le c\sqrt\Delta$
the absolute bound improves the mass bootstrap. After
rescaling to physical radius $R$ the uniform quadratic
bound holds for $|K|/R\le\Delta^{3/(2+12\Delta)}$.
For the whole slab use $e\le c\Delta^{3/4}$ or allow the
gap in the constant. The numerical counts distinguish
these requirements. They prescribe no graph.

At equality the subset estimate gives the sharp factor
$|K|^{1/3}/(1+\log_2(1/|K|))$ for squared mass. Preserve
the cell $\ell^2$ norm inside the weighted frequency
$\ell^6$ norm. L36-04b §6 gives compatible data with finite
weight and $\sum_i Z(E_i)^2=\infty$ at fixed scale.
For both branches, $L_R\le c\epsilon$ at just one scale
suffices in [L36-03 (2)](../work/L36-03-restart.md), with
$\epsilon=\sqrt\Delta$ or $1$ respectively. Near a finite end
with bounded pointwise slopes and a common margin some ball
of radius at most $32d$ fails this test at time distance $d$.
The fixed-center question is resolved in [L37](../work/L37-04-result.md).

## 26 December 2026 · Simultaneous and separated foci

[B2-68](../work/M0.B2-68-result.md) · [Transfer](../work/M0.D-74-transfer.md)
· [First review](../work/M0.B2-67-audit.md) · [Second review](../work/M0.B2-67b-check.md)

For $R=\alpha m^3/(\nu^2h)$, $t_0=1/(\nu m^4h^2)$ and
separation at least $40R$, count $A$ centers on a shell
of half thickness $64R$. Put
$\mathscr L=\min(m,p_m+\log(2+\alpha)+\log(2+A))$.
The free observation uses ambient support before gradient
projection. The signed estimate needs the full exact wave,
the extra coefficient bounds in B2-66 (7) and one central
L24 piece for injections. It suffices that
$\log(2+\alpha A)\lesssim m/p_m^2$ and
$E+\mathfrak a\lesssim1/p_m$. Simultaneous pulses with
$\mathcal N\le\nu^{1/8}$ and $\mathcal N^2\le\alpha m^{7/2}$
have $\mathfrak a=O(m^{-1/2})$. At two separate times a
single graph can keep $\mathfrak a\gtrsim\kappa_0^2$ for
every choice of one focus with $D_*\le\nu^{-10/3}$.
Both tests miss B1 selection. The variable front criterion
is conditional and B2-68 (3) remains open.

## 26 December 2026 · Concentration at the exact radius

[L37](../work/L37-04-result.md) · [Theorem 3](../tex/overview.tex)
· [Math audit](../work/L37-03-audit.md) · [Manuscript audit](../work/L37-03b-overview.md)

Use $r=\min(s-1,7/4)$, $\rho=r-3/2$ and $\epsilon_r=\sqrt{r-5/3}$
at strict order, $\epsilon_r=1$ at weighted equality. For the
physical slope $G$ use the infimum of $A_r$ over ambient
extensions of $G(y+H\,\cdot)-p'$ on the unit ball, allowing
any constant $p'$. The compatible centered extension costs
a universal multiple of this quotient. Its intrinsic formula
in L37-04 (2) includes the gradient term $H^{-1/2}
\|\partial_zG\|_{L^2(B_H(y))}$ as well as gradient differences.
At equality keep the weighted $\ell^6$ sum in unit scales.
Finite $H^{5/3}$ and bounded weighted blocks do not replace it.

Conditional on a finite maximal end there is a nonempty
compact set of centers $x_*$ common to all approaching times.
Take $d=|\tau_*-\tau|<1/8$ and $|y-x_*|\le H-d$. Bounded
slope and a positive margin at $x_*$ force
$\mathcal N_H(G;y)\gtrsim(H/d)^\rho\epsilon_r$.
The same pointwise assumptions just at $y$ give
$\mathcal N_H(G;y)\gtrsim\epsilon_r$. Smallness at the
exact radius permits a strict enlargement depending on
that trace. [L38](../work/L38-04-result.md) establishes the
strict and weighted linearized estimates on a common plane.

## 26 December 2026 · Signed scalar faces and transport

[D-77](../work/M0.D-77-result.md) · [Current review](../work/M0.D-76-audit.md)
· [Angular review](../work/M0.D-76b-angular.md) · [Graph review](../work/M0.D-76d-check.md)
· [Signed test review](../work/M0.D-76e-signed.md)

At the first angular width with $r\asymp d\asymp m/\nu$ the
error in (2) is $O(\nu^{-1-1/100})$. Use both actual gradients
and $\mathcal Y_i^0(nN-\beta_{\rm sh}-V_l)+(s-v)\mathcal Y_i V_l$
with the original translation. The stationary three-carrier
test fits the signed estimate even where the earlier projected
bound fails. At $U=8H_o$ a shifted pair instead reaches
$\mathfrak B_h\asymp\mathfrak B_o\asymp
\sigma_0 m^{-1}\nu^{-33/32}$ on events of comparable mass.
The absolute transport tests fail. Selection fails at
the tested $j$ on the short intervals.

For the signed reduction use the gap
$\delta_0=\mathfrak b\kappa+\sqrt m/(\nu p_m^3)$ fixed before
testing. The inner modulus includes both diagonal products
and every intermediate interval. Its charge before event
averaging can be bounded by $C(p_m\delta_0+
\mathfrak C_h/\delta_0)$ in $S_+S_-$ units. Concentration
can make the quotient larger than $\sqrt{p_m\mathfrak C_h}$
in the numerical test. For the two sufficient averages of
[D-77 (3)](../work/M0.D-77-result.md) see D-80 below.

## 26 December 2026 · One derivative of loss in the comparison

[L38](../work/L38-04-result.md) · [Normal review](../work/L38-03-audit.md)
· [Column review](../work/L38-03b-energy.md) · [Sharpness review](../work/L38-03a-sharp.md)

Take $\gamma=r-1\in[2/3,3/4]$ on a common plane.
The smallness $c\sqrt{\gamma-2/3}$ at strict order absorbs
the $\Delta^{-1/2}$ cost of the projected free observation.
At equality use the weighted $\ell^6$ variation and
$\ell^3$ for the square root of the excess count.
The derivative on $c_j'=-(\nu-\nu_j)^2/2$ uses
a genuine square sum for high inputs returning to low
output at the half derivative. The estimate controls
$X_\gamma$ for smooth vertical variations and for the
constructed slope difference, with the weighted path
norm included at equality. The direct signed slice product
bound L38-02 (13) fails by at least $\lambda^{\gamma-1/2}$.

At equality set $B_m^*=\{j:2^m\le1+j<2^{m+1}\}$ and
$x_j=2^{\gamma j}\|P_j z(0)\|_2$. For
$0\le\alpha<1/6$ the input
$\|(2^{(\alpha+1/3)m}\|x\|_{\ell^6(B_m^*)})_m\|_2$
suffices for the $X_\gamma$ bound with factors
$(1+j)^\alpha$ inside its square sum. The same holds for
ordinary $Y_\gamma$ input. For both, the best uniform cost
as $\alpha\uparrow1/6$ has order $(1/6-\alpha)^{-1/3}$.
One low direction and an exact superposition give the lower
bound, even at a fixed nonzero time. The same example
excludes $\alpha=1/6$. A constant-sized spike of the
numerical excess count tests the obstacle to removing the
input condition at $\alpha=0$. The signed remainder
[L38-04 (3)](../work/L38-04-result.md) on arbitrary weighted
backgrounds remains open. [L39](../work/L39-04-result.md)
transfers the reviewed comparison to physical slices.

## 26 December 2026 · Restricted comparison at equality

[B1-12](../work/M0.B1-12-result.md) · [Review and extensions](../work/M0.B1-11-audit.md)
· [Further review](../work/M0.B1-11b-check.md)

In the chain class the normalized cost at every output is
$(2^jh)^{-1/3}N_j\log(1+2^jh/N_j)\lesssim C_*$ on each
subinterval of a unit half. A large cost forces
$h>(1+j)^{-9/2}$ before the first predecessor is chosen.
No mass at the top index is required. With
$u_j=2^{5j/3}\|P_jq_*\|_2$ the separate condition
$e(1+(A^\#)^2)\le c$, $A^\#=\sup_j(1+j)^{3/4}u_j$,
$e=\|q_*\|_{H^{5/3}}$, gives a cost $O(1+(A^\#)^4)$ on
a unit half. Both conditions absorb the unweighted variation
observation in L38. In the finite comparison use two segments
through the Fourier projection onto the smaller radius at
each frequency. The total $H^{2/3}$ length costs at most
$\sqrt2$ times the original distance. The estimate survives
contractive Fourier limits. The numerical obstruction on
general weighted data persists even with a fixed ball entry.

## 26 December 2026 · Outer overlap and the inner diagonals

[D-80](../work/M0.D-80-result.md) · [Signed transport](../work/M0.D-78-transport.md)
· [Graph](../work/M0.D-79b-graph.md) · [Outer estimate](../work/M0.D-79-audit.md)
· [Outer review](../work/M0.D-79c-outer.md)

At outer gaps $R\gtrsim D_c=m^3/\nu$ the weighted polarized
stress in D-79 (R11) transports displacement to angular
multiplication at the original launch. With $D_G=d+B(t)\kappa$,
the time minimum $\min(1,dD_G/(|v-t'|R))$ costs
$O(\sqrt{d/R})$ in the event average. After summation
the normalized overlap costs $O(X(d+p_m\sqrt{dD_c}))$.
Thus the direct outer work costs $O(\lambda^2\sqrt m\,p_m)$.
For $R\lesssim d$ the same minimum can be one.

For the inner signed criterion the two diagonal suprema can
reach $d^2$ and $d^2/p_m^2$ on one smooth exact graph at
spatial frequency $8\mu$ in the linear profiles and modulation
comparable to $d^{-1}$. The mixed supremum on these events is
$O(d\alpha/\sqrt{p_m})$. The two full momentum faces in (5)
require no lower bound on the terminal impulse. The example
uses its lower bound for partial intervals. The tests miss B1
selection and satisfy the signed work estimate on these events.
The open general inner estimate is D-80 (8).

## 26 December 2026 · Physical comparison

[Verdict](../work/L39-04-result.md) · [Supplement](../tex/stability.tex)
· [Localization audit](../work/L39-03-audit.md) · [Exact tests](../work/L39-03a-sharp.md)
· [Source review](../work/L39-03b-source.md)

For $G^i$ as in L35, $D_*=G^1-G^0$, $W=\phi^1-\phi^0$,
$r=\min(s-1,7/4)$ and $\gamma=r-1$, the common physical
interval supports $Y_\gamma\to Y_\gamma[J]$ for $D_*\mapsto d_XW$
in the finite difference sense. Retain the initial height ball
to recover $Y_r[J]$. Separate cell comparisons can lose
$N^{1/3}$ on $N$ cells. The bounded number of groups in
eq:st-number depends only on the lower parameters. The cutoff
uses local means and the comparison uses equality on physical
cones inside the cutoff. It gives no restriction norm bound
on arbitrary shrinking balls.

At equality keep both background weights. The unweighted
$H^a\to X_a$ estimate holds for $0<a<2/3$. In (2) of the
verdict the cost $(1/6-\alpha)^{-1/3}$ is sharp, even for
a fixed smooth velocity direction. For $\gamma<b<r$ the
interpolated power $D^{r-b}$ in $Y_b[J]$ is sharp, where
$D=\|D_*\|_{Y_\gamma}$. At equality (3) gives the refined
square moduli, including the top cost
$(1+\log_2(1/D))^{\alpha-1/6}$ for $0<D\le1/2$ and
$0\le\alpha<1/6$. Compact exact waves give all these lower
tests. Above $s=11/4$ the estimate at $s-2$ with a higher
norm factor is treated in [L40](../work/L40-04-result.md).

## 26 December 2026 · Variable observation and the two-window comparison

[B2-71](../work/M0.B2-71-result.md) · [D-81](../work/M0.D-81-transfer.md)
· [Circles](../work/M0.B2-70c-check.md) · [Graph kernel](../work/M0.B2-70e-graph.md)
· [Latitude audit](../work/M0.B2-70g-check.md)

Keep $p=0$, a small smooth exact graph and the scale conditions
of B2-69 (1), in particular $d+\mathcal I(I)\lesssim m/\nu$
and $K_q=\lambda\int_I\|q\|_\infty^2dt\le K$ fixed.
Projection of the momentum equation with cutoff $M\asymp\nu^2m^5$
charges $\sqrt{\lambda\mathcal I(I)/M}\lesssim m^{-2}$ for
the high coefficient, preserving all returns of the scalar
gradient. The thin Euclidean estimate B2-71 (6) fails even
for $K_q=o(1)$. With $\Gamma=dM^2/\lambda\asymp m^{11}$ the
two-mask test yields at least $\Gamma^{-29/4}$ in units
$\lambda^2/d$, against a predicted $O(\Gamma^{-8})$.
The energy error in these units is $O(\Gamma^{-15/2})$.

For integrated observation let $\theta=m^{20}\alpha/\nu$,
$20\theta\le a\le1/4$. If $n_*(a)$ counts centers within
$20ad$ of one point, with minimum one, the squared restricted
cost in units $\lambda^2$ is at most a constant times
$$
 1+\log(1+\lambda d n_*(a)\theta^2)
       +m\min(1,n_*(a)\theta/a).
$$
Use both polar regions and bound the occupied fraction of
every other latitude. Treat the complementary Gram on each
time side separately. In the two-window circular example
$a=(100\lfloor\nu^{1/8}\rfloor)^{-1}$ gives $n_*=1$ and
$\alpha=h=1$ suffices. The earlier majorant costs order $m$
even optimized, but the refined comparison gives
$O(\lambda^2\sqrt{m\log(2+m)})$ at all cuts. The examples
miss the B1 threshold. Dense clusters, unbounded integrated
charge, nonzero tilt and one-form transfer are open for the
general selected estimate. D-80 (8) remains a separate priority.

## L40 · Higher variation at a fixed lower threshold · 26 December 2026

[Verdict](../work/L40-04-result.md) · [Tensor review](../work/L40-03-energy.md)
· [Transfer](../work/L40-03c-normal.md) · [Lower factor](../work/L40-03d-critical.md)
· [Exact tests](../work/L40-03a-sharp.md)

Take $A=s-1>r=7/4$, $b=A-1$, $\gamma=3/4$.
The physical slope difference of the two constructed solutions
on the L39 interval satisfies
$$
 \|d_XW\|_{X_b(J)}\lesssim_{M,q_0,A}
      \|D_*\|_{H^b}+M_A\|D_*\|_{B^{1/2}_{2,1}} .
$$
The lower path norm uses separate suprema in the same Besov
sum. The height estimate at $A$ adds the initial ball. The
forced estimate includes both input orders in $L^1_t$.

The tensor estimate uses a two-sided kernel $2^{-|j-k|}$
before weighting at $-1<\delta<1$. For $\delta=0$ the
adjoint controls low returns and the product conversion
gives a kernel of order $3/4$ by Bernstein from $L^{4/3}$.
Take $\sigma=5/8$, $\alpha=3/13$ in L25. Both
$\gamma-\sigma-\alpha/2$ and $\sigma-1/2-\alpha/2$
equal $1/104$. Thus the count and the $H^{1/2}$ scalar
observation retain a strict margin. In the commutator
$1+\sigma+1/2-r=1-\sigma=3/8$. The critical spatial sum
$\sum_j\|P_j y\|_\infty$ costs the Besov norm of $dy$.

The power $b$ is maximal even for bounded $M_A$. The
coefficient growth is at least linear for unbounded $M_A$.
At order $1/2$ in the second input, $B^{1/2}_{2,p}$ fails
for $p>1$. The Sobolev weight $(1+\log\langle\xi\rangle)^\rho$
works exactly for $\rho>1/2$ with constant of order
$(2\rho-1)^{-1/2}$ near the boundary. Keep $n_p=1$ for
the purely spatial tilt. The last shell and forced error
are those of L40-04 §3. These are tests on exact solutions.

For the deferred [L41](../work/L41.md), the count and observation need
$r'-1>\sigma+(1-\sigma)/(2+2\sigma)$ and
$\sigma>(\sqrt5-1)/2$ with the present strict margins.
The displayed commutator requires $r'\ge1/2+2\sigma$.
The remaining conversions at $r'<7/4$ require review.

## M0.D2 · Centering the first null face · 26 December 2026

[D-84](../work/M0.D-84-result.md) · [Calculation](../work/M0.D-82-impulse.md)
· [Review](../work/M0.D-83-audit.md) · [Range](../work/M0.D-83b-check.md)
· [Exact face](../work/M0.D-83c-face.md)

At the first width and $r\asymp d\asymp m/\nu$, use
$\kappa\asymp m^{1/4}/\nu$, $\mu\asymp\nu^2/m^2$.
The fixed-cutoff bound for the inner work divided by $\lambda^2$
is
$$
 C e^{C\Gamma_i}\left(m^{3/4}p_m^3+
       \nu\sqrt{mp_m}\langle A_i^c\rangle\right),\qquad
 \Gamma_i\lesssim\sqrt{H_i dX},\qquad p_m=\log(2+m).
$$
At $i=h$ the sufficient size $\sqrt m/(\nu p_m^{5/2})$
remains open. For $H_i/\mu\le c(\log m)^2$ one can spend
$m^\epsilon$ for fixed $0<\epsilon<1/4$ with $c$ sufficiently
small, requiring the corresponding gain on the average.
This uses one cutoff. On the D-80 test pair the signed
primitive costs $O(\alpha^2)$ after removing a common force
by stationarity. The spatial variation costs
$O(\sigma_0 Ud^2\alpha^2)$ with $U=8\mu$. Test this subtraction
above fixed multiples of $\mu$ where that last bound can
grow. For the mixed formula the errors $J,\mathcal C$ and
intermediate faces remain. D-80's uncentered obstructions
and the unrestricted endpoint question are unchanged.

## L42 · Strict paper, 26 December 2026

[Statement](../publication/sections/theorem.tex) · [Audit](../work/L42-04-result.md)
· [Next proof](../work/L43.md)

The common time uses $r=\min(s-1,7/4)>5/3$ and the timelike
margin, independently of higher norms. The rough trace lemma
includes the local $L^\infty H^{5/3}$ competitors. The smooth
energy growth is conditional on the actual mass. The outline
keeps $0<|I|\le1$ and both optical costs. With a good interior
anchor, unit two-sign input, an annular cutoff and prefactor
$\lambda^{-1}$ the wave cost required later is
$O(\sqrt{U\mathcal V}+\mathcal V)$ in $L^1 L^2$.
The standalone result uses this mixed term. The tilted graph
in L42-03c excludes charging the whole error to $\mathcal V$.

## B2 and D1 · Opposite observations, 26 December 2026

[B2-74](../work/M0.B2-74-result.md) · [D-85](../work/M0.D-85-transfer.md)

The sampled angular masks and normalized two-event residuals give
$O_K(\lambda^2\log(2+m))$ for opposite scalar tests in B2-72 (1).
The sample loss uses $d/r_c\lesssim m^{13}$ and $m^{40}$ samples.
The two-label comparison is after the far cap error has been
separated. The coefficient tail and absolute series depend on
$K_q$ and do not extend the result to growing charge. See
[D-88](../work/M0.D-88-result.md) for the subsequent D2 calculation.

## L43 · Differentiated sources, 26 December 2026

[Integrated section](../publication/sections/sources.tex) · [Verdict](../work/L43-04-result.md)

Require smooth exactness on the normalized graph. For
$M=2^j$ and $\delta=\gamma-1/2$, the quadratic return costs
$O(M^{3/2-\delta}E_t B)$. Alternatively, splitting at
$M^{3/2}E_t^{-3}$ for $E_t>0$ gives
$\|\partial_t^2s_j\|_\infty\lesssim M(\Lambda_j+E_t^6)$.
This uses only $\gamma\ge2/3$ in the stated range. Use the
spatial brackets to estimate projected time derivatives
before applying full brackets to source differences.
The positive displacement matrix requires both gaps strictly
positive. At centered exponent $1/8$ they are at least
$1/8$ and $13/24$. The source displacement supremum follows
the time integral over $I\cap(I-\tau)$.

## D2 · Transported momentum, 26 December 2026

[Derivation](../work/M0.D-86-momentum.md) · [Referee](../work/M0.D-87-audit.md)
· [Trace review](../work/M0.D-87b-trace.md) · [Verdict](../work/M0.D-88-result.md)

On the D-82 pair the signed trace has first face and bulk costs
$\nu^{-2}R_0/m$ and $\nu^{-2}R_0^3/m^4$. Both can reach
$\nu^{-2}\sqrt m$ at $R_0=m^{3/2}$. This uses two scalar
heights and the full time flux. At $R_0\sim c(\log m)^2$
an oscillation gain $R_0^{-3/2}$ would bound the diagonal
exponent. The mass budget alone gives no such factor.
The sufficient average D-88 (3) keeps its minimum inside
the test average with one deterministic cutoff. Both mixed
faces and the low direction derivative remain necessary.

## L44 · Reconstruction, 26 December 2026

[Integrated §5](../publication/sections/reconstruction.tex) · [Verdict](../work/L44-03-result.md)

Bound the coefficient on each slice in $H^{1+\gamma}$ after
subtracting its constant part. For the six special maps the
cost is $O((|p|+E_t)E_t)$. Localizing this factor when
$|j-k|\ge4$ gives the $3/2-\gamma$ and $1+2\gamma$ exponents
before weights and $1/2$ and $1+\gamma$ at the two equalities.
The norm of the separate time suprema is unchanged up to constants
between the field and the slope derivative. Recover the ball by
one extra trace. The $\delta$ gain does not allow applying a
full derivative to $w$ in the absolute source estimate.
The next propagation argument still requires positive gaps.

## L45 · Propagation, 26 December 2026

[Integrated §6](../publication/sections/propagation.tex) · [Verdict](../work/L45-04-result.md)

The simultaneous derivative costs $B(t)^2+B(t')^2+
a^{-1}\mathcal I(q,[t,t']_*)$, including $a>|J|$. Averaging
requires $j\ge1$, $a\le |J|$ and uses both halves. For the
projected flat residual use the full $L^3$ derivative of the
coefficient on a high return and keep the ball. The two initial
tails have exponents at least one and two at the weight equalities.
The displacement sum requires both gaps open and can cost
$1/\kappa$. Choose $(A_1+\varepsilon)\varepsilon\le\kappa/(4C_{\rm en})$
and cut at this same mass threshold for all frequencies.
The centered envelope has square kernel $2^{-|j-l|/4}$.
Changing the order to $0<\sigma<1$ allows the slope threshold
to depend on $\sigma$. All conclusions use the actual mass.
No dispersive bootstrap or endpoint summation enters.

## B2 and D1 · Displaced cones, 26 December 2026

[Verdict](../work/M0.B2-77-result.md) · [D1](../work/M0.D-89-transfer.md)

On the smooth exact horizontal-reference graph retain the full B2-75
§1 hypotheses including $c_1/(\nu m^2)\le d$ and $d+X\le c_0m/\nu$.
The auxiliary comparison cutoff $M\simeq\nu^2m^{3A+5}$ makes the
discard $O(m^{-A-2})$ at polynomial charge $K_q\lesssim m^A$.
There is no change to the optical lifespan. A fixed center throughout
the time integral defining $\mathcal O_d$ suffices on each spatial
cube. The two-root scalar estimate costs
$O(\lambda^2 p_m(1+\mathcal O_d))$. At residual charge of order
$m$ the exterior bound loses $p_m^2$ and the central bound loses
$p_m$ relative to B2-77 (2). Test (3) on the graph independently.
The abstract burst in B2-76 rules out a deduction just from the
additive model budget. D2 still needs D-88 (3) with its own
transported oscillation and independent wave.

## L46 · Optical coordinates, 26 December 2026

[Integrated §7](../publication/sections/rays.tex) · [Verdict](../work/L46-04-result.md)

On the smooth exact graph of (2.10) with $2/3\le\gamma\le3/4$,
the height and mass estimates hold for every $k\ge0$. For the
rays require $D=(M|I|\mathcal J_k(I))^{1/2}$ small and take a
single time satisfying (7.5). Restriction preserves the original
parameters. The smoothed immersion may have nonzero mean curvature.
Use the exceptional pure time jet $O(M(\Lambda+E^6))$ only where
needed. The integrated wave cost of its extra term is $O(E^6D/M)$.
The scalar estimates (7.25) allow scaled angular derivatives.
The full amplitude has no corresponding spatial estimate.
[L47](../work/L47.md) uses $M(1+M|I|)\le C_0\lambda$ and both
signs to test superposition independently of the forcing budget.

## M0.D2 · Adjacent momentum, 26 December 2026

[Calculation](../work/M0.D-90-adjacent.md) · [Verdict](../work/M0.D-92-result.md)

In D-90 §1 keep the first width, both independent roots, the
specified launches and all propagated outputs. Project the
connection difference after its formation. For the adjacent
primitive before displacement, the enlarged annulus misses
$O(X/R_0^2)$ in supremum and one scaled derivative. This gives
$g_i\lesssim Ud(\mathrm{osc}_i+X/R_0^2)$ for the cumulative
primitive using a ball. Bounded $g_i$ together with sufficiently
small $\rho_{\rm ad}$ allows absorption in the increment
estimate. Neither smallness follows from the mass budget.
Keep the upper residual and both partial faces. The two-path
example is numerical. The graph average D-92 (3) and mixed
work for the independent wave remain open.

## L47 · Operators on one slice, 26 December 2026

[Integrated §8](../publication/sections/operators.tex) · [Verdict](../work/L47-04-result.md)

For either sign of §7 use $\theta\in[0,1]$, with $\theta=1$
for propagation, and any fixed compact annulus in $\xi/\lambda$
away from zero. Use $m_*=\lambda/\mathcal P_M$ and
$M/m_*\le C_0$. The first frequency derivative of the height
column costs a constant. Higher scaled frequency derivatives
in (8.18) are on the fixed annulus. The argument at every
nonzero radius for (8.16) uses only spatial and independent
height derivatives after removing the rough vector.
Keep $\tau\lesssim EM^{1/2-\gamma}$ even for the ball.
The comparison uses one extra profile derivative. Do not
replace the smooth plateau by the sharp data band. The next
calculation is [L48](../work/L48.md) for arbitrary time traces
and the integrated error with all spatial returns.

## B2/D1 · The center and the exterior, 26 December 2026

[Verdict](../work/M0.B2-80-result.md) · [Scalar transfer](../work/M0.D-93-transfer.md)

For B2-77 graphs use one cut and unrestricted scalar gradient
launches with the two opposite tests within $r_*$ of the cut.
Then $K_C B_*\sqrt{2r_*/\lambda}\lesssim m^{-2}$, sufficient
for a commuted moment after translating the packet center.
The model kernel gives $O(\lambda^2)$ after integration and
unmasked comparison. The exact charge example uses L27 (1)
at physical scale and a free comparison after rescaling.
It rules out B2-77 (3). The exterior bound for arbitrary
diagonal model residuals can exceed the target by $\log p_m$.
Its scalar pulse matrix violates the closed slope constraint.
The exterior test B2-80 (4) for graph coefficients, tilt, curl
and general moving fragments remain open.

## L48 · The Cauchy lift and integrated error, 26 December 2026

[Article §9](../publication/sections/waves.tex) · [Disposition](../work/L48-04-result.md)

Use the §8 scales with a fixed smooth radial plateau across both
edges of $[b_0,b_1]$. The two signs and the same anchor give a
uniform $O_\vartheta(E+D)$ error for the five by two product.
For inversion take this bound at most $\min(1,b_0)^2$ and
compress only to the data band. Keeping $\partial_t^3 A$
outside the column gives integrated cost $O(E^6D/M)$ for its
exceptional term. The estimate for the total wave error is
$O_\vartheta(D+(\lambda/M)\mathcal J)$ per unit input.
It applies even when the latter cost is large. For
[dispersion](../work/L49.md) keep a separate upper bound on
$(\lambda/M)\mathcal J$. For later residual absorption choose
the band before taking the small thresholds.

## M0.D2 · An exact graph at an adjacent band, 26 December 2026

[Calculation](../work/M0.D-94-force.md) · [Verdict](../work/M0.D-96-result.md)

Take $D=2U$ for the graph carrier radius in this test.
Fix the logarithmic comparison constants, then take fixed
$\sigma>0$ small enough for $Cd\sqrt{\sigma D}\le(\log m)/16$.
Although $Ud\|\mathcal P_U\mathbf a_{\rm ad}\|_\infty$
grows like $\sigma c_0^2R_0$, the second moment of the energy
controls the root mean square distance in carrier units by
$O(m^{-11/8}p_m^2)$. The force vanishes to leading order at the
center. Both partial faces and both mixed spatial terms remain
within the required scale. No corresponding localization for
arbitrary fixed strength, general graphs or graph-adapted band
selection follows. Next test D-96 (4) with the first wave inside.

## L49 · Dispersion, 26 December 2026

[Article §10](../publication/sections/dispersion.tex) · [Disposition](../work/L49-04-result.md)

Take the §9 hypotheses and impose $\mathcal V\le C_1$ separately.
At widths $\nu\ge1/\lambda$ the near-cone cap costs
$O(\nu/S_0)$ under precisely this bound in the argument.
The estimate on the five rows is (10.7) for Lebesgue time sets,
including the square root logarithm for $p_t=2$. There is no
assumed gain across phase resets. The ordinary subset norms
give the cell and cover estimates needed in [L50](../work/L50.md).
The one-form recovery, absorption and the count remain separate.

## B2/D1 · Refocusing through one exact evolution, 26 December 2026

[Graph result](../work/M0.B2-83-result.md) · [First split](../work/M0.D-97-transfer.md)

With $\mathfrak a=p_m=\log(2+m)$ the lower bound is
$\gtrsim_\alpha\lambda^2(m/p_m)\log p_m$ for the unmasked
scalar gradient on the exact graph, also at the first sibling
split for either subdivision. In the localized diagonal model
the selected masks retain this order. The graph has
$K_q=(2K_v+o(1))m$. It realizes the integrated quadratic profile
at a shorter duration than the comparison bump. The first
longitudinal moment is estimated on the reference wave only.
The crossing exists but $h^{2/3}m^3A_j^{\rm in}=o(1)$ and
$m\mathcal J_k^{2/3}=o(1)$ here. The selected bound and the
aggregate scale $\lambda^2m$ remain open. See D-100 below for D2.

## L50 · Recovering the slope, 27 December 2026

[Article §11](../publication/sections/transfer.tex) · [Disposition](../work/L50-04-result.md)

On a single optical interval with (8.1) and (11.1), use
$2\le p_t<\infty$, $1/p_x=1/2-1/p_t$ and the cost (10.6)
on each measurable set. The full curl is essential even on a
plane. The second order zero of the flat average permits sharp
data at any time in either half. Subdivide by source integral
before taking the band and thresholds. Retain the full output
of the error and the separate ball. The low column subtraction
recovers $\mathfrak D_j(K)$ on each restriction. At two the
slope cost squared is (11.23). The interval count and temporary
bounds still require [L51](../work/L51.md).

## D2 · Growth with a large logarithmic coefficient, 27 December 2026

[Derivation](../work/M0.D-98-adjacent.md) · [Verdict](../work/M0.D-100-result.md)

Keep the D-90 first width and a plane family admitting $p=0$.
Fix small $\sigma$ and then $c_0\sqrt{\sigma C_1}\ge2^{12}$.
On the exact graphs chosen for the adjacent band, both averages
in D-96 (3)–(4) divided by $\sqrt m/(\nu p_m^{5/2})$ grow at
least as $m^{(9/8)\cos(1/4)-1}p_m^{7/2}$. For (3) use exponents
sufficient in D-88. The force in (4) can be small one band
higher. D-96 used strength sufficiently small after fixing the
coefficient and remains valid. The prefix sign in D-100 (2)
is a diagonal identity. Neither an independent-wave obstruction
nor an endpoint counterexample follows.

## Article §12 · Closing the smooth estimates, 27 December 2026

[Count](../work/L51-01-partition.md) · [Mass](../work/L51-02-mass.md)
· [Review](../work/L51-03-article.md) · [Verdict](../work/L51-04-result.md)

For the original slope in the normalized chart fix either trace and
take $K\subseteq J$ of length $d>0$. The two partitions use (8.1)
and (11.1). With the optimized one the excess count is
$O(\lambda^{1/3}R_j)$, $\|R\|_{3/2}\lesssim d^{1/3}X^{2/3}$
for $X=\mathcal I(q,K)$. Sum ordinary time observations. At
$a=1/p_t=8/28$ and $\gamma=2/3$ use the spatial square sum first.
At $a=1/3$ the loss on a differentiated block is $\mu_j^{1/9}$.
At two use Jensen for the logarithm. Under the temporary bounds,
for every set of outputs $\mathcal A$ and $0<\Delta=r-5/3\le1/12$,
$$
 \sum_{j\in\mathcal A} X_j\lesssim d^{2r-3}
 \left(\|C\|_{\ell^2(\mathcal A)}^2+
 \Delta^{-1}X^{2/3}\|C\|_{\ell^6(\mathcal A)}^2\right).
$$
Keep the full $X$ on the right. Taking all outputs and absorbing
gives (12.2) with one trace throughout. The sixth-order term costs
$O(c^6)$ at $c\sqrt\Delta$ and is $O(c^4)$ relative to the quadratic
term at $c\Delta^{3/4}$. The latter is used for uniform constants.
At equality keep (12.7), (12.10), (12.13) under the temporary bounds
without imposing (12.16)'s weight on a competitor. Existence of
exact smooth graphs with a common time is the next task.

## B1/B2 and D1 · Selected siblings, 27 December 2026

[Derivation](../work/M0.B2-84-selection.md) · [Selection](../work/M0.B2-85-audit.md)
· [Dilation](../work/M0.B2-85b-dilation.md) · [Verdict](../work/M0.B2-86-result.md)
· [Metric test](../work/M0.D-101-transfer.md)

On a smooth horizontal witness require $E_{\rm w}\le\varepsilon/2$,
$\mathcal I_{\rm w}(J_0)\le\min(1,C_*h_0)$, $h_0=|J_0|\le1$,
$Y_0\ge a^{-4}$ at the last crossing and $a=\log(2+m)$.
Then the rounded dilation retains $r\asymp m\min(a^{-1},Y_0^{2/3})$
periods. The two separate signed window lists give
$\gtrsim\lambda^2r\log a$ on actual siblings after restarting.
In the undilated necessary condition B2-84 (7) require
$r/m\gtrsim1/(a\log a)$. Keep the numerical failure below this
range in B2-85. The integrated metric criterion fails on insertion.
A uniform selected bound would require
$$
 \sup_l [\log(3+l)\log\log(10+l)]^{3/2}\mathcal J_l([0,1])
 \lesssim1
$$
uniformly on this small graph class on the unit interval, without
an a priori crossing hypothesis. The numerical arrays alone can
violate this decay even for small fixed weighted trace. The exact
question and the aggregate operator remain open. The next general
D2 test is D-100 (3) with the independent launch retained.

## Article §13 · Smooth perturbations of one plane, 27 December 2026

[Higher current](../work/L52-01-higher.md) · [Local construction](../work/L52-02-local.md)
· [Paper referee](../work/L52-03-article.md) · [Verdict](../work/L52-04-result.md)

Fix $5/3\le r\le7/4$ on an exact smooth graph with $E$ small.
One threshold gives (13.3) at every integer $d\ge0$. Keep
$\mathbf D^{d-1}\Theta$ in the frame at orders $d\ge2$, including
every derivative slot. The product of order $d+1$ leaves the square
of a one-sided convolution with $2^{-j/2}$, $j\ge0$, on the half
derivatives. Normalize the homogeneous norm and integrate in spatial
directions to avoid absorbing $C_d E$. Estimate (13.3) needs no
mass threshold.

From compatible smooth traces construct locally for
$c_* /(1+\|q_*\|_{H^3})$ in the normalized chart. Pass to the
limit before using §12. At $0<\Delta=r-5/3\le1/12$ one choice
$e_{\rm in}\le c\sqrt\Delta$ gives exact restart through $[-1,1]$
with $Q(P(q))\ge3Q_p/4$. Retain the initial height ball in the
inhomogeneous estimate. Comparison by (13.20) alone uses the
smooth Lipschitz integral. The uniform comparison in [L53](../work/L53.md)
requires a separate forced estimate.

## D2 · Longitudinal separation for two waves, 27 December 2026

[Derivation](../work/M0.D-102-inner.md) · [Frequency review](../work/M0.D-103-audit.md)
· [Face review](../work/M0.D-103b-faces.md) · [Refinement review](../work/M0.D-103c-strip.md)
· [Verdict](../work/M0.D-104-result.md)

Under D-102 §1 impose the separation at the two launches before
integrating the displacement. The partial primitive and adjacent
increment use $P,R$ and the auxiliary inverse. Their signed bounds
at separation $\nu^{-1/16}$ follow from the force identity, with no
individual power estimate on the momentum faces. Retain both
velocity corrections. The separate trace cost $O(\sqrt m/\nu^2)$
fits the logarithmic budget $m/(\nu^2p_m^5)$.

For the original $P,R_{\rm old}$ use the actual gap inverse and
launch cylinder of radius $C\lambda m^3/\nu$. The narrower
$\nu^{-1/3}$ separation costs $\nu^{1/3}$ in the differentiated
form. The bound after restoring units is
$O(m^Cp_m^2\nu^{-1/24})\lesssim\nu^{-1/32}$. This removes the
opposite signs for the retained first width. No restriction is
placed on the propagated output. For equal signs it leaves D-104
(3). Test (4) with the relative position phase and both transverse
waves. Flat diagonal energy precludes a gain by strip volume
alone. This gives no graph counterexample to (3) or to the
endpoint.

## Article §14 · Jacobi forcing and comparison, 27 December 2026

[Product](../work/L53-01-product.md) · [Paths](../work/L53-02-path.md)
· [Paper referee](../work/L53-03-article.md) · [Disposition](../work/L53-04-result.md)

Use (14.3) on a closed positive-length interval $K$ with small
$E$ and $\mathcal I(q,K)\le1$. Even at $r=5/3$ the product
estimate with $h^{2\gamma-1}H_{\gamma,1}(K)^2$ needs no extra
trace weight once these hypotheses hold. The normal field
starts with an $L^6$ representative at one trace. For a
vertical field choose a single constant once. Retain the
full time derivative and the strong vertical source.

The comparisons in (14.1) use compatible smooth data, one plane
and $\Delta=r-5/3>0$. Only the initial difference needs a finite
homogeneous negative norm for the second estimate. First let
the terminal perturbation tend to zero, next test the two
momentum variables separately, then add the converted slopes.
The high constants in (14.12) are pair dependent. The bounds
for $X_a$ with $a>-1$ are inhomogeneous and require the initial
height ball for $X_{1+a}$ of the height. At $a=-1$ the upper
sum from one high input loses the decay in the output index.
This tests the estimate only. The uniform mass tails use a
fixed positive gap. For [§15](../work/L54.md) the cone argument
must keep the affine difference on physical balls.

## B1/B2 with D1 · Long significant chains, 27 December 2026

[Energy and examples](../work/M0.B2-87-decay.md) · [Radial review](../work/M0.B2-88-audit.md)
· [Centered review](../work/M0.B2-88b-cutoff.md) · [Two peaks](../work/M0.B2-88c-centers.md)
· [Disposition](../work/M0.B2-89-result.md) · [D1](../work/M0.D-105-transfer.md)

At $p=0$ the smooth radial class in B2-87 §1 gives
$\sum_l 2^{l/3}X_l\lesssim e^2$ at slope order $5/3$ from
either face. The last populated index $j_L$ in (10) attains
$X_{j_L}\asymp_\zeta 2^{-j_L/3}\zeta^2/(1+j_L)$ at fixed
weighted trace and unbounded significant depth. Initial
amplitude selection does not ensure the required coarse mass.
The estimate on arbitrary smooth graphs under B2-89 (3)
uses a derivative bound about one fixed center for the entire
interval. Inversion symmetry does not supply it, even with the
same trace conditions, by the translated profiles. The smaller
pair only needs a possibly shrinking prefix to disprove a
uniform spherical ratio of the proposed size. No selected
sibling or unrestricted endpoint conclusion follows.

## Article §15 · Physical cones and strong limits, 27 December 2026

[Physical calculation](../work/L54-01-cone.md) · [Limit](../work/L54-02-limit.md)
· [Paper review](../work/L54-03-article.md) · [Disposition](../work/L54-04-result.md)

Use the uniform estimate for physical balls on small strict
perturbations, keeping the whole affine difference. The time
face uses $S(T,T)d\mu_g$ and the physical side speed is one
even with nonzero shift. The transversal coefficient can vanish.
Use Hessians only for exact agreement, and reserve room for
comparison on the enlarged plane family $Q_p\ge q_1/2$.

At fixed plane and $a=s-1>5/3$ the only small trace norm is
$H^r$ at $r=\min(a,7/4)$, bounded by $c\sqrt{r-5/3}$. For the
time row in (15.7) both kernels are summable with $k>b$, $b=r,a$.
The normalized tails in (15.8) use the same zero trace on each
half and require uniform control of the high trace tails. Include
the initial ball for height continuity. Comparison at a common
plane in the homogeneous negative norm requires that norm on the
initial difference. The limits compare on physical balls across
different planes. General competitors require the short comparison
in [§16](../work/L55.md) and local identification in §17.

## D2 · Two transverse widths, 27 December 2026

[Derivation](../work/M0.D-106-matched.md) · [Launch review](../work/M0.D-107-audit.md)
· [Stress review](../work/M0.D-107b-stress.md) · [Application review](../work/M0.D-107c-graphs.md)
· [Disposition](../work/M0.D-108-result.md)

Use the D-102 retained set, keeping the two launches, both
Cauchy traces and the actual inverse on the second column.
The absolute sum target on the matching intervals is equivalent
to the terminal observation D-108 (2). The signed target D-104 (3)
could hold under weaker hypotheses. The product of the two widths
in (3) of D-108 suffices when the mean geometric width is at most
a constant times $\sqrt m/(\nu p_m^{5/2})$. The available general
estimate with zero centers allows order $m/\nu$.

On the D-98 graphs with fixed strength before the large coefficient,
the leading determinant lies on one axis per event up to
$O(\sigma\nu^{-1/16})$ over all of $K$. The widths $\alpha,d$
give the required bound even on the product of mass $1/100$.
There the individual row lower bound at equal widths $\beta_0$
uses time polarizations and all phases one. It leaves cancellation
against the propagated wave open. Test (5) of D-108 next for D2.
Use a parallel profile as an orientation test only if the full
dyadic list entering the frame is aligned.

## Article §16 · Short comparison, 27 December 2026

[Error](../work/L55-01-residual.md) · [Launch](../work/L55-02-window.md)
· [Article review](../work/L55-03-article.md) · [Verdict](../work/L55-04-result.md)

Lemma 42 works on one physical slice at slope order $5/3$,
also at a one-sided time face. For compact smoothing at
$2^{-j}$, the residual powers in $L^2,\dot H^{-1}$ are
$5/6,11/6$. The covariance retains the two small differences.
The multiplier argument includes the ball and output near zero.
Compatible concentration tests attain both powers.

The trace threshold for Proposition 43 is small $R_j$ as defined
in (16.9), with a common plane, smooth compatible data and a
finite initial difference in the requested comparison norm.
The recovered frequencies satisfy $2/3<\sigma_0<\sigma_1<3\theta/8$
where $16/9<\theta<11/6$. The upper range starts at $\sigma_2j$,
$1<\sigma_2<3\sigma_0/2$. These gaps keep both sums uniform.
The §14 variation lemma applies at equality. Construction and
restart here use the short argument in §16. The article still
needs the recovered trace bound for the competitor. See
[L56](../work/L56.md) for the localized first exit.

## B1/B2 and D1 · Derivative concentration, 27 December 2026

[Construction](../work/M0.B2-90-angular.md) · [Full review](../work/M0.B2-91-audit.md)
· [Optics](../work/M0.B2-91b-optics.md) · [Verdict](../work/M0.B2-92-result.md)
· [D1](../work/M0.D-109-transfer.md)

The weighted equality theory supplies the smooth unit interval
at $p=0$, with $\zeta$ fixed small, $\lambda=2^{D^2}$ and
$\delta=\zeta/\sqrt{1+n_1}$. The exact derivative peak is at
distance comparable to $\delta^2$ from zero. Reflection gives
failure of the bound with weight $1+|x-y|^{-5/6}$ for every
center $y$, by a factor at least $c\lambda^{1/6}\delta$.
The nonzero velocity pulse varies with frequency. The higher
chain shells are causally disjoint and the estimate
$\mathcal J_l(K)\lesssim(1+l)\delta^2 2^{-l/4}$ uses that
separation. No large selected group occurs there. The case of
overlapping shells, fixed dilations with zero velocity and the
general estimate B2-92 (3) remain open. Give the next slot to
[D2](../work/M0.D-108-result.md) (5).

## Article §17 · Propagation of equality, 27 December 2026

[Reflection](../work/L56-01-extension.md) · [Iteration](../work/L56-02-cones.md)
· [Article review](../work/L56-03-article.md) · [Disposition](../work/L56-04-result.md)

Use the divergence equation and the traces of §2 on both
graphs. Lemma 45 controls the compatible extension in $L^2$,
$H^2$ and the global negative norm by the respective local
norms. The inverse moment is essential for the velocity pairing.
Lemma 46 uses smooth cone agreement only for the modified
trace. The comparison of unequal smooth slopes at a common
plane is uniform for small $R_j$.

The reference in Proposition 44 has slope order $5/3<r\le7/4$.
Use the strict gap on its middle weight and compact convolution
on both upper tails. Extend the smoothed difference on the
shrinking ball. The negative error power $11/6$ exceeds
$\theta>16/9$, enough to absorb the fixed comparison factor
on each of $1+(1+j)a_*$ intervals for small fixed $a_*$.
An outer collar at each launch suffices for negative advances.
The resulting equality covers both time orientations and
included faces. A competitor needs only the local slope bound
at $5/3$ and a locally uniform timelike margin. The argument
does not give the missing middle weight for two arbitrary
unweighted slopes at equality.

## D2 · Transverse momentum and localization, 27 December 2026

[Calculation](../work/M0.D-110-annuli.md) · [Full audit](../work/M0.D-111-audit.md)
· [Moment audit](../work/M0.D-111b-moments.md) · [Verdict](../work/M0.D-112-result.md)

Use the general smooth exact graph class of D-102 §1, the
matched strip and terminal reduction of D-108. The two force
differences and the independent gradients retain a joint
choice of multipliers. Set $A=\kappa+X$, $X=\int_I B^2$.
The joint signed terminal stress costs $O(\beta_0\delta)$
per annulus below $A$. For $D=\delta/A>1$ the mixed spatial
moment requires keeping the tilted trace, integrating its
frozen part by the height identity. A gradient launched from
a localized height tests the arriving energy. With the cutoff
$D^{-1/8}$, both reviews give $O(\beta_0 XD^{-1/16})$
after averaging. Only the first moment of $\mathfrak b$ is
used. The resulting bound reaches D-108 (5) on pieces with
$X\lesssim\beta_0$. No lower bound on the mixed work is implied
by the logarithm in a separate row norm. Test D-112 (3) using
the mass over the shorter time span, keeping the full terminal
shift. [B2-95](../work/M0.B2-95-result.md) completed the test of [B2-92](../work/M0.B2-92-result.md)
with D1 on overlapping shells.

## Article §18 · Common slab, 27 December 2026

[Lattice](../work/L57-01-lattice.md) · [Physical estimates](../work/L57-02-physical.md) · [Review](../work/L57-03-article.md) · [Disposition](../work/L57-04-result.md)

For $r=\min(s-1,7/4)>5/3$, individual perturbations cost
$O(R^{r-3/2}\|G\|_{\dot H^r})$. Choose the common dyadic radius
with $C_0(M+1)R_*^{r-3/2}\le c\Delta^{3/4}$, without the
height ball or a higher order bound. The physical square
sum needs $b>3/2$ for sampling and includes the lower
$R^{-b}\|G\|_2$ term. After localization, summing at orders
$b,b-1,1/2$ keeps every return and the separate time norms.
The full slopes agree where partition derivatives occur.
Only the full sum cancels those derivatives. This proves
(1.5), with $Q(P)\ge3q_0/4$ and the prescribed uniqueness.
[L58](../work/L58.md) must justify the limit under varying
traces and the higher regularity argument at fixed $r$.

## B1/B2 with D1 · Overlapping launches, 27 December 2026

[Calculation](../work/M0.B2-93-overlap.md) · [Mass audit](../work/M0.B2-94-audit.md) · [Peak audit](../work/M0.B2-94b-peak.md) · [Verdict](../work/M0.B2-95-result.md) · [D1](../work/M0.D-113-transfer.md)

B2-95 (1) suffices for $\mathcal I(K)\lesssim |K|^{1/3}e^2$
on closed subintervals in the smooth weighted construction.
The proof uses the asymmetric energy gap $1/12$ and the full
coefficient for inputs above the coarse cutoff. The large
derivative peak survives for the simultaneous data B2-93 (1).
The significant chain does not force high D1 selections.
The count fails for general closed sets of the same measure
and the contraction need not hold at the displaced centers
of L25-02. The latter example is numerical. Next test D-112 (3)
for general D2 gradients. B2-95 (5) is the next nonradial
B1/B2 and D1 test. Neither question blocks the strict paper.

## L58 · Physical flow, 27 December 2026

[Limit](../work/L58-01-limit.md) · [Restart](../work/L58-02-restart.md) · [Article audit](../work/L58-03-article.md) · [Order audit](../work/L58-03b-orders.md) · [Disposition](../work/L58-04-result.md)

Fix $s>8/3$, $a=s-1$, $r=\min(a,7/4)$, $\Delta=r-5/3$.
At fixed planes of the limit, (19.2) corrects both initial rows
including the derivative of the cutoff. Uniformly small omitted
data in $\ell_i^2H^a$ and individual continuity give (19.1)
including the observation. The sixth power uses
$\Delta^{-3}(2c\Delta^{3/4})^4=(2c)^4$. A bounded set alone
need not have spatially tight data. For each finite $b>a$,
$k=\lfloor b\rfloor+1$ gives the gaps $k+1-b,b-1>0$ for the
time derivative. The original $H^r$ smallness controls every
truncation used here, with higher estimates allowed to depend
on $b$. The mesh for higher persistence still uses the lower
time. A bounded subsequence of lower norms and inverse margins
would give a restart across any finite endpoint, proving (1.6).
The [global audit](../work/L59.md) remains pending.

## M0.D2 · Terminal cubes, 27 December 2026

[Calculation](../work/M0.D-114-cubes.md) · [Audit](../work/M0.D-115-audit.md) · [Moment audit](../work/M0.D-115b-moments.md) · [Verdict](../work/M0.D-116-result.md)

For the first retained matched scalar pair, the tilted current
requires the trace coefficient
$\mathbf g(T,D_i)+\widehat\tau\mathfrak c_i$. On the long
segments with $X_h\le\sigma\delta$, $0<\sigma\le m^{-1/4}$,
the one-sided time estimate (11) and the moment exponent $3/4$
give the cost in D-116 (1). At $X\asymp d$, $\sigma=m^{-1/4}$
this saves $m^{-1/8}$ against $\beta_0 X$ and permits a loss
$m^{3/8}p_m^2$ against $\beta_0^2$. The scalar burst example
only tests that majorant. Retain the signed joint work in (2).
The next D2 test is (3) with the time-dependent tilted field
for the subtracted means. [B2-95 (5)](../work/M0.B2-95-result.md)
is the next independent nonradial experiment.

## 27 December 2026 · Joined proof in edition 17

[Range reports and disposition](../work/L59-06-result.md) · [Comparison](../work/L60-02-increments.md) · [Independent check](../work/L60-03-cones.md)

The interval estimate in §12 uses one original trace. At
$\Delta=r-5/3>0$, $e\le c\sqrt\Delta$ gives the strict
improvement of (12.3) and $e\le c\Delta^{3/4}$ gives the
quadratic bound for summation in physical coordinates.
Only the fixed count under the temporary bounds is used
for the short launches at slope order $5/3$. There is no
assertion of a common time for general data at equality.
The local comparison identifies a competitor against the
strict reference, including at the time faces. A zero extension
of its velocity would fail the negative norm bound. The
reflected dual test has zero trace. The fixed launch's collar
allows negative increments in (17.14), and the comparison
constant in (17.15) occurs once per short step. The independent
global and focused reviews found no unresolved inference there.

## 27 December 2026 · Long nonradial chains

[Derivations and reviews](../work/M0.B2-98-result.md) · [D1 and D2](../work/M0.D-117-transfer.md)

For the fixed profile of B2-96 (1) the weighted existence
argument produces a smooth graph. The additional bounds
$\sup_l(1+l)^m\mathcal J_l(J)\le C_m$ for fixed $m>0$
and $\mathcal I(K)\lesssim |K|^{1/3}e^2$ on closed intervals
are uniform in the number of shells. Require
$d\in\mathbb Z_{\ge0}$ for B2-96 (5)–(6). Negative shifts
admit a numerical counterexample. The local gain (8) uses a
fixed depth, spatial moment and angular density. It fails on
varying opposite caps even on exact graphs. The signed and
transverse derivative gain (3) at $2^{-L/2}$ leaves B2-98 (4)
open. High D1 selection is excluded for the original family.
The next general-graph step is D-116 (3).

## 27 December 2026 · Final strict article and endpoint thresholds

The [integrated calculation](../work/L60-08-integration.md) gives (12.11)
for the entire interval $0<1/p_t\le3\gamma/7$ by Hölder on each block
before frequency summation, with the same finite optical thresholds.
The [final amendments](../work/L60-09c-final.md) preserve the lifespan
and competitor class. [Edition 18](../review/2026-12-27-publication-18.html)
remains strict. See the [offline disposition](../work/L61-03-result.md).

The [two-momentum bound](../work/M0.D-120-result.md) concerns one
matched window only and retains both nested high interactions. Test
the [curvature reduction](../work/M0.D2.md) before averaging. In the
[aggregate hierarchy](../work/M0.A-03-result.md), for total exceptional
length $D$ and mass $Z$, $mD^{1/3}Z^{2/3}\lesssim h^{1/3}+X$ suffices
with bounded remaining costs. A fraction $1/m$ in just length or
mass need not suffice for the numerical intermediate losses. One
full $O(m)$ loss per $m$ fragments is affordable, with rounding once
per selected frequency. The sufficient common-input excess in (4)
depends on local $c_j(S)^2$ and remains open. The graph version
collapses to one span and is equivalent up to the paid baseline.
No endpoint construction or comparison follows.

## 27 December 2026 · Signed curvature on a single window

[D-123 (2)](../work/M0.D-123-result.md) retains the original mass cut,
independent gradients and both nested terms. The spatial trace uses
averages over disjoint collars inside $1/D$ and $XL/D=o(1)$ with
$L\asymp\nu^{9/4}m^{20}$. Full connection products and commutators
cost $O(X(E L^{5/6}+E^2 L^{2/3})/D)=o(\beta_0)$.
For a primitive of the signed Hessian wedge the gap kernel gives
$O(Xm^{-5/8})$ outside the retained pairs after the event gain.
The normalized work costs $\lesssim m^{-1/8}\mathcal Y_j+o(\beta_0)$
with the tail weights of D-123 (3). Sufficient smallness of
$\mathcal Y_j$ on a single piece is $O(Xm^{-3/8}/p_m^2)$.
For disjoint whole pieces a sufficient bound for paying the full loss
on exceptions in the per-index count is
$\mathcal Y_j(K;\nu^2m)\lesssim (|K|^{1/3}+\mathcal I(K))m^{-11/8}/p_m^2$.
This says nothing about the other windows or overlapping pieces.

The flat overlap estimate has a prescribed external mass. Its transfer
to a graph and the signed estimate D-123 (4) are open. See the
[aggregate and column tests](../work/M0.A-04-covariance.md).
No change to the strict theorem or the status of equality.

## 27 December 2026 · Separated observations

For a given smooth exact graph with the [A-03](../work/M0.A-03-result.md)
temporary bounds, [A-07 (1)–(3)](../work/M0.A-07-result.md) compares
the entire distinct-child operator with the observation cost after paying
the span logarithm. In its ordered scalar path version the change from
all pairs to whole separated rectangles costs at most
$C e^2(h^{1/3}+X)$ in the aggregate positive excess. Keep the original
common launch, both signs, ball and all returns. In A-07 (4) require
$C_*C_Y\zeta<1$ before shrinking the small slope threshold.

For the actual graph the time test [G-03 (1)](../work/M0.G-03-result.md)
uses all $j\ge1$. With $W(I)=|I|^{1/3}\mathcal I(I)^{2/3}$ retain
$W([r,t])>W(K)/m$, where $h=|K|$, $X=\mathcal I(K)$ and $m=1+j$.
This sharp deletion is justified for the product of two actual
observations. For the scalar kernel use cells with at least one whole
intervening cell. Even adjacent cells of individually small $W$ may
have large $W$ on the union. The physical time gap for the actual
averaged entry on each half is $h/m^3$, or $h/m^{7/2}$ for its
piecewise homogeneous comparisons. The latter accounts for up to
$O_\eta(\sqrt m)$ source pieces per frequency. Require
$C_3\theta+C_4\delta_p^2<1$ for the translation. All these bounds are
conditional on the respective remaining excess or graph estimate.
[D-124](../work/M0.D-124-overlap.md) targets one signed contribution.
Neither its uniform necessity nor a full endpoint theorem follows.

## 27 December 2026 · Longitudinal localization and necessary repetition

In [D-127 §§1–4](../work/M0.D-127-result.md) keep the original
$d\asymp X\asymp m/\nu$ and $\delta\asymp X/\sigma$,
$\sigma=m^{-1/4}$, $p_m=\log(2+m)$. The direct and two nested
integrals use different time domains with the same real localization.
A common shift leaves the relative drift. After signed primitive
transfer and the frequency reduction the unresolved estimate is
$\mathfrak N_0(R_{\rm opp})\lesssim\beta_0$ at opposite background
time signs with $cM^2\le2^{k+b}<mM^2$ on the original cut.
With the direct clock enlarged the remaining background multiplier
has $|\Omega|\le2m^{-4}\max(2^k,2^b)$. Its uncut pointwise size
is not used for the moving edge.

For a separate positive estimate on the projected primitive the
[squared strip current](../work/M0.D-125e-strip.md) uses relative
aperture $a=g_m^3$, $g_m=m^{-1/16}p_m^{1/8}$. Include the
[cap moments](../work/M0.D-126b-longitudinal.md) outside the
localization radius. The squared overlap on the ordinary endpoint set
costs $O(g_m^2\max(1,y^{-2/3}))$ at $y=|s-t'|/(\sigma d)$ with
$y\ge\sigma$. This singularity is integrable. On this window
$\mathcal Y_j(I;D)\lesssim X m^{-5/16}p_m^{-17/8}$ would suffice.
For disjoint whole fragments in this regime the marked singleton
allowance becomes
$$
 C\sum_{j\ {\rm selected}} c_j(K)^2 m^{21/16}p_m^{17/8}
                          \mathcal Y_j(K;\nu^2m).
$$
There is no proof of absorption. No estimate on arbitrary overlapping
windows or individual absolute curvature terms follows.

In [D-127 §§5–6](../work/M0.D-127-result.md) reset $h=|K|$,
$X=\mathcal I(K)$ and $D_K=h^{1/3}+X$. Take the minimal count
$N_j$ with individual cutoffs on each L24 child. On the whole span
the sharply deleted test with $N_j([r,t])\le N_*+\lfloor\nu D_K/m\rfloor$
costs $O(\nu D_K)$ per scalar index in normalized units.
This includes the boundary price $O(\log^2(1+\lambda h))$.
For the minimum over partitions delete whole rectangles as in
[D-125d §2](../work/M0.D-125d-count.md). Scalar and actual graph
estimates in D-127 (3) remain open. For the latter use all positive
indices and the prescribed Jacobi translation. On the single span
every retained pair requires $\mathcal I([r,t])\gtrsim m^{-3/2}$
and $t-r\gtrsim D_K/m^3$. These restrictions apply to observations.
Intervening propagation is unchanged.

For large $F^*=\sup_j X_j(K)/(h^{1/3} c_j(K)^2)$ at positive indices,
choose $j$ attaining at least half this value. A common lower block
$j_1=2j/3+O(\log(2+m))$ contributes on at least a constant times
$P_j/p_m$ high-output quantiles, $P_j\asymp\nu F^*h^{1/3}/m$.
It has $X_{j_1}(K)\gtrsim(F^*/m)^{3/2}$ and an initial block within
$O(\log(2+m))$ of that same index with amplitude at least a constant
times $(F^*)^{1/4}h^{-1/6}m^{-3/4}$. Use the
[reviewed exponents](../work/M0.D-126d-count.md) at every fixed
later depth, $p_1=3/2$, $p_{i+1}=3(p_i+1)/2$ in the lower bounds
$X_{j_i}(K)\gtrsim_i m^{-p_i}$. No spatial coincidence, nested
quantiles or top trace lower bound is required. [A-08](../work/M0.A-08-returns.md)
asks whether repeated observations can be controlled without individual
curvature estimates. This does not change the strict proof.

## 27 December 2026 · Signed observation and spatial concentration

Keep the smooth chart hypotheses of [A-11 §1](../work/M0.A-11-result.md).
At $j\ge1$, $m=1+j$, $\nu=2^{j/3}$ and $D_K=h^{1/3}+X$,
use $d=n_j=N_*+\lfloor\nu D_K/m\rfloor$ on the greedy children.
The signed test (2) is sufficient. A fixed exceptional set of $O(d)$
children changes either optimized test multiplied by $m$ by at most
$C\nu D_K$ on selected indices. This is a cost for whole rows with
the same evolution, even for the square sum. The conditional ordered
estimate needs propagation on the remaining long pairs. The flat
kernel supplies an extra bound beyond the intervening mass count.

For the actual graph the new spatial budget on $|D|\le R$ is
$$
 x_D+\lambda M^{-2}\int_D(\Lambda_{k,C^+}+E R^{-5/6})^2,\qquad
 MR\ge1,\quad M(1+MR)\le C_0\lambda .
$$
The charge can be subdivided at fixed $R,M$. Keep both global energy
and full sources in [A-11 (3)](../work/M0.A-11-result.md). The stress
estimate (4) on subfamilies uses $\lambda R\ge\lambda^{1/8}$.
At large normalized ratio (5) gives the preceding lower bounds
inside moving balls around a single causal curve at every fixed depth.
Quantitative high mass at the first step uses radius $O(M^{-1/3})$
at the quantile scales. Peaks may occur at distinct times. The
retained-pair lower bound uses all visited labels.

At the fixed scales for [A-11 (6a)](../work/M0.A-11-result.md),
$M\asymp\nu^2 h^{-1/3}m^{-1/2}$. It suffices to estimate the
moving tube excess above $A m^{-3/2}$ when
$h^{1/3}m^{3/2}c_j^2>\delta_0$ and
$|l-k|\le2\log_2(2+m)$ inside the background sum. Small weights
cost $O(\delta_0 X)$ and the omitted squares and baseline cost
$O_A(e^2h^{1/3})$. The resulting bound and the signed actual
alternative (7) are open. Keep the different $D\asymp\nu^2m$
of the [next geometric test](../work/M0.D-128-concentration.md)
distinct. These restrictions affect only the endpoint investigation.

## 28 December 2026 · Generator contraction and aggregate charges

On the original D-128 cut let $X_I\asymp d\asymp m/\nu$,
$\sigma=m^{-1/4}$, $p_m=\log(2+m)$ and $\beta_0=\sqrt m/(\nu p_m^2)$.
Keep $1+B(t)+B(t')\le m^3$ and both auxiliary jumps.
[D-131 (1)–(3)](../work/M0.D-131-result.md) give a sufficient local
mass threshold $\mathcal Y_j(I;D)\lesssim m^{-1/4}p_m^{-3}X_I$
for the signed term. Over disjoint whole fragments the resulting
singleton price is at most $C m^{5/4}p_m^3 c_j^2\mathcal Y_j(K;\nu^2m)$.
This price is unpaid in general. The signed upper cutoff
$M_+=\lambda\delta m^{3/8}p_m^4$ leaves input frequencies between
$D/(8m)$ and $C\nu^2m^{21/8}p_m^4$. The positive tests instead remove
pairs with minimum frequency at least $\nu^{15/7}m^{10}$ with half
thresholds on the remainder. The [reviewed localization](../work/M0.D-130f-local.md)
admits spatial derivatives of the test weight up to $m^{C_*}L$
for fixed $C_*$, while the propagated errors still use global norms.

The full-frame currents give $R^{2/3}$ for all good entries squared
and $R^{4/5}$ for the generator square on the specified moving tubes.
The second bound uses the first on incoming balls.
On a causal center with velocity deficit $a_\gamma$ it becomes
$R^{4/5}+a_\gamma$. At $R=m^{12}\nu^{-2}$ the projected transfer
costs $L^{2/3}R^{4/5}\lesssim m^C\nu^{-1/10}$. A cover by
$P_j^*\le\nu^{1/20}$ compatible curves pays the marked singletons
for the separate local force mark of [D-131 §3](../work/M0.D-131-result.md).
Such a cover is open. For a single independent high wave (7)
charges $m^C\nu^{3/2}\mathcal D_\omega$ and the weighted angular
mismatch. The mean momentum does not ensure alignment.

For one scalar evolution or the prescribed translation on a fixed union
use the optimized price [D-131 (11)–(12)](../work/M0.D-131-result.md).
The joint large-price restriction [D-129c (8)](../work/M0.D-129c-aggregate.md)
applies to the mass mark above at $a\gg m^{1/2}p_m^6$. A large price
needs a lower observation in the tube and a separate higher global
population. The time and place of the latter may differ. The first
unpaid aggregate (13) requires the surviving work through the union
and the excess for $m^{3/2}c_j^2>\delta_0$. The next
[ordered tail test](../work/M0.A-12-propagation.md) concerns that
propagation. The unrestricted equality case remains open.

## 28 December 2026 · Ordered tails, angular deficits and visits

Use the smooth graph, selected windows, weights, physical slices and smallness order of [A-15 §§1–3](../work/M0.A-15-result.md). The common weight is fixed for both exact rows. The squared observation costs at most $C\log^2(2+n_*)\mathcal L T_*$ or the one-cut bound in (2). The actual angular deficit carries $m^C\nu^{3/2}$. The first-order sources are charged to the small path cost. For separated directions at distance $\nu^{-1/5}$, the additional mixed cost is at most
$$
 m^C(\nu^{-1/4}\mathfrak E+\nu^{19/10}\mathfrak D).
$$
The power gain uses the spatially Lipschitz weight, the $L^2$ potentials with their $\lambda$ factor, the common direction allowance and $\mathfrak D\lesssim m^C\nu^{-2}\mathfrak E$. None of these last data conditions follows from an initial band throughout the evolution. [A-14f](../work/M0.A-14f-far.md) rules out a uniform full-side deficit of order $m^C\nu^{-8/5}T_*$ whenever the large selected configuration has a mark and a positive gap. The example gives no weighted lower bound or existence at unbounded indices. [D-132](../work/M0.D-132-local.md) tests a localized version.

For a replacement, keep [A-15 (5)–(6)](../work/M0.A-15-result.md) and the unpaid sum [A-13c (12)](../work/M0.A-13c-maps.md). For the original scalar price each incomplete piece contributes at most five, even for zero complete pieces. The [repaired comparison](../work/M0.A-14b-prices.md) costs an additional $O(c_j^2|A_j|)$ at baseline. At count level $a$, the lower center is $\nu^2\sqrt{a/m}$ with width $C+\tfrac32\log_2^+(m/a)$ octaves to either side. At $a\asymp m$ the lower mass must recur on $\gtrsim m$ disjoint windows, each of length and mass $\asymp1/\nu$. The higher global mass may be separate.

On the prescribed graph translation retain the gaps and the visits of [A-15 (9)–(10)](../work/M0.A-15-result.md), with the original count on the intervening interval. The high point, lower mass and quantitative high integral use $C,C^+,3B'$ respectively. The test is equivalent up to strict absorption to the quadratic smooth rate. Neither that estimate nor the unrestricted equality theorem has been established.

## 28 December 2026 · Transport, overlap and two flux bounds

Use the physical graph and event restrictions of [D-135 §1](../work/M0.D-135-result.md), $\lambda=\nu^3=2^j$, $m=1+j$, $p_m=\log(2+m)$, $\sigma=m^{-1/4}$, $X=x_I\asymp d\asymp m/\nu$, $\delta\asymp X/\sigma$. Keep the original moving cut, both signed inner terms, both propagation signs, the common real weight, two auxiliary waves and all frequency returns. The corrected momentum identity (2) works for the stated screen derivative bound or a longitudinal enlargement, with [both position faces](../work/M0.D-134-current.md). Arbitrary transported masks and the actual large-force mask are different tests. The actual comparison (3) remains open.

The direct, earlier and later overlap coefficients against a common time majorant are now $O(\sigma)$, $O(\sigma X/\delta)$ and $O(\sigma\sqrt{p_m} X/\delta)$ by [D-133b](../work/M0.D-133b-positive.md) and [D-134b](../work/M0.D-134b-positive.md). The positive tests can use levels $\sigma p_m^{-2}$, $p_m^{-2}$ and $p_m^{-5/2}$ respectively, each with high-set allowance $X\sigma^2 p_m^{-3}$. Use half levels after removing high inputs. Only the signed comparison permits removal at $M_+=\lambda\delta m^{3/8}p_m^4$. For the full signed product a sufficient mass threshold is now $X\sigma p_m^{-2}$. The individual marked cost over disjoint selected windows in (7) still carries $m^{5/4}p_m^2$.

The two alternatives keep different angular costs. In [D-135 (9)](../work/M0.D-135-result.md) the power $14/57$ accompanies a localized charge between observations. The translated pulse has vanishing charge in this form at each fixed configuration. For $\chi=(11-\sqrt{13})/9$, (11) gives the generator contraction with tube exponent $\chi$ and the full velocity deficit. The path estimate gains $2\chi-4/3$ in powers of $\nu^{-1}$ using radii $m^{12}/\mu_k$ inside the kernels. On the remaining screens the separation $\nu^{-7/40}$ yields a conditional gain with the stated potentials, common directions and summed deficit. The incoming local cost at $\mu_k\asymp\nu^2$ can still be estimated only at $\nu^{-2/3}$ by the radius argument, compared to $X$ of order $m/\nu$. These bounds leave the signed work, localized deficit, intervening propagator comparison and unrestricted endpoint open.

[D-134g](../work/M0.D-134g-launch.md) verifies the transverse mismatch on [exact graph events](../work/M0.D-100-result.md) in plane families admitting $p=0$, with graph depending on $j$ and annulus depending on the event and row. This rules out a uniform estimate at individual faces for freely chosen transported weights and admissible gradient tests. The corrected difference at zero modulation is zero, so the example does not transfer to the prescribed observation.

## 28 December 2026 · Joint packing, signed mass and the prescribed translation

Use [A-19 §§1–2](../work/M0.A-19-result.md) on smooth exact graphs with the original count on each physical interval. Write $\kappa=m^{-1/4}p_m^{-2}$, $p_m=\log(2+m)$, $m=1+j$. Choose disjoint completions at each frequency. Their joint cost $\sum_{j,S}M(S)/2^j\lesssim X$ pays for all levels with $m^{3/2}c_j^2/\sqrt a\le\delta_0$ without a loss in the number of levels. Use one maximizing cube per visited parent. Preserve the incomplete pieces, actual filters and strict slack before decreasing the slope size. Compare marks with common filters.

In [A-19 §3](../work/M0.A-19-result.md) take the full signed event average on one window. The narrower band $[c\nu^2m^{3/4}p_m^{-2},C\nu^2m^{3/2}p_m^2]$ requires signed work at least $\beta_0$ and the no-jump terminal comparison for its upper end. The estimate for a single evolution in (7) uses a fixed threshold and already follows from the larger band after the ratio gain. These implications do not bound an unsigned high set or force a large graph observation.

In [A-19 (8)](../work/M0.A-19-result.md) integrate reciprocal incidences over portions of the actual averaged-column current. One portion must survive between the two entrances and through the second parent for a contribution. The comparison is for optimized observations up to baseline and the summable translation difference. Use the full inward commutator window of [L18](../tex/chords.tex) for the averaged kernel. Require a full observed count for the common lower label, preserving both radii and possibly different high and lower times within each piece. The ordinary tube test (9) pays separately for spatial packing. The gap and visit sum (1), scalar comparison, signed local force estimate and unrestricted endpoint remain open.

## 28 December 2026 · Angular separation in a signed force

In [D-139 (1)–(5a)](../work/M0.D-139-result.md), take the small
smooth exact graph with $E=\sup_J\|q\|_{H^{5/3}}$, $x_J\le1$,
whole marked windows and two actual ordered rows. The threshold
is independent of $j$. The new multiplier has
$|\Omega|\le2D_1m^{-4}$. The signed screen identity excludes
$|N_1-N_2|\ll m^{-1/2}$ before convolution. The relative error
in squared screen size is $O(m^{-7/4})$. Keep integer screen
levels, both signs, all intermediate times and the original
averages on the halves. With $x_O=\int_O B^2$,
$$
 \int_O\!\!\int W |Z_P^\pm|^2
 \lesssim m^C(\nu^{-2/3}+\nu^{-1/3}\sqrt{x_O})
                 T_*\|a\|_{L^2(P)}^2 .
$$
This allows the original force at fixed relative separation or
the common $W^\circ$ over all angles. The latter uses a signed
replacement specific to the event integral. The power relies on
both spatial convolution estimates, control of the adjoint with
one derivative and the exact compressed inverse. The spatial
tail estimate is unavailable for arbitrary unit data.

For a polynomial skew norm in $m$ the ordered cost suffices for
the auxiliary comparison in D-139 (6)–(7). The two observation
costs are comparable up to baseline. Neither the remaining
summed work (8), the separate signed comparison (9) nor the
actual [gap and visit bound](../work/M0.A-19-result.md) follows.
There is no change to the strict threshold or the weighted result.
[Next test](../work/M0.A-20-lower.md) concerns the propagation of
the common lower frequency at two observed visits.

## 28 December 2026 · Unweighted mass on a given smooth graph

[A-23 (1)](../work/M0.A-23-result.md) and the
[composition audit](../work/M0.A-22g-composition.md) apply on the
original physical slices for $0<|J|\le1$, $E=\sup_J\|q\|_{H^{5/3}}$
sufficiently small, $Q\ge Q_p/2$ and $x_J=\int_J B^2\le1$.
Use either face $t_0$, $e_{\rm in}=\|q(t_0)\|_{H^{5/3}}$ and
$c_j=\lambda^{2/3}D_j(K)$ with the separate suprema, on each
closed subinterval of length $h>0$. Then
$$
 X_j(K)\lesssim c_j^2(h^{1/3}+x_K)\quad(j\text{ large}),\qquad
                      x_K\lesssim e_{\rm in}^2 h^{1/3}.
$$
This uses no initial weight or restriction on frequency cascades.
At $\lambda=\nu^3$, $m=1+j$, a grid at $R=m/\nu$ handles the long
ranges $h\ge m^{-9/2}$. Charge $x_I>m^4/\nu$ by total length.
On the rest $M\asymp\nu^2m^{-10}$ gives squared deformation
$O(m^{-5})$ and allows $O(m^{14})$ in the usual forcing budget.
On the actual columns the two-current strip pays the separated
directions. Within the remaining bounded family of caps the local
operator error is $O(m^{-5/2})$, sufficient even with up to $O(m^3)$
children for the residual. Use a common trace at one time per $I$.
The flat logarithm in one observation persists. So do the previous
exact graph failures of stronger comparisons. The smooth estimate
is separate from the [unweighted construction and comparison
questions](../work/M0.G-04-common.md) and from the weighted theorem.

## 28 December 2026 · Unweighted flow on a fixed plane

[G-07 (1)](../work/M0.G-07-result.md) and the
[composition review](../work/M0.G-06e-flow.md) use $r=5/3$, the same
admissible plane, small compatible $v=(F_1,\partial_x F_0)$ in $H^r$
and $I=[-1,1]$. They give the full $X_r$ bound, $X_{r-1}$ for all
first derivatives, $x_K\lesssim |K|^{1/3}\|v\|_{H^r}^2$, continuity
in these norms and comparison in $L^2$ and in $\dot H^{-1}$ when
the corresponding initial difference norm is finite. Recovering
$F$ in $X_{8/3}$ also requires its initial height ball.
The completion uses the block bound of A-23. With $d_l=2^{5l/3}\|P_l v\|_2$,
$$
 \sum_{j\ge N}\sup_K |K|^{-1/3} X_j(q,K)
   \lesssim\sum_{l\ge N}d_l^2+\sum_{l<N}2^{-(N-l)/2}d_l^2 .
$$
Uniform tails on compact trace families suffice. A concentrated
exact velocity precludes uniform tails on the entire small ball.
The fixed target applies to small essentially bounded $H^r$ paths
on segments of length at most one and gives uniqueness against
arbitrary timelike $C H^r$ competitors of the same trace by restarting.
See [G-05e §§4–5](../work/M0.G-05e-flow.md) for the different radii.
General local essential bounds, different planes and assembly
require [the physical comparison](../work/M0.G-08-cones.md) and
further work. No unweighted theorem for general data is recorded.

On the smooth graphs of A-23 the additional [D2 calculation](../work/M0.G-06-optics.md)
and [grid audit](../work/M0.G-06g-grid.md) give
$X_j(K)\lesssim m^{-2}c_j(K)^2(|K|^{1/3}+x_K)$ for large $j$ and
$|K|\ge c_* m^{-9/2}$, fixed $c_*>0$. Keep the true observation
logarithm $m=1+j$ while taking the internal grid length comparable
to $m^3/\nu$, $\nu^3=2^j$. The gain pays the subdivision charge in
[D-139 (8)](../work/M0.D-139-result.md) on selected indices. Use the
whole $K$ at lower frequencies, retaining the original marks. There
is no such gain on arbitrary short spans, and (9) is separate.

## 28 December 2026 · Physical cones and rough one-forms

[G-11 (1)](../work/M0.G-11-result.md) assumes locally essentially
bounded $H^{5/3}$ slopes and positive timelike margins through
the included faces. On $B_{4R}$ use a common cutoff bound $M$
and [G-09e (2)](../work/M0.G-09e-cones.md) for the smallness
of $(M+1)R^{1/6}$. The comparison constant is uniform in $R$
and the two launches. The representatives are locally
$C H^{5/3}\cap C^1 H^{2/3}$. On arbitrary common compact cones
one propagates **equality** by subdivision. No global estimate for
an infinite family of cells follows from the uniform single-cell
bound. See [G-12 (2)](../work/M0.G-12-assembly.md).

On the constructed G-07 background [G-11 (3)](../work/M0.G-11-result.md)
allows arbitrary distributional $L^\infty L^2$ one-forms with
divergence and exterior derivative in $L^1L^2$. For existence with
prescribed sources keep the spatial curl compatibility in
[G-09d (6)](../work/M0.G-09d-forms.md). For the same scalar input
[G-09c (8)](../work/M0.G-09c-rough.md) gives projected operator
convergence, using a fixed interval, two graph densities and the
initial momentum term. The exact [velocity plateau](../work/M0.G-09f-operators.md)
excludes a uniform energy comparison over the scalar input ball
as the background varies. The nonlinear comparison in (1) uses
neither of these scalar limits.

## 28 December 2026 · Physical endpoint estimates

[G-15](../work/M0.G-15-result.md) records the implication from
the unweighted fixed-plane evolution and local cone comparison.
Take real $H^{8/3}\times H^{5/3}$ data, $G=(\phi_1,\partial_z\phi_0)$,
$\|G\|_{H^{5/3}}\le M$, $Q(G)\ge q_0>0$. Use the physical radius
$R=2^{-k}\le1/2$ with $C_{\rm lat}(M+1)R^{1/6}\le c_B/2$
for [G-09 (3)](../work/M0.G-09-planes.md). The sampled constants
cost $R^{-3/2}\|G\|_2$ in the scaled square sum. In physical
variables the price is $\|G\|_{\dot H^{5/3}}+R^{-5/3}\|G\|_2$,
plus the height ball for the height. Uniformity is in this order.
The margin recovered is $3q_0/4$. Keep locally essentially bounded
$H^{5/3}$ slopes and uniformly positive margins on compact
subcylinders through included faces for uniqueness.

For continuity use a fixed common $R$ on converging data. Compare
full physical slopes on $B_3$ down to $B_2$ in the scaled variables,
then use [G-13e (6)](../work/M0.G-13e-physical.md) for the tails,
including the observation with **separate interval suprema**.
These tails do not vanish uniformly over the whole bounded
ball. The optional symmetric envelope [G-15 (2)](../work/M0.G-15-result.md)
requires [G-05e (3)](../work/M0.G-05e-flow.md). Uniform Lipschitz
control is claimed only for the physical slope in $L^2$ and for
height increments with the elapsed time factor.

For [G-15 (3)](../work/M0.G-15-result.md) on the constructed
physical graph retain the full spatial curl, both mixed and
divergence sources, a common face and compatibility
[G-13c (7)](../work/M0.G-13c-forms.md) when prescribing data.
The per-output squared cost after division by $\lambda^2$ is
$C\min(\lambda h,(\lambda h)^{1/3})$ per squared energy including
the sources. The bound is independent of the chosen admissible
radius. Neither summation over outputs for arbitrary one-forms
nor uniform energy convergence over varying scalar inputs is
asserted. For [G-16](../work/M0.G-16-audit.md) the actual
columns suffice.

## 28 December 2026 · Separate paper at equality

See [L62](../work/L62-12-result.md) and the [publication register](endpoint.md).
The new calculation has no extra data weight. On the smooth bootstrap,
the centered propagation weight $2^{-|j-l|/4}$ retains gaps $1/12,5/12$.
Equation (3.1) gives a squared observation bound
$C\lambda^2\nu(h^{1/3}+x_K)\mathcal E_S(W)^2$ for an independent
upper one-form on an inward half of a closed time interval. The
lower directional test uses the slope of the metric. The heavy
charge is $O(\nu x_K)$ and separated and discarded terms cost
$O(m^C\nu^{1/3})$ when $h\ge m^{-9/2}$. Dispersion requires
the amended pole argument with $G^2\mathcal V=o(1)$ even though
$\mathcal V$ may grow. In the residual, $m^4m^{-5}=m^{-1}$.

On returning to the graph, $\lambda\nu D_j^2=c_j^2$ gives (7.2).
The input for continuous dependence is convergent data at the
exact Sobolev order. Boundedness alone does not give uniform tails.
The three synthesis powers are $3/2-r$, $3/2-(r-1)-1$ and
$1/2-1/2-1/6$, all $-1/6$. The proof changes neither the
single-interval logarithm nor the status of the stronger individual
comparison questions. Earlier statements of open status in this
chronological record apply to their own versions.
