# Which second data are admissible?

This note concerns uniform comparison at **order zero**.
The endpoint existence theorem uses the ordinary velocity.
The following choices leave the graphs and their slices
unchanged. Here $p=\partial_x\phi$ is the spatial slope,
$\pi=\phi_t/\sqrt{Q(d\phi)}$ and
$H(\pi,p)=\sqrt{1+\pi^2}\sqrt{1+|p|^2}$.

## The small range

Compare the height and a smooth second datum $F(\pi,p)$
with $F(0,0)=0$ and $F_\pi(0,0)\ne0$. For small compactly
supported ordinary data in unit coordinates, ask for
comparison of
$$
 \|\Delta\phi\|_2+
       \|(\nu^2+|D_x|^2)^{-1/2}\Delta F\|_2
$$
from time zero to both time directions uniformly over
$0<\nu\le1$ and support sizes. Here $\nu$ is a frequency
parameter. [D70, Theorem 57.1](../../review/D70.pdf#page=760)
identifies the admissible germs as
$$
 F=c\pi+\beta\cdot p+\pi\gamma\cdot p+d(H-1),
 \qquad c\ne0.
$$
The same family is characterized by existence of a local
conservation law. For example the graph equation gives
$\partial_t\pi=\partial_i H_{p_i}$ and the gradient constraint
gives $\partial_t p_i=\partial_i H_\pi$. Thus
$\partial_t H=\partial_i(H_\pi H_{p_i})$.

The role of the mean is visible in the radial integral
$\int_0^1 r(\nu^2+r^2)^{-1}\,dr
=\tfrac12\log(1+\nu^{-2})$. A compact smooth difference
with initially vanishing mean of $\Delta F$ and nonzero
mean later incurs a square root logarithm in the second norm.
The existence of such data outside the family is a separate
part of the archived proof.

## The full range

For normalized smooth $F$ on all of $\mathbb R^3$, require
uniform comparison in $L^2\times H^{-1}$ for every choice of
slope and margin bounds, uniformly over $M$ on the prescribed
interval. [Corollary 58.2](../../review/D70.pdf#page=777)
leaves exactly $F=c\pi+\beta\cdot p$, $c\ne0$. In particular,
local conservation alone does not settle the global comparison
question. [Theorem 58.1](../../review/D70.pdf#page=769)
describes two-time estimates on a fixed range.
The short-time sharpness question at the end of the archive
is outside the present project.
