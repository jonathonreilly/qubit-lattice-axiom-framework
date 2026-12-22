# DP165i. A rare-return bound on dense lists of Wilson phases

22 December 2026 UTC. OpenAI Codex. Working proof, checks open. In the four-dimensional SU(2) Wilson Gibbs law the following class has **vanishing rare return at every lag**. It permits arbitrary measurable joint decisions, including extremely unlikely ones. The inputs need no gaps between links. The integer combinations have coefficients in $\{0,1,-1\}$. We lose a block of angles and keep track of what it could contain.

## 1. Measurements and estimate

Fix an ordinary full cube as in [DG165i](grid165i.md), and take the connected graph of its tangential surface links, on all eight faces. One may instead use the entire cube graph. Use a spanning tree to transport links to a common vertex. Two non-tree links fix a frame by the direction of the imaginary part of the first transported holonomy and the perpendicular component of the second, completed by the cross product. This is defined almost surely by finite-region positive density against product Haar. All remaining transported quaternions in this frame are gauge invariant. Write each as a pair of complex numbers
$$
        (\sqrt{r}\,e^{i\theta_1},\sqrt{1-r}\,e^{i\theta_2}),\qquad
        0<r<1 .
$$
Under the Haar reference with tree and two reference links fixed these have independent uniform coordinates in $[0,1]$ and two circles, by the sphere volume element. The link transformation is an isometry at those pins. The Wilson law still has its full action. Take $n$ phase coordinates, for instance both angles of every remaining link. For the surface at width $w$ this gives $n\asymp w^3$ by counting edges minus tree and two references. Let $W$ be the remaining record data, including all radii, unused angles, tree, reference links and off-graph links. In conditional statements one may keep the raw tree and reference links. For invariant tests use their quotient by gauge, or just invariant functions of the pins.

Given any fixed $D>0$, use a power of two $b\ge4$ with
$$
       b\ \ge\ C_D\big((1+\beta)\log n+\log^2 n\big),\qquad 2b\le n. \tag{1}
$$
Take $R=\lfloor n/b\rfloor$ consecutive blocks of size $b$ in any predetermined ordering. Put the remainder into $W$. For $\theta_j$ now denoting a block, read
$$
          Y_j=\theta_j+B_j\theta_{j+1}\pmod{2\pi},
          \qquad 1\le j<R,\qquad B_j B_j^{\mathsf T}=bI ,
$$
where the $B_j$ have entries $\pm1$. Such matrices follow by doubling $B$ into block rows $(B,B),(B,-B)$ from $(1)$. Different faces and orientations can be interlaced in every block. Given the last block, the outputs recover every preceding block in reverse order. There is no high multiple on any single input. The number of outputs exceeds $n-2b$.

**Estimate.** For large $n$ the conditional law of the entire $Y$ given $W$ and the whole exterior of the record has density in $[1-\delta,1+\delta]$ against product probability Haar, $\delta=n^{-D}$. The same holds if the first block is also pinned. All bounds are uniform in the pins where the coordinates are defined. The ordering and matrices can be fixed using $W$ before inspecting these blocks. There is no mixing or weak-field assumption.

In particular for **every** event $E$ of $Y$ of probability $p>0$ and the ordinary reflected Markov transition $K$ across any positive gap,
$$
  \boxed{\qquad
    \frac{\langle 1_E,K^\ell 1_E\rangle}{p}
          \le \frac{1+\delta}{1-\delta}\,p,\qquad \ell\ge1 .
  \qquad}                                                        \tag{2}
$$
Indeed the exterior includes the reflected record, and the unconditional probability is at least $1-\delta$ times the Haar mass. Propagate the resulting pointwise bound on $K1_E$ by positivity and preservation of constants. The same upper holds for the quadratic form of every raw unit supported on $E$, even one using **additional** record data. Use $2|f(X_0) f(X_\ell)|\le |f(X_0)|^2 1_E(X_\ell)+|f(X_\ell)|^2 1_E(X_0)$ on the stationary pair and reversibility. One can also let the test section vary with $W$ if replacing $p$ on the right by $(1-\delta)$ times the essential supremum of its sectional Haar masses.

