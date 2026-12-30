# WT300. Moving the gauge variation through a later Wilson face

30 December 2026 UTC. Same-family working argument on [HS300 §§1–5](switch300.md), [CF300 §§1–4](frame300.md), [PR176i (1)](perimeter176i.md) at power sixteen and the fourth-moment and product comparisons in [SH300](sharp300.md). [Finite checks](ward300.py). No independent verification.

The strongest result is (9) in §5, without the logarithmic factor in the preliminary estimate.

## 1. Statement and inputs

Use exactly the ordinary isotropic four-dimensional SU(2) transfer of HS300, both spatial half weights, Haar probability, integrated temporal links and the true Perron divisor. Take $k=\lfloor\beta^{1/5}\rfloor$, $L$ the least dyadic integer at least $\sqrt{\beta k}$, even spatial side $s\ge128L$, $V=s^3$. For all sufficiently large $\beta$ and absolute $C,D$ on these inputs,
$$
              \boxed{1-\rho_1\ge \exp[-CV(1+\log\beta)^D\beta^{-2/5}].}    \tag{1}
$$
Here $\rho_1$ is the full centered invariant norm. Write $\lesssim_*$ for an upper up to a fixed absolute constant and fixed power of $1+\log\beta$. Put $[Z]_p=(V^{-1}E_w\sum |Z|^p)^{1/p}$ summing over the appropriate sites, links or faces. Use the HS300 two independent open paths in temporal gauge, the frames determined only by their starts and auxiliary randomness, and $w=|f(X_0)-f(Y_0)|^2/2$ for a real invariant centered unit. Restrict to the narrower band $P\ge1-\beta^{-12}$. Use $x_j,y_j$ for the corrected rows and $A_j=\operatorname{Im}x_j$ for the first field alone.

Here is the precise input needed of the corrected construction, including its common harmonic shift $h$ and $a_j=\operatorname{Im}(x_j-y_j)$. For $0\le j<k$, $n=j+1$,
$$
\begin{aligned}
 [1-x_j]_4+[1-x_{j+1}]_4 &\lesssim_*\sqrt{n/\beta},
 & [h_j]_4+[h_{j+1}]_4 &\lesssim_*\beta^{-1/2},\\
 [h_j]_2+[h_{j+1}]_2 &\lesssim_* (\beta n)^{-1/2},
 & [d h_j]_2+[h_{j+1}-h_j]_2&\lesssim_* n^{-3/2}\beta^{-1/2},\\
 V^{-1}\beta |E_w\langle h_{k-1},a_k\rangle|
       &\lesssim_* k^{-2}+\sqrt{k/\beta}.
\end{aligned}                                                         \tag{2}
$$
Require the same row bounds on the second field. Use the SH300 §1 fourth bounds $[F]_4\lesssim_*\beta^{-1/2}$ for spatial plaquette chords $F=U_p-1$ and single-bond temporal differences. All estimates use the actual coupled weight $w$.

## 2. The link field after removing high gradient frequencies

Use $R=\lceil\sqrt k\rceil$, independently of the scale used to construct the frames. Let $S_R$ be the product of the forward and backward length-$R$ uniform averages in all three axes. With $\nabla$ the tail-minus-head difference, $P_L$ the gradient projection (zero at zero), and $\Delta$ the nonnegative scalar Laplacian, set
$$
          Q=P_L(I-S_R),\qquad \mathcal K=\Delta^{-1}\nabla^*(I-S_R).
$$
Inverses vanish on constants. We claim
$$
                 [(I-Q)A_j]_4\lesssim_*1/\sqrt\beta.                 \tag{3}
$$
In particular this costs no $\sqrt j$. By the first-difference heat estimate in HS300 §3 and splitting heat between differences, at $u\ge1$ the norm on every spatial $\ell^p$ of a first difference of heat followed by $I-S_R$ is at most
$C u^{-1/2}\min(1,R^2/u)$. Indeed symmetrize the displacement, write its second difference as a product of two first differences, and telescope each along at most $3R$ coordinate steps. A further derivative costs $C u^{-1/2}$ by splitting heat again. At $u<1$ use boundedness. Integrating gives $\|\mathcal K\|_{p\to p}\le CR$, $\|Q\|_{p\to p}\le C\log(2R)$, including $p=\infty$. Thus it suffices to prove (3) for $Z=A_j-A_0$.

