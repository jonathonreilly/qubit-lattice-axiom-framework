# UD229. Two unstable directions cannot carry a slow Wilson update

27 December 2026 UTC. Same-family working proof using [PC227](alternate227.md) and the gradient estimates [NP194](patch194.md) and [HW194](force194.md). The observable here is the **actual conditional update cost**. The proof projects a scalar onto the low gradient band only after testing it against a small sum of localized residuals.

## 1. Estimate at every pin

Take ordinary four-dimensional isotropic pure SU(2) Wilson tori or the pinned cubes of PC227. Use probability Haar, the unit round metric, $V=\sum_p(1-\operatorname{Tr}U_p/2)$ with every incident face retained, density proportional to $e^{-\beta V}$ and arbitrary exterior links. Put
$$
 A=\nabla^*\nabla,\qquad B=\operatorname{Hess}V,\qquad
 H=\sum_i h_i,\quad g_i=h_i f,\qquad D=\sum_i\|g_i\|^2,
$$
where $h_i=I-P_i$ with $P_i$ the conditional average on free link $i$. Derivatives run over free links. For large $\beta$ take an integer $2\le n\le 2\beta^{1/8}$, with torus periods $> 2n+2$ when periodic. Write $J_i(r)$ for all free links within maximum base distance $r$ of $i$, periodic on tori. For a nonempty free set $J$ let
$$
 L(J)=\max\left\{[-\lambda_2(B_{J,J})]_+,\ \max_{j\in J}|\nabla_j V|\right\}.
$$
The second eigenvalue is in increasing order including multiplicities, with three coordinates per link. For the whole band $f\in\operatorname{ran}1_{[0,t]}(H)$, $0\le t\le1/2$, we obtain
$$
 \boxed{\qquad\sum_i E\,1_{\{L(J_i(n))\ge1/n\}}|g_i|^2
       \ \le\ C\left(\sqrt{nt}+n^{-1/2}\right)D .\qquad}             \tag{1}
$$
No invariance or smoothness of $f$ is required. At $t=A_0/m^2$ and $\beta\asymp\log m$ take $n=\lceil\beta^{1/8}\rceil$. This discards an $O(\beta^{-1/16})$ share of $D$, hence an $o(W/M)$ multiple of $D$ in the weighted PC227 core cost by the bound on its maximum weight. A first unstable direction remains possible.

## 2. A small test in the scalar space

Use all translates of the length-$n$ sine product in PC227 (1). Write $q_{zi}=w_{zi}/W_n$, $W_n=\sum_z w_{zi}\asymp n^2$. Thus $\sum_z q_{zi}=1$, $\sum_i q_{zi}\le4$, with free links only. In the pinned case extend by zero and take translates on the infinite grid. Write $H_z^q=\sum_i q_{zi} h_i$. PC227 gives
$$
 W_n^2\sum_z\|H_z^q f\|^2+
 \sum_{d(i,j)\ge n}\|h_jh_i f\|^2\le(t+\Delta_n)D,\qquad
 \Delta_n=18\pi^2/(n+1)^2.                                        \tag{2}
$$
On each nonempty placement let $\chi_z$ be the ramp from zero to one on $[1/(2n),1/n]$ of $\max_{i:q_{zi}>0}L(J_i(n))$, extended constantly outside that interval. Its Lipschitz constant is $Cn$. Indeed each force and the Hessian matrix in invariant frames have uniformly bounded variation in the maximum link displacement. Each matrix row and column reads boundedly many faces with uniformly bounded derivatives, and the eigenvalues are Lipschitz in operator norm. Maxima preserve this bound. The mask reads only the placement enlarged by $n+1$.

