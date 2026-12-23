# LC175i. A finite fourth norm for the short rectangles used by the walk

23 December 2026 UTC. OpenAI Codex. Working proof, independent check open. This removes a large-side input to [SW175i](split175i.md). Use [CU173i §§1–3](curl173i.md) for the elementary face moments and local identities and [FH173i (4)](four173i.md) for an initial rectangle estimate. We apply the identities **to the cube of the whole surface sum**.

## 1. Claim

Put $\epsilon=\beta^{-1/2}$, $K=\lfloor\epsilon^{-1/18}\rfloor$. Use any of the ordinary four-dimensional isotropic SU(2) Wilson tori with even sides at least $64/\epsilon$. For an embedded axis rectangle of longer side $1\le R\le C_* K^2$,
$$
                   \|1-U_{\rm rect}\|_4\le C\epsilon\sqrt R .              \tag{1}
$$
Constants may depend on fixed $C_*$. No volume limit or assumption on the phases. Work in unit quaternions. Take
$$
                  M=K^6,\qquad H=\lceil K^{13/4}\rceil .
$$
In a box of radius $10H$ about a corner use coordinate routes to bring the scaled imaginary plaquettes to this vertex. Take a fixed color component $F_p$ at every positive face in that frame. All fixed moments are uniformly bounded as in CU. We can extend this array by zero outside. Use ordinary counting adjoints and the forward lattice coboundary $d$ on the infinite lattice. Write $f$ for the oriented indicator of the tiled rectangle on faces and $Y=\langle f,F\rangle$.

## 2. Smoothing the last term

Write $Q=I-\tau\Delta$, $0<\tau<1/16$, with the componentwise positive lattice Laplacian. For a face in the original rectangle,
$$
                        \|(Q^M F)_p\|_4\le C K^{-3}.                     \tag{2}
$$
The probability of leaving a box of radius $H$ at any one walk time up through $M$, starting in the rectangle, is $O(\exp(-c K^{1/2}))$ by the bounded-step exponential bound on each coordinate. A union over the times costs only $M$. Thus truncate the **endpoint weights** to the box for (2).

In each fixed plane parallel to the face, sum by parts once in each face direction against the cumulative rectangular sums from a lower corner of the box. Every such sum has fourth norm at most
$$
                       C(H^{3/4}\sqrt{\log(2H)}+\epsilon H^4).
$$
Indeed change paths to a common tiling and telescope the product as in CU §3. There are $O(H^2)$ faces, with path replacement cost $O_4(\epsilon H^2)$ per face by eighth moments, and scaled product error $O_4(\epsilon H^4)$. The boundary term uses FH (4) at length $O(H)\ll1/\epsilon$. Extend the truncated input faces by zero, so the same cumulative bound holds up to and beyond the last cut. The sum of the absolute mixed second differences of the endpoint weights over **all** planes is $O(1/M)$. Split the convolution into two comparable parts and use the $O(M^{-1/2})$ first-difference bound of CU §3 on each. Truncating the weights changes this by at most four times the discarded mass. This proves (2) since $(13/4)(3/4)-6=-57/16$ and $-18+13-6=-11$. In particular
$$
             \|\langle Q^M f,F\rangle\|_4\le C R^2 K^{-3}\le C\sqrt R .
$$

## 3. Test the first-order equations

Set $G=\tau\sum_{l<M} Q^l$, $a=Gd^* f$ on links and $b=Gd f$ on three-cells. Then
$$
       f=Q^M f+da+d^* b,\qquad \|a\|_1+\|b\|_1\le C R^2\sqrt M .           \tag{3}
$$
Use commutation of differences with the walk and sum the first-difference estimate. Also
$$
        0\le\langle a,d^* f\rangle\le C R .                                 \tag{4}
$$
Indeed $d^* f$ is a boundary of four straight runs. The multiplier of $G$ lies between zero and $1/\Delta$ in Fourier notation. For a length-$l$ run integrate first in the three transverse frequencies. The integral of the reciprocal of their three-dimensional Laplacian is finite and bounds the inner integral uniformly. In the remaining frequency the squared run polynomial integrates to $l$ with normalized measure. Squared triangle on four runs proves (4). This is the perimeter gain.

Write $u=\|Y\|_4$. In the box of radius $2H$, the coefficientwise bounds we need are
$$
 \begin{split}
 |E[(d F)_c Y^3]|&\le C\epsilon H^2 u^3,\\
 |E[(d^* F)_e Y^3]-3(d^*f)_e E Y^2|
        &\le C\epsilon H^2(u^3+R^2 u^2).                                  \tag{5}
 \end{split}
$$
For the first use the product on a unit cube from CU (2) before pairing, with transport changes in fourth norm at most $C\epsilon H^2$. For the second vary only link $e$ by left speed $\epsilon$ times the unit column transported from the common vertex to its source. The action derivative is $(d^*F)_e$ with fourth-norm error $C\epsilon H^2$. This follows by cycling each incident face to the insertion and comparing paths by at most $O(H^2)$ elementary swaps. The divergence of the moving direction is bounded by $C\epsilon H$ by path length. Integrate this score against $Y^3$. In $D_e Y$ the incident face insertions give $(d^* f)_e$ up to second-norm error $C\epsilon H^2$ by the same path comparison, using the incidence signs and $U_p=1+O_q(\epsilon)$ at fixed moments. Differentiations on the measurement routes cost at most $C\epsilon H R^2$ in second norm even summing absolute values. Hölder with $Y^2$ proves (5). In particular the measuring frame was differentiated too.

Outside the smaller box the total weight of $a,b$ is smaller than any inverse power of $K$ by the same walk tail, expanding differences into shifts. There are no contacts there. Pair (3) with $F Y^3$ and take expectation. Using (2), (4), (5) and the uniform face moments gives
$$
  u^4\le C\sqrt R\,u^3+C R u^2
                  +C\epsilon H^2\sqrt M R^2 (u^3+R^2 u^2).
$$
Here $\epsilon H^2\sqrt M R^4\le C K^{-18+13/2+3+8}=C K^{-1/2}$. This closes $u\le C\sqrt R$, also when $u=0$.

Finally do the same in the three colors. To recover the chord, the imaginary-part estimate by itself would miss a holonomy near minus one. Instead telescope the **full quaternion** minus one around the tiled surface. The real linear part after division by $\epsilon$ costs $C\epsilon R^2$ in fourth norm by the squared chord identity on individual faces. The product and route errors cost $C\epsilon(R^4+R^2H^2)$ in that norm by the same bounds as §2. This proves (1) including the real part. The proof does not estimate a rectangle of order $1/\epsilon$ by the square-root power.
