# L14-03b · Does the full estimate need a time derivative on the input?

24 December 2026 · [Card](L14.md) · [Source module](../tex/source.tex)

This is a coordinator's reconstruction of a test proposed during
the fresh review of L14. Use the hypotheses, time coordinate, positive
norms and exact two choices of density in the source module.
Assume the plane family contains a plane with $\ell_0\ne0$, and
fix it. For the full bracket in (L14.2) consider the stronger line
$$
 [\Delta_j F_{\rm src}]_{j,2}\stackrel{?}{\lesssim}
                  B^2\,\mu_j\|q_j\|_2 .                              \tag{1}
$$
The following calculation uses the signed trace, column $b=0$,
on a single initial face. A first derivative of the source
increment will be nonzero even when $q_j$ vanishes there.

## A difference frequency in the time row

The multiplier $P_1(\xi)=\chi(\xi/2)-\chi(\xi)$ equals one
at $\xi=\pm2\mathbf e_1$ and is real and even. Take $\rho_*>0$
small enough that it exceeds $1/2$ on the two balls of radius
$2\rho_*$ about these points, with $\rho_*<1/8$.
Use a real even Schwartz $\psi$ with smooth nonnegative
Fourier transform in $|\xi|<\rho_*$ and $\psi(0)=1$.
Fix $\lambda\ge16$, let $\epsilon>0$ tend to zero and take
$$
 \begin{aligned}
 v&=\psi(x)(\cos(\lambda x_1)+\cos((\lambda+2)x_1)),\\
 F(0)&=\epsilon x_1^2\psi(x)/2+\epsilon v/\lambda,\qquad
 \partial_t F(0)=\epsilon v .
 \end{aligned}                                                       \tag{2}
$$
All supports are compact in Fourier space. The exact smooth
realization of [the frame module, §3.1](../tex/frame.tex)
applies with radius $2\lambda$, with $\sup_J E_t=O_\lambda(\epsilon)$
on either short half. It preserves timelikeness. At the face
$q_1=P_1q=0$ identically. By the mixed rows of the graph equation,
$\partial_t q_1$ has only a time component.

For $V=q_{\rm t}$, $W=q_{\rm sp}$, Taylor expansion of the solved row
in the source module gives
$$
 \begin{aligned}
 \partial_t V
 ={}&\operatorname{div}W
     +2\ell_0(W\cdot\partial_x V-V\operatorname{div}W)\\
 &+2\ell_{\rm sp}\cdot(V\partial_x V-(\partial_x W)W)
     +O_\lambda(\epsilon^3) .
 \end{aligned}
$$
The error estimate is in supremum at the face.
The spatial tilt term is odd and the even projection kills its
value at zero. Low-low products and the linear term have no
$P_1$ output, and neither do the low-high terms. Thus
$$
 \rho:=(\partial_t q_1)_{\rm t}(0,0)
 =\frac{2\ell_0\epsilon^2}{\lambda}
    P_1(|\partial_x v|^2-v\Delta_x v)(0)+O_\lambda(\epsilon^3).
                                                                    \tag{3}
$$
The symmetrized product symbol at two spatial input frequencies
$\xi,\eta$ is $|\xi-\eta|^2/2$. With the nonnegative input transforms,
only the cross terms near output $\pm2\mathbf e_1$ survive, and
they give a strictly positive integral. Therefore $\rho\ne0$
for all sufficiently small positive $\epsilon$.

## Variation of the normalized connection at the origin

Use $D_{\alpha,j}$ and $K_{\alpha,j}$ as in
[the source module](../tex/source.tex), eq:src-frame.
At $(0,0)$, $s_0=s_1=0$, $Y_0=Y_1=e^{(0)}=e^{(1)}=I_4$,
$D_0=D_1=K_0=K_1=0$ by eq:src-step. The spatial derivatives of
$s_0,s_1$ agree, with only $\partial_1 s_i=\epsilon dx^1$
nonzero for $i=0,1$. The time derivatives are $r\,dt$ and
$(r+\rho)dt$ for some scalar $r$. Let $a_0=Q_p^{-1/2}$.
Differentiating eq:src-step at step one gives exactly
$$
 \partial_t(\Delta_1 D_\alpha)=a_0^2\rho
       \left[-\partial_t\otimes\partial_\alpha s_0
             -(m^{-1}\partial_\alpha s_1)\otimes dt\right].       \tag{4}
$$
Terms with an undifferentiated $q_1$ or $D_0$ vanish. The
normalization map acting on this variation is
$X\mapsto (X-m^{-1}X^Tm)/2$. Indeed at $Y=I_4$ and $G=m$,
$dC_m[H]=-m^{-1}H/2$. Derivatives on its coefficients are multiplied
by $D_0$ or $D_1$, both zero. For $\alpha=0$ the matrix in (4)
is $a_0^2\rho^2\partial_t\otimes dt$, which is $m$-self-adjoint.
For $\alpha=1$ it is $m$-skew. Hence the only nonzero variation
of the normalized difference is
$$
 \partial_t(\Delta_1 K_1)=-a_0^2\rho\epsilon
   (\partial_t\otimes dx^1+\partial_1\otimes dt),                 \tag{5}
$$
where the subscript inside the difference is the coordinate
direction.

Both algebraic forms in eq:src-form have value
$a_0\epsilon(dt\otimes dt+dx^1\otimes dx^1)$. The two densities
have value one, and terms differentiating the form, the density
or the undifferentiated columns multiply a vanishing connection.
In eq:src-slots, the signed time contraction contributes zero by
the normalization above. Each of the two slots in $M_{11,0}$
contributes $-a_0^3\epsilon^2\rho$. Consequently
$$
 \partial_t(\Delta_1 F_{\rm src})_{\rm trace}(0,0)
       =-2a_0^3\epsilon^2\rho\ne0                                 \tag{6}
$$
for either density. Smoothness gives a positive $L^2_x$ norm.
The right side of (1) vanishes, whereas the $\beta_1$ in
(L14.2) is positive. This is a failure of the purely spatial
input for the full time derivative. It does not affect the
spatial bracket, the source estimate with $\beta_1$, or the
strict theorem.

| File | Locator | SHA-256 prefix |
|---|---|---|
| [Frame](../tex/frame.tex) | sec:frame-series, eq:frame-normalization | B24472725A08 |
| [Source](../tex/source.tex) | eq:src-solved, eq:src-step, eq:src-form, eq:src-slots | 002E316EA05A |
| [Task](L14.md) | (L14.2) | B1DC47916EF9 |
