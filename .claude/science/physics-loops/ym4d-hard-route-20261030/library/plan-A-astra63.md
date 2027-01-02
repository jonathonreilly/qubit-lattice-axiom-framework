# Expert prompt inspired by Elliott H. Lieb

*Written for this task. This is my proposed approach, not a quotation or an endorsement.*

> Start with a variational bound on the entropy of the Wilson transfer spectrum that survives both limits. Fixed-box estimates lose the volume dependence, and a gap or a small-pressure bound would ask for more than the target. Exploit the cancellation between the two periods before estimating either partition function. Track the price per physical cell and prove exactly how often it can exceed a finite ceiling. If the estimate fails, isolate the unpaid term and prove what the remaining terms buy.

# Row 2500 · Doubled periods and the frequency of large excesses

**Status. I did not prove (A).** The strongest result here is (44). It is a two-sided comparison on the matched Wilson law, conditional on the specific upstream results named below. The proof pays for the change from the full microscopic slices to finite-valued observations, and for the spatial boundary in the remaining information rate. There is still a long-distance estimate to prove. No purchase, new account or owner input was needed.

## What was proved and where the proof stops

**PROVED, conditional.** For any nonnegative sequence define
\[
 d(X)=\inf_{M>0}\liminf_{J\to\infty}
         \frac{\#\{0\le j<J:X_j>M\}}{J}.
\]
The requested statement is \(d(C)=0\) for one admissible common extraction and one fixed reference length. On a common selection as specified below take \(t_j=2^j t_*\), \(P_j=t_j^4p_1(t_j)\) and \(C_j=2P_j-P_{j+1}/8\). Each \(C_j\) is taken **after** both physical limits. We may work on an aligned dyadic grid for the observation experiments. The argument following (32) proves that \(d(C)\) is unchanged by any fixed change of reference within range.

* **The direct result, (28)–(34) and (39)–(44).** Observe two opposite bands of half-width \(A\log t\) on a single fixed grid from the matched construction. Bin every observed bond by the **same finite partition** for all times. In one unit spatial cell of the first band, predict one bond at a time from previous readings, then add the opposite band to the prediction. Only a finite spatial neighborhood of radius \(\lceil t^5\rceil\) in the selected infinite-space law is needed. Let \(D_j\) be the mean squared change in the vector of bin probabilities as defined before (44). There are positive constants \(c,K\) such that
\[
       c C_j-K/t_j\ \le\ t_j^3\log(t_j) D_j
                         \ \le\ K C_{j-2}+K/t_j .
\]
  The upper comparison from the bare slices to the binned bands costs \(O_a(t^{-a})\) per thermal volume for any fixed \(a>0\) on choosing \(A\) accordingly. This is a one-sided information estimate. The other direction uses two unmarked transfer gaps. The boundary estimate costs \(O(t^4/s)\) at spatial radius \(s\). Neither loss requires a bound on the remaining predictions.
* **Inside the original four-copy affinity, (35)–(38).** Keeping one complete slice and the other on any prescribed, sufficiently separated bounded patches numbering \(O((L/t)^3)\) contributes at most a fixed constant to the normalized log, uniformly in the microscopic precision. A growing-patch version uses the signed array comparison. The joint readings left out can still be expensive.
* **Independent spectral route, (1)–(27).** There is a bounded average allowance on every prefix after charging the maximizing zero-momentum bins on two consecutive rectangles. On expanding cubes, failure with \(d(C)>0\) would force \(d(Y^{\rm loc})\ge d(C)/3\) in (21). Here the count compares a single exponentially narrow zero-momentum energy interval with **all** momenta below a lower density. One can insist on a large subspace indistinguishable by the joint slice measurements in (20a) at bounded additive cost in normalized log dimension. This route does not require the local recovery estimates of (28).

**First unproved step.** In the direct result the bound obtained is \(D_j=O(1/(t_j\log t_j))\). What remains is to prove, for one such extraction,
\[
 \forall\epsilon>0\ \exists K<\infty\ \forall J_0\
 \exists J\ge\max(1,J_0):\
 \#\{0\le j<J:D_j>K/(t_j^3\log t_j)\}\le\epsilon J .
\]
One may set the unused initial \(D_j\)'s to zero. By (44) this is equivalent to the target. I claim no strict weakening from this restatement. The proved inputs are the estimates for the discarded information, the spatial boundary and the restrictions on spectral and slice contributions. No upper bound of the required frequency strength on the remaining term follows here.

## Setting and sources

**CITED, conditional.** I work at the staged lane revision `866847a36` given in the brief. BUILD means `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md`. **CHECKED by me** its SHA-256 is `0632697f3404976c0d5ceb8c90bfcf9053f34d29fe43932c33266d7ef00d846d`. I assume the selection in BUILD:8412–8425,8727–8743,8990–8998 on the OpenAI 4 November Wilson Yang–Mills matched family, with the compatible full lists and pressures of BUILD:9000–9015,9025–9047,18212–18219,52501–52507. The choice is for ordinary pure SU(2), normalized fundamental real trace, product probability Haar, with all the construction data retained on the same extraction. I take the fields along with the lists, without using vacuum uniqueness or restricting the trace to a cyclic space. All comparisons at a given refinement use one coupling. I treat these upstream existence and list results as hypotheses. No replay of the release or of the construction proof.

**CITED, public source.** OpenAI, *Wilson Yang–Mills comparators*, 4 November 2026, [published matching solution](https://github.com/yang-mills-group/OpenAI-YM-20261104/blob/c1bb5a5566b2bad9d593980d470439f815895317/lean/Comparators/Matching/Solution.lean#L8-L12). In the staged copy under `_releases/OpenAI-YM-20261104` see README.md:1–24, lean/Comparators/Matching/Solution.lean:8–12 and lean/YangMills/WilsonLattice.lean:20–33,48–57. The hypotheses on common limits and local comparisons in this answer are from the lane construction. They are not conclusions I attribute to the public comparator. The outside FR62 pin supplied with this task is 45d75281d24b796f54f64a754a2e62fda690f4b4.

**CITED, convention for the common choice.** Use the ordered construction of BUILD:18024,18410–18412,30971,31283,31616,31741–31747,34500–34513,52501–52507. For fields use the required divisible mesh roundings. For the blocking estimates include the aligned tori as additional ordinary observables on the **same sequence of refinement indices, tuning periods and bare parameters**. The latter tori need not have the increasing powers-of-two divisibility of the field approximants. Only the unmarked spectral and pressure limits are identified between these two approaches to the same lengths. This uses convergence along every allowed approach in BUILD:17755–17774 and (541)–(543). No identity of limits of marked readings for different roundings is needed. When taking subsequences, retain the already chosen data and add countably many finite lists and laws by diagonal selection in the same order. The blocked observations in (28)–(44) are kernels of the original Wilson measure using exactly the reference transitions of §212. Constants in physical-unit powers refer to the fixed length unit of this construction.

**Scope of the proof labels.** Each PROVED statement is my written deduction conditional on the listed upstream inputs for that route. CHECKED refers only to the specific check named. The estimates below do not assume either the low value or the preceding scale condition in BUILD:53085–53093,53119–53125,55119–55136,55149–55153. In particular the conclusion (3615) is not used to control the heat trace.

**PROVED from those inputs.** Use physical lengths. Write \(p_i\) for the excess log density with \(i\) lengths still finite, after subtracting the common four-volume bulk, \(p_0=0\). These functions are symmetric and nonincreasing in each length. With \(g(a;b,c,d)=\log\operatorname{Tr}\exp(-aH_{b,c,d})\), energies measured above the ground, one has
\[
 abcd\,p_4(a,b,c,d)=a b c d\,p_3(b,c,d)+g(a;b,c,d).
\]
Indeed at finite mesh the difference on opening the first axis is exactly the log normalized power sum divided by the physical volume, by taking the top eigenvalue to the original power. The error in each density on opening a side of physical length \(L\) is at most \(C Q/L\) by (541)–(542), uniformly in the other sides in range. Consequently the opened values obtained after refinement agree with the selected open-first ones, by approximation with finite lengths. Use compatible approximants, in exact integer ratios when needed. This also proves the volume normalization in (3459).

At fixed \(t\), doubling the first period cancels the ground power in \(2\log Z(t)-\log Z(2t)\). Multiplication by \((t/L)^3\) on a spatial cube of side \(L\), then the prescribed limits, gives \(C(t)=2P(t)-P(2t)/8\), \(P(t)=t^4p_1(t)\). These ordinary heat sums include every multiplicity. **CITED** the corresponding finite-lattice affinity is FR62 (1), `_astra-thread/research/mass-gap/ym4d-20261215/followup/force62.md`:9–40 at the supplied outside pin, **CHECKED by Claude Opus 5.5** at LANE/library/check-astra-thread-r63-opus.md:132–147. Here and below LANE is the parent of the BUILD directory. The vanishing high-noise piece in LANE/library/next-plan-astra63.md:270–295,483–490, **CHECKED by Claude Opus 5.5** at LANE/library/next-plan-astra63-check.md:430–441,519–541, still leaves all of \(C(t)\) in the physical limit. I will use a different subtraction.

**CITED, conditional.** I also take the inverse-square theorem (1689) of BUILD:26662–26693, including two compact spectators. With
\[
 \kappa(a;b,c)=a b c\,[p_3(a,b,c)-p_2(b,c)]
\]
both \(a\kappa(a;b,c)\) and \(a^2p_1(a)\) are nonnegative nonincreasing in \(a\). Thus \(3P(t)/2\le C(t)\le 2P(t)\). The growth \(P(t)=O(t^2)\) allowed by this input is a real issue. The function \(p_1(t)=c/t^2\) with \(c>0\) passes that scalar comparison and violates (A). This is a scalar test only. The exact ordinary crossed model of BUILD:27020–27042,27140–27165 is specifically obstructed by further shifted-trace requirements there.

## A cancellation before estimating any counts

**PROVED.** Fix any two spatial spectators \(b,c\). Temporarily suppress them in \(\kappa(a)\) and in \(g(a;x)\), where \(x\) is the third spatial side. Put
\[
 h(u,v;x)=g(u;x)-g(v;x), \qquad u<v .
\]
This is nonnegative by the excitation convention. For \(x<y<z\),
\[
 \begin{split}
 &(z-y)\kappa(x)-(z-x)\kappa(y)+(y-x)\kappa(z)\\
 &\qquad=h(x,y;z)+h(y,z;x)-h(x,z;y).                 \tag{1}
 \end{split}
\]
Indeed, subtract \(axbc\,p_2(b,c)\) from the symmetric log mass on \(a,x,b,c\). The result is \(x\kappa(a)+g(x;a)=a\kappa(x)+g(a;x)\). Sum the antisymmetric differences around the triangle in the order giving (1). For \(y=2x,\ z=4x\), the left side is at least \(x\kappa(x)/2\) since \(\kappa(2x)\le\kappa(x)/2\). The negative drop can be discarded. Thus two nonnegative **time differences on fixed sections**, each cancelling a time-independent log multiplicity, control the extra open-direction pressure. No condition on a low block enters this identity.

### One shape at consecutive sizes

**PROVED.** Write
\[
 W(t)=t^4 p_3(t,t,t),\qquad {\cal L}_R=(R,2R,4R),\qquad
 G_R(s)=g(sR;{\cal L}_R).
\]
Thus \(s\) is dimensionless. Use \(x=R,\ y=2R,\ z=8R,\ b=2R,\ c=4R\) in (1). By the inverse-square comparison the left side is at least \((5/2)R\kappa(R;2R,4R)\). By spatial permutations the two positive terms on the right are
\[
 H_{2R}^{\rm early}=G_{2R}(1/2)-G_{2R}(1),\qquad
 H_R^{\rm late}=G_R(2)-G_R(8).
\]
Both use exactly the same spatial ratios. The minus term is the drop from \(R\) to \(8R\) on \((2R,2R,4R)\).

Here is the passage to the pressure with all space open. Set \(b_0=p_3(R,2R,4R)\), \(a_0=p_3(2R,2R,4R)\). Starting at \(a_0\), open the sides in increasing order, ending at zero. At each step with current density \(a\) the drop is at most \(b_0-a\). Indeed shortening the side to \(R\) costs at least its subsequent opening drop by (1689) since the side is at least \(2R\). The density after shortening is at most \(b_0\), by the order chosen and monotonicity. Thus \(b_0-a\) at most doubles at each step, so \(a_0\le7(b_0-a_0)\). As \(p_3(4R,4R,4R)\le a_0\) and \(b_0-a_0\le \kappa(R;2R,4R)/(8R^3)\), we obtain
\[
 \boxed{\displaystyle
 \tfrac12 C(4R)\le P(4R)\le W(4R)
 \le 224R\kappa(R;2R,4R)
 \le \tfrac{448}5\big(H_R^{\rm late}+H_{2R}^{\rm early}\big).}       \tag{2}
\]
For a check on the sign in (1), expand each of the three \(h\)'s as differences of the **four**-compact log masses minus the corresponding ground terms. Each log mass occurs twice with opposite signs, leaving the coefficients \(z-y,-(z-x),y-x\) of the three ground logs per length. Their terms linear in the third spatial side from \(p_2\) also cancel.

The absolute count at a time and the loss of count with time can differ greatly. For instance, an arbitrarily large multiplicative factor independent of time at each section costs exactly zero in both \(H\)'s. These statements concern the differences as functionals of lists. There is no assertion of independently adjustable multiplicities in Wilson theory.

## What must be carried at exactly zero spatial momentum

**CITED, conditional extra upstream inputs for the rest.** Use the choices allowing (1082), (1889) on the same ordered representative, with zero offset, as in BUILD:17285–17293,17753–17774,18024–18031,29553–29559,29592,31616,31632–31636. The short-period selection is made upstream before the common limits. In particular I assume the compatible selection of the fields as in (3459). Only finitely many shapes per scale are needed, hence countably many in total. The momentum statements are used on limiting lists, never as an estimate uniform in a growing box at fixed cutoff. The bound used for every occurrence in each coordinate of length \(T\) with other lengths \(b,d\) is
\[
 |k_T|\le K T\,[E+\kappa(\delta_0 T;b,d)]                         \tag{3}
\]
for constants \(K<\infty,\ 0<\delta_0<1\). The full translated lists converge for real closing fractions. No numerical value for these constants is needed.

**PROVED from those inputs.** On \({\cal L}_R\) let \(u_i=R E_i\) and let
\[
 M_{R,k}(s)=\sum_{i:k_i=k}e^{-s u_i},\qquad
 G_R^0(s)=\log M_{R,0}(s),\qquad k\in\mathbb Z^3.
\]
The Fourier series with coefficients \(M_{R,k}(s)\) is nonnegative for all real fractions. Indeed before limits a spatial translation on closing the positive-kernel Wilson path gives an integral of a nonnegative function. All normalizations multiply it by positive scalars. Take the limits in (1082), or first use rational fractions and continuity. Its Fourier coefficients are absolutely summable by the full trace. Integrating against a character and taking moduli gives
\[
                     M_{R,k}(s)\le M_{R,0}(s) .                    \tag{4}
\]
In particular the zero sector contains a ground occurrence. Otherwise, at fixed section its sum tends to zero as \(s\to\infty\), contradicting (4) on a ground label. This reasoning does not need a simple top.

Choose a fixed inverse power of two \(\eta\le\delta_0\), and take \(R\) sufficiently large. By monotonicity
\[
 T\kappa(\delta_0T;b,d)
 \le \delta_0 T^2 b d\,p_3(\eta R,\eta R,\eta R)
 \le K_\eta W(\eta R).
\]
Consequently \(\|k_i\|_\infty\le K'(u_i+W(\eta R))\) on these sections. For any fixed \(a<1/2,\ a>0\), (4) gives
\[
 \begin{split}
 e^{G_R(1/2)}
 &\le M_{R,0}(a)\sum_{k\in\mathbb Z^3}
       \exp\{-(1/2-a)(\|k\|_\infty/K'-W(\eta R))_+\}\\
 &\le K_a(1+W(\eta R))^3 e^{G_R^0(a)}.                         \tag{5}
 \end{split}
\]
For the last sum count all integer points through twice \(K'W(\eta R)\) in a cube, then sum an exponential in the radius. This pays the momentum sum without a bound on the number of energy levels.

Put \(B_R=G_R^0(a)-G_R^0(1/2)\). For any fixed \(v>1/2\),
\[
 G_R(1/2)-G_R(v)
 \le \frac{v-a}{1/2-a}\, B_R + \log K_a+3\log(1+W(\eta R)).      \tag{6}
\]
Indeed \(G_R(v)\ge G_R^0(v)\), and the log sum on that one sector is convex by Hölder, so the later loss per unit time cannot exceed the earlier one. The left side with \(v=8\) controls both types of drop in (2) on their own sections. No sign or convexity for the **ratio** of momentum traces was assumed.


## A bound with a summable cost on each prefix

**PROVED.** Fix \(t_*\) sufficiently large once, independently of refinement. It may be any such reference. Use \(t_j=2^j t_*\), \(R_j=t_j/4\), \(W_j=W(t_j)\). Take the initial size large enough also for the finitely many earlier sizes below, or omit a fixed initial segment. Put \(\eta=2^{-l}\) in (5), \(q=l+2\), \(b_j=\log(1+W_j)\). Equations (2),(6) give, with a fixed \(K\) enlarged as needed,
\[
 W_j\le K[1+B_{R_j}+B_{R_{j+1}}+b_{j-q}+b_{j-q+1}].              \tag{7}
\]
Here negative indices down to \(-q\) only specify finitely many earlier physical lengths.

The logarithms cannot simply be replaced by \(O(\log t_j)\). Instead \(W_{i+1}\le16 W_i\) by monotonicity of the density, so \((b_{i+1}-b_i)_+\le\log16\). Write
\[
 V_j=\sum_{i=j-q}^{j-1}(b_i-b_{i+1})_+.
\]
Each earlier \(b\) in (7) is at most \(b_j+V_j\). The term \(2K b_j\) is at most \(W_j/2+K'\) since \(\log(1+w)=o(w)\). Also
\[
 \sum_{j<J} V_j\le q\left[b_{-q}+(J+q)\log16\right].
\]
Indeed a decrease is charged at most \(q\) times, and total decrease is bounded by initial height plus total increase since all heights are nonnegative. It follows that
\[
 \boxed{\quad C_j\le 2W_j\le K_1(B_{R_j}+B_{R_{j+1}})+r_j,\qquad
 r_j\ge0,\qquad \sup_{J\ge1}J^{-1}\sum_{j<J}r_j<\infty.\quad}      \tag{8}
\]
One can use \(r_j=K_2(1+V_j)\). Constants may depend on the chosen fixed data. In particular for **every** prefix the part allowed to \(r_j\) above \(M\) occupies at most \(K_3/M\) of it. This is an estimate on the Wilson pressures after opening space. It pays a potentially unbounded part of the upper bound, with no hypothesis on frequencies.

### A single band chosen by the spectrum

**PROVED.** Fix \(0<s<a<1/2\). Let \(N_R(I)\) count the occurrences of **exactly** \(k=(0,0,0)\) on \({\cal L}_R\) with \(R E\in I\). Define \(m_R\) to be the least maximizing nonnegative integer in
\[
                   \max_{m\ge0} e^{-s m} N_R([m,m+1)).           \tag{9}
\]
A maximum exists since the sum is bounded by \(e^s M_{R,0}(s)<\infty\), and the first bin has at least one entry. For the maximizer \(m=m_R\),
\[
 M_{R,0}(a)\le\frac{e^{-s m}N_R([m,m+1))}{1-e^{-(a-s)}},
 \qquad M_{R,0}(1/2)\ge e^{-(m+1)/2}N_R([m,m+1)).
\]
Consequently \(B_R\le (1/2-s)m_R+O_{s,a}(1)\). The effective occupation in (9) has been used at a slightly earlier time. This bounds the sum over arbitrarily many other bins with a geometric series independent of \(R\). In particular, for fixed constants \(A_1,A_2<\infty\),
\[
 \boxed{\displaystyle
 \sup_{J\ge1}\frac1J\sum_{j=0}^{J-1}
     [\,2W_j-A_1(m_{R_j}+m_{R_{j+1}})\,]_+\le A_2 .}            \tag{10}
\]
Every occurrence is counted on the actual limiting spatial rectangles, including degenerate ones. The field version of the whole list is the one in BUILD:31741–31747. No claim about its cyclic subspace is required.

There is also a uniform restriction on the **crowding** of such a band. For every \(0\le u\le m\), summing (9) over the bins through \(\lfloor u\rfloor\) gives
\[
 N_R([0,u])\le (1-e^{-s})^{-1} e^{-s(m-u)} N_R([m,m+1)).        \tag{11}
\]
Choose any \(0<\theta<1\), \(0<\gamma<s(1-\theta)\). Partition \([m,m+1)\) into \(\lceil e^{\gamma m}\rceil\) equal half-open intervals. Some interval \(I\) satisfies
\[
 \begin{split}
 |I|&\le e^{-\gamma m},\\
 N_R(I)&\ge \tfrac12(1-e^{-s})\,
       e^{[s(1-\theta)-\gamma]m}\,N_R([0,\theta m]).              \tag{12}
 \end{split}
\]
This conclusion compares an exponentially narrow window with **all** the lower states through a fixed fraction of the energy. In physical energies the window width is at most \(e^{-\gamma m}/R\). It does not assert exact coincidences. Nor does \(m\to\infty\) imply that \(m/R\) tends to zero.

**PROVED upper cutoff for this search.** On the same lists \(m_R\le K_s R^2\). Indeed the winning weight is at least one, so \(M_{R,0}(s/2)\ge e^{s m_R/2-s/2}\). The full log heat sum there is \(O_s(R^2)\) by BUILD:26702–26717, (1692) at the least length, times the spatial volume for the second bound. Here \(R\) is fixed during refinement and only then varied. Equivalently this area bound follows by summing the cube increases of BUILD:14970–14976 with (1691), BUILD:26695–26700. This still allows a physical energy of order \(R\) in (12).

**PROVED frequency consequence.** For \(d(X)=\inf_{M>0}\liminf_{J\to\infty}J^{-1}\#\{j<J:X_j>M\}\), write \(m_j=m_{R_j}\). For each \(M>0\), (10) gives
\[
 \rho_J(((2A_1+1)M,\infty))
 \le 2J^{-1}\#\{j<J:m_j>M\}+J^{-1}+A_2/M .                       \tag{13}
\]
Indeed outside the two adjacent events the positive part must exceed \(M\). The shifted count costs at most one extra endpoint. Take the lower limit **at fixed \(M\)** on both sides, then send \(M\) to infinity. Thus \(d(C)\le 2d(m)\). In particular if \(d(C)=\delta>0\), then for every finite \(M\) the index in (9) exceeds \(M\) on a fraction with lower limit at least \(\delta/2\). On every one of those scales (12) holds at that index. For any smaller fraction this is an eventual assertion, with starting prefix allowed to depend on \(M\). This works for each fixed \(s\) in the stated range.

## A Wilson bound on local measurements of **all** low states

**PROVED below, conditional on (1692) and the signed reflection comparison in BUILD.** The remaining cost in (10) can be restricted further. There is a reason one cannot charge large \(m\) just to many locally distinguishable alternatives. Even though the microscopic number of links in a fixed patch diverges, the following estimate on a *single* bare spatial slice has no cutoff factor.

Take physical \(h\) sufficiently large, a spatial section of shortest side at least \(8h\), and use fine mesh approximations at these fixed sizes. A patch is a spatial cube of side at most \(h/3\) on one slice. Allow **arbitrary bounded real functions** \(f\) of its links. Let \(P_E\) project onto the full positive-transfer spectral span through physical excitation energy \(E\). Its rank is finite at the mesh, with no rank bound assumed in the estimate. Write
\[
                       {\cal T}(f)=P_E f P_E
\]
for compressed multiplication. All constants below are independent of the mesh on sufficiently fine tails, with \(h\) fixed in that passage. The thresholds for fineness can depend on the physical sizes. Compression to a smaller spectral subspace is allowed throughout.

**The local estimate.** For every fixed \(\varepsilon>0\) and every \(z\ge0\) there is a real-linear map \(T_z\) into Hermitian matrices such that
\[
 \begin{split}
 \operatorname{rank}_{\mathbb R} T_z
       &\le \exp(C_\varepsilon h^2+\varepsilon z),\\
 \|{\cal T}-T_z\|_{\infty\to{\rm op}}
       &\le \exp(C_\varepsilon h^2+2hE-z).                         \tag{14}
 \end{split}
\]
The rank refers to dimension of a **space of matrices**, not the ranks of its individual members. The tail for the mesh can be chosen independently of \(z,E\). In particular for every finite observation \(f_i\ge0,\ \sum_i f_i=1\) on the patch,
\[
                    \boxed{\quad
        \sum_i\|P_E f_i P_E\|\le \exp(C h^2+2h E).\quad}            \tag{15}
\]
This includes randomized observations, with no restriction on their number of outcomes. For example, among \(D\) equiprobable unit states in the energy range, the probability of correctly guessing their index from one such observation is bounded by the right side divided by \(D\). Absorb the decision rule into the \(f_i\) and bound each success probability by the operator norm.

### Proof of (14), the reference torus

**CITED.** Use the signed single-mark comparison (2066), BUILD:32251–32262, with the conventions of BUILD:30229–30236,30247–30267,30275–30288. Its reference side is twice the chamber width. This is the version in §550, which explicitly removes the earlier \(h\le B/16\) restriction of §500. It uses (1692). Take chamber widths \(h'\to h\) with the divisibility of §518 (BUILD:30971), and place the slice at a nearest site layer to the center. Use sections with the indicated slot clearances, taking a small slack in the side condition if necessary. The normalized transfer through the marked chamber is
\(e^{-h_-H} f e^{-h_+H}\)
on the positive modes, with \(h_-+h_+=h'\) and each tending to \(h/2\). The half-steps are the spectral ones of BUILD:30247–30251. The two flanks need not be equal. Therefore
\[
 \|{\cal T}(f)\|\le
 e^{C h^2+2h E}
 \left|\int \prod_{\omega\in\{0,1\}^4} f_\omega(x_\omega)
                    F(\mathbf x)\,d\mathbf x\right|^{1/16}.         \tag{16}
\]
Here \(F\) is the joint **probability density** on the sixteen reflected copies of the patch in the ordinary reference torus of side \(2h'\), with product Haar on their separate link lists. \(f_\omega\) is the corresponding reflected reading, and \(f_{\mathbf 0}=f\). Indeed one multiplies the padded norm by at most \(e^{h'E}\) on compression. This use of (2066) is on the original mesh, for signed bounded marks, before passing to any field limit. The patches are separated in each direction where the bits differ. By translating and centering the original chamber there are margins bounded below by a fixed multiple of \(h\).

**PROVED.** For each of the four partitions of these sixteen variables into two halves by a bit, \(F\) has an approximation in \(L^1\) by a sum of \(r\) products across that partition. For every \(\lambda>0\) and \(w\ge0\) we may take
\[
              r\le e^{C_\lambda h^2+\lambda w},\qquad
   \text{error}\ \le e^{C_\lambda h^2-w}.                          \tag{17}
\]
One common mesh tail works for all \(w\). To see this, read the corresponding bit axis as time. Enclose the two groups of patches in two disjoint integer-step slabs with both free gaps of lengths \(d_1,d_2\ge c h\) for an absolute \(c>0\). For example take slabs of widths near \(h/2\) about the two centers. For a bounded function \(A\) of the first group let \(W_A\) be its normalized slab kernel including the two endpoint slices. Define \(W_B\) for the other group. Absolute kernel domination by the free integer-step transfer for \(|A|\le1\) gives \(\|W_A\|\le1\), and the same for \(B\). This follows by taking pointwise absolute values of the two test vectors. No pointwise positivity of a fractional step is needed here.

Expand the two free gaps in a real orthonormal eigenbasis of the symmetric Wilson transfer. If its normalized physical energies on this section are \(e_i\), the integral of \(A B\) is
\[
 \frac{1}{M(2h')}\sum_{i,j}e^{-d_1 e_i-d_2 e_j}
               (W_A)_{ij}(W_B)_{ji}
\]
up to interchanging the gap names. Zero transfer eigenvalues disappear. Each matrix entry is integration against a real signed density in the corresponding group of variables, of \(L^1\) norm at most one. Indeed it is obtained by integrating the two eigenfunctions against the finite Wilson slab measure, and the preceding domination applies to every bounded test. Absolute continuity follows by the original Haar integration. The series thus converges in \(L^1\) as a sum of product densities, and gives \(F\) by testing rectangles.

Cut both energies at \(D/h\). The discarded norm is bounded by
\[
                2 e^{-cD/2} M(c h/2)^2
\]
with the heat sums on spatial side \(2h'\). For any fixed small \(\zeta>0\) the retained number of pairs is at most \(e^{2\zeta D} M(\zeta h)^2\). One can round the comparison times down slightly to grid values. By (1692) these two log heat sums are at most \(C_\zeta h^2\) on the fine tails, since their times and spatial sides are fixed positive multiples of \(h\). Increase the starting \(h\) depending on \(\zeta\) as needed. Take \(D=2w/c\) and then \(\zeta\) sufficiently small for (17). There are only four readings. Nothing requires an estimate of high-energy list convergence uniform in the cutoff \(D\).

### Proof of (14), isolating one patch in \(L^1\)

**PROVED.** Separate approximations across crossing cuts do not automatically give a common expansion. The following sampling argument supplies one. Let \(F_\alpha\) be the approximant for bit \(\alpha\), with rank at most \(r\) and error at most \(d\) as in (17). Use coordinates \(x\) on the zero half and \(y\) on the one half of that cut, so the distinguished patch is always among the \(x\)'s. Take a linearly independent basis \(u_1,\ldots,u_b\) of the functions on the \(y\) side of that expansion, \(b\le r\). If the rank is zero one may include the constant function and take \(r\ge1\). Sample \(b\) points \(Y=(y_1,\ldots,y_b)\) with density proportional to
\[
                        |\det[u_i(y_j)]_{i,j=1}^b|
\]
against product measure. The integral is finite by expansion and positive by linear independence. For instance successively chosen evaluation vectors have positive probability of increasing their span until full rank, since no proper subspace contains the evaluation vector almost surely. Use measurable representatives.

Let \(V_\alpha\) interpolate the \(y\) variable on this basis from the sampled sections. Explicitly
\[
 (V_\alpha f)(x,y)=\sum_{j=1}^b f(x,y_j)
       \frac{\det[u_i(y_k)]_{y_j\ {\rm replaced\ by}\ y}}
            {\det[u_i(y_k)]}.
\]
This fixes \(F_\alpha\) almost surely. For every fixed integrable \(f\),
\[
                 {\mathbb E}\|V_\alpha f\|_1\le b\|f\|_1 .
\]
Indeed the denominator cancels the sampling weight. In the \(j\)-th term the replacement determinant integrated in \(y\) and the other \(b-1\) points costs the normalizer, independently of \(y_j\). Restricting to nonsingular tuples only reduces this upper bound. Fubini justifies the sampled sections without any boundedness assumption on the basis.

Use independent samples for the four operators. Telescope \(I-V_1 V_2 V_3 V_4\) as a sum of \(V_1\cdots V_{\alpha-1}(I-V_\alpha)\). By the last bound and reproduction of the respective \(F_\alpha\), the expected error on \(F\) is at most
\[
                (1+r+r^2+r^3)(1+r)d .
\]
For a fixed realization with at most twice this bound, the result \(V_1 V_2 V_3 V_4 F\) separates the distinguished patch from **all** others with rank at most \(r^4\). In expanding any term, all interpolation multipliers depend on variables other than the distinguished one. Every one of the other fifteen variables is set to a sampled value at least once before the evaluation of \(F\). Repeated replacements use the corresponding sampled values. The resulting sections and products are integrable for almost all the samples, by the same iterated absolute estimates term by term. In particular we can take the finitely many distinguished functions to be \(L^1\) densities. This construction would not follow by pretending the four cuts independent in the original law.

Consequently for any \(\lambda>0\) sufficiently small there is a subspace of at most \(e^{C_\lambda h^2+4\lambda w}\) linear tests of the distinguished mark such that for \(\|f\|_\infty\le1\) annihilated by them,
\[
       \|{\cal T}(f)\|
          \le \exp\!\left(C_\lambda h^2+2hE
                            -(1-4\lambda) w/16\right).              \tag{18}
\]
Indeed the integral in (16) of the approximant vanishes just from that one copy of the mark. All the other factors are bounded by one, so the \(L^1\) error applies directly.

### Proof of (14) and (15), linear maps and sums

**PROVED.** The quotient of the real \(L^\infty\) by the common null space in (18) has dimension \(n\le e^{C_\lambda h^2+4\lambda w}\). Choose a basis in the unit ball maximizing the absolute determinant in fixed coordinates. Each coordinate functional in this basis has norm at most one by replacement of its column. Lift each basis vector to a function of norm at most two. The resulting linear lift composed with the quotient is a map \(U\) of norm at most \(2n\), with \(f-U f\) annihilated by the tests. Use the zero map for dimension zero. Now \({\cal T}U\) has rank at most \(n\), and (18) times \(1+2n\) bounds the error. Taking \(w=32z\) and \(\lambda\) sufficiently small that
\[
       128\lambda\le\varepsilon,\qquad
       32\big((1-4\lambda)/16-4\lambda\big)\ge1
\]
proves (14). The constant \(C_\varepsilon\) and the starting \(h\) can increase when \(\varepsilon\) decreases.

A real map \(S\) of rank \(n\) satisfies
\[
                      \sum_i\|S f_i\|\le n\|S\|
\]
for the observations of (15). In the determinant basis of its range each coordinate has summed absolute values at most \(\|S\|\) by testing the signed sum of the \(f_i\), whose sup norm is at most one. Use (14) with \(\varepsilon<1\), write \({\cal T}=T_0+\sum_{k\ge0}(T_{k+1}-T_k)\), and apply this rank bound to every term. The ranks of differences are bounded by the two ranks added together, and their norms by the two errors added together. The series costs at most \(e^{C h^2+2hE}\sum_{k\ge0}e^{-(1-\varepsilon)k}\) up to a constant, including \(T_0\) by \(\|{\cal T}\|\le1\). Absorb the finite constant into \(C\). This proves (15).

## Consequence on the crowded bands

**PROVED under the same upstream inputs.** Fix \(s,\theta,\gamma\) as in (9),(12). There are \(c_0,c_1,c_2>0\) and a finite starting index \(m_0\) such that the following holds whenever \(R\) is sufficiently large and \(m=m_R\ge m_0\). Write \(N_-=N_R([0,\theta m])\).

* Take the single exact zero-momentum interval \(I\) of (12). On arbitrarily fine representatives at this fixed shape one can use the corresponding **bare** zero-momentum positions in an interval enlarged by at most \(e^{-\gamma m}/R\) on either side in physical energy. There is a subspace \({\cal C}\) of their span of dimension at least \(e^{c_1 m}N_-\).
* Let \(\nu\) be the bare slice probability law of the normalized projection onto \({\cal C}\), i.e. the uniform density matrix there. For **every** spatial cube of side \(\le c_0\sqrt m\), and every function \(f\) of its original slice links of pointwise operator norm \(\le1\), even with values in complex matrices of any fixed finite size, one has
\[
 \boxed{\displaystyle
 \big\|(P_{\cal C}\otimes 1)f(P_{\cal C}\otimes 1)
          -P_{\cal C}\otimes\textstyle\int f\,d\nu\big\|
                      \le e^{-c_2 m}.}                             \tag{19}
\]
  The space is common to all these tests and all locations. In particular all its unit vectors have patch probability laws within \(e^{-c_2 m}\) of the same law in total variation. No comparison with the vacuum is asserted. The space need not be invariant under \(H\). The containing spectral interval has width at most \(3e^{-\gamma m}/R\).

The length units are the fixed physical units of BUILD. Equivalently \(c_0\) in this statement carries a length unit. The side grows without bound even if \(m\) grows arbitrarily slowly. The exponent and the lengths are determined before returning to the fine representatives, with no joint rate in \(m\) and the cutoff.

### Three details in the proof

**PROVED, matrix errors.** For (14) take \(0<\varepsilon<1\). The error after truncation at integer \(z\ge0\), applied entrywise to a matrix test, is bounded on the tensor product by
\[
                 \exp(C'_\varepsilon h^2+2hE-(1-\varepsilon)z)
                  \sup_x\|f(x)\| .                                \tag{20}
\]
Indeed for a real map \(S\) of rank \(n\) into Hermitian matrices use the same determinant basis of its range. Each real coordinate functional has norm at most \(\|S\|\). Its complex-linear extension has that same norm on complex scalar functions, by rotating the value to be real and taking the real part of the test. Its entrywise application to \(f\) has the same bound by pairing with two unit vectors in the external matrix space. Summing the \(n\) tensor terms gives \(n\|S\|\sup_x\|f(x)\|\). Apply this to the successive differences in (14) and sum as for (15), starting at \(z\). The constants do not depend on either Hilbert space dimension. This controls simultaneous arbitrary bounded readings, not just a fixed finite set of observables.

**PROVED, scalar compression in finite dimension.** On a complex space of dimension \(D\), any real space of \(n\) Hermitian matrices has a simultaneous scalar compression of dimension at least \(D/(n+1)^3\). First take orthonormal vectors greedily, each orthogonal to all earlier ones and to their images by a basis of the given matrices. Each choice excludes at most \(n+1\) dimensions, so there are \(L\ge D/(n+1)\) vectors. The compressed matrices on their span are diagonal. Their joint diagonals are \(L\) points of \(\mathbb R^n\).

There is a point common to the convex hulls remaining after *any* deletion of fewer than \(L/(n+1)\) indices. Every \(n+1\) or fewer of these hulls intersect since their deletions do not cover the list. For completeness, in a minimal family of convex sets with empty intersection pick a witness in all but each one in turn. If there are more than \(n+1\) witnesses, an affine dependence, split into positive and negative weights and normalized, gives a common point of the hulls of two disjoint witness lists. For each set one of those lists is wholly in that set, a contradiction. This proves the intersection assertion. Represent the common point using at most \(n+1\) of the remaining points, since an affine dependence among any larger set of positive weights allows one weight to be reduced to zero while preserving the convex combination. Remove those indices and repeat while the deletion threshold has not been reached. This gives at least \(L/(n+1)^2\) disjoint representations. The vectors with the square roots of the respective coefficients on the indicated orthonormal vectors now have the desired scalar compression. This proves the dimension claim including integer rounding.

**PROVED, the application.** Put \(d=s(1-\theta)-\gamma>0\). From (12) the number of positions selected is \(D\ge (1-e^{-s})e^{d m} N_-/2\). Their labels and multiplicities transfer at fixed physical lengths by (1082), including the separated-cluster assertion and the bounded-energy label compactness in BUILD:17755–17774,18024. To see the precision needed, take the finitely many distinct energies contributing to \(I\), surround each by a disjoint interval with endpoints off the spectrum and with the prescribed enlargement, and retain the zero labels. This only needs eventual convergence at fixed \(R,m\). One can take the spatial grid sides in exact ratios. In a two-stage representative the assertion means cofinally late tuning periods and arbitrarily fine refinements there, or the common realizing diagonal. There is no need to transfer a discontinuous bin boundary or to identify a specific vector in a degenerate eigenspace.

Use (14),(20) on the selected span, with \(E=(m+2)/R\), \(h=\alpha\sqrt m\) and \(z=\lceil b m\rceil\). First fix \(\varepsilon<1/2\), then take \(b>0\) so small that \(3\varepsilon b<d/4\). By \(m\le K_s R^2\), we can choose \(\alpha>0\) so small that \(8h<R\) with slack, \(3 C_\varepsilon h^2<dm/4\), and
\[
                 C'_\varepsilon h^2+2h E
                          < (1-\varepsilon)b m/2
\]
for all large \(m\). Indeed \(hE/m\le\alpha\sqrt{K_s}(1+2/m)\). The fixed lower bound on \(h\) holds once \(m_0\) is large enough.

Use the scalar compression on the range of the approximating map for one patch of maximal allowed side, compressing first to the selected span. The loss in log dimension is at most \(3\log(1+\exp(C_\varepsilon h^2+\varepsilon z))\le dm/2+O(1)\). The remaining dimension is at least \(e^{c_1m}N_-\) with any fixed \(0<c_1<d/2\) and large enough \(m_0\). On the resulting space the approximate map is scalar on all real tests and thus tensor-scalar on matrix tests. By (20) replacing the scalar by the normalized partial trace of the actual compression costs at most a second copy of the same error, since normalized partial trace is contractive in operator norm by averaging diagonal blocks. This is (19) at the chosen location. Every vector in the space is exactly translation invariant on the grid. Translation of that one patch therefore gives the same conclusion everywhere, with smaller patches included by restriction. Use \(c_0<\alpha/3\) to leave room for rounding. This proves (19).

**Scope.** The measurement estimate is for ordinary multiplication by slice functions. It gives no such conclusion for arbitrary operators on the Hilbert space of a patch, nor for simultaneous readings of a cover of the entire slice. Large families of almost indistinguishable states on small sets can be separated by joint observations. The ground sector need not share their statistics. No exclusion of these spaces in the Wilson theory follows from the dimension argument.

## The pressure cost at fixed energy densities

**PROVED, with the array estimate proved below.** There is a version in which the energy range is prescribed in advance, the denominator includes **every momentum**, and the spatial cubes themselves open to infinity. This gives both directions of the frequency comparison. It removes the dependence of the test on the location of the maximizing band in (9).

Here are the quantifiers. For \(t=t_i\) fixed and a physical spatial cube of side \(L\) write
\[
 V=L^3,\qquad \Lambda=V/t^3,\qquad e_t=t^{-4}.
\]
Use common refining limits at the fixed physical sizes throughout. Define
\[
 N_-(L,t)=\#\{E\le V e_t/64\}
\]
on the full list, including the ground. Consider only **zero spatial momentum** and only
\[
         V e_t/32\le E\le 2V e_t .
\]
One is allowed to choose **one** interval \(I\) here of physical energy width at most \(t^{-1}e^{-\Lambda}\). First let \(D_{\rm all}(L,t)\) be the maximum of \(N_0(I)\), where \(N_0\) counts exactly those zero-momentum positions without any further restriction. These are finite counts and the maximum exists, with zero allowed.

For the more restrictive \(D_{\rm loc}(L,t)\), count instead the largest dimension of a subspace of the chosen positions having property (20a) below on fine representatives. More precisely, use the corresponding mesh spectral clusters of those positions, at exact zero label. Allow degeneracies in full, with mesh energy enlargement of at most \(t^{-1}e^{-\Lambda}\) on each side and dimension capped at the selected limiting count. Require existence eventually at fixed \(L,t\) along the common realizing diagonal. A choice of subspace may depend on the mesh. This formulation does not require a limiting bare-link algebra or a choice of microscopic eigenvectors stable across cutoffs. The integer maximum over attainable dimensions, including zero, makes sense. One can take \(L\) through any fixed common sequence of expanding cubes for (3459).

Choose once a sufficiently large physical \(h_0\), and \(t_*\ge h_0\) sufficiently large. For each of the two chamber widths \(h=h_0,t\), take \(p=2\lfloor L/(4h)\rfloor\) slots per axis on the spatial cube, using a centered chamber of width \(h\) in each slot and a central slice patch of side at most \(h/3\) per product of slots. Use near-grid versions as in (16), with the same intervals for a given axial slot. For fixed \(h,t\) let \(L\) be sufficiently large. Any of the following collections is allowed.
* At \(h_0\), choose **any** subset of at most \(\lfloor\Lambda\rfloor\) of the \(p^3\) patches.
* At \(h=t\), choose **any** subset of at most \(\lfloor\Lambda/t^2\rfloor\) patches, in particular a single such patch on the spatial tail.

Include every common grid translate of each chosen collection. The property defining \(D_{\rm loc}\) is that on **one subspace** \({\cal C}\), simultaneously for both grids and all these collections,
\[
   \left\|(P_{\cal C}\otimes 1) f(P_{\cal C}\otimes 1)
             -P_{\cal C}\otimes\textstyle\int f\,d\nu_{\cal C}\right\|
               \le e^{-\Lambda}                                    \tag{20a}
\]
for all bounded matrix tests of pointwise norm \(\le1\) on the **union** of the selected patches. As in (19), \(\nu_{\cal C}\) is the normalized projection's slice law. The choice of \(t^{-2}\) in the second budget uses the fixed physical units. Either number of observations grows proportionally to volume at fixed \(t\). The first budget allows one fixed-size patch per thermal volume in total. A joint test need not factor.

For \(u={\rm loc},{\rm all}\) use
\[
     Y_i^u=\liminf_{L\to\infty}
           \frac1{\Lambda}\log\!\left(1+\frac{D_u(L,t_i)}{N_-(L,t_i)}\right).
\]
The same conclusions below hold with spatial upper limits. These are logarithms of **relative** dimensions per thermal volume.

**The bounds.** There are finite constants independent of \(i\) such that
\[
 \begin{split}
   &0\le Y_i^{\rm loc}\le Y_i^{\rm all}\le P_i+2,\qquad
                  Y_i^{\rm all}-Y_i^{\rm loc}\le K,\qquad
                  Y_i^{\rm all}\le K' t_i,\\
   &\boxed{\qquad d(Y^{\rm loc})=d(Y^{\rm all})
                    \ \le\ d(C)\ \le\ 3\,d(Y^{\rm loc}).\qquad}   \tag{21}
 \end{split}
\]
In particular, one finite additive allowance per thermal volume pays for imposing (20a), including the choice of subspace common to all outcomes, matrix sizes and subsets. Thus **ordinary locally resolvable information on these arrays cannot by itself account for failure of (A)**. This is a bound on the original Wilson lists. No modified dynamics was used.

### Proof of the pressure comparison in (21)

**PROVED.** First \(D_{\rm all}\le e^{2\Lambda}\operatorname{Tr}e^{-tH_L}\), \(N_-\ge1\). This gives the first upper bound by (3459). Using instead inverse time \(t^2\) in the same fixed length units gives the upper bound
\[
              2t+t^3 F(t^2)=O(t),\qquad F(u)=u p_1(u).
\]
Here \(F(u)=O(1/u)\) by (1689). This second bound still diverges. The additive comparison of the two \(Y\)'s will follow from the array proof.

At fixed \(u\) in range the zero-sector log heat sum divided by \(V\) tends to exactly \(F(u)\). To verify this, on the spatial cube (3) bounds all three labels in sup norm by \(C(LE+L^2)\) for large \(L\), since \(\kappa(\delta_0L;L,L)\le C L\) by (1691). Apply (4) here as well. For fixed \(\xi>0\), summing the bound
\[
 M_{L,k}^{\rm cube}(u+\xi)
 \le M_{L,0}^{\rm cube}(u)
      \exp[-\xi(\|k\|_\infty/(C L)-L)_+]
\]
costs only a polynomial in \(L\). In this formula the argument is **physical time**. Count the cube of radius \(2CL^2\), then sum the geometric tails in three coordinates, using that the maximum dominates a third of the sum. Therefore the lower limit at zero momentum is at least \(F(u+\xi)\), the upper limit at most \(F(u)\). The finite log heat sums per volume are convex and nonincreasing. Their finite limiting function \(F\) is convex, hence continuous in the open range by secants. Let \(\xi\downarrow0\).

Take a fixed differentiability point \(u\) of \(F\) and put \(e=-F'(u)>0\). Under the zero-momentum Gibbs weights at \(u\), \(E/V\) lies in \([3e/4,5e/4]\) with probability tending to one. Indeed for the upper tail use \(\exp(\xi E)\) and Markov's inequality. The log probability divided by \(V\) has upper limit at most
\[
           F(u-\xi)-F(u)-5\xi e/4<0
\]
for small positive \(\xi\). For the lower tail the bound is \(F(u+\xi)-F(u)+3\xi e/4<0\). Only fixed real times in the common extraction occur. Thus the log count in the interval is at least
\[
                     V(F(u)+3ue/4-o(1)).                          \tag{22}
\]
This step uses full spatial opening at fixed time, with no equivalence-of-ensembles assumption.

For every \(j\) use \(u_j=\alpha t_j\) with **one** \(\alpha\in(1/2,1)\) making all the \(u_j\) differentiability points. Convexity leaves only countably many exceptions by the disjoint open intervals between left and right slopes. We can equivalently make the common selection for all fixed times first by compact convergence. This choice does not move \(t_*\). At any differentiability point,
\[
      e(u)=-F'(u)\ge F(u)/u=p_1(u),\qquad
      e(u)\le 2F(u/2)/u .                                          \tag{23}
\]
The first follows by differentiating the nonincreasing \(uF(u)\), the second by a secant. In particular \(e(u_j)\to0\). For \(v\ge2u\) at these points, the same two inequalities give
\[
                    e(v)\le 4(u/v)^2 e(u).                         \tag{24}
\]
Indeed \(F(v/2)\le(2u/v)F(u)\).

For all sufficiently late \(j\) with \(P_j>1\), choose the unique \(i\ge0\) such that
\[
                    e_{t_i}/16 < e(u_j)\le e_{t_i}.
\]
Then \(i\le j\) since \(e(u_j)\ge p_1(t_j)>e_{t_j}\). Each \(i\) occurs for at most three different \(j\)'s, because separation by at least three indices gives a factor at most \(1/16\) in (24), and the lower end of the interval is open.

For this \(i\), abbreviate \(t=t_i,\ u=u_j,\ e=e(u_j)\). The interval in (22) lies inside the allowed range. Partition it into intervals of width at most \(e^{-\Lambda}/t\), using at most \(1+V e t e^\Lambda\) pieces up to an inessential extra endpoint. Thus the best piece costs at most \(\Lambda+o(V)\) in log count at this fixed \(t,u\). The denominator with all momenta has log at most
\[
                    V(F(u)+u e_t/64+o(1))
\]
by using the full trace at \(u\). Since \(e_t/64<e/4\), this proves
\[
               Y_i^{\rm all}\ge t_i^3 u_j e(u_j)/2 -1
                                     \ge c P_j^{1/4}-1 .           \tag{25}
\]
For the last inequality, \(t_i^3 e^{3/4}>16^{-3/4}\) and \(u_j e^{1/4}\ge\alpha P_j^{1/4}\). All inequalities giving (25) hold on the whole spatial tail at the two fixed times. There is no need for derivative convergence of finite-volume lists.

By the additive estimate below we may replace \(Y^{\rm all}\) by \(Y^{\rm loc}\) at cost \(K\). For any sufficiently large fixed \(M\), a \(C_j>M\) after the fixed initial segment therefore maps to
\[
              i\le j,\qquad Y_i^{\rm loc}>c(M/2)^{1/4}-1-K.
\]
Each image is counted at most three times. This bounds the count on **every prefix** by three times the corresponding \(Y^{\rm loc}\) count on that prefix plus a fixed endpoint cost. Take the lower limit at fixed \(M\), then let \(M\to\infty\). Conversely \(Y_i^{\rm all}\le P_i+2\le C_i+2\). This proves the frequency statements once the additive cost has been verified. In particular the proof never assumes a common subsequence of good prefixes at different ceilings.

### Joint observations on the arrays

**PROVED.** Work again at the mesh. Use \(k\ge1\) selected patches at one of the two widths \(h\) at a time. Write \(r(f)\) for the sixteenth root in (16) on the corresponding single reference patch. The signed product form of (2066) gives, on any span through energy \(E\), with projection \(P\),
\[
           \left\|P\left(\prod_{\alpha=1}^k f_\alpha\right)P\right\|
           \le e^{C k h^2+2h E}\prod_{\alpha=1}^k r(f_\alpha).      \tag{26}
\]
Only one pair of temporal flanks was removed. A direct application of (26) to a sum of products with large coefficients could lose all uniformity in the mesh. Here are the details for avoiding that loss.

For each patch and every integer \(n\ge0\), the proof preceding (18) supplies a finite list of scalar integrals against real \(L^1\) densities. We may take at most \(e^{Ch^2+n/4}\) such tests so that on their common kernel
\[
                    r(f)\le e^{Ch^2-4n}\|f\|_\infty .
\]
Indeed before applying (16) the sixteenth root error is at most \(e^{C_\lambda h^2-(1-4\lambda)w/16}\). Use \(w=128 n\) and sufficiently small fixed \(\lambda\). Include all previous lists through \(n\) to make the kernels nested, absorbing the geometric factor in \(C\). Use a lift \(U_n\) of the resulting quotient as for (18), with \(U_{-1}=0\). The functions in the range of \(S_n=U_n-U_{n-1}\) lie in the preceding common kernel for \(n>0\). Take a determinant basis of the range with sup norms at most one. Thus
\[
 S_n f=\sum_a \ell_{na}(f)v_{na},\qquad
 \#\{a\},\ \|\ell_{na}\|\le e^{Ch^2+n/4},\qquad
 r(v_{na})\le e^{Ch^2-4n}.
\]
The constant absorbs the step from \(n-1\) to \(n\), and the bound at zero uses \(r(v)\le\|v\|_\infty\). Each \(\ell_{na}\) is a linear combination of the integrating tests since \(U_n,U_{n-1}\) factor through them. Thus these are genuinely \(L^1\) functionals, not arbitrary dual elements of \(L^\infty\).

For a joint test \(f\) on the \(k\) patches, use the expansion with products of the \(\ell_{n_\alpha a_\alpha}\) applied as product integrals to \(f\), and coefficient matrices
\[
                P\left(\prod_\alpha v_{n_\alpha a_\alpha}\right)P .
\]
Scale each product functional to norm at most one and incorporate the factors in its matrix. For fixed \(\mathbf n\), (26) bounds the sum of operator norms of the coefficient matrices by
\[
                \exp(Ch^2 k+2hE-3\textstyle\sum_\alpha n_\alpha).
\]
Indeed the number and the norms of the functionals together contribute at most \(\exp(Ch^2 k+\sum n_\alpha/2)\) before the decay in \(r\). This is absolutely summable. For product tests the sum equals compressed multiplication. To check this, first replace each factor by \(U_n f_\alpha\), one axis of the product at a time. The remainder \(f_\alpha-U_n f_\alpha\) has sup norm at most \((1+2e^{Ch^2+n/4})\|f_\alpha\|_\infty\) and lies in the \(n\)-th kernel. For any fixed other factors the error tends to zero by (26). Take the limits successively, justified by absolute summability of the multiple series. For general tests each matrix entry of the expansion is a finite signed measure with an \(L^1\) density by the same summability. The actual compressed multiplication also has this property by Haar integration of pairs of vectors. Agreement on product indicators gives agreement on the product sigma field by uniqueness of finite measures. Complex and matrix tests follow entrywise, with dimension-free norm estimates since integration against a density of \(L^1\) norm at most one is contractive on matrix tests.

In particular truncating at \(\sum n_\alpha\le z\) gives a linear combination of Hermitian matrices with
\[
 \begin{array}{ll}
 \text{number of matrices} &\le e^{C k h^2+2z},\\
 \text{sum of their norms} &\le e^{C k h^2+2hE},\\
 \text{error on matrix tests of norm at most one}
                   &\le e^{C k h^2+2hE-2z}.
 \end{array}                                                       \tag{27}
\]
For the number use \({\bf1}_{\sum n_\alpha\le z}\le e^{2z-2\sum n_\alpha}\). For the error retain \(e^{-\sum n_\alpha}\) to sum after extracting \(e^{-2z}\). The geometric factors to the \(k\)-th power are absorbed in \(e^{Ckh^2}\). All constants are uniform in the subset, the mark, and the number of links per patch, and \(h_0\) can be taken above the fixed starting threshold. At the spatial tail the slot condition and side margins of BUILD:32251–32262 hold. In particular dividing into real slots first and then choosing the same centered interval in each slot of an axis permits the prescribed mesh rounding.

### Simultaneous compression with an exponential number of choices

**PROVED.** We use the following finite-dimensional estimate, giving its proof to account for the size of the family. Suppose \(N\) Hermitian contractions act on a complex space of dimension \(D\). For \(0<\delta<1\) there is a subspace of dimension at least \(c D\delta^2\) on which each is within \(\delta\) of its normalized trace times the identity, provided
\[
                     \log(2N)+1\le c' D\delta^2
\]
for sufficiently small absolute \(c,c'>0\). For a uniform complex unit vector, the squared coordinates in an eigenbasis have law \(X_l/\sum X_l\) for independent mean-one exponentials \(X_l\), by normalizing independent complex Gaussians in polar coordinates. For \(|a_l|\le2\) and small real \(r\),
\[
   \log {\mathbb E}\exp\left(r\sum_l a_l(X_l-1)\right)
       =\sum_l[-r a_l-\log(1-r a_l)]\le C D r^2
\]
by the Taylor series on \(|r a_l|\le1/2\). The probability of \(\sum X_l<D/2\) is at most \(e^{-cD}\) by a fixed negative \(r\). Use eigenvalues minus their mean for \(a_l\) and \(r\) of either sign proportional to \(\delta\) to bound deviations of the quadratic form by more than \(\delta/2\) with probability at most \(C e^{-cD\delta^2}\). A random orthonormal frame of \(d\) columns sends each fixed unit input to a uniform vector, by unitary invariance. On its input sphere take a \(1/4\)-net of size at most \(9^{2d}\), by packing disjoint balls of radius \(1/8\) in the ball of radius \(9/8\). The supremum of absolute Hermitian quadratic forms is at most twice the supremum on this net by the norm inequality on replacing each vector. Union over the net and the \(N\) matrices has probability below one with \(d=\lfloor c''D\delta^2\rfloor\) for small \(c'',c'\), absorbing the rounding into \(c\). This is an existence proof, with no numerical sampling.

### Cost of imposing (20a)

**PROVED.** At fixed \(t\) and large \(L\), select the positions attaining \(D=D_{\rm all}(L,t)\). If \(D>0\), retain all those positions in their mesh clusters at the prescribed precision just as for (19). This uses exactly zero momentum. On the selected span one can take \(E\le 3V/t^4\) eventually. For each of the two grids,
\[
                      k h^2\le C\Lambda,\qquad 2hE\le6\Lambda ,
\]
where \(C\) may depend on \(h_0\). Choose \(z=A\Lambda\) in (27), with fixed \(A\) large enough. Each error is at most \(e^{-3\Lambda}\), and the number and sum of norms for each subset are at most \(e^{B\Lambda}\) for some fixed \(B\). At most \(2^{p^3}\) subsets occur for each grid. Hence for all subsets on both grids combined the logarithm of the number of coefficient matrices is at most \(C V+B\Lambda+O(1)\). Common translations introduce **no more matrices** after compression to zero momentum. Individual coefficient norms need only be paid within each subset. The empty subset contributes just constants.

Use the finite-dimensional estimate on the nonzero matrices divided by their norms, with \(\delta=e^{-(B+3)\Lambda}\). For \(D\ge e^{K_0\Lambda}\) with \(K_0>2(B+3)\) fixed sufficiently large, its condition holds on the spatial tail, because at fixed \(t\), \(V=t^3\Lambda\) and \(D\delta^2\) grows exponentially in \(\Lambda\). This is the point of taking the spatial limit first at each \(t\). It gives dimension at least \(D e^{-K_1\Lambda}\), with \(K_1\) fixed, for a common space. On each collection the sum of the approximation errors against matrix inputs is at most \(\delta e^{B\Lambda}+e^{-3\Lambda}\) before replacing the scalar by the normalized partial trace on that space. That replacement at most doubles the error as in (19), giving (20a) for large \(L\). The construction works for every sufficiently fine mesh at fixed \(t,L\), and the required dimension can be rounded down with a fixed enlargement of \(K_1\).

If \(D< e^{K_0\Lambda}\), the contribution of \(\Lambda^{-1}\log(1+D/N_-)\) is already bounded by \(K_0+o(1)\). Otherwise \(D\le e^{K_1\Lambda}D_{\rm loc}\). Thus in both cases the difference of the two normalized logarithms lies in \([0,K]\) on the spatial tail, for a constant independent of \(t\). This proves the additive claim of (21) for either limit and completes its proof.

**PROVED additional interpretation.** The estimate from (26)–(27) without truncation bounds the sum of operator norms of all outcomes of any one joint measurement of the selected links by \(e^{C k h^2+2hE}\), exactly as in (15). Indeed the sum of absolute values of the outcomes under each product functional of norm at most one is at most one. At the prescribed energy densities the cost in log units is \(O(\Lambda)\). For a family with \(\log D/\Lambda\) diverging this allows an exponentially small success probability for every such measurement. The common-space assertion is stronger in a different respect, giving uniform near-equality of readings for arbitrary superpositions on a single selected subspace.

## Direct estimate on the information discarded from the two Wilson slices

**PROVED below, conditional on the indicated local construction estimates.** There is a reduction at *one fixed physical resolution*, without a smallness hypothesis on the long-distance correlations. Unlike a total-variation approximation to the law of two whole layers, the estimate survives the spatial limit even if the error in TV for those layers is one. It also permits a finite alphabet for each fixed physical time.

For the proof use any sufficiently large reference \(t_*\) a multiple of four in the construction units and spatial sides \(L\) tending to infinity through multiples of four. This supplies alignment down to every level, even bare periods, opposite slices, and the same parameters on doubling. Below I give the comparison for an arbitrary fixed reference length. There is no selection of a reference depending on the cutoff. Set \(t=t_j\) and use the ordinary torus of time \(t\), with full bare spatial slices \(X,Y\) at times zero and \(t/2\). Denote their mutual information by \(I(X:Y)\), with natural logarithms. Use the joint random local readings of BUILD on this very law. No randomization is applied to the action or included in the partition function.

Fix **one** sufficiently high finite level \(m\). Given any fixed \(a>0\), take the two level-\(m\) lists of all bonds based within \(w(t)=A\log t\) of the respective times, denoted by \(B_1,B_2\), for all sufficiently large \(t\). Here \(A<\infty\) is fixed, depending on \(a,m\) and the upstream constants. Write \(B'_1,B'_2\) for the lists rounded separately, with the partition of the group specified below. In particular the partition is independent of \(L,N\), and the alphabet size per bond is polynomial in \(t\). Then, with \(V=L^3\), \(\Lambda=V/t^3\),
\[
 \boxed{\displaystyle
 I(X:Y)\le I(B'_1:B'_2)+C_a V t^{-3-a},\qquad
 I(B'_1:B'_2)\le 2\log M_L(t/4).}                               \tag{28}
\]
Here \(M_L\) is the **full normalized bare** heat sum at this mesh. The bounds hold before opening space and uniformly for sufficiently fine meshes. For the second inequality one can equally use the unrounded lists. In the first inequality the bands have slightly more time extent than the slices. There is no reverse data-processing claim from the slices to the bands.

### From the four-copy affinity to information

**PROVED.** In this paragraph use the symmetric normalized transfer \(K_v\) through physical time \(v\). At grid times it is an integral kernel, \(M_L(v)=\operatorname{Tr} K_v\). The joint density of the two slices is \(p(x,y)=K_{t/2}(x,y)^2/M_L(t)\). Define
\[
 {\cal A}(p)=\int\sqrt{p(x,y)p(x',y)p(x,y')p(x',y')}.
\]
All variables in this integral use their base measures. Ordinary kernel composition gives \({\cal A}=M_L(2t)/M_L(t)^2\), recovering FR62 (1). Put \(f=p/(p_Xp_Y)\). The integral is the mean under **two independent copies of the joint law** of
\[
           \sqrt{\frac{f(x',y) f(x,y')}{f(x,y) f(x',y')}}.
\]
Direct Jensen on this last formula would bring in the reverse divergence. Instead, for fixed \(x,x'\) put \(q_x=p(\,\cdot\,|x)\). The affinity is the mean square under \(p_X\otimes p_X\) of \(\int\sqrt{q_x q_{x'}}\). It is at least the square of the mean. That mean is \(\int(\int\sqrt{q_x(y)}\,dp_X(x))^2\,dy\). Pair the inner average with \(\sqrt{p_Y}\) by Cauchy–Schwarz. It follows that \({\cal A}\) is at least \(({\mathbb E}_p f^{-1/2})^4\), hence
\[
           2\log M_L(t)-\log M_L(2t)\le 2 I(X:Y).                  \tag{29}
\]
This rederives the information bound used in the plan. The loss I will estimate concerns the information on the right. No subtraction of a TV error from an exponentially small affinity will be used.

### The cost of an entire discarded level

**CITED, conditional.** Use BUILD:8087–8093,8108–8114,8420–8425 for \(d_i,b_i\), the positive kernels and their ranges, BUILD:8257,8907–8914,8936 for the tree coordinates and the joint law on changed rectangles, BUILD:16157–16170,16185–16199,16210–16212,18381–18393 for (1126) including the shorter distances and arbitrary prescribed individual pins at the next finer level. Use the one-coordinate **log density** estimate in the proof of (546), BUILD:9083–9091. These are needed on the aligned rectangles of §212 at zero offset. In particular, I use the local comparison for the parameters of a fixed supplied \(Q\) as specified there, not an arbitrary solution of a flow equation on the changed rectangle. These estimates are additional named upstream hypotheses of (28).

**PROVED from those inputs.** Index a step by its **input** \(i\), from \(U_i\) to \(U_{i-1}\). Thus \(i=m+1,\ldots,N\). Take the exponent \(\delta>0\) of (1126), decreased if necessary as allowed by its proof, and use the distance
\[
                   s_i=H\, d_{i-1}^{-\delta/2}\log t .
\]
Here \(H\) is a constant to be chosen large. Take \(m\) sufficiently high. These distances pay for the small-cell version of (1126), since \(d_{i-1}^\delta s_i=H d_{i-1}^{\delta/2}\log t\) dominates both a large constant and a large multiple of \(\log d_{i-1}\). The physical block diameters and restoration margins are \(o(d_{i-1}^{-\delta/2})\) by the ranges in §212. The distances sum to \(O(H\log t)\), since \(d_i/d_{i-1}\ge3\).

Start with the two full slices on level \(N\). At each step enclose each input list in the list of its tree coordinates including all needed gauges, with a one-block enlargement for restoration. Use no tag as a pin. Take as the output list on its side all bonds of \(U_{i-1}\) in a band widened by \(10s_i\) from the old half-width. Thus every input tree coordinate is covered with its \(s_i\)-neighborhood of outputs, allowing also the small-cell cover and changes of centers. Denote the two enlarged tree lists by \(D_1,D_2\), the two new bands by \(F_1,F_2\), locally in this step. The final bands fit inside \(B_1,B_2\) for sufficiently large fixed \(A\). For large \(t\) all the opposite lists are remote by more than every distance needed. This choice works simultaneously in the spatial tail \(L\ge t\).

By appending the outputs to the enlarged inputs and applying the chain rule,
\[
 I(\text{input 1}:\text{input 2})\le I(F_1:F_2)
       + I(D_1:D_2,F_2\mid F_1)+ I(D_2:D_1,F_1\mid F_2).           \tag{30}
\]
Indeed expanding the augmented information counts the term \(I(D_1:D_2\mid F_1,F_2)\) just once, whereas the right side counts it twice. Use the chain rule on each first argument in the last two terms, in a predetermined order. In each summand for one coordinate \(Z\), condition on its own output band and the earlier tree coordinates on its own side as pins. The two distributions of \(Z\), with and without the opposite lists given, then have mean TV distance at most
\[
                C\exp(-c H d_{i-1}^{\delta/2}\log t).              \tag{31}
\]
Indeed (1126) gives a common kernel without the opposite lists. Conditional expectation and the triangle inequality cost at most a factor two. One can use a fixed number of small cells for the coordinate, shrinking \(s_i\) by a fixed factor for clearance. No adaptive choice of a favorable pin pattern has been made.

The conditional densities in this comparison have absolute log at most \(b_i^2\) with respect to one probability Haar, by the local proof of (546). That proof permits the present lists because it first conditions on all other tree variables and the observed coarser bonds, then integrates to sublists. Only **two adjacent levels** enter, and the tags were integrated out. In particular, the estimate is independent of the number of pinned links and does not put the *bare* value \(b_N\) on a coarse coordinate. For densities \(p,q\) so bounded,
\[
 D(p\Vert q)\le D(p\Vert q)+D(q\Vert p)
      =\int(p-q)\log(p/q)\le 4b_i^2\,d_{\rm TV}(p,q).
\]
There are at most \(C V(1+H\log t)(1+d_i)^4\) such coordinates on each side at step \(i\). The number comes from the band thickness and three spatial lengths, with a bounded multiple for tree restoration. Therefore summing (30) pays at most
\[
 C V(1+H\log t)\sum_{i>m} (1+d_i)^4 b_i^2
                         t^{-c H d_{i-1}^{\delta/2}} .
\]
This is \(O_a(Vt^{-3-a})\). Indeed \(d_i\le d_{i-1}^2\) eventually by (493),(509), and \(b_i=O(1+\log d_i)\). Use half the exponent at \(t\ge2\) for a convergent series and choose \(H\) so the other half supplies at least \(4+a\) powers. The telescoping uses only actual marginals on successive pairs of levels. In particular a coarse link is never conditioned on an extra, much finer layer. This proves the first inequality of (28) before rounding.


### Quantization and the reverse comparison

**PROVED.** Conditional on its predictors the final output at \(m\) uses independent noises with log density a constant minus a bounded multiple of the translated price. The bound at fixed \(m\) is uniform by the band of allowed parameters, as in BUILD:8108–8114,16214–16226. The price is Lipschitz in the matrix entries, since it is one minus the normalized real trace (OpenAI, 4 November, `lean/YM/Gauge/MatrixGroup.lean`:116–121). Unitary translation preserves the matrix distance. Consequently the joint density of \(B_1,B_2\) has log oscillation at most \(C_m n\epsilon\) when each of \(n\) bonds changes by at most \(\epsilon\). The pointwise product ratio bound survives averaging over all predictors. Each marginal satisfies the same bound with its own count.

Use the partition by a rectangular grid on real and imaginary matrix entries of diameter at most \(\epsilon=t^{-4-a}\), discarding Haar-null cells. The fixed number of bounded coordinates gives a polynomial alphabet. The rounded joint-to-product ratio on a product cell is the average of the unrounded ratio against the normalized marginal product there. Thus the log ratio differs from the rounded log ratio by at most \(2C_m n\epsilon\). Here \(n\le C_{m,A}V(1+\log t)\). Integrating proves the first inequality of (28). This proof needs no lower bound uniform in the number of bonds on the probability of a whole word.

For the upper bound enclose the two bands and their entire forward input scopes in two opposite bare time slabs. At fixed \(m\) the extra radius is bounded uniformly by the summable block ranges in BUILD:16162–16170. Use slabs of width \(w\) with free gaps \(g=t/2-w\ge t/4\), in integer steps, leaving slack at both ends. This works since \(\log t=o(t)\). Coupled to the bare law, the two observations are obtained by separate kernels on these two slabs, with independent randomness on disjoint scopes. Hence their information is at most that of the two bare slabs by Jensen for the density ratio.

Write \(\mu_w(dA)\) for the positive transfer measure on one slab, with endpoint marginal \(K_w(x,y)\,dx\,dy\), including the endpoint factors of the symmetric kernel. Use \((x,y)\) and \((x',y')\) for the endpoints of the two slabs. The joint law against the product of these unnormalized slab measures has density
\[
                      K_g(y,x')K_g(y',x)/M_L(t).
\]
By the positive operator inequality \(|K_g(b,c)|\le\sqrt{K_g(b,b)K_g(c,c)}\), this is dominated by a product of two copies of the same factor \(\sqrt{K_g(x,x)K_g(y,y)}\) divided by \(M_L(t)\). The inequality follows by the spectral square root or a split into two equal grid steps when available. For arbitrary integer gaps one can also apply positivity to two approximate point masses and use continuity. The integral of that factor under \(\mu_w\) is
\[
           \langle \sqrt{\operatorname{diag}K_g},
                    K_w\sqrt{\operatorname{diag}K_g}\rangle
                    \le M_L(g)
\]
since \(\|K_w\|=1\). Normalize the dominating factors separately. Divergence to this product is at most \(2\log M_L(g)-\log M_L(t)\). It dominates mutual information by the chain rule, since it adds the two marginal divergences. Now \(M_L(t)\ge1\), \(M_L(g)\le M_L(t/4)\). This proves (28).

### Exact quantifiers for the remaining finite-valued cost

**PROVED.** Use the same ordered refinement as in (3459). Write \(\mathop{\rm LimInf}\) for the iterated lower limits in that order followed by the lower limit in \(L\) through the aligned cubes. Equivalently for the bounds below one may use upper limits in any of these positions, or common realizing representatives. Set
\[
                 T_j=\mathop{\rm LimInf}
                      \frac{I(B'_1:B'_2)}{\Lambda}.
\]
The observations use the chosen \(a,m,A\) throughout. One can retain all their joint finite laws on a further common subselection for fixed geometries, since there are only countably many, the alphabets are finite and the probability simplices compact. This does not change any of the selected Wilson limits. The bounds do not need convergence of the observed information upon opening space. Equations (28),(29) give on the tail
\[
       \boxed{\quad C_j/2-C_a t_j^{-a}\le T_j
                          \le 128 P_{j-2}\le128 C_{j-2},
                    \qquad d(T)=d(C).\quad}                        \tag{32}
\]
Indeed at \(t/4\) the new thermal volume count is \(64\Lambda\). For the equality, a fixed dilation of the ceiling and addition of a bounded constant do not change the infimum of lower tail frequencies. A shift of two indices costs at most two endpoints on any prefix. These comparisons in opposite directions give equality with no exchange of infimum and lower limit.

For another positive fixed reference, shift one grid by a fixed number of indices to arrange \(u\le t<2u\) throughout the tail. Then \(P(t)\le4P(u)\) and \(P(2u)\le4P(t)\) by (1689). With \(3P/2\le C\le 2P\) this gives equality of \(d(C)\) for the two grids on the same extraction. Thus the alignment restriction in this proof places **no restriction on the fixed length in (A)**. For a nonaligned reference use the aligned companion grid for (28)–(32), not an unlicensed blocking on a rounded torus.

**PROVED single-bond form.** Order the bonds of the first band arbitrarily in advance. Let \(p_l\) be the conditional distribution of its \(l\)-th rounded bond given the earlier ones, and \(q_l\) the conditional distribution also given the whole opposite rounded band. Write \(\sigma\) for the vector of probability Haar masses of the alphabet. Both \(p_l/\sigma\) and \(q_l/\sigma\) lie between two strictly positive fixed constants depending on \(m\), since the last independent noise has these bounds even conditional on the predictors and other outputs. Hence
\[
 I(B'_1:B'_2)=\sum_l{\mathbb E}D(q_l\Vert p_l)
       \asymp_m \sum_l {\mathbb E}\sum_c
                      \frac{(q_l(c)-p_l(c))^2}{\sigma(c)} .         \tag{33}
\]
The first identity is the chain rule. The comparison follows by Taylor's formula for \(x\log x\) on the common compact positive interval, with reference weights \(\sigma(c)\). The constants are independent even of the alphabet size. This is a squared change of a posterior probability with the previously read bonds held fixed, averaged under the actual Wilson experiment. It requires neither a fitted estimator nor a covariance bound. Dividing the last sum by \(\Lambda\) and taking the same limits gives a cost with **exactly** the escape frequency \(d(C)\), for every predetermined ordering.

In particular the first unproved estimate in this reduction is the following one. For every \(\epsilon>0\), find a finite \(K\) such that on arbitrarily long prefixes at most \(\epsilon J\) indices have the limiting normalized sum in (33) greater than \(K\). Equivalently the average squared prediction change per bond would have to stay below a tolerance-dependent multiple of \(1/(t^3\log t)\) off that exceptional set, since there are \(\asymp_{m,A} V\log t\) bonds on the first side. No bound of this strength has been proved here. What is paid in (28) is the entire upper comparison cost of resolving the two bare slices beyond these finite readings, to **any fixed inverse power per thermal volume**. The remaining prediction problem is an equivalence, with a proved estimate for what has been removed.

## Strengthening (28)–(33) to one fixed finite alphabet

**PROVED under the same local hypotheses, including the local amplification results specified below.** One can use a **single finite partition** of SU(2) for all \(t,L,N\) in (28)–(33). It suffices to choose \(m\) large once, then the partition sufficiently fine once. It can be the same partition for all \(a>0\), with \(A\) allowed to depend on \(a\). In particular (33) now uses a fixed finite sum of squared changes of ordinary conditional probabilities. The binwise bound \(C_m n\epsilon\) above is too expensive for this purpose. We make the rounding inside the local recovery proof at the last step.

**CITED, conditional.** I use the product specification and common cost in (974), BUILD:16043–16055, the many-test estimate (979), BUILD:16128–16146, the local construction of (981) including the proof's choice of cost, BUILD:16157–16180, with the additional fixed pin version at BUILD:16210–16212, and Theorem 537 in the form (1119)–(1120), BUILD:18282–18297,18339–18350. In particular (1120) is a general result for the stated local specifications, with constants independent of the dimension of the cells. I spell out the change of observation, including how the smallness used by this result is obtained.

### Local perturbation with the pins retained

**PROVED.** Use original cells of unit physical side and the fixed radius \(R=R_0\) of (981). Only in the step from \(m+1\) to \(m\) observe on the \(m\)-grid the **bins** of the bonds. Use a finite measurable partition of matrix diameter \(\tau\), ignoring null parts. Hold the tags in the finer history just as in §212. Integrate each final noise density over the indicated bin. This gives a product of positive local factors of the same scopes, since conditional on the predictors the noises are independent. It realizes exactly the joint law of the original finer history and the binned observations. No factor of a longer range is introduced. The finer variables and the list overlaps of §212 are unchanged.

Fix also any one prescribed set of additional individual pins at \(m+1\). In a base ball there are at most \(n_0=C_R(1+d_m)^4\) observed level-\(m\) bonds. Recall precisely the two laws compared for the base cost of (981). The first is the law of the center list given the local observation, pins and full collar, obtained from the local factors. The second can be taken as a kernel of the local observation and pins alone on the lifted reference. In particular one may take the **actual reference conditional** given just these latter data. To see the size of the cost with this choice, a comparison with any kernel of these data in mean TV bounds the comparison with the actual conditional by twice that error, by conditioning. Apply this for each pattern of earlier list pins and take their maximum, paying only the fixed number of patterns in the base ball. The extra prescribed individual pins stay fixed in this maximum. Thus for exact readings \(o\) the reference mean of this maximum is at most \(C_R e^{-\exp(c b_{m+1})}\), with a possible reduction of \(c\). The argument uses the local \(Q\)-cube comparison, where the true collar separates the interior. It needs no agreement of the conditional given the pins alone between that cube and the large rectangle.

For each of these two conditionals, replacing exact \(o\) by its bins changes the law in TV by at most
\[
                           e^{2 C_m n_0\tau}-1 .
\]
In fact the pointwise likelihood ratio between two exact readings in the same product cell is bounded in both directions by \(e^{C_m n_0\tau}\), before integrating any finer variable. This is the last-noise bound used above, with pinned and collar values held fixed when appropriate. Integrating unobserved outputs costs nothing. Integrating other variables and normalizing costs at most a second copy of that factor. The binned conditional is an average over the exact readings. Supports of the conditioning integrals are unchanged up to null sets by strict positivity of these noises. This gives the bound also with zero factors elsewhere and without any lower estimate on probabilities of pins.

Use now as \(h_R\) the maximum, over the base list-pin patterns, of TV between the **two binned conditionals**, using the corresponding lifted reference conditional as \(q\). This is a function of the readings in the ball, including only the actual collar and indicated local data for each pattern. It lies in \([0,1]\). In the local experiment it already bounds the difference for the specified pattern using just the fixed readings for that pattern. Thus it has (974) after expectation, even if some other terms in the maximum use more coordinates. Its reference mean is bounded by
\[
              C_R e^{-\exp(c b_{m+1})}
                          +2(e^{2 C_m n_0\tau}-1).                 \tag{34}
\]
For a given required positive threshold take \(m\) high first, then fix \(\tau>0\) small. The forward scopes are still those of (981). The possibly very large \(n_0,C_m\) are **fixed**, independent of the actual refinement and the physical lengths. This is why the calculation is local.

### Lifting the binned estimate

**PROVED.** The constants \(L_{\rm conn},K,c,C\) of (1119)–(1120) for this base radius are fixed before (34) is made small. Reduce \(c\) if needed to have \(0<c<1\). Under the original law with binned observations on the large rectangle, the probability that \(k\) specified distinct centers all have \(h_R\ge c/2\) is at most \(\xi^k\) for an arbitrarily small fixed \(\xi>0\) on making (34) sufficiently small. Indeed apply (979) with separation one to the threshold indicators, using Markov on the reference. The needed local randomizations are independent on disjoint forward scopes given the bare input. The fixed pin pattern need not be translation invariant. Its local restrictions are included in the tests translated to the reference. The constants of (979) at unit separation are independent of \(m,\tau\).

For a set of \(l\) centers with \(\sum h_R\ge c l\), at least \(cl/2\) centers must reach \(c/2\). There are at most \(D^l\) connected sets of size \(l\) containing the root for a constant \(D\) depending only on \(L_{\rm conn}\) and the dimension, by traversing a rooted spanning tree twice and recording the bounded-range steps. Allowing \(2^l\) choices of the expensive subset, the probability in (1119) is at most
\[
                   \sum_{l\ge cn}(2D\xi^{c/2})^l
                                 \le C' e^{-c'n}
\]
for sufficiently small fixed \(\xi\). Now (1120) gives a mean cost \(O(e^{-c'' n})\) in (974) for the ball of radius \(n\). This use of the amplification theorem only needs smallness at one fixed base radius.

For one coordinate in (30) at the last step, take \(n\) a sufficiently small fixed multiple of the last band enlargement, rounded down. The ball embeds and its observations all lie within the prescribed binned output band. Condition additionally on its complete collar and exterior, which separates the interior under the local binned specification. The earlier individual pins inside the ball are the prescribed pins. The law of the center list is compared by (974) to the same kernel without the remaining collar. Marginalize to the desired coordinate, then remove the extra conditioning by convexity. This is the single-coordinate use of the proof of (1126). It gives mean TV at most \(C'e^{-c'' n}\) with or without the opposite lists, using the same kernel. The bound is for each fixed order and step under the original law. No supremum over pin patterns selected from the data is needed outside the base list patterns.

Finally the conditional log bound from (546) persists under binning. Given the earlier tree readings, with or without opposite tree readings, average the conditional of the next coordinate over the **exact** observed outputs consistent with their bins. This is an average of densities in the same two-sided bounds. Hence the KL argument of (30)–(31) applies. Use a last enlargement \(H_m\log t\) with \(H_m\) large enough depending on \(a\) to pay for the \(O_m(V(1+\log t))\) coordinates at this step. On steps \(i>m+1\) use exactly the unrounded construction, so that the last input is the true \(U_{m+1}\) band. Increase \(A\) to include the last enlargement. The slab domination is unaffected. This proves (28)–(33) with the one fixed alphabet and no mesh-dependent partition or time-dependent precision.

## A part of the actual doubled-period log with an absolute ceiling

**PROVED.** Here is an estimate directly in the affinity of FR62, requiring neither momentum labels nor (2066). Keep the **whole** first slice. On the second slice read **every microscopic link** in any \(k\) prescribed patches of bounded physical diameter, mutually separated by a sufficiently large fixed physical distance. Denote these readings together by \(Z\). At compatible aligned periods as above, for fixed patch diameter there is a constant \(K\), independent of the periods, number of patches, fine mesh and positions, such that
\[
  0\le -\log{\cal A}(X,Z)\le
     \min\{\,2\log M_L(t)-\log M_L(2t),\ K k\,\}.                   \tag{35}
\]
In particular at \(k\le K_0\Lambda\) the normalized contribution has a uniform absolute ceiling. It can be subtracted **with its sign**, before any limits. The estimate is uniform over joint postprocessing of the chosen observations. It is not a statement that one can add the costs of several overlapping collections to control the full information.

**Proof.** I first prove a bounded-patch versus arbitrary-remote-list bound for the bare field. Write \(A_0\) for the raw links of one bounded patch and \(R_0'\) for **any** bare links outside a sufficiently large fixed neighborhood. In particular they need not form a single box. Use the same hypotheses on (1126), (493),(509) and the last independent noises as in (28). I claim
\[
                    I(A_0:R_0')\le C.                              \tag{36}
\]
One must avoid a volume factor for the second argument. Take at each stop \(l\ge m,\ l<N\) just the \(U_l\) bonds \(B\) required by (1126) in a fixed neighborhood of the patch, at the fixed separation allowed. The number of unit cells for the patch is bounded. By (1126) and conditioning as in (31), the actual law \(\pi\) of \((A_0,R_0')\) is within \(C e^{-c d_l^\delta}\) in TV of
\[
               \pi_l=\int {\cal L}(A_0\mid B=b)\,
                                      d{\cal L}(b,R_0').
\]
Here the integrand is the actual conditional without \(R_0'\). This estimate follows by integrating the conditional TV difference over the true \(B,R_0'\) law and projecting away \(B\).

Let \(\pi^\times\) be the product of the two **actual** marginals. Uniformly in the remote list, \(\pi_l\le e^{D_l}\pi^\times\) with \(D_l=C_0 d_l^p\) for some fixed \(p,C_0\). Indeed \(B\) has \(O((1+d_l)^4)\) bonds. Its density conditional on the bare remote list, and its unconditional density, are between \(e^{-C b_{l+1}(1+d_l)^4}\) and \(e^{C b_{l+1}(1+d_l)^4}\) by the last independent noises. Integration against the conditional of \(A_0\) proves the domination. At \(l=N\) take \(\pi_N=\pi\). Conditional on all other bare links, the patch density is between \(e^{\pm C b_N(1+d_N)^4}\) in the sense of lower and upper bounds, by counting just plaquettes touching the patch. Integration again gives the domination with the same choice enlarged. No inverse power of a probability of the remote list is used.

For the event \(E_l=\{\log(d\pi/d\pi^\times)>D_l+\log2\}\) one has \(\pi_l(E_l)\le\pi(E_l)/2\). Thus \(\pi(E_l)\le 2C e^{-c d_l^\delta}\) and \(E_N\) is null. Integrating the positive log tail, the information is bounded by
\[
              D_m+\log2+2C\sum_{l=m}^{N-1}
                              D_{l+1} e^{-c d_l^\delta}.
\]
This is uniformly finite by \(d_l\ge3^l,\ d_{l+1}\le d_l^2\) on this tail. This proves (36) by a different argument from the adjacent-level calculation. It controls arbitrarily rare large likelihoods without multiplying a variation error by the final bare log bound.

Reveal the \(k\) patches \(Z_l\) in order. By the chain rule, each term \(I(X:Z_l\mid Z_{<l})\) is at most \(I((X,Z_{<l}):Z_l)\le C\) by (36), since \(t/2\) and all the interpatch distances are sufficiently large. Apply (29) to the observed pair, using its general affinity-to-information proof. Finally, conditional on \(x,x'\) the overlap \(\int\sqrt{q_x q_{x'}}\) increases under any common channel on the second argument, by Cauchy–Schwarz at each output and integration. It is at most one. This proves both signs in (35), including the bound by the original full log.

For precision, at each mesh take the supremum of \(-\log{\cal A}(X,Z)\) over these choices with \(k\le K_0\Lambda\). Let \(U_j\) be the successive lower limits of the **difference of the two logs** (full cost minus this supremum), divided by \(\Lambda\). The sharp conclusion needed here is
\[
                0\le C_j-U_j\le K K_0,\qquad d(U)=d(C).            \tag{37}
\]
The full normalized cost converges in the prescribed order, and the subtracted normalized term lies in a fixed compact interval at every step. This also works with successive upper limits. Even unlimited precision in these separated observations, with the opposite slice entirely available, cannot give an escaping term in (37). The joint cost of the remaining readings is uncontrolled.

## Growing patches without a fixed-resolution hypothesis

**PROVED, independent route using just the signed array and heat bounds.** On the grids used for (26), one can also allow \(h=h_j\) tending to infinity with \(h_j=o(t_j)\) and \(h_j\ge h_0\). Take any \(k\) slots with
\(k h_j^2\le K_0\Lambda\). Let \(S_j\) be the successive upper limits of the supremum of the normalized cost \(-\Lambda^{-1}\log{\cal A}(X,Z)\) over these choices and common translates. Use even grid time periods for \(X,Y\), with the common field roundings if desired. No alignment to a fixed blocking grid is needed. For fixed \(h_0\) large enough,
\[
 \begin{split}
        0\le S_j&\le \min\{C_j,\ K_1+32(h_j/t_j)P_{j-1}\},\\
        d(C-S)&=d(C).                                              \tag{38}
 \end{split}
\]
Moreover for every \(\epsilon>0\) the set of \(j\) with \(S_j>K_1+\epsilon C_j\) has **upper** density zero. The additive ceiling in (35) is stronger for fixed patches. Here the sides of the observed patches can approach the thermal length up to an arbitrarily slowly growing divisor.

**Proof.** In (26) retain the two flanks. For a finite observation \(f_i\ge0,\ \sum f_i=1\) of the union, put \(W_i=K_{h_-} f_i K_{h_+}\). By (2066) in place of (26), the joint expansion up to (27) gives
\[
                           \sum_i\|W_i\|\le e^{Ckh^2}.
\]
Indeed there is no flank removal cost. The product coefficients need not be Hermitian in this application. Their operator norms are bounded by the same absolutely summable series, and equality of the expansion can be tested between arbitrary pairs of vectors, since the padded multiplication has \(L^1\) matrix elements by Cauchy–Schwarz. Each norm-one integrating functional costs at most one summed over observations. Alternatively one can first compress to arbitrarily large finite energy spans **after** padding and then increase the spans.

Use the grid time \(t'\to t\) and \(h'=h_-+h_+\to h\). Given the first slice \(x\), the unnormalized density at outcome \(i\) is the diagonal of
\[
                    K_{t'/2-h_-}\,W_i\,K_{t'/2-h_+}.
\]
Thus the joint density is bounded by
\[
         \|W_i\|
          \frac{\sqrt{K_{t'-2h_-}(x,x)\,K_{t'-2h_+}(x,x)}}{M_L(t')}.
\]
This follows by the Hilbert space norm bound. One may split off a positive full step next to \(x\) on each side to define the vectors at every \(x\). The diagonal times displayed are integer grid times. Integrating the square root costs at most the geometric mean of the two heat sums by Cauchy–Schwarz. Normalize this product bound as in (28) and write \(G=\log M_L\). It follows that
\[
 I(X:i)\le Ckh^2+
               \tfrac12\big[G(t'-2h_-)+G(t'-2h_+)\big]-G(t')
         \le Ckh^2+\frac{2h'}{t'}[G(t'/2)-G(t')].
\]
The second inequality uses convexity since \(2h_\pm\le t'/2\) on the relevant tail. The bound applies to \(I(X:Z)\) for the whole patch list by increasing finite partitions. At each fixed finite mesh the joint and marginal densities are continuous and strictly positive on compact products, so averaging the likelihood on cells of vanishing diameter and passing to the log gives this convergence directly. By (29), divide twice the information by \(\Lambda\), bound \(G(t')\) below by zero, and take the prescribed limits. This proves the numerical bound in (38) with \(K_1=2CK_0\), since the earlier count is normalized at \(t/2\).

For the density assertion let \(a_j=\log(1+P_j)\). Its rises are bounded by \(\log4\) by (1689). Therefore its total downward variation through \(J\) is at most \(a_0+J\log4\). The set where \(a_{j-1}-a_j>\tfrac12\log(t_j/h_j)\) has upper density zero. Indeed after any fixed large initial segment the threshold exceeds any preassigned constant on choosing that segment large enough. Off this set the second term in (38) is at most \(32\sqrt{h_j/t_j}(1+P_j)\). To obtain the stated upper-density assertion even for small \(C_j\), a violation requires \(S_j>\epsilon C_j+K_1\), hence \(C_j>K_1\) when \(0<\epsilon<1\). Enlarge \(K_1\) to at least one. Now \(1+P_j\le 2 C_j\) in that case. For \(\epsilon\ge1\) the event is empty. Finally take \(\epsilon=1/2\) and compare the tails of \(C_j-S_j\) and \(C_j\) on each prefix, with the exceptional set contributing \(o(J)\). This gives (38). The cost of the complementary observations still has to be controlled.


## Removing the expanding window from the remaining test

**PROVED.** The fixed alphabet has a further consequence. The unpaid information can be read from a **single finite joint probability table** for each \(t\) in an infinite-space cylinder law on this same extraction. There is a bound on the error from restricting the table to a spatial block. In particular there is no need to estimate the rate of convergence of a pressure with the spatial side, or to use a conditional entropy of a weak limit as though it automatically equalled a limit of entropies per volume.

Use the fixed \(m\), fixed partition and bands of (28)–(34). Use aligned spatial sides through integers divisible by four. Take common subsequences for the local laws of the binned bands in the prescribed order, refinement followed by spatial opening at fixed \(t\). For example take spatial sides through multiples eventually divisible by each positive integer. Each finite-alphabet cylinder probability is bounded, and there are only countably many of them. The consistent limits define a law \(\mu_t\) on the two infinite bands by the extension theorem for countable finite alphabets (equivalently use compactness of the product and finite-coordinate step functions). Translation by a physical integer in space preserves these laws because it preserves all block alignments and the original action. All the estimates below work on **any** such subselection retaining the chosen Wilson limits.

For \(b=1,2\) and \(x\in\mathbb Z^3\), let \(A_b(x)\) be the finite word of band \(b\) based in the spatial cell \(x+[0,1)^3\), using half-open spatial conventions also on the torus. The word length is \(O_m(1+A\log t)\), with directions included. Put \(Q_s=\{0,\ldots,s-1\}^3\), for positive integer \(s\). Then for all sufficiently large \(s\),
\[
 \boxed{\quad \left|T_j-\frac{t^3}{s^3}
       I_{\mu_t}\big(A_1(Q_s):A_2(Q_s)\big)\right|
                  \le K\,\frac{t^4}{s}. \quad}                     \tag{39}
\]
Here \(T_j\) is for the fixed alphabet **on the subselection just described**. In fact the normalized information has a limit along that selection. The constant is independent of \(j,s\). One can thus use \(s=\lceil t^4\rceil\) at bounded cost, or \(s=\lceil t^{4+a}\rceil\) at cost \(O(t^{-a})\). The table is a marginal of the selected cylinder law. It is not asserted to be the periodic law in a box of side \(s\).

### One-sided information bound with arbitrary remote data

**PROVED.** The following extension of (36) is needed for a large separator. For any bare list \(D\) covered by \(M\) unit physical cells and any other bare list \(Z\) outside a fixed sufficiently large neighborhood of that cover,
\[
                                I(D:Z)\le C M.                      \tag{40}
\]
In particular the constant does not multiply the size of \(Z\). A likelihood-tail estimate on the whole cover at once, as in (36), would encounter a large prefactor in the error probability. Instead keep \(Z\) unchanged and use just one side of (30).

In detail use enlargements \(10s_i\) with \(s_i=H d_{i-1}^{-\delta/2}\) and a fixed sufficiently large \(H\). Their sum is finite. Use the corresponding fixed separation and lower side thresholds. Start with \(D\), and at each step take the restoring tree list \(D_i'\) and all the coarser output bonds \(F\) in the enlarged region. Then
\[
                   I(\text{input}:Z)\le I(F:Z)+ I(D_i':Z\mid F).
\]
Chain the last term over single tree coordinates \(y\). Equation (1126) applies to each such coordinate with its earlier pins, exactly as for (31), since \(Z\) is an allowed remote reading of the history. It costs \(C e^{-c H d_{i-1}^{\delta/2}}\) in mean TV. There are at most \(C M(1+d_i)^4\) coordinates, since the fixed enlargement of each original unit cell has bounded volume.

There is a log-density detail here that is different from (30). One further conditions on a remote **bare** list, possibly many levels finer. For \(i<N\) the law of the ordinary input \(U_i\) conditional on \(Z\) is still a mixture of products of the last noises producing it. Indeed \(Z\) is known before those noises are sampled. Changing one restored tree coordinate affects ordinary bonds only in a bounded physical neighborhood, by BUILD:8257,8907. Consequently the absolute change of log density given \(Z\) is bounded by \(C(1+d_i)^4 b_{i+1}\), by a product ratio before averaging. For \(i=N\) use the bare plaquettes in this neighborhood instead. Remote bare constraints are unchanged when varying the coordinate. Equivalently disintegrate in the other tree coordinates first, of which those remote readings are functions.

Conditional on \(U_i\), the likelihood of the indicated \(U_{i-1}\) observations is independent of \(Z\). Its log oscillation in \(y\) is also polynomial in \(d_i\). To see this, omit output noise factors in the bounded physical neighborhood containing all affected predictors and their tag dependencies. The remaining integrated product is unchanged by locality of the independent frame and conditional bond draws (BUILD:8108,9089). Restoring at most \(C(1+d_i)^4\) factors costs \(C(1+d_i)^4 b_i\) in log by the two-sided density bounds. This reasoning also handles a vertex gauge. Haar preservation in the tree variables, normalization, and averaging away unconditioned coordinates now give absolute conditional log bounds \(C(1+d_i)^p\) for some fixed \(p\), with or without \(Z\). These are bounds at the coordinate's own level, uniform in the remote volume. They do not use the law of a finer field conditional on a prescribed global output.

Apply the symmetrized divergence estimate after (31). The resulting costs sum to \(O(M)\) by the same growth bounds. At the fixed stopping level the remaining output list has \(O_m(M)\) bonds. Its density given \(Z\) and its marginal are between \(\exp(-C_m M)\) and \(\exp(C_m M)\) by the last independent noises, so its information costs \(O_m(M)\) too. This proves (40).

### Separators and entropy

**PROVED.** At fixed \(t\) and finite spatial side a multiple of \(s\), tile space into \(s\)-cubes. Write \(W_D\) for the word in such a cube \(D\) from band one, band two or both. In any predetermined order,
\[
                       I(W_D:W_{\rm earlier})\le C t s^2 .          \tag{41}
\]
Trim a fixed-width spatial boundary strip of \(D\), paying its word entropy at most \(C(1+\log t)s^2\) by the fixed alphabet. The trim is chosen large compared with the fixed radii of the forward input scopes and the separation for (40). The core readings and all earlier readings now come from separate kernels of their respective bare inputs. These kernels have independent randomizations conditional on the inputs, and each uses only its own inputs. Thus their information is at most that between the two bare input lists.

Between these lists take a closed spatial shell of fixed thickness around the core, extending through the entire time circle. Keep a fixed clearance from the core inputs sufficient for (40) and leave the earlier inputs outside. Include all links incident to a layer of sites there, thick enough that no plaquette touches both the residual inside and residual outside. In the original Wilson product density, conditioning on the shell separates these regions by direct factorization. Hence the information between the bare input lists is at most that between the core inputs and the shell, by the chain rule for this Markov relation. The shell is covered by \(O(t s^2)\) unit cells. Apply (40) **with the shell as the first argument**, which proves (41) also around the periodic seams. For a single spatial tile the past is empty.

Let \(H\) denote discrete entropy. The chain rule and (41) give for each of the three choices
\[
   0\le s^{-3}H(W_{Q_s})-V^{-1}H(W_{\rm torus})\le Ct/s .
\]
Here translation invariance identifies the tile marginals, and the total deficit of entropy is the sum of the informations with preceding tiles. Combine the three inequalities to compare the mutual informations, then multiply by \(t^3\). At fixed \(s,t\) the tile entropy passes to the selected limit by continuity on a finite simplex. Consequently both upper and lower limits of the normalized torus information are within \(K t^4/s\) of the same table value. Letting \(s\) tend to infinity proves agreement and (39). The tiling uses only aligned cubes whose sides can be made multiples of every fixed \(s\) eventually, without affecting (3459).

### One spatial cell instead of a finite table

**PROVED.** Write \(\mathcal P\) for the strict lexicographic past of zero in \(\mathbb Z^3\). The same remaining cost is exactly
\[
        T_j=t^3 I_{\mu_t}\big(A_1(0):A_2(\mathbb Z^3)
                                           \mid A_1(\mathcal P)\big).
                                                                    \tag{42}
\]
For clarity, define the conditional entropy of a finite word given a countable list as the infimum over finite conditioning sublists. This agrees with the ordinary conditional entropy by bounded convergence of finite-alphabet conditional probabilities along increasing lists, or by \(L^2\) projection onto the closed union of their simple functions and continuity of entropy. Conditional information here is the difference of the two conditional entropies.

Expand \(H(A_1(Q_s))\) in lexicographic order, and do the same for \(H(A_1(Q_s)\mid A_2(Q_s))\). Each summand dominates the corresponding translated infinite conditioning entropy. For the reverse bound fix any finite part of the infinite conditioning list. Its translate is available except on a fraction going to zero near the boundary of the cube. Bound those exceptional terms by the entropy of one word, finite at this fixed time. Divide by \(s^3\), pass to the limit, and then exhaust the conditioning lists. Subtract and use (39). This proves (42) with no ergodicity or uniqueness premise.

In (42) order the bonds of \(A_1(0)\) once. The chain rule and the last-noise bounds again give (33), now for just \(O(1+\log t)\) bonds, with the first band's spatial past added to the earlier bonds and the entire second band available in the second prediction. The bounds pass to finite conditional lists by the finite-alphabet limits and then to the infinite lists by conditional expectation convergence. Thus the remaining question can be stated with one cell, a fixed number of outcomes per bond, and **no limit of extensive information left to justify**. It still concerns a very nonlocal conditioning experiment.

### A finite neighborhood for the single-cell test

**PROVED.** In (42) it even suffices to give a finite past and a finite opposite band neighborhood at each \(t\), with an error bound. Let \(R_s=[-s,s]^3\cap\mathbb Z^3\) and define
\[
   T_j(s)=t^3 I_{\mu_t}\big(A_1(0):A_2(R_s)\mid A_1(\mathcal P\cap R_s)\big).
\]
Then
\[
                           |T_j(s)-T_j|\le K t^4/s.                \tag{43}
\]
Indeed either conditional entropy in the difference for (42), with conditioning truncated this way, is at least its infinite version. It is at most the corresponding entropy per site on \(Q_s\) used in the lexicographic proof. Every translated conditioning list for a summand on that cube fits inside the truncated list at zero. For the first entropy the gap between the cube average and its limit is at most \(Ct/s\) by (41). For the second use the difference of joint and second-band entropies and their separate bounds from (41), giving at most \(2Ct/s\). This proves (43). It is important to bound both entropies separately, since conditional information itself need not be monotone under enlargement of the first conditioning list.

**PROVED, quantitative statement of the open cost.** For definiteness fix \(a=1\), \(s_j=\lceil t_j^5\rceil\) and the single alphabet above. Put \(n_j=\#\{\text{bonds in }A_1(0)\}\), so \(n_j\asymp\log t_j\). Inside the word choose any predetermined order. For a bond \(l\) let \(p_{jl}(c)\) predict its bin \(c\) given \(A_1(\mathcal P\cap R_{s_j})\) and the preceding bonds in the word. Let \(q_{jl}(c)\) do the same given also \(A_2(R_{s_j})\). These are conditional probabilities under \(\mu_{t_j}\). Define the scalar
\[
       D_j=\frac{1}{n_j}\sum_{l=1}^{n_j}
           {\mathbb E}_{\mu_{t_j}}\sum_{c}
                    (q_{jl}(c)-p_{jl}(c))^2 .
\]
Use all positive-mass bins. The fixed finite alphabet permits dropping the weights \(1/\sigma(c)\) in (33) at the cost of fixed factors. Combining (32),(33),(43), there are strictly positive finite constants \(c_*,C_*\) such that on the tail
\[
 \boxed{\displaystyle
      c_* C_j-\frac{C_*}{t_j}
       \ \le\ t_j^3\log(t_j)\, D_j
       \ \le\ C_* C_{j-2}+\frac{C_*}{t_j}.}                       \tag{44}
\]
This holds for every fixed choice of orders, including orders varying deterministically with \(j\). In particular it gives the Wilson estimates
\[
          D_j=O\!\left(\frac{1}{t_j\log t_j}\right),\qquad
          d\big((t_j^3\log(t_j)D_j)_j\big)=d(C).
\]
The rate follows from \(P(t)=O(t^2)\). It is a bound on the actual conditional predictions even after opening space. There are two powers of time between this guaranteed rate and the scale in the desired **frequency** assertion. A uniform improvement by those powers would be more than is required. None of these rates requires a bare-coupling change.

## What the estimates rule out

**PROVED.** A positive value of \(d(C)\) means that some \(\beta>0\) works for **every** finite ceiling \(M\), with at least \(\beta J\) exceedances for every sufficiently large \(J\) depending on \(M\). In fact one can take any \(0<\beta<d(C)\) by the definition of lower limit. Conversely such a \(\beta\) implies \(d(C)\ge\beta\). Thus, on any extraction under consideration, all the following are necessary for failure.

1. At the same frequency in the sense of \(d\), the squared changes in (44) exceed every fixed multiple of \(1/(t^3\log t)\). This holds even with the same finite partition throughout and after the spatial boundary error in (43). Arbitrarily accurate resolution of an individual link is unnecessary to see this obstruction.
2. The contribution beyond the best of the separated observations in (35) still has the full frequency by (37). The analogous statement for growing sparse patches is (38).
3. The charged zero-momentum intervals in (12) occur with unbounded indices at lower frequencies at least \(d(C)/2\) in the sense of (13). In (21), arbitrarily large normalized relative log dimensions must occur with lower frequencies at least \(d(C)/3\), even with the simultaneous restriction (20a). The estimates do not upper bound joint distinguishability on a whole dense cover. In particular, dimensions with very small matrix elements on each permitted collection could still grow too fast.

These statements apply after fixing the extraction. I have not shown that the obstruction is present or absent on any extraction. The pressure comparisons alone allow growth. Even success on (A) would allow any fixed finite positive coefficient. For example as a scalar check \(P(t)=p\) gives \(C(t)=15p/8\), hence zero escape for arbitrarily large fixed \(p\). Unbounded excursions on a set of zero lower density with bounded values elsewhere are also compatible with the prefix quantifiers. These are statements about the test, not realizations by the Wilson law. There is no proof here of a low value for (3615), a gap, an infrared estimate for the physical fields or exclusion of a finite nonzero gas.

## Calculation and verification record

**CHECKED by me with Lean 4.36.0.** The source is [Row2500.lean](./ym4d-A-2500/Row2500.lean). It uses Init, proof terms including those elaborated by omega, and plain decide. The kernel checks cover the displayed integer specializations of crossing, opening and the two-drop bound, powers and rank losses, prefix counts and variation, the compression count, the density-window and separation constants, the array exponents, threshold and tail arithmetic, endpoint costs and rescalings. Integer specializations check arithmetic. The proofs for real quantities, the probability estimates, the Wilson construction hypotheses and the passage to limits are outside this kernel check. No numerical experiment is used.

**CHECKED by me, runs.** I used the local machine and the folder authorized in the footer. All five preflight readings were 71 percent free. The command was `~/.elan/bin/lean -j1 -M 4000 Row2500.lean` with the 4.36.0 toolchain selected. The complete per-run environment and status lines are in `ym4d-A-2500/kernel1.log` through `kernel5.log`. Run 1 failed on a power rewrite in rankLoss. I made the successor-power rewrite explicit and run 2 passed. After extension, run 3 failed on an invalid rewrite of a recursive value in twoEndpoints. I changed the goal by definitional equality and removed an unused simplification argument. Run 4 passed. Run 5 passed on the final extended file. The placeholder axiom in each failed diagnostic was emitted by Lean error recovery, and neither failed run is used. There is no admitted theorem or native decision in the final source. No release proof replay or independent formal verification of the analysis was performed.

**Final verbatim axiom output**, [Row2500-5.log](./ym4d-A-2500/Row2500-5.log)

```text
'Row2500.crossedTriangle' depends on axioms: [propext, Quot.sound]
'Row2500.opening' depends on axioms: [propext, Classical.choice, Quot.sound]
'Row2500.twoDrops' depends on axioms: [propext, Classical.choice, Quot.sound]
'Row2500.shapeFactors' does not depend on any axioms
'Row2500.rankLoss' depends on axioms: [propext, Quot.sound]
'Row2500.interpolationSlack' depends on axioms: [propext, Quot.sound]
'Row2500.shiftedEvents' depends on axioms: [propext, Quot.sound]
'Row2500.variation' depends on axioms: [propext, Quot.sound]
'Row2500.compression' depends on axioms: [propext]
'Row2500.densityWindows' depends on axioms: [propext, Classical.choice, Quot.sound]
'Row2500.separation' depends on axioms: [propext, Quot.sound]
'Row2500.densityFactors' does not depend on any axioms
'Row2500.arraySlack' does not depend on any axioms
'Row2500.subsetThreshold' depends on axioms: [propext, Quot.sound]
'Row2500.informationTail' depends on axioms: [propext, Quot.sound]
'Row2500.twoEndpoints' depends on axioms: [propext, Quot.sound]
'Row2500.thermalFactors' does not depend on any axioms
'Row2500.paidPart' depends on axioms: [propext, Classical.choice, Quot.sound]
```

<details>
<summary>Run 1, failed, invalid as a proof · Row2500-1.log verbatim</summary>

```text
'Row2500.crossedTriangle' depends on axioms: [propext, Quot.sound]
'Row2500.opening' depends on axioms: [propext, Classical.choice, Quot.sound]
'Row2500.twoDrops' depends on axioms: [propext, Classical.choice, Quot.sound]
'Row2500.shapeFactors' does not depend on any axioms
Row2500.lean:39:28: error: Type mismatch: After simplification, term
  Nat.mul_le_mul_left (r ^ 2) h
 has type
  r ^ 2 ≤ r ^ 2 * r
but is expected to have type
  r * r ≤ r * r * r
'Row2500.rankLoss' depends on axioms: [propext, sorryAx, Quot.sound]
'Row2500.interpolationSlack' depends on axioms: [propext, Quot.sound]
'Row2500.shiftedEvents' depends on axioms: [propext, Quot.sound]
'Row2500.variation' depends on axioms: [propext, Quot.sound]
'Row2500.compression' depends on axioms: [propext]
```

</details>

<details>
<summary>Run 2, passed before extension · Row2500-2.log verbatim</summary>

```text
'Row2500.crossedTriangle' depends on axioms: [propext, Quot.sound]
'Row2500.opening' depends on axioms: [propext, Classical.choice, Quot.sound]
'Row2500.twoDrops' depends on axioms: [propext, Classical.choice, Quot.sound]
'Row2500.shapeFactors' does not depend on any axioms
'Row2500.rankLoss' depends on axioms: [propext, Quot.sound]
'Row2500.interpolationSlack' depends on axioms: [propext, Quot.sound]
'Row2500.shiftedEvents' depends on axioms: [propext, Quot.sound]
'Row2500.variation' depends on axioms: [propext, Quot.sound]
'Row2500.compression' depends on axioms: [propext]
```

</details>

<details>
<summary>Run 3, failed, invalid as a proof · Row2500-3.log verbatim</summary>

```text
'Row2500.crossedTriangle' depends on axioms: [propext, Quot.sound]
'Row2500.opening' depends on axioms: [propext, Classical.choice, Quot.sound]
'Row2500.twoDrops' depends on axioms: [propext, Classical.choice, Quot.sound]
'Row2500.shapeFactors' does not depend on any axioms
'Row2500.rankLoss' depends on axioms: [propext, Quot.sound]
'Row2500.interpolationSlack' depends on axioms: [propext, Quot.sound]
'Row2500.shiftedEvents' depends on axioms: [propext, Quot.sound]
'Row2500.variation' depends on axioms: [propext, Quot.sound]
'Row2500.compression' depends on axioms: [propext]
'Row2500.densityWindows' depends on axioms: [propext, Classical.choice, Quot.sound]
'Row2500.separation' depends on axioms: [propext, Quot.sound]
'Row2500.densityFactors' does not depend on any axioms
'Row2500.arraySlack' does not depend on any axioms
'Row2500.subsetThreshold' depends on axioms: [propext, Quot.sound]
'Row2500.informationTail' depends on axioms: [propext, Quot.sound]
Row2500.lean:141:8: error: Invalid rewrite argument: Expected an equality or iff proof or definition name, but `pref a
  (j + 2 + 1)` is a value of type
  Nat
Row2500.lean:138:24: warning: This simp argument is unused:
  Nat.add_assoc

Hint: Omit it from the simp argument list.
  [apply] simp [pref]

Note: This linter can be disabled with `set_option linter.unusedSimpArgs false`
'Row2500.twoEndpoints' depends on axioms: [propext, sorryAx, Quot.sound]
```

</details>

<details>
<summary>Run 4, passed before extension · Row2500-4.log verbatim</summary>

```text
'Row2500.crossedTriangle' depends on axioms: [propext, Quot.sound]
'Row2500.opening' depends on axioms: [propext, Classical.choice, Quot.sound]
'Row2500.twoDrops' depends on axioms: [propext, Classical.choice, Quot.sound]
'Row2500.shapeFactors' does not depend on any axioms
'Row2500.rankLoss' depends on axioms: [propext, Quot.sound]
'Row2500.interpolationSlack' depends on axioms: [propext, Quot.sound]
'Row2500.shiftedEvents' depends on axioms: [propext, Quot.sound]
'Row2500.variation' depends on axioms: [propext, Quot.sound]
'Row2500.compression' depends on axioms: [propext]
'Row2500.densityWindows' depends on axioms: [propext, Classical.choice, Quot.sound]
'Row2500.separation' depends on axioms: [propext, Quot.sound]
'Row2500.densityFactors' does not depend on any axioms
'Row2500.arraySlack' does not depend on any axioms
'Row2500.subsetThreshold' depends on axioms: [propext, Quot.sound]
'Row2500.informationTail' depends on axioms: [propext, Quot.sound]
'Row2500.twoEndpoints' depends on axioms: [propext, Quot.sound]
```

</details>

RESULT: PROVED conditional on the named matched Wilson inputs, the fixed finite-alphabet comparison (44) with quantified information and boundary errors, the sparse affinity bounds (35)–(38) and the spectral bounds (10), (19), (21). I did not prove (A). The first unproved step is a finite ceiling for \(t_j^3\log(t_j)D_j\) outside each prescribed exceptional fraction on arbitrarily long prefixes of one common extraction.
