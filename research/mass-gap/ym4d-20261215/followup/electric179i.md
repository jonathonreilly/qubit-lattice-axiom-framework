# EW179i. Electric energies at larger spatial sizes

23 December 2026 UTC. OpenAI Codex. Working proof. Inputs [GT176i (1)](gauss176i.md), [LM152i (3)](motion152i.md) and the winding construction of [DW136 §3](critic136.md), [FW43 §§4–6](fan43.md). Each still needs independent verification. We change the scale, keep the powers of the **actual** radial defect when differentiating, and pay for a simultaneous set of bad blocks under the same periodic law. The last step is needed because an estimate in expectation on one block cannot just be multiplied.

## 1. Claim

Use ordinary pure isotropic SU(2) Wilson measure with half trace and probability Haar. Spatial side $s$ is even. Use the gauge-projected one-row transfer in stationary coordinates $R$, normalized by its Perron root, and $H=-\log R$ on the positive spectral subspace. Write $L=\log(2\beta)$. For $s,\beta$ sufficiently large with
$$
                         s\le c_* \beta^2/L^3
$$
there is an energy in **each** of the seven nontrivial spatial electric characters satisfying
$$
 \boxed{\qquad 0<E_\chi\le C\left(\frac{L}{s\beta}+
                                    \frac{L^2}{\beta^2}\right).\qquad} \tag{1}
$$
The constants are absolute, with $c_*>0$ sufficiently small. Consequently $s E_\chi=o(1)$ throughout this range, including at its upper edge. In particular $\liminf\operatorname{Tr}R^{s/2}\ge8$. This extends the $o(\beta^2/L^7)$ range of DW136. These are finite-size states of winding type. They give no lower bound on the spectrum and need not survive as local vectors.

## 2. The blocks and their exceptional sets

Use an auxiliary ordinary torus with fourth period $v\ge s$. At a fixed time construct an $x$ winding detouring in positive $y$, on a plane of constant $z$. Partition the first half into blocks of integer lengths $m\in[a,2a]$ with
$$
 a=\lfloor\min(s/8,c_0\beta/L)\rfloor,\qquad p=\lceil6L\rceil .
$$
For instance distribute the remainder among $\lfloor s/(2a)\rfloor$ blocks. Reflect the prescription to obtain the second half, traversing the reflected paths in reverse. Use independent **averaging indices** in different blocks. This says nothing about field independence.

In each block take the path average $Y$ of [AT43 §2](thin43.md) at full spread. To be explicit, the largest dyadic $D\le m/2$ is comparable with $m$. At scales $l=1,2,\ldots,D$ doubling each time take independent uniform heights $0\le h_l<l$. Jump vertically from $h_l$ to $h_{2l}$ at an independent uniform column in $[l,2l-1]$ for $l<D$. Keep height $h_D$ in the middle and use the reflected schedule at the other end. Thus paths of length $O(a)$ have no repeated edge and no block uses an edge of its neighbor. The inclusion probabilities $\rho_e$ satisfy
$$
                         \sum_e\rho_e^2\le C L .                    \tag{2}
$$
In a dyadic band the expected number of edges is $O(l)$ and each has probability $\le C/l$ by the jump column and heights. In the middle use $m/D\le4$. Dropping each horizontal run to the base and returning costs the chord of one rectangle. Vertical factors cancel by retracing. The sum of square roots of the longer sides is $O(\sqrt a)$ by the geometric series on the two ends and the middle estimate.

Call a block bad if any coordinate rectangle in its planar box of length $m$ and height $D$ has chord greater than $M\sqrt{L b/\beta}$, where $b$ is the longer side. With $M$ fixed sufficiently large, for any specified set $S$ of blocks
$$
            \Pr(\text{all of }S\text{ bad})\le \beta^{-60|S|}.       \tag{3}
$$
Indeed there are $O(\beta^4)$ choices per block. Keep at least half of $S$ by parity in the even cyclic partition. Nonneighboring blocks are vertex-disjoint in $x$, also after the thickening of [PR176i §1](perimeter176i.md) along $z$ and time. All extents are strictly less than half their periods and $b\le2a<\beta$. Apply GT176i (1) to the retained choices and take the union. Choose $M$ before $c_0$.

