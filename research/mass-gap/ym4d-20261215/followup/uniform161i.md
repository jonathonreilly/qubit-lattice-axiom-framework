# UP161i. Uniform screening of a small Wilson record, including prescribed pins

22 December 2026 UTC. OpenAI Codex. Working argument using [AR160i](area160i.md), [SP161i](sparse161i.md) and [SR161i](return161i.md). The new issue is what a **fixed** outside configuration can do. No claim of screening on the physical scale.

## 1. Result

Let $\mu$ be any reference law as in SR §1, at inverse coupling $\beta$. Use integer radii and coordinate maximum distance. Write $\pi_r$ for its marginal on the complete closed cube of radius $r$, $P_{r,u}$ for the same record under the Wilson filling with arbitrary tangential pins $u$ at radius $N$. For fixed
$$
             0<\gamma<1/12,\qquad 0<\epsilon<1/3-4\gamma ,
$$
uniformly for $1\le r\le\beta^\gamma$, $N\ge\lceil\beta^{1/3}\rceil$ and **all** $u$, we obtain for large $\beta$
$$
 \boxed{\qquad
             \|dP_{r,u}/d\pi_r-1\|_{L^2(\pi_r)}
                         \le \beta^{-1/3+4\gamma+\epsilon}.
 \qquad}                                                           \tag{1}
$$
In particular the same bound holds for an arbitrary exterior tilt of positive finite mass. Conditional mixtures may be singular on the original pin space. No upper bound on $N$ is required. At bounded $r$ one can take every fixed power strictly below $1/3$ for the decay. The physical size of such a record at a growing [MA57](match57.md) last crossing tends to zero.

Here is the mechanism. The pointwise price from AR is $O(\beta)$ **in log** on the largest scale we will use. First lower it through a small power margin using the all-probability likelihood bound in SR. Next, two unequal event powers reduce the log price by almost the fourth power of each ratio of radii. Only after the log price is bounded do we use centered contraction. The separate treatment of the longest tails prevents the additive error of the Gaussian experiment from entering a bound at an exceptional pin.

## 2. A comparison that removes a constant potential

Fix $0<h<1/40$ and a sufficiently large fixed integer $D$. Take the two tangential surfaces at radii $l,Dl$ with $\beta^\gamma\le l$ and $Dl\le\beta^{1/3-h}$. Rounding the smaller lower limit by a bounded factor changes nothing. Write $X,Y$ for these records with marginal laws $\pi_X,\pi_Y$ under $\mu$. For events on the two surfaces we claim
$$
     \mu(X\in A,Y\in B)
       \le C_{D,h}\pi_X(A)^{2/3}\pi_Y(B)^{1-C_0 D^{-4}}
                                +e^{-\beta^{1-2h}},                 \tag{2}
$$
where $C_0$ is absolute. We will take $D$ large before choosing $h$. The two different powers are essential.

Start with SR (3) on these lists with margin $h$. In the infinite Gaussian experiment write $G$ for the free potential and $u_i$ for its average in direction $i$ over the links of the entire inner cube, componentwise. One may replace $G$ by $G-u$ on $X$ alone in **both** probability comparisons, at any fixed powers below one, with an additional error $\le e^{-c\beta^{1-h}}$ before composition. We verify this at relative precision. Using only the small total variation error of SR §6 here would be insufficient.

Take standard Gaussian coordinates $t$ producing the infinite potential on a doubled inner box and the outer surface. Let $A_0 t$ be the list on $X,Y$. Then $\|A_0^+\|\le4$ by the covariance lower bound in CA159i §1, with $+$ denoting the least-norm inverse on the right. Set $\psi_x=\sum_i x_i u_i$ about the inner center, $d\psi=u$. On inner observed links set
$$
 e_i=\lambda\log(e^{-\psi_x/\lambda}
            e^{(G_i-u_i)/\lambda}e^{\psi_{x+i}/\lambda})-G_i ,
                     \qquad \lambda=\sqrt\beta .
$$
Set $e=0$ on the outer list. The exponentials of $G+e$ at scale $\lambda$ are exactly gauge-equivalent to the desired shifted observation on the chart. Use the map $t\mapsto t+A_0^+e$ on $\|\Pi t\|<R=\lambda\beta^{-h/4}$, where $\Pi$ projects onto the rows producing $G|_X,u$. Rank $O(l^3)$ is $o(R^2)$, so the complement even at half the radius costs $e^{-cR^2}$.

Here are the operator bounds. For a unit input the linear $G$ extends to the lattice with gradient second norm at most one by the Green isometry of [CA §1](curl159i.md). Its local second norm on the doubled box is $\le C l$ by [SP §5](sparse161i.md), its fourth norm at most a fixed log power by CA §1. Thus $|u|\le C/l$, $\|\psi\|_\infty+\|\nabla\psi\|_4\le C$ there. Evaluate the extension using $\Pi t$ on the whole box. The slots $p=\psi_x$, $v=(G_i-u_i,u_i)$ obey
$$
 \|p\|_\infty+\|\nabla p\|_4+\|v\|_4+\|\nabla v\|_2+l^{-1}\|v\|_2
                                                 \le P_0 R
