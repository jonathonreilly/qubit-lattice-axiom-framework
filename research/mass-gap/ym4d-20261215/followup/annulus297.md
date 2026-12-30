# TA297. Removing the harmonic remainder from a growing Wilson plaquette window

30 December 2026 UTC. Working argument for ordinary pure isotropic Wilson SU(2) in four dimensions, probability Haar and face action $\beta(1-\operatorname{Tr}U_p/2)$. Use the stationary temporal limit on each finite periodic spatial cube of side $s$, integrated temporal links, both spatial half actions, true Perron normalization. This strengthens [DS297 §4](decode297.md) given the local identities and moment estimates of [NR288 §2](return288.md), [W10](ward10.md) and the **single straight path** case of [JP176i (1)](paths176i.md). [Finite diagnostics](annulus297.py). No empirical premise. A same-family reader challenged the common roots, annulus comparison, truncation and end scales. The dependency chain is unaudited.

Take one spatial $12$ plaquette and $B=\beta(1-(\operatorname{Tr}U_p/2)^2)$. Let $\nu$ denote the spectral measure of $B-\pi B$ for $P$. Whenever the integer $j\to\infty$ with
$$
                 j^{20}=o(\beta),\qquad j^2=o(s),
$$
we obtain
$$
 \boxed{\quad j^8\operatorname{Cov}(B_0,B_j)\longrightarrow 6/\pi^4,\qquad
   j^8\nu\{a\le-j\log x\le b\}\longrightarrow
           \frac{6}{\pi^4}\frac{b^8-a^8}{8!}
       \quad(0\le a<b<\infty).\quad}                                \tag{1}
$$
In particular this test includes the accumulated mass down to **zero**, with an absolute normalization and arbitrarily small fixed $b$. It is a statement about one spectral measure on scales still short in physical units.

## 1. Two radii, one rooted field

Choose integer $R$ with $R/j\to\infty$ slowly enough that $R^{10}/\sqrt\beta\to0$ and $16R^2\le s$. Put $L=R^2$. Work in a common lifted cube about the first face, using the coordinate paths in NR288. Denote the rooted field by $W_f=\sqrt\beta\,\operatorname{Ad}_{G_x}\operatorname{Im}U_f$ for a face at $x$. All finite moment norms of each component are uniformly bounded. A rooted link $U'_e=G_x U_e G_y^{-1}$ differs from one by $O_q(D/\sqrt\beta)$ in $L^q$ inside distance $O(D)$ for $D=R,L$, by swapping the extra step through $O(D)$ elementary faces. The inner estimates still use the inner distances.

At either face $u=e_0,e_j$ use the infinite-lattice cubical operators, $\Delta=dd^*+d^*d$, and a fixed smooth cutoff scaled about $u$, one through radius $D$ and zero past $2D$. Set
$$
 h_D=\chi_D d^*\Delta^{-1}u,\quad l_D=\chi_D d\Delta^{-1}u,\quad
 b_D=u-dh_D-d^*l_D,\quad Y_D=\langle b_D,W\rangle .
$$
Here $Y_D$ has three colors. By the Green difference estimates of W10,
$\|h_D\|_1+\|l_D\|_1\le CD$. The coefficient $b_D$ is supported on the cutoff annulus up to bounded shifts, with differences of order $a=0,1,2$ bounded by $C_a D^{-4-a}$. Indeed the common uncut terms cancel and each remaining product has at least one difference of the cutoff. In particular $\|b_D\|_1\le C$.

## 2. Control the large annulus by actual rectangular loops

We claim
$$
                  \|Y_L\|_4\le C(L^{-1}+L^2/\sqrt\beta).            \tag{2}
$$
Consider any coordinate rectangle inside the large chart of side lengths at most $5L$. Set $A_e=\sqrt\beta\,\operatorname{Im}U'_e$ with orientation. For unit quaternions $q_i$ one has
$$
 \left|\operatorname{Im}\prod_i q_i-\sum_i\operatorname{Im}q_i\right|
            \le\sum_{i<k}|q_i-1|\,|q_k-1|
