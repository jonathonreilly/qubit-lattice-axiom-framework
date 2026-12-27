# HP218. A single positive heat on at most $s+2$ momenta detects every Wilson survivor

27 December 2026 UTC. Working estimate for pure isotropic four-dimensional Wilson SU(2), periodic spatial cube of side $s\ge4$, probability Haar and $\beta>0$. This replaces the opposite-momentum tensor square of [PM216](pair216.md) by one amplitude with a restricted set of momenta. The reduction uses multiplication **on a common stationary row**. No cost for an independent physical copy is required to see a missing momentum. A heat upper on the reduced set is still open.

## 1. A norm comparison at every interval

Use the true positive transfer $T$ of [PG217 §2](gram217.md), $K=T/\|T\|$, the positive unit Perron function $\phi$, $\mu=\phi^2 dx$ and $P=\phi^{-1}K\phi$ acting on gauge-invariant row readings in $L^2(\mu)$. It is a reversible Markov operator with nonnegative spectrum. Every signed permutation of spatial axes preserves the Wilson action and product Haar. Reverse the link and invert its matrix on an orientation change. These maps and spatial translations commute with the transfer and fix $\phi$ by simplicity. They act on momenta by the ordinary signed permutations. These are symmetries of the true row. We need no reflection action on a discretization.

Write momenta as residues in $(\mathbb Z/s)^3$ and put
$$
 A=\{(a,0,0)\},\qquad D=\{(u,v,v):2u=2v=0\},\qquad J=A\cup D .
$$
Thus $|J|=s$ for odd $s$, $s+2$ for even $s$. Let $g(j)$ be one minus the operator norm of $P^j$ on the centered space, and $g_J(j)$ the same loss restricted to the direct sum over $J$, still removing just the vacuum. For **every** integer $j\ge1$,
$$
                    \boxed{\quad g_J(j)/4\le g(j)\le g_J(j).\quad}   \tag{1}
$$
In particular the same lower loss holds on the normalization of any nonzero centered survivor after an arbitrary previous wait. It holds even for states arbitrarily concentrated under $\mu$.

**Proof.** For $z=(a,b)\in\mathbb C^2$ put
$$
 F(z)=(|a|^2-|b|^2,\,2a\bar b)/|z|\in\mathbb R\oplus\mathbb C,
 \qquad F(0)=0.
