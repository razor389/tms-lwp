# D20b · The error of a spatial truncation

23 December 2026 · [Solved equation](D20-uniqueness.md) · [Spatial blocks](../notes/notation.md)

## 1. The estimate needed for uniqueness

Work on the small segment of D20a. Use the inhomogeneous
spatial cutoff $S=S_j=\chi(D_x/\lambda)$, $\lambda=2^j$,
$j\ge0$, with a real even smooth symbol equal to one on
the unit ball and zero outside radius two. Write $X_j(t)=S G[t]$.
Its ordinary slope is $S q(t)$. Since $S$ commutes with
both types of derivatives, D20a (6) gives
$$
 X_j'-V(Sq)=(0,R_j),\qquad R_j=S B(q)-B(S q).
 \tag{1}
$$
In particular $X_j$ is $C^1$ in every integer trace
space for fixed $j$. The projected graph does not have
to solve the equation.

For $E=\sup\|q(t)\|_{H^{4/3}}$ small enough that also
$S q$ lies in the coefficient ball, D20a (7) gives
$$
\begin{aligned}
 \|R_j\|_{H^{-1/2}}
 &\le\|(1-S)B(q)\|_{H^{-1/2}}
       +\|B(q)-B(Sq)\|_{H^{-1/2}}\\
 &\lesssim \lambda^{-5/6}\|B(q)\|_{H^{1/3}}
                   +\|q-Sq\|_{H^{1/2}}\\
 &\lesssim E\lambda^{-5/6}.
\end{aligned} \tag{2}
$$
The gain uses the support of $1-\chi(\xi/\lambda)$.
Both contributions have discarded the cancellation of
the constant coefficient part. This estimate suffices
for D20c.

The following improvement is a spatial statement on
each slice, valid even before any spacetime estimate.
For an arbitrary small $H^{4/3}$ slope $q$, with
$e=\|q\|_{H^{4/3}}$, we prove for $0<b\le1$
$$
     \sum_{j\ge0} 2^{(5/3-b)j}\|R_j\|_{H^{b-1}}
                \lesssim_b (|p|+e)e^2 . \tag{3}
$$
At $b=1/2$ the exponent is $7/6$. For paths use (3)
at fixed time. No interchange of the sum and the time
supremum is implicit.

## 2. Two cancellations

It suffices to treat one term $A(q)\partial_i q$ in
$B(q)$, with $A$ a component of the first row of D14a (4).
Write $a=A(q)-A(0)$, $w=\partial_i q$ for the component
being differentiated, and $\Delta=|p|+e$. On the slope
ball under consideration $|DA|\lesssim\Delta$ and the
higher derivatives are bounded. D20a (4) gives
$$
                    \|a\|_{H^{4/3}}\lesssim\Delta e .
$$
Indeed $\partial_i a=DA(q)\partial_i q$, with
$\|DA(q)\|_{\mathcal B_{1/3}}\lesssim\Delta$.
The constant coefficient cancels in (1). The remainder
is the sum of
$$
           C_j=S(aw)-(Sa)(Sw),\qquad
           D_j=(S A(q)-A(Sq))Sw . \tag{4}
$$
The first term is a difference of products. The second
one measures the replacement of the original slope in
the coefficient and may have arbitrarily high output.

Let $K_\lambda(z)=\lambda^2 K(\lambda z)$ be the
Schwartz kernel of $S$, normalized to have integral one.
Write $\delta_z f(x)=f(x-z)-Sf(x)$ in this calculation.
Then
$$
\begin{aligned}
 C_j&=\int K_\lambda(z)\,\delta_z a\,\delta_z w\,dz,\\
 |D_j|&\lesssim |Sw|\int |K_\lambda(z)|\,|\delta_z q|^2\,dz .
\end{aligned} \tag{5}
$$
Expand the first product. In the second use Taylor's
formula about $Sq$ and integrate the linear term to
zero. No sign condition is needed on $K_\lambda$.
All segments lie in the coefficient ball since $e$
is small and the kernel norms are uniform.

For $\mu_l=2^l$ put
$$
 d_j(f)=\sum_{l\ge0}2^{-|j-l|/6}\mu_l^{4/3}\|P_l f\|_2,
 \qquad H_j=d_j(a)d_j(q)+e\,d_j(q)^2 .
