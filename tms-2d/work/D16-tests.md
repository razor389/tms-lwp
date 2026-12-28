# D16e · Sharp time powers on the plane

22 December 2026 · [Estimate](D16-energy.md) · [Weights](D16-blocks.md) · [Source powers](D16-retarded.md)

## 1. Concentration at the inverse length

Take $q=0$ in the normalized chart of any allowed affine
plane. This is an exact graph, $\mathbf g=m$, $\varrho=1$
and $\pi_z=\partial_t z$. Set $\lambda=2^j=h^{-1}\to\infty$,
$K=[0,h]$, and take a nonzero Schwartz function $V$ with
smooth Fourier data in a fixed annulus where the rescaled
output symbol $P$ of $P_j$ is nonvanishing. Let
$$
 w(t)=\exp(\mp it|D_x|)V,\qquad
 z_h(t,x)=h^{-1/2} w(t/h,x/h) . \tag{1}
$$
Both signs solve the equation. Complex tests are allowed
by taking real and imaginary parts. The heights scale in
$L^2$ by $h^{1/2}$ and the velocities by $h^{-1/2}$.
Consequently $\|Z_{z_h}(0)\|_{\mathcal H^{1/2}}\simeq1$.
For $O=L^p L^b$ either $S$ or $S_0$ we have
$$
\begin{aligned}
 \|P_j z_h\|_{O(K)}&\simeq h^{1/p+2/b-1/2}=h^{\alpha_O},\\
 \lambda^{-1/3}\|P_j z_h\|_{L^4_K L^\infty}
        &\simeq h^{1/3+1/4-1/2}=h^{1/12}.
\end{aligned} \tag{2}
$$
The constants are norms of the fixed projected profile
on the unit interval and are positive by continuity.
The same mixed norm scaling holds without the projection.
This proves sharpness of the time powers in the free
estimates.

The concentration also tests angular summation. With
$d\xi=\rho\,d\rho\,d\omega$, an annular sector of aperture
$\theta$ has area comparable to $\lambda^2\theta$.
Smooth nonnegative data of Fourier size
$\lambda^{-3/2}\theta^{-1/2}$ filling a fixed proportion
of the sector give unit half-order state up to constants
and height comparable to $\lambda^{1/2}\theta^{1/2}$ at
the origin. The phases remain within a small constant
on $|t|+|x|\le c/\lambda$ for either sign. In a fixed
sector where $|P|$ is bounded below with constant sign,
one may fit $\simeq\theta^{-1}$ disjoint smaller sectors.
Normalize their sum by the square root of their number.
Orthogonality keeps the data bounded, and coherence on
this box recovers $\lambda^{1/2}$. A gain for one narrow
sector need not survive summation.

## 2. Zero traces and a source

Use the same scaling with $w(t,x)=\chi(t)V(x)$,
$0\ne\chi\in C_c^\infty((0,1))$. The data vanish at
both faces and
$$
 G_h=f_h=h^{-5/2}(\square_m w)(t/h,x/h).
$$
This source is nonzero by free uniqueness. For $R=L^p L^b$
in the same list,
$$
 \|G_h\|_{R'(K)}
      \simeq h^{-5/2+1/p'+2/b'}=h^{-\alpha_R}. \tag{3}
$$
The supremum of the state is comparable to one and (2)
still holds. In particular forward and backward forcing
both require the powers $\alpha_R$ for the trace,
$\alpha_R+1/12$ for the weighted fourth norm and
$\alpha_R+\alpha_O$ for the mixed norm. These tests take
place near the diagonal $j=k$. They do not establish
optimal decay in $|j-k|$ in D16c (1).

The exponent two in the square sum of the trace terms
in D16c (8) cannot be decreased. At $s_0$ take $N$
well separated dilations of the data in (1), each of
half-order size $N^{-1/2}$. Orthogonality bounds the
input independently of $N$. The selected projected trace
terms have $\ell^a$ norm at least $cN^{1/a-1/2}$.

## 3. A limitation of counting by total mass

If only the total bound $\mathcal I(J)\le1$ is inserted
in D16b (3), the short powers need further information.
For a numerical test take $h=\lambda^{-2/3}$, $J=K$ and
$B^2=h^{-1}$ on $K$. Each admissible piece has length
at most $\delta\lambda^{-1}$. Allow an output with
$L^2$ size $\lambda^{-1/2}$ and $L^\infty$ size
$\lambda^{1/2}$ throughout. These numbers meet the two
short estimates of D16b §2 at the matching input orders
$\lambda^{-1/2}$ and $\lambda^{1/2}$. Yet
$$
 \lambda^{-1/3}h^{1/4}\lambda^{1/2}=1 .
$$
Thus those numerical bounds alone cannot supply a
positive time power on this term. This example prescribes
only a budget and sizes. D13a (2) excludes this budget
on the small exact graphs in D16a (1).
