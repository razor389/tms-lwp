# L46-03c · Curvature and continuation of the ray inverse

Independent review, 26 December 2026. Reviewed publication/sections/rays.tex
lines 243–320, SHA-256
BCADC91BEE7B64FC6390B3408F0D78A43C932826E74746F2EF0C29D20C090B77.
Inputs are geometry.tex lines 34–100, 117–138, 156–179 and rays.tex
lines 12–242, with the article's notation and ../tex/krs.sty.

For every admissible plane and smooth graph in (2.10), use the fixed
slice-preserving chart (2.2), any $M=2^k\ge1$, $I$ and $t_*$ as in
(7.1), (7.4)–(7.5), and small $E,D$. Work first on the annulus
$1/2\le|\eta|\le2$ and only where the provisional inverse exists.

**(7.13) supported.** Write $A_{\mu\sigma}=\partial_{\mu\sigma}A$.
Differentiating $U_v=H_v(\ell+v)$ by (2.3), (2.5) gives
$$
\partial_\mu U_v^\rho
=a_v^2 H_v^{\rho\sigma}A_{\mu\sigma}
-U_v^\rho U_v^\sigma A_{\mu\sigma}.
$$
The last term cancels the connection in $\mathbf D^v_\mu U_v^\rho$.
Thus the coordinate curvature of (2.6) is
$(\mathbf D^v_\mu U_v^\rho)A_{\nu\beta}
-(\mathbf D^v_\nu U_v^\rho)A_{\mu\beta}$, since the third derivatives
cancel. Lowering $\rho$ by $\mathbf g_v$ gives (7.13). Contracting
slots one and three by $H_v$ retains the mean curvature term and the
signed second contraction. By (7.2), scaled spatial derivatives preserve
the respective costs $\Lambda,\Lambda^2$ of connection and curvature.
Neither coefficient depends on $\eta$.

**(7.14) and its trace supported.** Since $Y(U_v)=(\ell+v)(V)$,
(2.6) gives $\partial_\alpha Y_\beta=S_{\alpha\beta}+\mathcal C A_{\alpha\beta}$.
Symmetry and the differentiated eikonal give $S_{\rho\beta}V^\rho=0$,
hence $\mathbf D^v_V V=0$. In the covector commutator,
$$
-V^\rho V^\sigma(\mathbf R_v)_{\sigma\beta\rho\alpha}
=-(\mathbf R_v)_{\beta V\alpha V}
=-(\mathbf R_v)_{\alpha V\beta V}
$$
by two antisymmetries and pair exchange. The remaining derivative gives
$-(\mathbf D^v_\alpha V^\rho)S_{\rho\beta}=-(SH_vS)_{\alpha\beta}$.
Metric compatibility yields exactly
$V(\operatorname{tr}_{\mathbf g_v} S)
=-\operatorname{tr}(H_v S H_v S)-\mathbf{Ric}_v(V,V)$.

**(7.15) supported.** For $B^\rho{}_\alpha=U_v^\rho A_{\alpha V}$,
$\mathbf D^v_V S=V^0\mathcal L S-B^T S-SB$ in coordinates.
Both terms move with positive signs. No derivative hits $V^0$.

Two local jet tests at launch check the signs independently. They
test immersion identities only, without asserting any cutoff realization.

- At $p=v=0$, take $\eta=e_1$, $A_{00}=a$, $A_{22}=2a$,
  $A_{02}=A_{20}=c$, other entries zero. Then $S=0$ and
  $\mathbf{Ric}_v(V,V)=2a^2-c^2$. The launch root is
  $Y_0=-1+(v_0+v_1)^2/2+O(|v|^3)$. Thus
  $\mathcal L S_{22}=\partial_{22}Y_0-2a\mathcal L\mathcal C
  =c^2-2a^2$, testing both curvature signs.
- For $\ell=\xi\,dx^2$, $0<|\xi|<1$, $A=a(x^2)^2/2$ and
  $\eta=e_2$, only the metric entry
  $(\mathbf g_v)_{22}=\sigma^2=1+2\xi ax^2+a^2(x^2)^2$ changes.
  At $x^2=0$ both curvature and $SH_vS$ vanish. Using
  $Y_0=-1/\sigma$ at launch and $S_{22}=\partial_2Y_2-(\sigma'/\sigma)Y_2$,
  $\mathcal L S_{22}=(\sigma''-3(\sigma')^2)+(-\sigma''+(\sigma')^2)=-2\xi^2a^2$,
  exactly the sum of the two connection terms.

**(7.16) supported.** The full Hamilton flow and uniform time
continuity of $J_X$ at fixed $M$ precede inversion (lines 199–215).
On the provisional interval $S_{ij}=-\mathcal C A_{ij}$ at launch
and $S(W,\cdot)=0$ fixes all time entries. Since $V^0\simeq1$,
the integrated curvature costs at most $C_1M\mathcal J\le C_1 K$.
For $K>0$ the remaining integral in lines 298–299, including its
prefactor, divided by $C_1 K$, is at most
$2C_1D+4C_1^2dK$ under $|S|\le2C_1K$. This is below $1/2$ by
(7.6), uniformly on each segment in either direction. For $K=0$
the phase is flat. Now (7.14) gives $|\partial W|\lesssim R$,
so $\|J_X-I_3\|\le\exp(C(D+dK))-1\le1/4$. Uniform time continuity
extends the strict $1/2$ inverse condition to both faces. Homogeneity
extends the Jacobian bound to every $\eta\ne0$.

No unsupported inference or repair identified in this range.
The review takes the cutoff estimates and local characteristic construction
as inputs and stops before the mixed derivative induction.
