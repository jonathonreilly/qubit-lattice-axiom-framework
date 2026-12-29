# The small-noise end of the thermal integral

This is a second route to the physical trace bound. It concerns
the true isotropic Wilson law at finite cutoff, without conditioning
on walls. Use an even $n\ge4$, $N=n^3$, even period $T\ge4$, and
$\beta>0$. As in [row 1337, (1)–(2)](../../library/gap-solve44-astra62.md#L17-L33)
let p be the joint Haar density of opposite spatial slices X,Y.
Its first argument alone undergoes independent round heat flow
$H_s$ with generator $\Delta/2$ summed over its links. Write
$p_s=H_s^x p$, $P_s=p_s(x,y)p_s(x',y')$, and $Q_s$ for the same
product with the y arguments interchanged. Put
$A(s)=\int\sqrt{P_s Q_s}$.

One may alternatively use the neutral transfer $\Pi F_{\rm W}$
with a center projection at **each half** in defining p. This is
the square of its half-period kernel divided by the neutral trace.
It is realized by averaging the two seam signs independently in
the two half cylinders before normalization. For that choice
write Z below for the neutral trace throughout. The two definitions
give the same identities with their respective Z.

With $B=1944 N\beta^2$, I obtain

$$
 A(0)=Z_{2T}/Z_T^2,\qquad
 0\le A'(s)\le \sqrt{B(1-A(s)^2)},\qquad
 0\le\arccos A(0)-\arccos A(s)\le s\sqrt B.                \tag{H1}
$$

In particular the omitted initial interval contributes $o(1)$
for $s=o(1/(\beta\sqrt N))$. The bound
$C\sqrt{N\beta s}$ in [row 1337, (15)](../../library/gap-solve44-astra62.md#L177-L183)
requires $s=o(1/(\beta N))$ to do this. The improvement comes
from taking the derivative in the observation time before
projecting to the two observed slices.

## One conditional link

Put $t=h\cdot x$ with $|h|=r$ and $x\in S^3$. The field includes
the six Wilson staples with their coupling, so $r\le6\beta$.
For the single-link conditional density proportional to $e^t$
the full Laplacian divided by the density is

$$
 W=r^2-t^2-3t,\qquad \mathbb E W=0,\qquad
 \mathbb E W^2=r^2+5\mathbb E t^2\le6r^2.                   \tag{H2}
$$

Indeed $\Delta t=-3t$ and $|\nabla t|^2=r^2-t^2$. By symmetry
$\int W\Delta e^t=\int e^t\Delta W$, where
$\Delta W=-2r^2+8t^2+9t$. Substituting $3\mathbb E t=r^2-\mathbb E t^2$
gives the identity. This includes zero field.

A separate one-dimensional calculation uses $t=r\cos\theta$,
$a=\sin^2\theta\,e^t$ and $F=-r\sin^3\theta\,e^t$. Direct
differentiation gives $F'=aW$ and
$(F(W+2t))'=a(W^2-r^2-5t^2)$. Both primitives vanish at 0 and
$\pi$. [Sphere.lean](Sphere.lean) checks the two derivatives,
centering and second-moment bound in the angular integral.

## Projection to the observation

Color the spatial links on X by direction and parity of the sum
of the other two coordinates. Each of the six colors has $N/2$
links. The parity is consistent at the periodic seam. No face
contains two links of one color. Given all other variables,
including any seam signs, one color is therefore a product of
the tilted spheres in (H2). The heat score $W_e$ for link e of
the full density uses all incident faces. Negative signs on some
terms in h do not change $|h|\le6\beta$. The conditional second
moment is at most $216\beta^2$. Distinct terms in a color have
zero cross moment. With $W=\sum_e W_e$, Cauchy–Schwarz across
the six colors gives

$$
 \mathbb E W^2\le 6\sum_e\mathbb E W_e^2\le 3888N\beta^2 .
$$

No long-range mixing assumption enters. All densities at a fixed
grid are smooth and positive, and differentiation through their
finite integrals is justified on the compact configuration space.
At noise zero the score $\Delta_x p/p$ is the conditional mean
of W given X,Y. Since the heat semigroup commutes with its
generator, $\ell_s=\Delta_x p_s/p_s$ is the conditional mean of
W given the heat output and Y. Equivalently, apply the transition
kernel to the signed density $p\ell_0$ and divide by $p_s$.
Thus $\ell_s$ has mean zero and second moment at most $3888 N\beta^2$
under $p_s$, even at arbitrarily large s.

For the two independent samples under $P_s$,
$S=\partial_s\log P_s=(\ell_s+\ell'_s)/2$ therefore has zero mean
and second moment at most B. Put $R=\sqrt{Q_s/P_s}$, so
$\mathbb E_{P_s}R=A(s)$ and $\mathbb E_{P_s}R^2=1$. Differentiating
the affinity gives $A'(s)=\mathbb E_{P_s} SR$. The two terms of
the derivative are equal by the exchange of y variables.
Subtracting $A(s)$ from R and applying Cauchy–Schwarz gives the
squared derivative bound in (H1). Affinity is nondecreasing by
Cauchy–Schwarz for the additional heat channel common to P and Q.
Integrate the bound on the derivative of $\arccos A$ up to the
first value one, taking a limit there if necessary. The affinity
then stays one. Finally the square roots at zero noise are the
positive half-period kernels divided by $\sqrt{Z_T}$. Closing the
four kernels in crossed order gives the trace at $2T$, also for
the projected kernel since $\Pi$ commutes with the transfer and
$\Pi^2=\Pi$. This proves (H1).

The finite-sum, projection, covariance and linear error estimates
are in [Noise.lean](Noise.lean). The gauge measure, conditional
independence, heat evolution, identification of the score, derivative
of the affinity and arccosine integration above are hand steps.

## What it buys on the logarithmic schedule

For example take $v=1/(\beta^2\sqrt N)$ with $\beta\to\infty$.
Then $A(v)-A(0)\le 18\sqrt6/\beta$. The previous lower endpoint
$1/(N\beta^2)$ can be multiplied by $\sqrt N$. No assumption
relating the time aspect to the coupling was used for this estimate.

For the ordinary trace, [row 1337, (16)](../../library/gap-solve44-astra62.md#L190-L207)
and the [larger high-noise region](../../library/gap-solve45-astra62.md#L115-L121)
address the other endpoint. On their stated trajectory, if one
uses the latter information estimate at
$s_\alpha=\frac1{12}\log(N/\beta^{2+\alpha})$ for $0<\alpha<1/12$,
then $A(s_\alpha)\to1$. Indeed vanishing mutual information gives
vanishing total variation from the product of marginals by Pinsker.
Two copies are then close to the same product before and after the
exchange, which implies affinity tending to one. Consequently

$$
 1-\frac{Z_{2T}}{Z_T^2}=\int_v^{s_\alpha} A'(s)\,ds+o(1).
$$

This last application uses the earlier hand result for **ordinary**
periodic data. A separate [Gaussian comparison](Gaussian.md)
treats both traces and enlarges the range of $\alpha$.
The strict cutoff upper limit below $1/1651$ at a permitted
physical size remains open. The linear error bound alone already
exceeds one well before fixed noise. In particular the short-period
Wilson examples in row 1337 are consistent with (H1).