The weighted eighth norm of each $x_j-x_0$ link is $O(\sqrt{k/\beta})$. The Gaussian feature argument of HS300 (2) works at power eight since the bounded-chord replacement costs $2^8\sqrt{2k\beta^{-12}}=O(\beta^{-4})$. Fixed starting frames preserve the difference norm. Also $[1-x_i]_8\lesssim_* k^{1/4}\beta^{-1/4}$ from (2) and boundedness, but we need the sharper $[1-x_i]_8\lesssim_* \beta^{-1/4}$ for $i=0,j$. Use the initial fourth norm, chord bounded by two, and the just proved increment bound.

For a word of $b$ oriented links with products $W_j,W_0$ on the two rows,
$$
 \left|\operatorname{Im}(W_j-W_0)-\sum_{\rm word}\pm Z_e\right|
 \le C\left(\sum_{\rm word}|x_{j,e}-x_{0,e}|\right)
       \left(\sum_{\rm word}(|1-x_{j,e}|+|1-x_{0,e}|)\right).
$$
Telescope the word difference and replace all unchanged factors in each summand by one. Conjugation on reversed links reverses their imaginary parts. Averaging over all translations in the bracket norm, the error in fourth norm is at most $C b^2 e$ up to logarithms, with $e=\sqrt k\,\beta^{-3/4}$. Subtracting before linearization is important for this power.

For a straight run of length $R$, the fourth norm of the product difference is $\lesssim_*\sqrt{k/\beta}$ by the marked time-by-space rectangle proof in SH300 (3) with duration $j$. For $j=0$ the difference is zero. For $j\ge1$ the longest side is at most $k$, with the same alternating disjointness rule. Average first along each component's own axis and then use contraction of the other averages. This gives
$$
                 [S_R Z]_4\lesssim_* \sqrt{k/\beta}/R+Re
                           \lesssim_*1/\sqrt\beta .                  \tag{4}
$$
For a spatial square of side $1\le r\le R$, each product chord has fourth norm $\lesssim_*\sqrt{r/\beta}$. At zero use the repeated-rectangle estimate of SG296 (3), which covers these sides. At time $j$ first replace $f(X_0)^2$ by $f(X_j)^2$ at cost $O(\sqrt{k\beta^{-12}})$ in the bounded fourth moment and use stationarity. In both estimates the second path contributes the vacuum bound by $w\le f(X_0)^2+f(Y_0)^2$. The plaquette sum inside the spatial square telescopes to its oriented boundary. Thus for the $r\times r$ forward average $U_r$ in each face's own plane,
$$
                 [U_r d Z]_4\lesssim_* r^{-3/2}/\sqrt\beta+e .        \tag{5}
$$

To pass to heat put $g(u)=[e^{-u\Delta}dZ]_4$. For $1\le u\le R^2$ take $r=\max(1,\lfloor c\sqrt u\rfloor)$ with small fixed $c>0$. Split off $U_r$ and apply the single-difference heat bound to the rest, telescoping shifts of length at most $2(r-1)$ after time $u/2$. Thus
$$
         g(u)\le C_*\big(u^{-3/4}/\sqrt\beta+e\big)+\tfrac14 g(u/2).
$$
Here $C_*$ may grow by a fixed logarithmic power, while the coefficient $1/4$ is absolute by choosing $c$ small. For $u<1$ use (5) at $r=1$. Iteration gives $g(u)\lesssim_*(1+u)^{-3/4}/\sqrt\beta+e$ up through $R^2$, and contraction keeps the bound at $R^2$ thereafter. The transverse component of $(I-S_R)Z$ is
$$
      \int_0^\infty d^*(I-S_R)e^{-u\Delta/2}e^{-u\Delta/2}dZ\,du .
$$
This follows frequency by frequency from $d^*d=\Delta(I-P_L)$, including zero because $I-S_R$ kills constants. Up to $2R^2$ integrate $C(1+u)^{-1/2}g(u/2)$. Above it use $C R^2u^{-3/2}g(R^2)$. The result is $\lesssim_*1/\sqrt\beta+Re\lesssim_*1/\sqrt\beta$ since $k\le\beta^{1/4}$. Together with (4) this proves (3).

## 3. Only the signed term needs a gauge variation

Use the exact common switch of HS300 §4. For each face subtract the squared-chord change at quadratic order as in SH300 (5)–(6). Use $F$ for the original chord vector, $L_f$ for its linearization, $c$ the signed linear shift, and $E'=F'-F-c$. Let $U$ sum the original link chords to one and $B$ sum the shift lengths on the face, including both starts at the first crossing as in sharp300. Then
$$
 |F-L_f|\le C U^2,\qquad
 |E'|\le C[B(U+B)+E_0],