$$
where $P_0$ denotes any required fixed log power. Variations on a unit input cost $P_0$. The error has zero first jet and vanishes at $v=0$. Apply the product rule of [CV159i (8)–(9)](change159i.md), with the signs of the vertex slots reversed. It gives $\|\nabla\dot e\|_2+l^{-1}\|\dot e\|_2\le P_0 R/\lambda$ in the box. Extend with a cutoff of difference $O(1/l)$ before its boundary, leaving the outer observations zero. The gradient second norm bounds the norm of the minimum input realizing these observations by duality with the infinite Green covariance. Hence $\|\partial(A_0^+ e)\|_{\rm op}\le P_0 R/\lambda=o(1)$. The rank projection here restricts the domain used to *estimate* the perturbation. The actual map retains all Gaussian coordinates.

As in SP §4, the maximum slot size $U$ has Gaussian tails up to log powers by the row bounds and a union bound. The derivative in Hilbert–Schmidt norm is at most $P_0 l^{3/2} U/\lambda$ by summing squared row derivatives. The mean shift norm restricted to the domain is at most $P_0 l^{3/2}/\lambda$ by the second-order Taylor bound. Both coefficients tend to zero with power room. The norm of the shift extends with the operator Lipschitz bound and has vanishing median. Gaussian concentration thus gives CV (2) at every fixed coefficient, with bounded right side. The map vanishes in its perturbation at zero, so the image contains the half-radius cylinder by contraction (the perturbation depends only on $\Pi t$). CV (3) now proves the comparison. Haar observation gauges absorb the vertex factors. This proves the stated replacement for joint and marginal events.

## 3. Unequal exponents

Every linear test of $G-u$ on the inner list is a current supported in the inner cube with zero directional sums. As in CA §3 the whitened cross matrix $C$ to the Gaussian outer list therefore satisfies
$$
                             \|C\|_{\rm HS}\le C_1 D^{-2}.
$$
Indeed subtract the Green kernel at the inner center, cut off both spatial arguments on disjoint collars of widths $O(l)$ and $O(Dl)$, and take mixed first differences. The pointwise bound is $O((Dl)^{-4})$ by the subtraction and the first two difference bounds. Their second norm is $O(D^{-2})$, bounding the whitened norm by the Green isometry, also on the subspace of the indicated currents. Whiten on the ranges.

Given the standard outer vector $y$, the inner conditional law has mean $Cy$ and covariance $I-CC^*$. Its density against the standard inner law has fourth norm at most $C_2 e^{C_2|Cy|^2}$. This follows by diagonalizing $CC^*$ and completing each scalar square, since variance losses $a\le1/2$ cost $O(a^2)$ in the centered log moment and shifts cost at most a constant times their squares. The displayed bound has bounded $L^q(d\gamma(y))$ norm for $q=c_2 D^4$ with $c_2>0$ sufficiently small. Indeed use the Gaussian product formula with $2qC_2\|C\|^2\le1/2$ and $q\|C\|_{\rm HS}^2=O(1)$. Conditional Hölder and then outer Hölder give free powers $3/4$ and $1-1/q$. The observation exponentials and independent vertex gauges act by separate probability kernels and preserve this inequality. Apply the joint upper comparison and the marginal reverse comparisons of §2 with powers arbitrarily close to one for this **fixed** $D$. Select them so the first exponent remains at least $2/3$ and the second at least $1-C_0 D^{-4}$ for one absolute $C_0$. The power margin in the error absorbs all finite compositions. This proves (2).

## 4. From a large log density to a small one

Use the ordinary conditional operator $T z=E_\mu[z(Y)\mid X]$. Nested surfaces form a Markov chain by SR §2. For $z\ge0$ of mean one on $Y$, write $B=\|z\|_2\ge1$. By SR §4 at moment four, for **one fixed** sufficiently large integer $D_0$,
$$
                  \|T z\|_2\le C\|z\|_{4/3}\le C B^{1/2}.           \tag{3}
$$
The choice of $D_0$ can be made independent of $h$. In SR §4 take for example a Gaussian moment $16$, probability powers close to one and AR at moment $32$. Only constants and the starting cutoff depend on $h$. By marginalization (3) holds also for $D\ge D_0$.

For $D\ge D_0$ sufficiently large assume now $\log B\le\beta^{1-3h}$. We show
$$
             \log\|T z\|_2\le C_{D,h}'+2C_0D^{-4}\log B .           \tag{4}
$$
Test on a nonnegative unit $f(X)$ in second norm. Put $S=\beta^{1-2h}$ and truncate both inputs at $H=e^{S/4}$. The pieces with either input above $H$ cost at most $C H^{-1/2}(B^{3/2}+B^{1/2})$ by the joint fourth moment against the product and Hölder, since $\|z1_{z>H}\|_{4/3}\le B^{3/2}H^{-1/2}$. The displayed cost vanishes. Integrate (2) over the two retained height ranges. Its additive error costs $\le H^2 e^{-S}$. The inner tail to power $2/3$ has bounded integral by the second norm. For $b=1-C_0D^{-4}>1/2$ use
$$
      \int_0^\infty \min(1,t^{-1},B^2 t^{-2})^b\,dt
                                      \le C_b B^{2(1-b)}