$$
by telescoping the product and bounding each prefix minus one. Thus $W-dA$ costs $O(L^2/\sqrt\beta)$ per face in fourth norm. Summing $dA$ over the rectangle cancels every internal edge. The boundary sum differs from the scaled imaginary part of the boundary product by $O(L^4/\sqrt\beta)$ in fourth norm, by the same inequality on at most $20L$ links with the eighth moment bounds. The actual boundary chord after multiplication by $\sqrt\beta$ has fourth norm at most $CL$ by JP176i (1), using one straight run and taking its other axis as time. Indeed the run has unit edge multiplicities, load square sum equal to its length $O(L)\le\beta$, and the interval of steps avoids a seam. Use first a sufficiently long ordinary time torus and then the stationary limit. The chord is unchanged by rooting. Consequently **every** such rectangular sum of $W$ has fourth norm $\le C(L+L^4/\sqrt\beta)$.

For each face orientation and each fixed transverse pair of coordinates, take the two successive prefix sums in the face plane from a corner of the support box. Summation by parts twice pairs them against mixed first differences of $b_L$, extending by zero across the margin. Their total absolute coefficient over the whole chart is $O(L^4 L^{-6})$. This proves (2). No cancellation between planes is assumed.

## 3. Compare the annuli before taking an absolute bound

For one color write $Z=Y_R^\alpha$, $t=\|Z\|_4\le C$. Then
$$
 t^4\le t^3\|Y_L^\alpha\|_4+C R^{-4}t^2+
                         C(L^2/\sqrt\beta)(t^2+t^3).               \tag{3}
$$
Indeed $Z-Y_L^\alpha$ pairs the same field against $d(h_L-h_R)+d^*(l_L-l_R)$ in this color. Test against $Z^3$. The $l$ term costs $CL^2 t^3/\sqrt\beta$ by the cube equation in NR288 (3) and Hölder. In the $h$ term the main derivative gives $3E Z^2\langle b_R,d(h_L-h_R)\rangle$, at most $C R^{-4}t^2$ since each differentiated potential is $O(R^{-4})$ on the inner annulus.

The error here uses more than just the scalar error in NR288 (3). In its single link variation the difference of the differentiated action from the linear reading has fourth norm $O(L/\sqrt\beta)$ by the bounded number of incident faces, their fixed moments and the short transport in the rooted frame. The generator divergence costs $O(1/\sqrt\beta)$. Both multiply $Z^3$. Differentiating $Z^3$ leaves $3Z^2$ times the variation of $Z$. The latter differs from its linear variation by $O(L/\sqrt\beta)$ in second norm by $\|b_R\|_1\le C$. A derivative of a root path uses the varied link at most once and rotates $W_f$ by a generator of size $O(1/\sqrt\beta)$. The face insertion itself differs from the signed incidence by the norm of at most four rooted link errors and the face error. Thus the two error types retain $t^3$ and $t^2$ respectively before summing the $O(L)$ absolute coefficients.

Divide by $t^2$ when positive and solve the quadratic. With $L=R^2$,
$$
 \|Y_R\|_4\le C(L^{-1}+L^2/\sqrt\beta+R^{-2}+L\beta^{-1/4})
                      =O(R^{-2})=o(j^{-2}).                       \tag{4}
$$
This holds at both faces without translation invariance of their common rooted frame.

## 4. Keep the derivative on the annular reading

Use only the inner chart now. Let $X_i=W_{e_i}$, $Y_i=Y_{R,i}$, $i=0,j$. In the integration by parts NR288 (4), retain the derivative on $Y_k$. Write $C_{ik}=c_{|i-k|}$ for the free projection and $A_{ik}=\langle d h_{R,i}, b_{R,k}\rangle=O(R^{-4})$, both tensored with color identity. The latter bound follows from annular support and $j=o(R)$. For a monomial $f$ of degree at most three,
$$
 E[(X_i-Y_i) f]
   =\sum_k E[(C_{ik}\partial_{X_k}+A_{ik}\partial_{Y_k}) f]
                        +O(R^2/\sqrt\beta).                         \tag{5}
