# SM75. Conditional prediction across a known spatial region with holes

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on the supplied Wilson action. No framework axiom, empirical input, independent check or standing claim.

Use the stationary law and reflection input of [PR75](predict75.md). On the time-zero plane use $X_i$ for the triple at base $i$, $B_R=[-R,R]^3\cap\mathbb Z^3$. There are absolute $C,c$ and finite $C_\beta$ uniform in the state such that for every nonempty $S\subset B_{\lfloor R/2\rfloor}$, $k=|S|$, $R\ge8$,
$$
 I(X_S;X_{B_R^c}\mid X_{B_R\setminus S})
                    \le C_\beta k e^{c\beta k} R^{-1/2}.          \tag{1}
$$
In fact the same bound holds for **arbitrary** $S\subset B_R$ if the exterior starts outside $B_{4R}$ and one conditions on $B_{4R}\setminus S$. Below we prove both with a choice of scale that keeps a positive fraction of translates. For one missing site the estimate applies to the whole exterior, with all the intervening links known.

As a consequence one may omit infinitely many sites in the relative tail problem of [two-slab][two] (734), (1070). Let $\mathcal P$ be the exact observation of all triples except on a deterministic set $D$. If along unbounded radii $R$,
$$
     k_R e^{c\beta k_R} R^{-1/2}\longrightarrow0,\qquad
                         k_R=|D\cap B_R|,                         \tag{2}
$$
then
$$
     \bigcap_{l\ge1}\left(\mathcal P\vee X_{B_l^c}\right)
       =\mathcal P,\qquad
     \mathcal C^t_{\mathcal P}=\mathcal C_{\mathcal P}
       =\mathcal P.                                               \tag{3}
$$
Completions are understood. This covers a sufficiently small positive multiple of $\log R$ missing sites along a subsequence. No bound on their locations inside the cube is needed. In the proof of (3) one needs holes all the way to the boundary of a cube. We give the version of (1) with an interior margin first and then address this issue explicitly.

## 1. Translated groups

Use the side-$L$ comparison of [PL75 §1](plane75.md) with $j=1$, so $D(P\Vert Q)\le C_\beta L^2$. Choose any group of $k$ bases and a family of $M$ of its distinct translates inside this cube, each at least two layers off the faces. In the jump part of PR75 §1 replace the sum of generators by the sum over this family of $\Pi_J-I$ for simultaneous Haar refreshment of all triples on a translate $J$. Under $Q$ each term of the likelihood derivative has conditional mean zero given the other links outside its own group, and absolute value at most $R_k=e^{36\beta k}$. This counts at most $18k$ touching plaquettes with half-trace oscillation two. Color the translates so that two of the same color neither overlap nor share a plaquette. At most $C k^2$ colors suffice, since a conflict fixes a relative displacement among a bounded number for each ordered pair of bases. Given the complement of a color the group terms are independent. Thus the argument of [NS75 §1](noise75.md), followed by the four projections in PR75, gives for the double-centered sum $K$
$$
            \log E_Q e^{\lambda K}
                \le C M k^2 R_k^2\lambda^2
                         \quad(\lambda\in\mathbb R).
$$
Here Hölder costs one factor of the number of colors in the quadratic bound. Entropy duality and optimization give $E_P K\le C_\beta \sqrt M k R_k L$.

No noise is now needed. By (708) and the group version of PR75 (6), $E_P K$ is exactly the sum over translates of the expected squared $L^2(dz)$ distances
$$
 \left\|
 \sqrt{\frac{\rho_J(z\mid X_{J^c})}{\rho_J(X_J\mid X_{J^c})}}
   -\sqrt{\frac{\rho_J^Q(z\mid x_{\rm box\setminus J})}
                  {\rho_J^Q(X_J\mid x_{\rm box\setminus J})}}
 \right\|_2^2 .
$$
In the first ratio use the full plane, in the second just the central cube. For clarity, the ratio for changing the entire group is still a product of the two half ratios as all affected terms are in the two closed half strips. The conditional expectation of that product is a square, exactly as for one triple. This uses none of the outside spatial seams of the reference.

Both densities lie in $[R_k^{-1},R_k]$ even after conditioning down. The norms before normalization are at least $R_k^{-1/2}$. The squared distance of normalized vectors is therefore bounded by $4 R_k$ times the original one. The divergence between the densities is at most $4R_k^2$ times that normalized squared distance by the chi-squared bound. Thus the **mean** divergence from the true full conditional density to the box predictor is at most
$$
                   C_\beta k R_k^4 L/\sqrt M .                    \tag{4}
$$
This argument permits $c=144$ in (1).

For $S\subset B_{\lfloor R/2\rfloor}$ take a cube of side $L$ close to $3R/2$, translated relative to $S$ so it stays inside $B_R$ and two layers away from $S$ on all faces. There are at least $c_1 R^3$ choices for sufficiently large $R$. Equivalently translate $S$ in the reference cube. By stationarity each predictor, pulled back to $S$, uses a subset of $B_R\setminus S$. The optimal predictor on this last set has no larger mean divergence than their average. Its cost is the conditional information in (1). Bounded remaining radii are covered by increasing $C_\beta$. Replacing $R$ by $4R$ gives the stated enlarged version.

## 2. Missing sites at the rim

One cannot simply use (1) on the sites inside $B_R$ while assuming that the rest of $B_{4R}$ is known. Instead, among the integer radii between $\lceil R/2\rceil$ and $R$ there is an interval of consecutive radii with no missing site of length at least $c_2 R/(1+k_R)$ when (2) holds and $R$ is large. This follows by deleting at most $k_R$ radii. With $a,b$ its first and last radii, take $S=D\cap B_b\subset B_{a-1}$. Translate a cube of side close to $a+b$ containing this $S$ with margin two inside $B_b$. This gives $M\ge c_3 (R/(1+k_R))^3$ in (4), and therefore an extra factor $(1+k_R)^{3/2}$.

To keep (2) as stated choose **$c=150$** there and in the theorem. For each fixed $\beta>0$ the extra factor is absorbed by $C_\beta e^{6\beta k_R}$, and (2) implies $k_R=O_\beta(\log R)$, so the interval argument applies. At $\beta=0$ the plane is independent Haar and the conclusions follow directly by independence and the tail zero-one law. For $\beta>0$ the bound obtained is
$$
              I(X_S;X_{B_b^c}\mid X_{B_b\setminus S})=o(1) .
$$
If $S$ is empty its cost is zero. Fix any finite subset $F$ of the missing sites. For all sufficiently large selected radii it lies inside $S$. The conditioning just displayed consists of all observed sites in $B_b$. Add the observed sites outside $B_b$ to the conditioning by the chain rule, dropping their own information cost. Restrict the first argument to $X_F$. Thus $I(X_F;X_{B_b^c}\mid\mathcal P)=o(1)$. Every event of the intersection in (3) belongs to the observation joined with each of these exteriors. Data processing gives conditional independence of this event from $X_F$ given the observation. Increase $F$ to all missing sites. The event itself is a function of the whole plane, hence is measurable given the observation. This proves the first identity in (3), and (1070) gives the other two.

The conclusion does not apply to independently missing sites of any fixed positive density. At such a density the number of affected plaquettes in the simultaneous refreshment is extensive. The exponential factor in (4) then defeats the surface saving. Nor can one remove the known part of the annulus in (1) by monotonicity of conditional information.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/cac8fc6829e6a8bf0dc9929aea9c0e37255af07a/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