$$
Young and Cauchy–Schwarz give $\sum_j H_j\lesssim\Delta e^2$.
For the full row add the finitely many such sequences.

## 3. Outputs near and above the cutoff

For $f=a,q$ and $L=1+\lambda|z|$, the following three
bounds suffice,
$$
\begin{aligned}
 \|\delta_z f\|_\infty&\lesssim L\lambda^{-1/3}d_j(f),\\
 \|\delta_z f\|_4&\lesssim L\lambda^{-5/6}d_j(f),\\
 \|\delta_z\partial_i f\|_2&\lesssim L\lambda^{-1/3}d_j(f).
\end{aligned} \tag{6}
$$
On input $l$, the translation minus the cutoff costs
$C L\min(1,\mu_l/\lambda)$ on any of the three spatial
spaces, by integration against $K_\lambda$ and Bernstein.
Relative to $\mu_l^{4/3}\|P_l f\|_2$ the remaining factors
are $\mu_l^{-\alpha}$ with $\alpha=1/3,5/6,1/3$. After
factoring out $\lambda^{-\alpha}$ the decay is
$1-\alpha$ on $l\le j$ and $\alpha$ on $l>j$. This
includes the ball.

Apply (6) to (5). Use the first and last estimates on
$C_j$, and the first twice on $D_j$ with $\|Sw\|_2\lesssim e$.
This gives
$$
       \|C_j\|_2+\|D_j\|_2\lesssim\lambda^{-2/3}H_j .
 \tag{7}
$$
On $|\xi|\ge\lambda/4$, the $H^{b-1}$ cost for $b\le1$
is at most $C_b\lambda^{b-1}$ times (7). The bound uses
no upper support assumption on the composed coefficient.

There is a direct check at half order. Use the $L^4$
and gradient bounds from (6) on $C_j$ and use the
$L^4$ and supremum bounds on the two differences in
$D_j$. Thus
$$
        \|R_j\|_{4/3}\lesssim \lambda^{-7/6} H_j .
$$
The inclusion $L^{4/3}\subset H^{-1/2}$ follows by
duality from D16b §1. For the other orders one must
also examine the low outputs.

## 4. Two large inputs returning to low frequency

For $|\xi|\le\lambda/4$ the multiplier of $C_j$ in the
convolution of $\widehat a$ and $\widehat w$ is
$$
       \chi(\xi/\lambda)-
          \chi(\eta/\lambda)\chi((\xi-\eta)/\lambda).
$$
If either input has radius at most $\lambda/4$, the
other has radius at most $\lambda/2$, and the multiplier
vanishes. Thus in this output region one can replace
both inputs in $C_j$ by their tails after $S_{j-3}$,
using zero for negative cutoffs. The tail norms in $L^2$
are bounded respectively by
$$
        C\lambda^{-4/3}d_j(a),\qquad
        C\lambda^{-1/3}d_j(q).
$$
For the second bound apply one spatial derivative on
each input block above the cutoff. Both follow by summing
the blocks with $l\ge\max(0,j-2)$.

Cauchy–Schwarz in the Fourier convolution bounds
$|\widehat C_j|$ there by $C\lambda^{-5/3}d_j(a)d_j(q)$.
For $D_j$ use (5), the $L^4$ bound in (6) twice and
$Sw$ in $L^2$. This controls its full spatial $L^1$
norm. Hence
$$
 \sup_{|\xi|\le\lambda/4}|\widehat R_j(\xi)|
                 \lesssim\lambda^{-5/3}H_j . \tag{8}
$$
With the unitary spatial Fourier transform and
$d\xi=\rho\,d\rho\,d\omega$,
$$
 \int_0^{\lambda/4} (1+\rho^2)^{b-1}\rho\,d\rho
      \lesssim_b
      \begin{cases}
       \lambda^{2b},&b>0,\\
       1+j,&b=0 .
      \end{cases}
$$
Combining with (7) proves (3). At $b=0$ this argument
gives the additional factor $\sqrt{1+j}$ on a single
block. D20e identifies the part of the graph coefficient
that produces it.

For each continuous slope path as in D20a the tails
in (3) tend to zero uniformly in time. Indeed the paths
of $q$ and $a$ have compact range in $H^{4/3}$. The
corresponding sequences $d_j$ therefore have compact
range in $\ell^2$. This gives a uniform tail for $H_j$
by Cauchy–Schwarz. The examples in D20f vary the data
with the cutoff.