$$
This radial extension of the Hopf map has $|F(z)|=|z|$ and is 2-Lipschitz in Euclidean distance. For unit $z,w$ direct expansion gives $|F(z)-F(w)|^2=4(1-|\langle z,w\rangle|^2)\le4|z-w|^2$. At radii $r,t$ the squared output distance is $(r-t)^2+rt|F(z)-F(w)|^2$, so the same bound holds. For geometric context see Dennis DeTurck, Herman Gluck and Peter Storm, [§1, pp. 1370–71](https://msp.org/agt/2013/13-3/agt-v13-n3-p04-s.pdf#page=2), where the base uses the submersion metric. No topological minimality statement is needed.

By orthogonality it suffices to consider one centered unit $f$ at momentum $p$. If $2p=0$, two coordinates are equal, so a permutation puts it in $D$. Otherwise permute to make $2p_1\ne0$, take $R$ to be reflection in that coordinate and $b=f\circ R$. The real component of $F(f,b)$ is translation invariant and has mean zero by exchange under $R$. The complex component has momentum $(2p_1,0,0)$, hence mean zero. Both are gauge invariant, including on the invariant set of simultaneous zeros. The sum of their squared norms is exactly two. With
$$
 \mathcal E_j(f)=\tfrac12 E_{\mu P^j}|f(X)-f(Y)|^2
                =\langle f,(1-P^j)f\rangle,
$$
summing component energies gives
$$
  2g_J(j)\le \mathcal E_j(F(f,b))
     \le4[\mathcal E_j(f)+\mathcal E_j(b)]=8\mathcal E_j(f).
$$
This works directly for all $L^2$ inputs. An unnormalized product would require a fourth moment and could be nearly zero for disjoint supports. A pair of **independent** rows would not give a one-row test. This proves (1).

## 2. A positive amplitude, independent draws and the rate

Let $\Pi_E$ for $E=A,D$ be the average of translations over the annihilator $E^\perp$. It is an entrywise nonnegative orthogonal projection onto precisely those momentum spaces. Use $Q=(\Pi_A+\Pi_D)/2$, with weights $q_p=(1_A(p)+1_D(p))/2$. For odd $s$ use just $Q=\Pi_A$. For even period $B=2t$ set
$$
 h_p=\operatorname{Tr}_p K^B,\quad H_B=\sum_p h_p,\quad
 Z_B=\operatorname{Tr}(Q^2 K^B)=\sum_p q_p^2 h_p .
$$
If $\rho_J$ is the largest centered transfer ratio on $J$, then
$$
                  \rho_J^B\le4(Z_B-1),\qquad h_0\le Z_B .            \tag{2}
$$
All multiplicities at zero momentum are retained. The extra sectors in $D$ are needed on the even cubes below. The sum of projections need not be a projection.

Use the finite positive matrix $M$ in [PG217 (3)–(6)](gram217.md) at accuracy exponent $a>0$, with its translation permutations. Denote finite quantities with hats. The characterwise eigenvalue **sum of absolute errors** in PG217 (5) gives $|Z_B-\widehat Z_B|\le e^{-a s^3}$ for all such $B$. Now let
$$
 Y=M^t/\|M^t\|_{\rm HS},\qquad C=QY,\qquad W=\|C\|_{\rm HS}^2,
 \qquad J_* = C^{\circ2}/W .
$$
Translation invariance and the positive top vector give $\|C\|_{\rm op}=\|Y\|_{\rm op}$ and $W/\|C\|_{\rm op}^2=\widehat Z_B$. So the maximum affinity of $J_*$ to a product probability is $1/\sqrt{\widehat Z_B}$ by taking the nonnegative unit singular vectors. The finite matrix only implements the heat, with (1) applied on the original Wilson law.

For exact draws write $Q=\sum_g w_g U_g$ with $w$ the indicated mixture of uniforms. Take $(g,h)$ with probability $w_g w_h a_{gh}/W$, $a_{gh}=\langle U_gY,U_hY\rangle_{\rm HS}$. Given the shifts, take **one** pair $(i,k)$ with law $(U_gY)_{ik}(U_hY)_{ik}/a_{gh}$. This expands the square exactly. For $n$ repetitions independently redraw the shifts and the conditional pair every time. The labels cost $O(n s^3\log(2+\beta+a))$ bits and the shifts $O(n\log s)$ bits by PG217. The mass $W$ is at least $\sum_g w_g^2$ by the diagonal shifts, in particular at least $1/(4s^2)$. This lower bound is not a bound on the complexity of computing or sampling the weights.

If a signed rank-$r$ matrix approximates $J_*^{\otimes n}$ with total entrywise error $\epsilon<1$, [AH216 (3)](adhesion216.md) gives
$$
 Z_B-1\le
 \left(\frac{r(1+\epsilon)}{(1-\epsilon)^2}\right)^{1/n}-1+e^{-a s^3}.
                                                                    \tag{3}
$$
Compared with [PG217 (7)](gram217.md), there is no second conditional pair, and we only need an upper on a weighted sum of at most $s+2$ sector heats. No assumption about independence within a Wilson row was made.

For $m$ bonds per unit time take $L=s/m\to\infty$ at each sufficiently large fixed $m$, then $m\to\infty$, for example at $\beta\asymp\log m$. Let $B\sim C_*m\log L$ with $C_*>0$. An upper $Z_B-1\le L^{-\gamma+o(1)}$ with fixed $\gamma>0$ suffices. This follows in particular from polynomial $r$ in $L$, $\epsilon$ bounded away from one and $n=\lceil L^\gamma\rceil$ in (3). Then $\liminf_s(-m\log\rho_J)\ge\gamma/C_*$ by (2), for every such $m$. At $j=1$, (1) gives
$$
 \liminf_m\liminf_s(-m\log\rho)\ge\gamma/(4 C_*),
 \qquad \rho=\|P\|_{\mathbf 1^\perp}.                               \tag{4}
$$
Indeed use $\rho\le 1-(1-\rho_J)/4$ before refinement. At any fixed physical increment $u>0$, the corresponding upper on the centered norm is $e^{-\gamma u/(4C_*)}$ in the iterated upper limit. This estimate is independent of the earlier waiting time. It transfers to a limit with convergent centered norms and time matrix elements on a total set, preserving the vacuum vector, by density. Existence, totality and nontriviality of such a matched limit remain separate.

Even full heat follows at a larger constant in the period. Positivity of $\operatorname{Tr} U_g K^B$ by kernel integration yields $h_p\le h_0$ by Fourier inversion. Therefore for any integer $b\ge0$,
$$
                  H_{B+b}-1\le \rho^b s^3 Z_B.                        \tag{5}
$$
Taking $b\sim c m\log L$ with $c>12C_*/\gamma$ gives power decay for all sufficiently large $m$. The large period shift in (5) is unnecessary for (4).

## 3. What can and cannot be lost

* The factor four in (1) cannot be improved for the general symmetry and positivity inputs. Let $4\mid s$ and use three independent unit circle heat kernels with time parameter $\tau>0$ and top vector one. Their product has eigenvalues $e^{-\tau|k|^2}$, $k\in\mathbb Z^3$, by wrapping independent Gaussian increments of variance $2\tau$. A lattice translation $x$ adds angles $\pi p_i\cdot x/2$ with $p_1=(1,2,2)$ and its two permutations $p_i$ placing 1 in slot $i$. Axis signs and permutations act by the corresponding signed permutations on the angles, since $-2=2$ modulo four. A Fourier mode has momentum $(s/4)\sum k_i p_i$. Cost one has three nonzero coordinates and one odd residue modulo four, costs two and three have at least two odd residues. None belongs to $J$. Cost four is attained by $2p_1$ on the axis. Thus $g(1)/g_J(1)\to1/4$ as $\tau\downarrow0$. These are comparison laws without Wilson identification.
* Dropping the even-side addition can fail outright. Let every unit translation exchange the two states of a fair bit and let the centered ratio be $e^{-1/(mL^2)}$. Cubic symmetries act trivially. Its momentum is $(s/2,s/2,s/2)$ and the axial heat is one. For the double-half orbit use the four sign triples with product one, uniform law and the same refresh ratio. Translate by multiplying by the three characters permuting $(0,s/2,s/2)$. Their product is trivial and the translation action is transitive. Cubic symmetries permute the signs. The three coordinate functions exhaust the centered space and the axial heat is again one. The order-two addition detects both. A translation-invariant bit of arbitrarily small stationary mass at the same energy is already detected by the zero sector. No lower on an overlap entered (1).
* In a massless Bose cube with the zero oscillator omitted, an axial quantum of momentum $2\pi/L$ alone makes $Z_B-1$ bounded below away from zero at these periods, since $B/(mL)\to0$. A bit with fixed positive physical energy $E$ instead has $Z_B-1=q_p^2 e^{-BE/m}$ if its character belongs to $J$. Passing the test is possible in a massive system. A massless mode whose momentum is outside $J$ cannot escape (1) on systems satisfying its hypotheses.
* The reduction can change the required accuracy by powers. Take the regular translation action on $s^3$ points and uniform refresh with centered eigenvalue $\rho$ such that $\rho^B=L^{-a_0}$, $1<a_0<3/2$. Then $Z_B-1=O_m(L^{1-a_0})$ vanishes while $\sum_p h_p^2-1=(s^3-1)L^{-2a_0}$ diverges. This tests the difference at the **same** period with a positive physical edge tending to $a_0/C_*$. It also illustrates why (5) changes period.

**Decision.** Attack the ordinary one-pair estimate (3) or a direct lower for $g_J$ on a physical interval. Keep the paired test if its doubled construction allows extra cancellations. Zero momentum alone can miss a surviving character. A count of low states in a moving patch is unnecessary for (1). Main de138ed5 and open PR searches for “axial momentum” and Hopf with Wilson and momentum found no matching estimate. [Finite checks](hopf218.py) use exact integers for the residue orbits, transfer controls and squared Hopf inequalities. Independent verification, the interacting upper and the full general Yang–Mills problem remain open.
