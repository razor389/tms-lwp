# L60-09b · Independent review of the introduction amendment

27 December 2026

**Verdict.** The revised outline accurately describes the projected Cauchy matching in §§8–11. I found no further material change needed. Theorem 1 and the proof dependencies are unchanged.

I substituted only the revised introduction.tex, raw SHA-256 881A23000B04287D0AEA1DDAFDB1D6AC6E95E6B2FA34ADEDAA307D94DDBA5B43, into the submitted article. The resulting expanded UTF-8 text with LF endings has SHA-256 72656E4750CC58BEA889E7959F5363313A89797F9A6B40DBBB8EEA549D450698. The only differences are the two changes at revised lines 164–166 and 176–180. The former fixes the band and the profile. The latter separates the choice of data from the normalization of the error estimate.

## Verification

For an interval denoted $D$ in the outline, the numerical parameter denoted $D$ in §§7–9 is $\sqrt{U\mathcal V}$, since $U=M_k^2 |D|/\lambda$ and $\mathcal V=(\lambda/M_k)\mathcal J_k(D)$. Write $D_{\rm ray}$ for this number here. The optical budget gives $M_k(1+M_k|D|)/\lambda\le2$. The launch time $t_D$ controls the Hessian and remains fixed even when the time of data prescription varies. As elsewhere in the article the smallness thresholds are chosen for the fixed annulus and profile.

- **Norm and signs.** Revised lines 168–175 use the same unitary normalization, $1/\lambda$ factor, direct-sum $L^2_\xi$ norm and two phases $\epsilon\rho\widetilde u(t,x,\epsilon\xi/\rho)$ as rays.tex 426–451 and waves.tex 9–39. Thus the full-output error is bounded by $C_\vartheta(D_{\rm ray}+\mathcal V)\|f\|_2$. In particular the displayed estimate holds for $\|f\|_2=1$. No output cutoff is used to prove it.
- **Matching.** With $\Pi_2$ the sharp spatial Fourier projection onto $b_0\le|\xi|/\lambda\le b_1$, take $\mathcal A_s f=(\lambda\psi_f,\mathrm i\partial_t\psi_f)(s)$. The comparison columns for these two rows have entries $(1,\epsilon|\xi|/\lambda)$ times the smooth cutoff (waves.tex 45–79). Pairing equal signs in each product, then summing signs, cancels the off-diagonal multipliers. The profile comparison in operators.tex 402–420 applies to smooth symbols. The sharp projection is applied to the resulting operator. Because the real radial profile equals one throughout the band, on the projected space
  \[
  \Pi_2\mathcal A_s\mathcal A_s^*\Pi_2
     =2\operatorname{diag}(1,|D_x|^2/\lambda^2)+R_s,\quad
  \|R_s\|\le C_\vartheta(E+D_{\rm ray})\le\min(1,b_0)^2.
  \]
  This has lower bound $\min(1,b_0)^2$. For each $s$ in the closed interval and any band data $d_s=(\lambda w_0,\mathrm i w_1)\in\operatorname{ran}\Pi_2$, the right inverse in waves.tex 198–216 gives $\|f_s\|_2\le\min(1,b_0)^{-1}\|d_s\|_2$. It yields the two projected traces exactly and their projected spatial gradient automatically. The input depends on $s$ and $d_s$. The phases are the same. The complementary output is allowed and is estimated in waves.tex 247–256. Even on the plane a unit input cannot prescribe traces of unbounded norm. The amended wording removes that ambiguity.
- **Application.** In dispersion.tex 165–207 the product estimate uses one sign at a time, which agrees with the direct sum. In transfer.tex 385–466 the band is chosen with $b_0<1/4$ and $b_1>4$ for this application. Only the longitudinal spatial component and the time row are prescribed by scalar data. The transverse component is charged to the curl of the input, and the small complement to the error in energy. Lines 468–489 choose the number of source pieces before fixing the band and the final smallness. There is no assertion of uniform inverse norm as $b_0$ tends to zero or of a projection on the input of the one-form estimate.

## Raw file manifest

| Input | Locator | SHA-256 prefix |
| --- | --- | --- |
| [main.tex](../review/2026-12-27-publication-18-submitted/main.tex) | Abstract and input order, lines 1–64 | 2C017AF26A8E |
| [introduction.tex](../review/2026-12-27-publication-18-submitted/sections/introduction.tex) | Submitted §1 lines 146–188 | 056AA8816982 |
| [introduction.tex](../publication/sections/introduction.tex) | Revised §1 lines 146–191 | 881A23000B04 |
| [rays.tex](../review/2026-12-27-publication-18-submitted/sections/rays.tex) | §7 Rays and correction, lines 1–572 | BCADC91BEE7B |
| [operators.tex](../review/2026-12-27-publication-18-submitted/sections/operators.tex) | §8 Operators, lines 1–427 | DFD0B9C1B80E |
| [waves.tex](../review/2026-12-27-publication-18-submitted/sections/waves.tex) | §9 Comparison waves, lines 1–281 | 5A7BA2934920 |
| [dispersion.tex](../review/2026-12-27-publication-18-submitted/sections/dispersion.tex) | §10 Dispersion, lines 1–280 | 6EC186B24448 |
| [transfer.tex](../review/2026-12-27-publication-18-submitted/sections/transfer.tex) | §11 Transfer, lines 1–658 | 81FD964BEF0F |