$$
by splitting at $1,B^2$. Thus the entire pairing is bounded by $C_{D,h} B^{2C_0D^{-4}}$. This proves (4) uniformly over the tilted densities. The head comparison alone would leave an uncontrolled pairing under a singular or very large starting likelihood.

There is one further estimate once the log cost is small. Since the centered norm is bounded by the Hilbert–Schmidt norm of the kernel minus one, SR §6 gives for sufficiently large fixed $D$ and all sufficiently large $\beta$
$$
                         \|T z-1\|_2\le C_3 D^{-4}\|z-1\|_2 .        \tag{5}
$$
Here $C_3$ is absolute by CA (5)'s two cutoff calculation and the vanishing transfer error for each fixed $D$. All these bounds are uniform over the stated radii, by applying the sequence assertions to any violating subsequence.

## 5. The radius budget

Let $s=1/3-4\gamma-\epsilon>0$. Pick $\xi>0$ small and then $D\ge D_0$ sufficiently large that both coefficients in (4),(5) are at most $D^{-4+\xi}$. Set $a=4-\xi$. Choose $h>0$ so small that
$$
             \gamma+\frac{s}{a}+\frac1a+
                           \frac{4h\log D_0}{\log 2}<1/3-h .       \tag{6}
$$
This is possible since at $\xi=h=0$ the left side is $1/3-\epsilon/4$. Starting from $l_0=\lceil\beta^\gamma\rceil$ multiply the radius successively by

1. $D$ for $k_1=\lceil s\log\beta/(a\log D)\rceil+1$ steps,
2. $D$ for $k_2=\lceil\log\beta/(a\log D)\rceil+1$ steps,
3. $D_0$ for $k_3=\lceil4h\log\beta/\log 2\rceil$ steps.

The last radius $L$ satisfies $2L\le\beta^{1/3-h}$ eventually by (6). Start **inward** at that surface. Under any prescribed pins at $N$ its density relative to $\mu$ has log bounded above by $C(L^3+\beta)\le C'\beta$ by AR (1), applied to the closed cube at $L$ given the tangential pins at $2L$, and averaged over both possible outer laws. This is the only step requiring a pointwise bound. The subsequent inner surface laws are obtained exactly by the successive $T$'s from the reference law, since each conditional filling is independent of the farther pins.

After $k_3$ applications of (3) the log of the second norm is at most $C_h+O(\beta^{1-4h})\le\beta^{1-3h}$. The $k_2$ applications of (4) stay within that bound and leave a bounded log, by a geometric sum and $D^{-a k_2}\beta\le1$. Finally (5) for $k_1$ steps gives centered second norm $\le C_{D,h}\beta^{-s}$. To remove this fixed prefactor, use $\epsilon/2$ in the construction. The whole innermost cube has the same likelihood as its surface, and restriction to smaller cubes decreases the norm. This proves (1).

## 6. What this removes at a crossing

Take $k$ small cubes of radii at most $\beta^\gamma$, whose concentric enlargements to radius $\lceil\beta^{1/3}\rceil$ are pairwise vertex-disjoint. Condition on the exterior of the enlarged cubes including their pins, or change that exterior by any probability tilt. Denote by $\nu_k$ the product of the **ordinary** small-cube marginals. The law $P'$ on the small records satisfies
$$
         \int(dP'/d\nu_k-1)^2\,d\nu_k
                    \le (1+\beta^{-2s})^k-1 .                      \tag{7}
$$
Indeed the fillings are independent given the pins, second moments multiply and mixing decreases the left side. This applies equally to the ordinary joint law. For any event $E$ on the union of mass $p$ in that ordinary law, any such exterior has conditional probability at most
$$
                         p+\sqrt{(1+\beta^{-2s})^k-1}
$$
by the two total variation bounds against the product. No division by $p$ occurs.

In particular for every $\kappa<2/3-8\gamma$ take $k\le\beta^\kappa$ and sufficiently small $\epsilon$. Every rare event on this union has vanishing conditional return even given an arbitrary positive-probability event in the reflected partner at a growing MA57 crossing. By [LS160i §5](signal160i.md) the gap then exceeds twice the enlargement radius eventually. Subsequent artificial draws preserve the upper by integration of the one-step row bound. Also the [MA60 (3)](match60.md) two-ended tilt changes the joint distribution on any such list in the free middle band by $o(1)$ in total variation, uniformly in the rarity, when the enlarged cubes miss both records. A rare surface label there cannot be predicted with order-one success at vanishing ordinary false-positive probability from that many separated small records. These assertions leave open information in a dense collective observation, including an entire surface. They give no strict [CR60 (2)](critic60.md) bound for arbitrary crossing events.
