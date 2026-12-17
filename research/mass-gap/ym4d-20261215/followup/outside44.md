# OT44. An unavoidable logarithm for a class of two-direction twist comparisons

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, outside44. Same-family exploratory argument. The test is a **lower** bound on the loss paid by a change of variables on the actual Wilson law. It bounds neither the twist ratio from above nor the neutral heat.

## 1. Class and result

On the ordinary isotropic four-dimensional pure SU(2) Wilson torus of periods $n_x,n_t,n_y,n_z\ge4$ take unit quaternions, probability Haar and half trace. Let
$$
 S=\beta\sum_p(1-\operatorname{Re}P_p),\qquad
 S'=\beta\sum_p(1-\epsilon_p\operatorname{Re}P_p(Tq)).
$$
The signs give a single $xt$ twist, one negative $xt$ face at the same $(x,t)$ in each fixed $(y,z)$ plane. Here $T$ preserves product Haar and acts by $q_e\mapsto a_e(q)q_e$ on positive links, with arbitrary measurable unit multipliers. A deterministic set of $m\ge1$ whole $xt$ planes is required to be **unread**. This means *every* multiplier, even off those planes, depends only on the links other than their $x,t$ links. The complement may use e.g. triangular Haar rotations. Independent auxiliary choices can be fixed first if the requirements hold for each choice.