$$
Color indices are implicit. This is the same cube and link variation as above with the two inner potentials. All moment factors are bounded and the inner gauge paths stay inside the inner chart. Dropping $A$ as an absolute error would be too expensive.

Let $F(a)=E\exp(z\cdot(aX+(1-a)Y))$ as a formal polynomial truncated at total degree four. Differentiate in $a$ and use (5) coefficientwise:
$$
 F'(a)=z^T(aC+(1-a)A)z\,F(a)+O(R^2/\sqrt\beta)
$$
modulo higher degrees. Integrating from zero to one gives the moments of $Y$ plus an independent Gaussian of covariance $C+(A+A^T)/2$, to the same error. In fact $A_{ik}=c_{|i-k|}-\langle d h_{R,i}, d h_{R,k}\rangle$ since $dd=0$ and the other point is inside the cutoff. The comparison covariance is positive for large $j$ by the fixed positive free diagonal and vanishing off-diagonal. This algebra makes no independence assumption on the actual field.

With $c'=c_j+O(R^{-4})$ the comparison covariance of the squared lengths is
$$
      6(c')^2+4c' E(Y_0\cdot Y_j)+
                 \operatorname{Cov}(|Y_0|^2,|Y_j|^2).
$$
The last two terms are $o(j^{-8})$ by (4). Also $R^2/\sqrt\beta=o(j^{-8})$. The free integral of [DS297 §4](decode297.md) gives $j^4c_j\to 1/\pi^2$ by angular integration of $(z_1^2+z_2^2)e^{-|z|}/(2|z|)$ against $d^3z/(2\pi)^3$. This proves the covariance assertion.

Push $j^8 x^j d\nu(x)$ to $y=x^j$ on $[0,1]$. Its moment of every fixed integer order $q\ge0$ converges by the first assertion at $(q+1)j$ to $(6/\pi^4)(q+1)^{-8}$. These are the moments of $(6/\pi^4)(-\log y)^7\,dy/7!$. Polynomial approximation on the compact interval proves weak convergence. On $[e^{-b},e^{-a}]$ divide by $y$ and use the absence of atoms at both endpoints to obtain (1).

## 5. Discrimination

In particular $\nu\{-j\log x\le b_j\}=o(j^{-8})$ for any $b_j\downarrow0$ by monotonicity followed by $b\downarrow0$ in (1). Along $\beta\asymp\log m$ this includes every fixed bounded physical-energy interval by taking $b_j=O(j/m)$. The statement is about this **unnormalized plaquette vector**. A normalized spectral projection in any fixed $[a,b]$, $a>0$, survives a step with squared loss $O(1/j)$ but retains at most $e^{-2aM/j}$ after $M$ steps, also after any prior wait. None of these windows is the required bottom estimate.

As a control use the positive measure $(6/\pi^4)E^7e^{-E}dE/7!$ in lattice energy $E$, pushed by $x=e^{-E}$. It gives (1) with no gap. Translating all energies up by $1/m$ gives the same limits and a physical gap of one. Adding a static atom of weight $e^{-\beta}$ also passes (1). A static sector with zero plaquette overlap passes even an exact test of this one measure. The massless Bose control still violates [GA30.5](activation30.md#limits-and-discrimination).

**Decision.** The harmonic uncertainty at this scale is removed given the stated inputs. Increasing $j$ to the physical scale is blocked already by the local $R^2/\sqrt\beta$ error in (5), before any density or vacuum issue. Test the same two-radius subtraction on the *blocked* readings of [HM273](match273.md), first tracking the extra terms from varying a blocked density and testing whether the effective face identity has any small remainder. Keep the full transfer loss and the actual heat upper as distinct obligations. The total interacting match, physical lower edge, simple limiting vacuum and independent verification remain open.