$$
where $E_0$ is zero except for the initial squared chords at the first crossing. The exact remainder in the squared change is
$$
        2(F-L_f)\cdot c+2F\cdot E'+2c\cdot E'+|E'|^2.
$$
By (2), $[U]_4\lesssim_*\sqrt{n/\beta}$, $[B]_4\lesssim_*\beta^{-1/2}$, $[B]_2\lesssim_*1/\sqrt{\beta n}$, $[c]_2\lesssim_*1/(\sqrt\beta n^{3/2})$, and $[E']_2\lesssim_* \sqrt n/\beta$. After multiplying by $\beta$, taking absolute values termwise and summing over $j$, the first, third and last terms together cost per volume at most
$$
        C_*\sum_{n\le k}\big(n^{-1/2}/\sqrt\beta+
                    n^{-1}/\sqrt\beta+n/\beta\big)
             \lesssim_* \sqrt{k/\beta}+k^2/\beta .                  \tag{6}
$$

For the middle term at the first temporal crossing use $[F]_2[E']_2$ directly. At any later temporal crossing, writing $U_1=x_j,W_1=x_{j+1}$ for the link values and with the appropriate common sign, expand
$$
 E'=\pm\{h_{j+1}(W_1-U_1)+(h_{j+1}-h_j)(U_1-1)\}+O(B^2).
$$
The first product is orthogonal to $F=W_1-U_1$ since the shift is imaginary. The second costs $[F]_4[c]_2[U]_4$. The $O(B^2)$ costs $[F]_4[B]_4[B]_2$. Both are covered by (6) after summation and action scaling.

For a spatial face based at a fixed corner, expand the **difference** in its product to one more order. Up to $O(B^2+B U^2)$,
$E'$ is a sum of fixed real bilinear expressions in one incident shift $h_{j,e}$ and one incident imaginary link $(A_j)_{e'}$. Indeed differentiate once along the signed left translations, bounding all second derivatives along that path by $CB^2$ using unit factors. In each first-derivative product expand the original links at one, retaining one imaginary part in addition to the constant term. Omitting the real deviations and the products with two or more deviations costs $CB U^2$. The constant term is $c$. Inverted links use quaternionic conjugation throughout. The discarded terms paired with $F$ cost at most $C([F]_4[B]_4[B]_2+[F]_4[B]_4[U]_4^2)$, again within (6).

Collect the remaining signed terms at row $j$ in $\langle G_j,A_j\rangle$. Each component of $G_j$ is a sum of a bounded number of fixed bilinear expressions in nearby $F$ and $h_j$. Hence
$$
      [G_j]_2\lesssim_*1/\beta,\qquad
      [G_j]_{4/3}\lesssim_*1/(\beta\sqrt n).
$$
Pairing with $(I-Q)A_j$ costs $\lesssim_* V/(\beta^{3/2}\sqrt n)$ by (3). For the other term set $\chi=\mathcal K G_j$. Then $QG_j=\nabla\chi$, $[\chi]_2\lesssim_*R/\beta$. Pairing with $A_0$ also costs $\lesssim_* V/(\beta^{3/2}\sqrt n)$ by $[QA_0]_4\lesssim_*1/\sqrt\beta$ and self-adjointness. It remains to estimate the expectation of
$$
          \sum_{t=0}^{j-1}\langle \nabla\chi,A_{t+1}-A_t\rangle.
$$

For each such $t$ rotate **all** rows from $t+1$ to $k$ of this path by the same vertex gauge at a single vertex $v$, with imaginary unit generator $b$. Denote the derivative by $\partial_{v,b}$. Hold starts and frame randomness fixed. The weight $w$, all $h$, the spatial weights, terminal Perron factor and all other crossings are invariant. Only the crossing from $t$ to $t+1$ changes. Use the scalar test $\chi_v^b$ (the component along $b$), differentiate its integral with the density, and sum over vertices and three orthonormal generators. For $U_1=x_t,W_1=x_{t+1}$ this gives
$$
 0= E_w\sum_{v,b}\partial_{v,b}\chi_v^b
     +\beta E_w\sum_{e=vu}(U_{1,e}-W_{1,e})
                      \cdot(\chi_v W_{1,e}-W_{1,e}\chi_u).          \tag{7}
$$
The subtraction uses tangency at $W_1$. Each fixed-side test is smooth in these variables and bounded with bounded derivatives at fixed parameters. No start-dependent frame is differentiated. Treating $\chi$ as independent of the future would drop the first term.

In fact $\partial_{v,b}$ sees $F$ only on plaquettes based at $v$, where it acts by the commutator $[b,F]$ of size at most $2|F|$. The matrix entries of $\mathcal K$ are bounded by $CR$ by its infinity norm. There are only boundedly many incident shifts per such term. Thus
$$
     E_w\sum_{v,b}|\partial_{v,b}\chi_v^b|
           \le C R V [F]_2[B]_2\lesssim_* R V/(\beta\sqrt n).
$$
Replacing the two tangent factors $W_{1,e}$ by one in the second sum of (7) costs, before the $\beta$ multiplier and per volume,
$$
    C[\chi]_2[U_1-W_1]_4[1-W_1]_4
          \lesssim_* R\sqrt n/\beta^2 .
$$
The remaining term gives the desired increment up to sign. Summing over $t<j$ and $j<k$ **after** taking each signed expectation and paying the action multiplier costs at most
$$
          C_* R\sum_{n\le k} n^{3/2}/\beta
                     \lesssim_* k^3/\beta .                          \tag{8}
$$
All steps hold for either path and either sign of the common shift.

## 4. Consequence

HS300 (6) for the quadratic part, (2) and (6)–(8) give
$$
       E_w J/V\lesssim_* k^{-2}+\sqrt{k/\beta}+k^3/\beta
                     \lesssim_*\beta^{-2/5}.
$$
The left side is the mean of the actual signed change on both paths. HS300 (8) and $1-r^k\le k(1-r)$ for $0\le r\le1$ give (1) after enlarging constants to absorb $2k$, using $s\ge128L$. On the remaining band the polynomial loss is already larger. The proof requires neither positivity of individual signed terms nor extra samples obtained by gauge changes. It uses one independent pair before the squared signal tilt, with the exact terminal normalizations of HS300.

Every normalized centered survivor after any prior wait has squared loss at least $1-(1-\exp[-CV(1+\log\beta)^D\beta^{-2/5}])^{2M}$ over $M$ further steps. A hidden sign losing $\exp(-V\beta^{-3/8})$ per step contradicts this bound eventually, while a sign losing $\exp(-V/\sqrt\beta)$ still fits and can defeat fixed physical loss on logarithmic running. Gapped signs and the nonzero free massless Bose control from HS300 both remain compatible. The guarantee vanishes in the spatial limit at fixed cutoff. The required total interacting match, simple limiting vacuum and uniform physical edge remain open.

**Decision.** The largest signed costs remaining here are the terminal low frequencies, the $A_j$ part in (3), and the gauge replacement in (7). Try keeping the exact covariant difference in (7) and charge only the part carrying the surviving signal. Equations (3)–(8) adapt the earlier [SH300 §2](sharp300.md) single-step fixed-start test to a later curvature reading. The derivative and normalization in (7) enter together.

## 5. Removing the logarithmic factor in (1)

The same inputs and range of sides in fact give
$$
                    \boxed{1-\rho_1\ge e^{-CV\beta^{-2/5}}.}           \tag{9}
$$
Here $k=\lfloor\beta^{1/5}\rfloor$, $J_0=1+\log\beta$. We track all terms of order $k^{-2}$.

**Initial correction.** For the uncorrected imaginary field $A$ in CF300 (3), $[A]_3\le C/\sqrt\beta$ by the inverse moment argument of HS300 (3) at the larger patch size. The normalization exception in CF300 §1 suffices. The ball $z\le 1/r$ on $A$ has second norm $\le C/\sqrt{r\beta}$ for $1\le r\le k$, by CF300 (3) and its scalar averaging multiplier. In the heat formula of CF300 (4) for $\nabla\phi$, split the integral at one and into intervals $[r^2,4r^2]$ with $r=1,2,4,\ldots$. Each interval operator has third norm at most $C\min(1,k^2/r^2)$ by the two derivative estimates there. For $r\le k$ its output has bracket second norm at most $C/\sqrt{r\beta}$, since the multiplier is bounded by $C e^{-c r^2 z^2}$ and one can sum concentric shells as in CF300 §3. Interpolate the output between orders two and three with weights $1/4,3/4$. The order $8/3$ costs at most $C r^{-1/8}/\sqrt\beta$, summable on the dyadic list. For $r>k$ use the third norm directly. The short initial interval is bounded in third norm. Thus $[\nabla\phi]_{8/3}\le C/\sqrt\beta$. By the exact chord bound of CF300 §2, $[A_0]_{8/3}\le C/\sqrt\beta$ in the corrected frame.

Also $[Q A_0]_2\le [P_L A_0]_2\le C/\sqrt{k\beta}$ by CF300 (3), (5) with averaging length $k$. Interpolating with $[Q A_0]_4\lesssim_*1/\sqrt\beta$ gives $[Q A_0]_{8/3}\le C/\sqrt\beta$. In §2 above the actual product chords in (4) and (5) carry no logarithms. Only $e$ in their error terms requires the logarithmic allowance. The heat recurrence therefore gives
$$
 [(I-Q)(A_j-A_0)]_4\le C/\sqrt\beta+C_* R e\le C'/\sqrt\beta
$$
since $R e=O(\beta^{-11/20})$. Thus $[(I-Q)A_j]_{8/3}\le C/\sqrt\beta$.

**Later face.** $[F]_8\le C/\sqrt\beta$ for both sorts of chord. Replace the initial square weight by the lower-time square for the bounded eighth-power mark at cost $O(\sqrt k\,\beta^{-6})$, then use the sixteenth moment of CF300 §1 for a spatial face or the duration-one eighth moment from the Gaussian estimate for a temporal crossing. In §3 this gives
$$
 [G_j]_{8/5}\le C[F]_8[B]_2\le C/(\beta\sqrt n),\qquad
 [G_j]_2\le C[F]_8[B]_{8/3}\lesssim_*1/(\beta n^{1/4}).
$$
The second inequality uses interpolation of $B$ between orders two and four. Pair the first estimate with $(I-Q)A_j$ and $Q A_0$ in order $8/3$. The resulting total cost after action scaling is $\le C\sqrt{k/\beta}$. The second estimate improves the tangent error of (7) by $n^{-1/4}$, so its sum in (8) is $\lesssim_* k^{11/4}/\beta=o(k^{-2})$. The differentiated-test term already sums to $\lesssim_* R k^{3/2}/\beta$.

**Other errors.** In (6) retain $[U]_4\le C(J_0^2+\sqrt n)/\sqrt\beta$ from CF300 and HS300. The first sum costs $C(J_0^4+\sqrt k)/\sqrt\beta$. The other two have strict power slack. Use orders $8,8/3,2$ whenever $|F|B^2$ occurs, giving $\lesssim_* k^{1/4}/\sqrt\beta$ after summation and action scaling. The discarded $|F| B U^2$ costs $\lesssim_* k^2/\beta$. The later temporal difference term with $c$ costs $\lesssim_*\log(2k)/\sqrt\beta$ by the orders $4,2,4$ above. The first crossing costs $\lesssim_*1/\sqrt\beta$.

**Terminal pairing.** Improve $[\phi]_2\le C\sqrt{k/\beta}$ in CF300 (4) by using $|1-\widehat S_k|/z\le C\min(k,1/z)$ on the ball of radius $1/k$ and successive dyadic shells. The shell bounds decay as $2^{-i/2}$ from the same ball estimate on $A$. Thus the initial correction error $E$ of CF300 (5) has $[E]_{4/3}\le C\sqrt k J_0^2/\beta$ by multiplying the potential in second norm against the two fourth norms there. Separate this error **before** splitting the terminal harmonic multiplier into longitudinal and transverse parts. By the walk formula of HS300 (5),
$$
       \|H_{k-1}\|_{4\to4}\le C\log(2+k)/k.
$$
Indeed the probability to hit zero is $1/k$ and the conditional mean time on that event is at most $k E_{k-1}\tau\le k^2/2$. Apply conditional Jensen to the logarithmic heat bound. Thus the cost against $[a_k]_4\le C\sqrt{k/\beta}$, after multiplying by $\beta$, is $O(J_0^3/\sqrt\beta)=o(k^{-2})$. All remaining terms in the proof of CF300 (7) cost $C(k^{-2}+\sqrt{k/\beta})$ with no logarithms. In particular its transverse ball bounds apply to the main part of CF300 (5) by scalar commutation.

Combining gives $E_w J/V\le C k^{-2}$. Apply HS300 (8) as before to prove (9). Its all-wait consequence is the same with the power of $1+\log\beta$ removed. The collapsing sign of loss $e^{-V/\sqrt\beta}$ still passes. The volume dependence, matching and limiting vacuum issues remain.