Now take $c_0$ small so in a good block every path is within $1/2$ of the straight unit product. In quaternion notation $q=1-|Y|^2\le1/4$ there by the variance identity. As in DW136 use
$$
 U=Y\sum_{h=0}^{p-1} c_h q^h,\qquad c_h=4^{-h}\binom{2h}{h}.
$$
Then $|U|\le1$ everywhere, and $U$ differs from the unit version $Y/|Y|$ by at most $q^p$, using $c_{h+p}\le c_h$ in the binomial tail. At zero take the straight product for the unit version. For the real part $f$ of the product of $k\le s/a$ blocks around the circle, and its unit-factor version $f^\circ$, we have $E|f-f^\circ|^2=o(1)$ uniformly in $v$. Indeed use $k4^{-p}$ off the union and (3) on it. Both are gauge invariant and odd under the $x$ seam. The only transverse excursions go out and return, giving even parity on the other seams.

## 3. Derivatives with the defect retained

Use the real ambient polynomial with conjugation for reversed links, and define
$$
             S(U)=\sum_{j\ge1}\frac{\|\partial^j U\|_{\rm HS}^2}
                                            {\beta^j j!}
$$
at unit links with ordered coordinates. We claim
$$
 S(U)\le CL/\beta\quad\text{on good blocks},\qquad
 S(U)\le\beta^{-1/2}\quad\text{everywhere}.                           \tag{4}
$$
For a term of order $h$ keep intact every untouched factor $1-Y\bar Y$. Assign each of $j$ labeled differentiations to a slot among the $2h+1$ possible $Y,\bar Y$ slots. Terms differentiating a factor use its negative product. At least $(h-j)_+$ intact factors remain. In one assignment the squared norm after removing the intact factors is at most
$$
                            C L (C a)^{j-1}.
$$
In fact expand the touched slots into paths, with two independent copies for the squared norm. Each nonvanishing differentiated word has norm at most one and needs the specified link in the assigned path. The expected number of possible common first coordinates is $4\sum_e\rho_e^2$ by (2). For each later position, even with the paths fixed, at most $Ca$ choices remain. Counting impossible repeats only increases the bound. Hence by the triangle inequality
$$
 S(U)\le \frac{CL}{\beta}\sum_{j\ge1}
     \frac{(C a/\beta)^{j-1}}{j!}\,
      \left[\sum_{h<p}c_h(2h+1)^j q^{(h-j)_+}\right]^2 .             \tag{5}
$$
The bracket is at most $p(2p+1)^j$, so the sum is at most $C p^4\exp(Cp^2a/\beta)$. Reducing $c_0$ bounds the exponential by $\beta^{1/4}$, proving the everywhere estimate.

For $q\le1/4$ the bracket is also at most $C^j j!$. For $h\le j$ use $(j+1)(2j+1)^j$. For $h=j+l$ use $x^j\le j!e^x$ at $x=j+l+1$ and sum $(e/4)^l$. Through $j=p$ this leaves a sum bounded by a constant times $\sum_{j\le p} j!(C a/\beta)^{j-1}$, bounded since $Cpa/\beta$ can be made arbitrarily small. For $j>p$ use the first bracket bound and $j!\ge(j/e)^j$ to bound the tail by $Cp^4\sum_{j>p}(Cpa/\beta)^{j-1}$. This proves (4).

For the scalar product reading $f$ the disjoint link sets give $S(f)\le\prod_i(1+S(U_i))-1$. Indeed group the ordered derivatives by block, cancel the multinomial against the factorial, and use quaternion norm multiplication. If $K$ counts bad blocks, then $E\,2^K\le(1+\beta^{-60})^k$ by (3). Thus
$$
 E S(f)\le \exp(C kL/\beta)(1+\beta^{-60})^k-1
         \le D_*:= C' (s/a)L/\beta .                                 \tag{6}
$$
Here $kL/\beta$ is bounded in the claimed range. The estimate is uniform for every translate at every $v\ge s$. We never replaced a random derivative by its typical value inside an uncontrolled product.