Use the following fact even at the boundary. For every free $i$ choose one free neighbor $j$ sharing a face. Such a link exists in each cube under consideration. The mixed block $T=B_{j,i}$ has singular values $1,1,|\operatorname{Tr}U_{\rm face}/2|$ by [ST195 §1](star195.md). On a two-plane where $T$ is isometric, use velocities $v,-Tv/6$ on $i,j$. The diagonal at $i$ is bounded above by $s_i$, the norm of the six staples, and the diagonal at $j$ by six. Thus the quotient is at most $(s_i-1/6)/(1+1/36)$. In particular
$$
 s_i\le1/12\quad\Longrightarrow\quad
          \lambda_2(B_{\{i,j\},\{i,j\}})\le -3/37.
$$
This conclusion holds for **all** values of link $i$ at such a fixed exterior since $s_i$ is independent of that link.

Assume $n\ge13$, the remaining cases being trivial by increasing $C$. Set
$$
 Y_z=\sum_i q_{zi}h_i(\chi_z g_i),\qquad Y=\sum_z Y_z .
$$
For $q_{zi}>0$ and $s_i\le1/12$ we have $\chi_z=1$ throughout the conditional fiber by the pair test and interlacing. Hence $P_i(\chi_z g_i)=0$. Else [LK212c (3)](link212c.md) gives conditional Poincaré constant at most $12/\beta$. Since $P_i g_i=0$,
$$
 |P_i(\chi_z g_i)|^2
   \le \operatorname{Var}_i(\chi_z)P_i|g_i|^2
   \le C n^2\beta^{-1}P_i|g_i|^2 .
$$
Using $Y_z-\chi_z H_z^q f=-\sum_i q_{zi}P_i(\chi_zg_i)$, weighted Cauchy and both weight sums gives
$$
 \sum_z\|Y_z-\chi_z H_z^q f\|^2\le C n^2\beta^{-1}D .
$$

