# Graph and frequency conventions

Use the [parent KRS conventions](../../notes/notation.md) in three
space dimensions. In this project $s=2+\gamma$ is the **height**
order and $s-1=1+\gamma$ is the slope order. Write $\gamma_{AB}$
with indices for a section metric.

## Physical and normalized slopes

Let $m=\operatorname{diag}(-1,1,1,1)$, $Q(P)=1+m^{-1}(P,P)$.
In physical coordinates $X=(t,x)$ write $P=d\phi$. The equation is
$$
 \partial_\alpha\big(Q(P)^{-1/2}m^{\alpha\beta}P_\beta\big)=0,
 \qquad Q(P)>0.
$$
Write $\phi=c_0+p\cdot X+f$, $|p|\le A_1$, $Q_p=Q(p)\ge q_1>0$.
The slice-preserving plane chart is
$$
 \begin{aligned}
 D_p&=(I_3+p_{\rm sp}p_{\rm sp}^T)^{1/2},&
 n_p&=\sqrt{Q_p}/\det D_p,&
 \beta_p&=p_0 D_p^{-2}p_{\rm sp},\\
 y&=C_pX=(n_pt,D_p(x+\beta_pt)),&
 F&=f\circ C_p^{-1},&q&=d_yF .
 \end{aligned}
$$
Then $P=p+C_p^Tq$, $C_p^TmC_p=m+p\otimes p$ and
$\ell=C_p^{-T}p$. Rename $y=(t,x)$ in the chart. The symbol $q$
always denotes the perturbation slope here. For a small covector $v$ use
$$
 \mathbf g_v=m+\ell\otimes v+v\otimes\ell+v\otimes v,\quad
 H_v=\mathbf g_v^{-1},\quad U_v=H_v(\ell+v),\quad
 a_v=Q(p+C_p^Tv)^{-1/2}.
$$
On the exact graph $\mathbf g=\mathbf g_q$,
$\Theta=a_q\partial q$ for the upward normal,
$\mathbf\Gamma^\alpha_{\mu\nu}=U_q^\alpha\partial_\mu q_\nu$ and
$H_q^{\mu\nu}\partial_\mu q_\nu=0$.
Use $\varrho_v=Q_p^{-1/2}/a_v$ and
$dV_{\mathbf g}=\varrho_q\,dt\,dx=n\,dt\,d\mu_g$.

## Frames and signs

Greek coordinate indices and frame indices $a,b,c$ run from zero to
three. Spatial indices $i,j$ run from one to three. Use $\mathbf D$
and $\mathbf R$ in spacetime and $g,\nabla,k$ on $\Sigma_t$.
The future unit normal is $T=-nH_q\,dt$. The future column $e_0$
of an orthonormal frame may differ from $T$. Use the full
$\mathbf D_\alpha e_a$ in every slot. Keep the shift.

For the branch with flat phase $u=x\cdot\omega-t$ let
$L'=\mathbf g^{-1}du$, $b^{-1}=-T(u)$ and $L=bL'=T+N$.
Here $b$ is the null lapse and $N$ the section normal. Use
$\mathbf R(X,Y,U,V)=\mathbf g(X,([\mathbf D_U,\mathbf D_V]
-\mathbf D_{[U,V]})Y)$. Keep the signed contraction
$\mathbf{Ric}_{LL}=-\mathbf g^{-1}(\Theta(L,\cdot),\Theta(L,\cdot))$.

## Spatial blocks

Use $D_x=-i\partial_x$, $\mu_j=2^j$, $j\ge0$.
For a real even smooth cutoff equal to one on the unit ball and zero
outside the ball of radius two, set $\mathsf S_j=\chi(D_x/\mu_j)$,
$\mathsf S_{-1}=0$, $P_j=\mathsf S_j-\mathsf S_{j-1}$, $q_j=P_jq$.
Include the ball $j=0$. In Fourier polar coordinates
$d\xi=\rho^2\,d\rho\,d\omega$, $\omega\in\mathbb S^2$.
Use positive component norms, $dx$ and $dt$, unless a geometric
measure or signed contraction is specified. On a closed interval $J$ write
$$
 \|V\|_{X_a(J)}^2=\sum_{j\ge0}\mu_j^{2a}\sup_{t\in J}\|P_jV(t)\|_2^2,
 \quad B(t)^2=\sum_{j\ge0}\mu_j\|q_j(t)\|_\infty^2,\quad
 \mathcal I(I)=\int_I B(t)^2\,dt.
$$
$B$ is the candidate $B_{1/2}$ in the parent's weighted notation.
A time supremum inside a frequency sum must be justified separately.