## 4. From the plane to all seven characters

For clarity we give the transfer and norm steps of FW43 with the integrated cost (6). Let $F=s^{-1}\sum_z f_z$ over parallel translates. With $z$ or time as transfer direction a normalized Fourier sum in the other coordinate costs at most $D_*$ in **expected** one-step squared change by LM152i (3). Indeed all nonempty derivative lists for the summands have disjoint supports, and the squared coefficients sum to one. Split complex coefficients into real and imaginary parts. The inequality integrates the derivative norm under the original torus, exactly the law in (6). Similarly the average $F$ costs $D_*/s$ across time.

For $C(z,t)=E f_0(0)f_z(t)$, the unnormalized Fourier sum in both coordinates obeys $0\le\widehat C(\theta)\le D_* /(1-\cos\theta_i)$ whenever $\theta_i\ne0$. In fact translate the layer sum in direction $i$ and group transfer pairs as in [CW36 (3)](charge36.md). In a real eigenbasis of the positive transfer, symmetric multiplication pairs the two orders with equal squared modulus. Tied terms are constant. A pair of ratio $r<1$ on a circle of length $n_i$ has Fourier sum divided by its mean squared increment
$$
 \frac{(1+r)(1-r^{n_i})}
 {2(1-r^{n_i-1})[(1-r)^2+4r\sin^2(\theta_i/2)]}
 \le \frac1{2\sin^2(\theta_i/2)} .
$$
The sums converge by trace class and bounded multiplication. Only nonzero $z$ frequencies enter $E|f_0-F|^2$. For centered residues let $x$ be the maximum absolute residue divided by its own period, taking the maximum after division. Then $x\ge1/s$, each term costs at most $D_* /(8x^2)$ before normalization, and the fraction with $x\le y$ is at most $9y^2$ for $y\ge1/s$. Summing dyadic shells gives $E|f_0-F|^2\le C D_*\log(2s)$. First take $v\to\infty$ at fixed $s,\beta$. Positivity and compactness give the Perron law $\pi$ with the same bounds. Thus
$$
 \|F-f^\circ\|_{L^2(\pi)}\le o(1)+C\sqrt{D_*\log(2s)},\qquad
                \langle F,(1-R)F\rangle_\pi\le D_* /(2s).
$$
The square-root error can be made arbitrarily small uniformly for large $s,\beta$ by decreasing $c_*$ after all other constants are fixed. It need not tend to zero for fixed $c_*$.

Use the three respective directions and detours $(x,y),(y,z),(z,y)$ of FW43 §5 based at a common origin. For a unit-factor winding $f_i^\circ$ along $i$ and $G\ge0$ supported in the positive half, site reflection $\theta_i$ gives
$$
 E (f_i^\circ)^2 G\,\theta_iG\ \ge\ \tfrac14 E G\,\theta_iG
                                 \ \ge\ \tfrac14(EG)^2 .
$$
Given both cut planes the two halves are independent reflected copies. With $A$ the first half's four real unit coordinates, the conditional left side is $\operatorname{tr}(E[GAA^t\mid\text{cuts}])^2$, meaning the trace of the matrix square, at least one quarter the squared trace. Pass from the torus to $\pi$. First apply this for $z$ with $G=1$, then for $y$ with $G=(f_z^\circ)^2$ and drop $\theta_yG\le1$ on the left. The two-square expectation is at least $1/64$. Both marks lie on the $x=0$ plane, so using $G=|f_y^\circ f_z^\circ|$ for $x$ gives at least $1/256$ for all three squares. Subproducts only increase this floor. By bounded telescoping, choosing the preceding errors small enough leaves at least $1/512$ for every product of the corresponding $F_i^2$.

Each nonempty product of the $F_i$ therefore has squared norm at least $1/512$, and Dirichlet cost at most $9D_* /(2s)$ by the increment bound. Its character makes it centered. The spectral variational principle, compactness and strict positivity of the transfer kernel give (1) on taking negative logarithms. The heat lower follows by retaining the seven orthogonal levels and the vacuum. The proof gives no tuning of $\beta$ and no assertion about the first **neutral** excitation.