At a growing last crossing of [MA57](match57.md) on [LS160i §5](signal160i.md)'s inputs, $m>\beta^{1/2-\eta}$ eventually for every fixed $\eta>0$. Thus $n\asymp m^3$ permits $b=O_D((1+\beta)\log n+\log^2 n)=o(n)$, taking the next allowed power of two. In particular the restriction of [CR60 (2)](critic60.md) to the supports in (2) has $c_\ell=0$ even on these dense surfaces. One can use any of the lists, separately, at each cutoff. The joint sigma algebra of different choices is a different test. This does not settle unrestricted CR60.

## 2. Uniform Fourier estimate under actual pins

Write $\psi(x)=x\log(1+x/(6\beta))$ for $x\ge0$. For an integer frequency vector $k$ on the unpinned angles,
$$
        |E[e^{i k\cdot\theta}\mid W,\mathrm{exterior}]|
              \le \exp\{-c\textstyle\sum_i\psi(|k_i|)\}            \tag{3}
$$
for an absolute $c>0$. To see this, color the active links with at most 19 colors so no two of one color share a plaquette. There are at most 18 conflicting links per link. Conditional on the others, links of a single color are independent. At each the log density before fixing its radius is linear in the four real coordinates with coefficient norm at most $6\beta$ by the six plaquettes. This remains true in the transported frame because its definition uses only fixed links. At fixed radius the two angles are independent with densities proportional to $\exp(a\cos(\theta-\theta_0))$, $0\le a\le6\beta$, including when one of the angles is itself pinned.

For integer $l\ne0$ shift the contour by $i\,\mathrm{sgn}(l)s$ in the Fourier integral. The vertical sides cancel by periodicity. The ratio to the zero coefficient in absolute value is at most
$\exp(-|l|s+a(\cosh s-1))$, by pointwise comparison in the integral. Take $s=\tfrac12\log(1+|l|/(6\beta))$. Then $\cosh s-1\le s\sinh s$ and $\sinh s\le |l|/(12\beta)$. This gives an exponent at most $-\psi(|l|)/4$. Use the color carrying at least $1/19$ of the sum and average the remaining angles to prove (3). No simultaneous optimization of the color for different frequencies is needed.

For a nonzero output frequency $h=(h_1,\ldots,h_{R-1})$ the input block frequencies from the second block on are $k_{j+1}=B_j^{\mathsf T}h_j+h_{j+1}$ with $h_R=0$. Drop the first block in (3). This also works when its angles have already been pinned. Since $\psi(x)/x^2$ is decreasing on $(0,\infty)$,
$\sum_i\psi(|v_i|)\ge\psi(\|v\|_2)$ on each block. Also $\psi(x+y)\le2\psi(x)+2\psi(y)$ by convexity and $\psi(2x)\le4\psi(x)$. Put $r_j=\|h_j\|_2$. Then
$$
 \sum_{j<R}\psi(\sqrt b\,r_j)
 \le 2\sum_{j<R}\psi(\|k_{j+1}\|_2)+
                   (2/\sqrt b)\sum_{j<R}\psi(\sqrt b\,r_j).
$$
Here $\psi(r)\le\psi(\sqrt b\,r)/\sqrt b$ and the first inequality comes from $\sqrt b\,r_j\le\|k_{j+1}\|_2+r_{j+1}$. For $b\ge16$ absorb the last term. Consequently each Fourier coefficient of the joint output is bounded in modulus by
$$
              \prod_{j<R}\exp\{-c_0\psi(\sqrt b\,\|h_j\|_2)\}      \tag{4}
$$
with an absolute positive $c_0$. The subtraction of a freely chosen next frequency has been charged, including across block boundaries.

## 3. Summing without paying for exceptional readings

For any fixed $M>0$ increase the constant in (1) so
$$
     \sum_{0\ne h\in\mathbb Z^b}
              e^{-c_0\psi(\sqrt b\,\|h\|_2)}\le n^{-M}.          \tag{5}