Put $Z=\int e^{-S}$ and $H=\min(n_x,n_t,\sqrt\beta)$. As $H\to\infty$ with $\log(n_x n_t)=o(\sqrt\beta)$, there is an absolute $c>0$ such that
$$
 \boxed{\quad
 -\log\frac{\int e^{-(S+S')/2}}{Z}\ \ge\ c m\log H,\qquad
 \mathbb E_{e^{-S}/Z}(S'-S)\ \ge\ 2c m\log H .\quad}                    \tag{1}
$$
No regularity, axis alignment or deterministic amplitude profile is needed. The first integral uses the **ordinary** denominator. For the normalized Hellinger affinity one must add $\tfrac12\log(Z_{xt}/Z)$ to its negative logarithm. In particular a small numerator can come from small twist weight itself. The second bound follows by Jensen. Thus a proof of $Z_{xt}/Z\ge\exp[-\mathbb E(S'-S)]$ pays this much in the exponent. On a cube with $n\ge\sqrt\beta$, $\log n=o(\sqrt\beta)$ and $m\gtrsim n^2$ this has the order $n^2\log\beta$ of [VT44](vortex44.md). The conclusion applies to its partition comparison whenever its transport reads $x,t$ only on the reserved rows, leaving a fixed fraction of entire planes unread. It does not bound the overlap **after marginalizing to endpoints**.

For instance a triangular map can preserve Haar without having any unread planes. Also a right rotation absorbed into the left by a link-dependent conjugation generally reads that link. Neither extension is used. In particular no bound is claimed for an unrestricted transport.

## 2. A mixed derivative forces the whole angular price

Write $F=S-S'$, $\Phi(s)=\log(\int e^{-S+sF}/Z)$, $0\le s\le1$, and $\mu_s$ for the normalized interpolating probability. Compactness and bounded $F$ give $\Phi''=\operatorname{Var}_{\mu_s}F$. With $\mathcal U$ the unread positive $x,t$ links,
$$
 \Phi''(s)\ge c\,\mathbb E_{\mu_s}\sum_{e\in\mathcal U}|\operatorname{Im}a_e|^2,\qquad \beta\ge1 .       \tag{2}
$$
This estimate allows arbitrary fixed face signs, including no twist. For a prescribed profile with $\sum_{\mathcal U}|\operatorname{Im}a_e|^2\ge L$ everywhere, the *normalized* Hellinger affinity is at most $e^{-c L}$ by convexity after subtracting $cLs^2/2$ from $\Phi$. Thus even the endpoint normalization correction for the two full laws cannot remove that price.

Indeed conditional on all but one unread link $u$, the law has density proportional to $e^{v\cdot u}$ with $|v|\le6\beta$, by incidence and orthogonality of quaternion multiplication. Every affine $g$ on this sphere satisfies
$$
 \mathbb E|\nabla g|^2\le C\beta\operatorname{Var}(g).                   \tag{3}
$$
For a direct check take the pole along $v$, $b=1+|v|$, $z=b(1-u_0)$. Its density is proportional to $e^{-(1-1/b)z}\sqrt{z(2-z/b)}$ on $[0,2b]$. The normalizer is bounded above and below absolutely, as are the first two moments from above. Two separated subintervals of $[1/4,1]$ have uniformly positive mass. Thus $\operatorname{Var}(u_0)\gtrsim b^{-2}$, $\mathbb E(1-u_0^2)\asymp b^{-1}$. Each transverse coordinate has variance one third of this last expectation by rotations. Since $|\nabla u_j|^2=1-u_j^2$ and the mixed forms vanish in these coordinates, (3) follows.

For any pair $u,v$ of distinct unread edges of a common face, $F$ is separately affine and only that face contributes a mixed derivative. Conditional on the other links, apply (3) first to the components of $\nabla_v F$ in the $u$ variable, bounding variance by the second moment, then to $F$ in the $v$ variable. This gives
$$
 \mathbb E\|\nabla_u\nabla_v F\|_{\rm HS}^2
 \le C\beta^2\,\mathbb E\operatorname{Var}(F\mid\text{all but the pair}).
$$
The same inequality sums over these pairs with right side $C'\beta^2\operatorname{Var}F$. Color the pairs so that within a color they are disjoint and no plaquette touches links of two pairs. Bounded incidence permits a bounded number of colors by greedy coloring. Given all other links, the pairs in a color are independent under $\mu_s$, and $F$ is a sum of their separate contributions plus a constant. The sum of the expected pair variances is therefore bounded by the full variance in each color. This is the step that needs the multipliers everywhere to ignore the selected links.

Here is the pointwise local calculation completing (2). On one unread face take outgoing links $X,Y$ from its initial corner, followed respectively by $U,V$ ending at the common terminal corner. In oriented order $q_1=U^{-1},q_2=X^{-1},q_3=Y,q_4=V$, write
$$
 P=q_1q_2q_3q_4,\qquad
 P'=\epsilon q_1 A q_2 B q_3 C q_4,\qquad
 A=a_U^{-1},\quad B=a_X^{-1}a_Y,\quad C=a_V.
$$
Inversion is an isometry. Use unit imaginary basis vectors $h,k$ for the tangent derivatives. For $q_1\mapsto e^{th}q_1$, $q_4\mapsto q_4e^{uk}$ the mixed derivative of $F/\beta$ is $\operatorname{Re}(h(P'-P)k)$. Its sum of squares is $3(\operatorname{Re}(P'-P))^2+2|\operatorname{Im}(P'-P)|^2$. For the same $q_1$ change and $q_2\mapsto e^{uk}q_2$ the mixed derivative is
$$
 \operatorname{Re}\left[h\left((\operatorname{Ad}_{q_1 A} k)P'-
                                      (\operatorname{Ad}_{q_1} k)P\right)\right].
$$
Replacing $P'$ by $P$ here costs at most $3|P'-P|$ in Hilbert–Schmidt norm. After replacement the matrix, up to sign, is
$$
 k\mapsto\operatorname{Im}\left[(\operatorname{Ad}_{q_1}(\operatorname{Ad}_A-I) k)P\right].
$$
The two possibly nonzero singular values before multiplication by $P$ are both $2|\operatorname{Im} A|$. Multiplication by $P$ is orthogonal and the final projection discards only one real coordinate. Hence the squared norm is at least $4|\operatorname{Im} A|^2$. Reverse the loop at the same base to get the corresponding estimate for $C$. Each positive $x,t$ link is a terminal link on one such face in its plane. Summing the three pair costs and dividing by $\beta^2$ proves (2). Just the terminal pair would miss $A$ and $C$ if $P'=P$.

## 3. Interpolation keeps both curvatures small on enough planes

The following elementary erasure estimate is the one-axis argument of [A19.1–2](audit19.md) iterated over the four axes. For any set $J$ of faces, the partition integral with the corresponding action terms deleted, ordinary or with the single electric seam, divided by $Z$, is at most $(C\beta^6)^{|J|}$. To recall the proof, first fold in time. With tangential weights $M_j$ and mixed crossing $K_j$ for layer $j$, the latter is positive semidefinite by the exponential series and commuting gauge average, including erased couplings. The twist is a closing unitary commuting with the tangential weights. Apply trace Hölder at the period $p$ to $M_j^{1/2}K_j M_{j+1}^{1/2}$, then factor each crossing into its two square roots with exponent $2p$. The resulting log partition upper bound averages the repeated crossing $j$ with repeated tangential weight $j$ or $j+1$, uniformly in $j$ and that binary choice, **untwisted**. Repeat along the other axes. The mean number of deleted terms is preserved. Terminal patterns are constant in each orientation, so the chance of any deletion is at most $|J|/V$ for $V$ sites. Their integrals are at most one. Use $Z\ge(c\beta^{-6})^V$ by restricting each link to a ball of radius $1/\sqrt\beta$ around identity, paying bounded action per face. This also proves $Z_{xt}\le Z$ with $J$ empty.

Put $D=-\Phi(1/2)\ge0$. Since $\Phi(0)=0$, $\Phi(1)\le0$, convexity gives $-2D\le\Phi(s)\le0$ throughout. For $1/4\le s\le3/4$, the entropy of $\mu_s$ relative to either $e^{-S}/Z$ or $e^{-S'}/Z$ is at most $10D$ by secants, using $|\Phi'(s)|\le8D$. The second reference is a subprobability. For either, the entropy inequality for $w$ is $\mathbb E_{\mu_s}w\le10D+\log\int e^w\,d\mathrm{ref}$ by Jensen.

Call a plane bad for a reference if any of its $xt$ plaquettes has $|1-P|>\beta^{-1/4}$ or, for the second reference, $|1-P'|>\beta^{-1/4}$. For any $j$ specified distinct planes the corresponding simultaneous event has reference mass at most
$$
 (C n_x n_t\beta^6 e^{-\sqrt\beta/2})^j .
$$
Select one witness per plane and erase it, using $1-\operatorname{Re}P=|1-P|^2/2$ or its signed counterpart. For the second law change variables by $T$ before erasure. Thus for the count $N$ of bad unread planes for that reference, expand the product defining $e^{N\sqrt\beta/4}$ to get log integral at most $o(m)$ under the size assumption. Hence if $D\le m\log H$, the expected number of unread planes bad for either reference under $\mu_s$ is $o(m)$ uniformly on this interval.

## 4. A discrete growth argument for odd flux

On a good plane put $\sigma_e=\operatorname{sign}\operatorname{Re}a_e$ (choose $+1$ at zero), $\alpha_e=\arccos|\operatorname{Re}a_e|$. Mark each face with $\epsilon_p\prod_{e\in\partial p}\sigma_e=-1$. Their number $k$ is odd. Let $R=\lfloor H^{1/8}/20\rfloor$. For every embedded square of faces of side at most $2R+1$ containing an odd number of marks,
$$
                    \sum_{e\in\partial\mathrm{square}}\alpha_e\ge c.     \tag{4}
$$
Indeed the ordinary boundary holonomy and the transformed boundary holonomy multiplied by the product of the face signs both have chord from one at most $(2R+1)^2\beta^{-1/4}=o(1)$. Peel faces along rows, using the triangle inequality and conjugation invariance. Removing the edge signs from the transformed path changes the relative center sign to minus one. The resulting products are separated by chord at least one for large $H$, while edgewise replacement costs at most the sum of $\alpha_e$. This proves (4) also for a single marked face.

Consequently $\sum_e\alpha_e^2\ge c k$ by bounded incidence. For $k<R$ start with unit squares about the marked face centers. Give a square of side $2r+1$ integer mass $r+1$. Merge any touching or overlapping two into a square of mass the sum of their masses, which suffices by bounding the coordinate spans in a common lift. The sum $s$ of masses starts at $k$ and is unchanged by merging. While $s<R$, take one disjoint square containing an odd number of marks, charge its boundary, and expand it by one layer, increasing $s$ by one. Merge again as necessary. Such a square exists by parity, and all squares embed since $R\ll\min(n_x,n_t)$. Previously charged edges are strictly interior to some current square, so none is charged twice. By Cauchy and (4) the charge in squared angles is at least $c/s$ at each expansion. Combining $k$ and $\sum_{s=k}^{R-1}1/s$ gives
$$
                 \sum_e |\operatorname{Im}a_e|^2\ge c\log H
$$
since $\sin\alpha\ge2\alpha/\pi$ on this interval. This argument permits arbitrary cancellations, moving defects and noncommuting rotations.

If $D>m\log H$ we are done. Otherwise §§2–3 give $\Phi''\ge c m\log H$ on $[1/4,3/4]$. The midpoint second difference on that interval and $\Phi\le0$ prove (1).

## 5. The prescribed profile on a whole trajectory

For [VT44 §§3,5](vortex44.md) the conclusion can be strengthened without §3 here. Fix the Gaussian variables and translations there, and either sign of (3) in that note. Every $x,t$ route uses $y$ in a reserved set of at most $1+2n/s_0$ values by the slot congruence with $s_0=1024$. In particular the nonreserved planes are unread, even when a multiplier on a reserved edge uses that edge itself. For the prescribed form (7) of VT44 write $s_*$ for its large side parameter ($S$ there). At level $j\to j+1$ for $2\le j<s_*/2$, the path in its definition has not stopped. The unit current splits over at most $2j$ dual edges, each carrying at most $1/j$ by the uniform slope. Distinct levels use disjoint edges. For a fraction $u$ there, $\sin^2(\pi u)\ge4u^2$. Cauchy gives
$$
 \sum_{e\in\mathcal U}|\operatorname{Im}a_e|^2
      \ge c n^2\sum_{2\le j<s_*/2}j^{-1}\ge c' n^2\log H .
$$
Here $s_*\asymp H$ and $H$ tends to infinity. By (2) this gives negative log **normalized** affinity and both relative entropies at least $c n^2\log H$ for the full trajectories, with no upper size restriction. Indeed the negative log affinity equals $(\Phi(0)+\Phi(1))/2-\Phi(1/2)$, and each entropy dominates twice that by Jensen.

This also works on the finite slab of VT44 with the same arbitrary integrable nonnegative boundary factor of positive integral at both ends of the comparison. Use the unread normal edges strictly interior to the slab and ignore their outermost layer for the angular count. The support margin in VT44 §5 ensures both adjacent mixed pairs and the terminal pair used to count each contributing edge lie in the interior. All conditional densities in (3) are unchanged in form. The statement is conditional on the auxiliary choices or keeps those choices in the full law when both laws have the same mixing weights. Marginalizing endpoints, interior variables or auxiliary choices can increase affinity. For the torus $Z_{xt}\le Z$, so this prescribed comparison also pays the stated order in the forward mean action difference under the ordinary law for each sign. For $n<\sqrt\beta$ this argument does not price the additional $\beta/H^2$ term of VT44.

## 6. Sources, scope and controls

The [prior digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round44.md) and [previous handoff](sources43.md) led to the two-direction test. I compared [SG34 §1](score34.md), [OD43B](odcheck43.md), [SC35 §1](contraction35.md) and [NT43 §5](neutral43.md). Searches on 17 December 2026 on main and in open pull requests for mixed derivative Wilson twist, ball construction flux and Hellinger twist returned no direct hit. Targeted literature searches covered posterior covariance, stochastic localization, variance lower bounds for learning graphical models and vortex growth. I chose a variance lower bound because it tests the full change of law without assuming log concavity of the transformed Wilson marginal.

* Nishanth Dikkala, Constantinos Daskalakis, Yuval Dagan and Anthimos Vardis Kandiros, [Learning Ising models from one or multiple samples](https://par.nsf.gov/servlets/purl/10279765), §6.3.1 Lemma 6 and §6.3.2 pp. 24–25, lower-bound the variance of a linear statistic for their bounded-interaction Ising law with conditional variance floor. They first control off-diagonal covariances in the small-interaction case and then use a conditioned subset retaining squared coefficient mass. Here a bounded-degree coloring makes **pairs** independent conditional on the rest. The mixed derivative on continuous spins recovers the rotation lost to affine nuisance terms. No Ising constant or weak-interaction assertion is used.
* Etienne Sandier and Sylvia Serfaty, [Global minimizers for the Ginzburg–Landau functional below the first critical magnetic field](https://ems.press/content/serial-article-files/17209), §3 before and at Proposition 3.1, pp. 135–136, dilate and merge balls with degree-dependent cost and controlled total radius, crediting Robert Jerrard. Their construction involves continuum maps with a gradient bound and the initial ball estimates of Lemma 3.1. Here nearest-center parity, integer square mass and the two curvature bounds replace those hypotheses. All comparison estimates used here are derived above.

[Finite control](outside44.py) tests the three mixed derivative blocks by direct quaternion multilinearity and exact fractions. A central pair alone misses two nonzero adjacent blocks. A discrete Abelian flux checks parity and exact shell lengths check the prescribed current. The last calculation illustrates a limitation. Tensor either normalized trajectory law with the same independent neutral two-state stationary chain, eigenvalues $1,e^{-aE}$. Its path density cancels in the affinity and its partition cancels in a twist ratio. Its centered return at physical time one is $e^{-E}$ for $1/a$ integral. Choosing $E=1$, $E\downarrow0$ or $E=0$ separates a gapped direction, a soft direction and an extra static label. A gapless positive continuum of rates can instead be approximated by independent chains at $E=j/k$, $1\le j\le k$, with equal squared coefficients $1/k$. Their centered return tends to $(1-e^{-t})/t$, and the ratio over any fixed increment tends to one after a diverging wait. A nonzero arbitrarily small weight on a static label likewise survives late reweighting. These controls extend the model and do not produce extra Wilson states. Next test the **marginal** likelihood ratio after the interior is integrated out, where the mixed derivatives on private links cannot be retained by this proof. No physical edge, uniqueness or continuum matching follows.
