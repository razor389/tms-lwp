# D20e · Which part of the tilt enters at order zero

23 December 2026 · [Product bounds](D20-defect.md) · [Tests on data](D20-sharpness.md)

## 1. A uniform version of the error estimate

Write $q=(v,z)$ with $z$ a spatial gradient. Retain
the conventions $\ell=C^{-T}p$, $\ell=(\ell_0,\ell_{\rm sp})$.
All norms of components are positive. For $\lambda=2^j$
and $0\le b\le1$ set
$$
 \Lambda_b(j)=\left(\sum_{k=0}^j2^{-2b(j-k)}\right)^{1/2},
 \qquad
 D_b(j,e)=|\ell_{\rm sp}|+(|\ell_0|+e)\Lambda_b(j).
$$
Then for each nonzero sufficiently small slope with
$e=\|q\|_{H^{4/3}}$,
$$
 \sum_{j\ge0}\frac{2^{(5/3-b)j}}{D_b(j,e)}
                       \|R_j(q)\|_{H^{b-1}}\lesssim e^2 .
 \tag{1}
$$
Here $R_j(q)=S_j B(q)-B(S_jq)$ is D20b (1).
The constant is uniform on the stated interval of $b$
and the compact plane family. The zero slope has zero
defect. At fixed $b>0$ the weight $D_b(j,e)$ is comparable
to $|p|+e$ with constants allowed to depend on $b$.

At $b=0$, $\Lambda_0(j)=\sqrt{1+j}$. A derivative on
the output removes this factor from the spatial part
of the quadratic term. The time component of the tilt
can produce nonzero mean at quadratic order. Even over
the horizontal plane a low velocity can produce it at
cubic order. D20f shows that for each sufficiently small
$\epsilon>0$ and all sufficiently large dyadic $\lambda$,
$$
 \sup_{\|q[D]\|_{H^{4/3}}\le\epsilon}
      \|R_j(q[D])\|_{H^{b-1}}
       \simeq \lambda^{b-5/3}\epsilon^2 D_b(j,\epsilon) .
 \tag{2}
$$
The supremum here is over smooth Sobolev data. The tests
are made on an initial slice of actual solutions. They
do not assert sharpness for time integrals or for the
change in a solution after propagation. In particular
$b=0$ here is a spatial estimate only.

## 2. The quadratic term in graph coordinates

For this calculation put $\zeta=\ell_{\rm sp}$, regarded
as a column by Euclidean identification. Use the spatial
metric, shift and squared lapse
$$
\begin{aligned}
 g&=I_2+\zeta\otimes z+z\otimes\zeta+z\otimes z,\\
 \beta&=g^{-1}(v \zeta+(\ell_0+v)z),\\
 n^2&=1-2\ell_0 v-v^2+g(\beta,\beta).
\end{aligned} \tag{3}
$$
These follow from $\mathbf g_q$ in the normalized chart.
The time row of the inverse is $(-1,\beta)/n^2$.
Set $P=n^2g^{-1}-\beta\otimes\beta$. Then D14a (4)
gives the acceleration
$$
             B(q)=2\beta\cdot\partial_x v+P^{ij}\partial_i z_j .
 \tag{4}
$$
At zero the linear parts of $\beta$ and $P$ are
$v\zeta+\ell_0 z$ and $-2\ell_0 v I_2-\zeta\otimes z-z\otimes\zeta$
respectively. Since $\partial_i z_j=\partial_j z_i$,
$$
\begin{aligned}
 B(q)&=\operatorname{div}z+B_{\rm sp}(q)+B_{\rm t}(q)
                               + A_2^i(q)\partial_i q,\\
 B_{\rm sp}(q)&=\zeta\cdot\partial_x(v^2-|z|^2),\\
 B_{\rm t}(q)&=2\ell_0(z\cdot\partial_x v-v\operatorname{div}z).
\end{aligned} \tag{5}
$$
The last coefficient is the Taylor remainder in
$(2\beta,P)$. It satisfies
$A_2^i(0)=0$, $|DA_2^i(q)|\lesssim |q|$ and
$|D^2A_2^i(q)|\lesssim1$. The expansion uses the
spatial gradient constraint only. It therefore applies
to the smoothed slope as well. In particular $\operatorname{div}z$
cancels in the defect.

At $z=0$ we will also use the exact values
$$
 \beta=v \zeta,\qquad n^2=1-2\ell_0v-(1-|\zeta|^2)v^2.
$$
Here $\zeta=D_p^{-1}p_{\rm sp}$ and
$1-|\zeta|^2=(1+|p_{\rm sp}|^2)^{-1}$ is uniformly positive.

## 3. Proof of the uniform bound

On the temporal quadratic term and the Taylor remainder
in (5), use D20b §§2–4 with $|\ell_0|+e$ in place of
$|p|+e$. The first derivatives of their coefficients
are bounded by $C(|\ell_0|+e)$ and the second derivatives
are uniformly bounded. Write $U_j$ for
their combined defect. D20b (7)–(8) give a sequence
$h_j\ge0$, $\sum_j h_j\lesssim (|\ell_0|+e)e^2$, with
$$
 \|U_j\|_2\lesssim \lambda^{-2/3}h_j,\qquad
 \sup_{|\xi|\le\lambda/4}|\widehat U_j(\xi)|
                                      \lesssim\lambda^{-5/3}h_j.
$$
Use the first estimate for $|\xi|>\lambda/4$. At lower
frequencies integrate over the unit ball and dyadic
annuli of radius $\mu_k\le\lambda$. On the latter the
area factor after the square root is $O(\mu_k)$ and
the Sobolev weight costs $O(\mu_k^{b-1})$. Hence
$$
             \|U_j\|_{H^{b-1}}\lesssim
             \lambda^{b-5/3}\Lambda_b(j)h_j . \tag{6}
$$
There is no factor blowing up as $b\downarrow0$ outside
the stated sum.

For the spatial quadratic term the defect is
$\zeta\cdot\partial_x W_j$, with
$$
        W_j=S_j(v^2-|z|^2)-(S_jv)^2+|S_jz|^2 .
$$
The support of $\widehat W_j$ has radius at most
$4\lambda$. The identity D20b (5) on each square
and the $L^4$ increment bound D20b (6) yield
$$
\begin{aligned}
 \|W_j\|_2&\lesssim\lambda^{-5/3}d_j(q)^2,\\
 \|\zeta\cdot\partial_x W_j\|_{H^{b-1}}
   &\lesssim|\zeta|\lambda^{b-5/3}d_j(q)^2 .
\end{aligned}
$$
At $b=0$ the derivative suffices even on the lowest
block. Divide these bounds and (6) by the weights
in (1) and sum. The resulting estimate includes the
upper bound in (2), since $D_b(j,e)$ increases with $e$.