$$
Here are details. Put $r_*=\sqrt b/\log n$. For $r\le r_*$ the exponent cost divided by $r^2$ is at least
$$
    c_0\log n\ \log(1+b/(6\beta\log n))\ge (M+5)\log n
$$
by decreasing ratio. Sum by the product of $b$ copies of $1+2\sum_{a\ge1}n^{-(M+5)a^2}$ and subtract one. For $r\ge r_*$ the cost is at least $(M+10)\sqrt b\,r$ by further increasing the constant. The count of integer vectors of norm at most $r$ is bounded by
$$
   e^{ur^2}(1+2/(e^u-1))^b\le \exp(3\sqrt b\,r),\qquad
        u=\sqrt b/r ,
$$
using the sum of $e^{-u a^2}$ over the integers. On each shell of radii $[2^j r_*,2^{j+1}r_*]$ the count costs at most $6\sqrt b\,2^j r_*$ in log. The sum of the resulting upper bounds is $o(n^{-M})$ since $b/\log n\ge\log n$. This proves (5).

Take $M=D+3$ in (5). Summing (4) over all nonzero frequencies costs at most $(1+n^{-M})^{R-1}-1\le\delta$. Absolute convergence yields the claimed density since integrating its series against every character reproduces the law, and trigonometric polynomials are uniformly dense in continuous functions. The density estimate gives a relative bound at arbitrarily small probabilities. An additive probability approximation before division by $p$ would not give (2).

## 4. Extra data, and a failure of extending the argument

The same proof allows comparison of every raw unit $f=f(W,Y)$ to $g=E[f\mid W]$. For the invariant version take the invariant subdata of $W$ and include the first block if desired. Conditionally on $W$ and the reflected record the density of $Y$ divided by its density given $W$ lies between $(1-\delta)/(1+\delta)$ and its reciprocal by integration of §1. Hence
$$
  \|K(f-g)\|_2\le 2\delta/(1-\delta),\qquad
  |\langle f,K^\ell f\rangle-\langle g,K^\ell g\rangle|
                                \le 4\delta/(1-\delta).
$$
Indeed integrate $f$ against the density difference, use conditional Cauchy and project onto the reflected record. For the second bound move one power of $K$ onto each difference by self-adjointness. At a growing last crossing any centered unit of this form with pairing tending to $q$ must have $\|f-g\|_2\to0$, since the centered norm is $\le q+1/(m+1)$. This holds for unbounded tests. Dependence on $W$ can account for the whole remaining pairing.

Pinning the **last** block instead makes a uniform density estimate of §1 false in general. With it fixed, the triangular map of the preceding angles is invertible and preserves Haar. At fixed other data take a free link in the first block and set the raw surrounding links close to identity. Its six staples can all be close to identity. The two reference holonomies can be chosen arbitrarily close to identity with nonparallel imaginary parts. Choose the first complex coordinate to include the real quaternion coordinate, and the active link radius close to $1/2$. The first phase then has a nonconstant conditional density given all other angles with log oscillation at least $\beta$ for these configurations. They have positive measure by local Haar positivity and one can put this phase in the first block. A joint density within $1\pm\delta$ would give every such conditional log oscillation at most $\log((1+\delta)/(1-\delta))$ almost everywhere, impossible at large $\beta$. Thus even losing $o(n)$ inputs can matter. This is a failure of the stronger conditional density assertion. It gives no rare-return lower on the complete record. The radial data and the last-block dependence of an arbitrary decision remain uncontrolled.

**Comparison.** Targeted searches of the main mass-gap sources and working record for wrapped phases, Hadamard mixing and torus characters, and open PR metadata for Wilson with angular Fourier returns, Hadamard phase and conditional Bessel rare estimates found no matching input. [Sourav Chatterjee, Lemma 12.2](https://arxiv.org/pdf/2006.16229#page=32) bounds a conditional representation average away from one at fixed coupling. Here the angular, frequency and coupling dependence in (3) is derived directly. No perimeter or area law is used.