Each placement has $O(n^4)$ others at distance at most $5n$. Using $2ab\le a^2+b^2$ and (2), the sum of the absolute pairings of $Y_z,Y_{z'}$ over these ordered pairs is at most
$$
 C\big(t+\Delta_n+n^6/\beta\big)D.
$$
For more distant placements, $h_i,h_j$ commute and each commutes with the opposite multiplier. The individual pairing before the $q$ weights equals
$$
 \left\langle h_i(\chi_z g_i),h_j(\chi_{z'}g_j)\right\rangle
   =E\,\chi_z\chi_{z'}|h_jh_i f|^2 .
$$
Move one commuting projection to each opposite factor to see this. Summing costs at most the distant squares in (2), since $\sum_z q_{zi}=1$. Thus
$$
                       \|Y\|^2\le C(t+n^{-2})D .                   \tag{3}
$$
Here $n^8/\beta$ is bounded. The outer $h_i$ in $Y_z$ is essential for the distant pairings.

## 3. Transfer of gradient suppression

For small fixed $c>0$ set $F=1_{[0,c\beta/n]}(A)f$. The comparison $H\ge A/(A+18\beta)$ of PC227 §4 applies to the set of all free links. In fact writing $A_i=\nabla_i^*\nabla_i$, the distinct-link identity in [LK212c §1](link212c.md) gives $\sum_i\|A_i u\|^2\le\|Au\|^2+18\beta\langle u,Au\rangle$. Take $u=(A+18\beta)^{-1}f$ and pair $A_i u$ against $h_i f$ by conditional centering and Cauchy. Hence
$$
             \|f-F\|^2\le C n D,\qquad \|\nabla F\|^2\le C\beta D.  \tag{4}
$$
There is no estimate here of $D(f-F)$ by a vanishing multiple of $D$.

By HW194 (1), $\nabla F$ belongs to the weighted one-form band through $c\beta/n$. For any $q_{zi}>0$ with $\chi_z>0$, interlacing gives $L(J_i(2n))>1/(2n)$. Thus
$$
 \sum_{z,i} q_{zi} E\,\chi_z^2|\nabla_i F|^2
 \le C\left(n^2e^{-c'\sqrt\beta/n^{3/2}}+
             n^4 e^{-c'\beta/n^2}\right)\|\nabla F\|^2 .           \tag{5}
$$
Use NP194 (1) at threshold $1/(2n)$ on $J_i(2n)$ and keep the anchor component. Its lower threshold and size requirements hold since $n=o(\beta^{1/5})$ and $n^7=o(\beta)$, and the spectral threshold holds for $c$ small. For the force use HW194 (3) with one prescribed link per anchor, summing over positions in the deterministic lists of size $O(n^4)$, padding shorter lists with the anchor. No gradient of the original input is taken.

Both one-form arguments apply on pinned cubes. The weighted Hodge identity is on the compact product of free spheres with the pinned potential. In NP194 (3) restrict the normalized component partitions on the infinite grid to the free indices. All mixed blocks and spatial differences have the same bounds. The coordinate partition and frozen invariant vector fields in NP194 (4) use only free coordinates, with the same entrywise variation bounds including the incident pinned factors. HW194's squares and product rule similarly differentiate only free coordinates. The free common-face graph still has fourth-power ball growth, and adjacency ratios of its exponential weights are unchanged. Thus the band maximizations in those proofs use the actual pinned law, with constants independent of its exterior.

For $q_{zi}>0$ and $s_i>1/12$ apply the same conditional Poincaré inequality to $\chi_z h_iF$ and $F$. This gives
$$
 P_i|\chi_z h_i F|^2
 \le \frac{C}{\beta}P_i(\chi_z^2|\nabla_i F|^2)
     +\frac{Cn^2}{\beta^2}P_i|\nabla_i F|^2.
$$
The differentiated cutoff costs $Cn^2 P_i|h_iF|^2/\beta$. The squared conditional mean costs the same by conditional Cauchy and $\operatorname{Var}_i(\chi_z)$. On $s_i\le1/12$ we have $\chi_z\equiv1$ in that coordinate, giving instead
$$
 P_i|\chi_z h_i F|^2\le\tfrac13 P_i(\chi_z^2|\nabla_i F|^2)
$$
by LK212c (3). Equations (4)–(5) absorb even this larger coefficient in the exponential term, while $n^2/\beta=O(1/n)$. Thus
$$
 |\langle F,Y\rangle|\le
 \sqrt D\left(\sum_{z,i}q_{zi}E\,|\chi_z h_i F|^2\right)^{1/2}
 \le C n^{-1/2}D .
$$
On the other hand $\langle f,Y\rangle=\sum_{z,i}q_{zi}E\,\chi_z|g_i|^2$ dominates the left side of (1). Bound $\langle f-F,Y\rangle$ by (3)–(4) to finish.

## 4. A single frustrated cube

By [ST195 (1)](star195.md) the region $s_i\le6/5$ is now negligible at an interior charged link with a full free star. There is a different exclusion even if all the individual six-face sums are positive.

Consider an elementary three-cube with its twelve links and their translates by one in the unused fourth axis free. Suppose the six cube faces are central, at least one equal to $-I$. All other plaquettes are unrestricted. In the adjoint group the cube is flat, so by transporting from a corner one can gauge its links to signs. Independence of the path follows by interchanging successive steps across square faces. This is a coordinate change, transforming any pins as well. Each link occurs twice in the six signs' product, hence two distinct faces $P,Q$ have sign minus.

Take velocities $r_e u$ for a color $u\in\mathbb R^3$ on the cube, where $r$ is the sum of the two oriented boundary circuits of $P,Q$. Each cube face contributes its sign times its squared oriented curl of $r$ times $|u|^2$ by commuting the exponentials. Every outside face contains at most one cube edge, contributing in total at most $4\|r\|^2|u|^2$ since each cube edge occurs on two cube faces and four others.

* For opposite faces use matching planar orientations. Then $\|r\|^2=8$, the two curl magnitudes are four and the other four vanish. The cube contributes $-32|u|^2$.
* For perpendicular faces orient the circuits in the same direction on their shared edge. Then $\|r\|^2=10$, and the curl magnitudes are $5,5,1,1,0,0$. The two remaining faces at the ends of the shared edge have canceling side velocities. The cube contributes at most $-48|u|^2$.

In both cases the full form is nonpositive on these velocities. Choose $e$ on $P$ outside $Q$, and let $e'$ be its fourth-axis translate. It shares a face with exactly one cube edge, namely $e$. By the mixed block formula of ST195 §1, $T=B_{e',e}$ has singular values $1,1,|\operatorname{Tr}U_{\rm face}/2|$. Restrict $u$ to a two-plane on which $T$ is isometric and add velocity $-T(r_e u)/6$ at $e'$. Since the diagonal block is at most six, this improves the upper by $|u|^2/6$. The squared norm is at most $(10+1/36)|u|^2$, giving
$$
              \lambda_2(B_{J,J})\le -6/361
$$
on this free set $J$. By compactness of the finite incident link set and continuity of the principal block, the bound $-1/64$ persists when every cube face is sufficiently close to a central value and at least one is near $-I$, uniformly in all surrounding fields. Equation (1) applies whenever this witness lies in $J_i(n)$.

For a Wilson configuration beyond the star threshold, take identity links except $U_2(x)=-I$ at $x_2=0,\ 1\le x_1\le k$, independent of $x_3,x_4$, on a torus with $2\le k\le N_1-2$ where $N_1$ is the first period. Only the $(1,2)$ faces at $x_2=0$ and $x_1=0,k$ are negative. Each link sees at most one, so every force vanishes, $s_i\in\{4,6\}$ and optimizing even one charged link releases zero action. Each negative face and its third-axis translate are the opposite pair above. Equation (1) applies also to the indicated open neighborhoods, without requiring these exact fields to have positive probability.

This is local to the original Wilson action. No assertion about a blocked effective action is involved. A negative face whose companions are far from central still needs a separate argument. The construction in [CS193 §2](curl193.md) concerned one changed link and a horizontal direction for pointwise curvature. Here the two directions can be tested in the full product tangent space because the one-form bound applies before gauge restriction.

## 5. Remaining test

The Gaussian sine with mass $m^{-2}$ in PC227 §5 at zero pins has positive Hessian and no second negative direction. Its update residual is proportional to its local linear force. For centered coordinates under precision $B_0=(8+m^{-4})I-\mathrm{Adj}$, the force $B_0 x$ has covariance $B_0$. Equivalently write the potential as $x^tB_0x/2$ and change variables to give precision $\beta B_0$. The latter convention gives force covariance $B_0/\beta$ and leaves the update spectrum unchanged. At its residual the force tail beyond $1/n$ on any of $O(n^4)$ sites still vanishes by Cauchy and the Gaussian fourth moment, although the interior test fails. A hidden independent slow coordinate is also outside the exclusions.

Keep the full signed-score test and the remaining moderate staple deficits on neighborhoods with small force and at most one appreciably negative Hessian direction. This restriction alone yields no gap, vacuum uniqueness or nontrivial matching. No independent or formal verification.

[Exact finite controls](unstable229.py) enumerate the 32 possible sign patterns on the cube and all 15 pairs of faces. The wrong sign on the extra edge fails the strict improvement in the opposite-face upper. On a three-spin chain with density proportional to $(3+xy)(4+2yz)$ the distant weighted pairing is $1/8$, changing to $3/8$ if the two outer centerings are dropped. These checks test the formulas. They give no uniform estimate by themselves.

**Search and scope.** Main at de138ed5e845d9bce916d6c91d4e20b413fc55f6 and the open PR search on Wilson mass gap, including #10133 and #10114, supplied no input for this argument. Searched for heat bath with Wilson Hessian, second negative direction, Morse index and center vortices. [Laurent Michel, §2](https://msp.org/paa/2019/1-2/paa-v1-n2-p01-s.pdf#page=7) studies the semiclassical Witten operator with a Morse potential. [Manfried Faber, Jeff Greensite and Štefan Olejník, pp. 14–15](https://arxiv.org/pdf/hep-lat/0005017#page=14) discuss stability for a three-dimensional blocked strong-coupling effective action. Neither result is an input. The proof above uses the actual four-dimensional conditional Wilson projections and requires no Morse hypothesis.
