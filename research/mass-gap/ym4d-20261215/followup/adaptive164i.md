# AD164i. A Wilson cut with adaptive subdivision

22 December 2026 UTC. OpenAI Codex. Working proof on [TC164i](tile164i.md), [HW161i §§1,3](wall161i.md), [SX161i §2](sharp161i.md), [MG160i §§2–3](band160i.md), [AR160i §3](area160i.md) and their stated inputs. Independent verification open. Use the same isotropic four-dimensional SU(2) Wilson law with probability Haar and one cost $\beta|1-U_p|^2/2$ per face. Keep the cell fractions of TC when cutting.

## 1. Arbitrary pins

For integer radii $0\le r<R$ put $d=R-r$, $S=R^3$. With $P_u$ the inner closed-cube marginal under the filling with fixed tangential outer links $u$, set
$$
 \Gamma(r,R)=\sup_{u,v,A,B}
      \left|\log\frac{P_u(A)P_v(B)}{P_u(B)P_v(A)}\right|.
$$
Use events of positive Haar mass. For each $\epsilon>0$, uniformly as $\beta\to\infty$,
$$
 \boxed{\qquad
       \Gamma(r,R)\le C_\epsilon R^3\beta^\epsilon
                           (\beta^{-1/2}+\beta/d^3).
 \qquad}                                                          \tag{1}
$$
In particular the cost for $d$ comparable to $R$ is $O_\epsilon(\beta^\epsilon(R^3/\sqrt\beta+\beta))$. The $\beta^{1/3}/d$ term in SX has disappeared. The argument estimates the integral on the portion of configuration space selecting each cut, and pays for the selection.

## 2. One frame before choosing any cuts

Write $J=1+\log(2\beta)$, allow fixed powers of $J$ in $\lesssim$, and take $0<\epsilon<1/20$. Fix
$$
           a=\epsilon/6,\qquad \eta=a/10,\qquad
           L\asymp\beta^{-a}\min(d,\sqrt\beta)
$$
with $L$ dyadic, rounding down. If the unrounded length is less than two, the crude outer-face estimate $C\beta S$ suffices in (1). Otherwise take $h=\lfloor d/4\rfloor$ and
$G=\Gamma(r,r+h)+\Gamma(R-h,R)$.

Draw independent fields under $(u,A),(v,B)$, the notation including conditioning on the indicated inner event. By AR §3 the marginal of each on the middle band between radii $r+h$ and $R-h$ has density at most $e^G$ against the ordinary stationary reference used in SX. The outer pin costs the second term. At its inner boundary divide the inner-event filling probability by its average, costing the first. This does not condition the reference on a potentially rare event.

On the middle third, enlarged by $d/100$ at both ends, choose a frame for each draw minimizing the sum of fourth powers of shortest log lengths. Their combined sum $F$ satisfies
$$
             E F\lesssim S d(\beta^{-2+4\eta}+d^{-4})
                                  +G\beta^{-1+\eta}.               \tag{2}
$$
This is SX (2), since lengths and chords are comparable. To recall its range, the MG covering uses largest dyadic radius comparable to $\min(\beta^{1/2-\eta},d/10000)$ with the fixed geometric factor small enough for the available extra band. At scale $l$ the neighborhood has $O(Sd/l^4)$ centers. On a color class of disjoint tests the probability of any $k$ prescribed failures is at most $\exp(-c\beta^{1-\eta}k)$ by SX §2 using [SQ160i (6)](pressure160i.md). These patch estimates use a local comparison torus even if $R$ is arbitrarily large. Expanding the exponential of the failure count and paying $G$ once per color and scale gives the second term. MG (4) charges the count and the top cover, with only logarithmic factors. This argument also works for $d<\beta^{1/3}$ as soon as the largest radius is at least one, since it makes no use of the fixed tile side in SX (3). The chosen frames are measurable by compact minimization as in [PA160i §3](pinned160i.md).

## 3. A family of fixed exchange geometries

Choose an integer $j$ uniformly among levels between $r+2d/5$ and $r+3d/5$. Color vertices by whether their maximum coordinate radius is $<j$ or $\ge j$. Independently shift the full lattice grid of side $L$ by an integer vector uniform modulo $L$. Subdivide each cube dyadically down to unit cells, using the induced grids. A cube is cut if it contains vertices of both colors. All cut cubes are in the framed band for sufficiently large $\beta$. At side $l$ there are at most $C S/l^3$ of them, by the volume of a thickness $O(l)$ neighborhood of the level.

Use just cut roots. On a visited cut cube of side $l\ge2$ stop if **both** sampled arrays in the chosen frames satisfy the $F_T\le\tau$ test of TC §1. Otherwise split, visiting only cut children. Stop on every cut unit cell. Let $N$ be the number of visited cut cubes, counting internal ones too. Let $D_T$ be the nonnegative change bound of HW (3) for each stopped cube of side $l\ge2$ using its two ordinary wall arrays and this $j$. Use the bound formed by summing the affected entries there, allowing any new straddling logs of length at most $\beta^{-1}$. Put $D_*=\sum D_T$. For a fixed pair of framed fields, averaging over the grid shift and level,
$$
            E_{\rm grid,j}(N+D_*)\lesssim S/L^3+(L/d) F .           \tag{3}
$$

For $N$, charge at most sixteen visits to each failed cut parent. At each side sum the test over **all** cubes contained in the band, before imposing the cut. Expected wall incidence of a fixed link is $O(1/l)$ by uniform residues and bounded multiplicity. Thus the expected sum of both tests is $O(F)$, and the number failing has mean $\le C F/\tau$. Each fixed cube is cut on at most $l$ levels by the Lipschitz property of the radius. Multiplying by $C l/d$ and summing proves the claim for $N$.

For $D_*$ include any cut cube that passes at its own scale and either is a root or has a failing parent. Their possible levels lie in one interval of length $\le l$. For a wall entry $e,f$ the number of levels affecting it is at most $C(1+|z_e-z_f|)$, with base vertices $z_e,z_f$. This includes a straddler at either entry. The $-4$ kernel of HW and three-dimensional shell counts give, for a given passing cube, the upper
$$
       E_j[1_{\rm cut}D_T]
          \le \frac{C J}{d}\left(\sum_{\partial T}|b|^2
                                                   +l^3\beta^{-2}\right)
          \le C J l/d .                                            \tag{4}
$$
Both fields are counted. The last inequality uses $l\sum|b|^4\le 2\tau$ and $l\le\sqrt\beta$. Summing this over **all** passing cubes at fine scales would cost too much. For $l<L$ keep the requirement that the parent failed, dropping only earlier ancestors. This condition is fixed before averaging $j$ because the tests use the already chosen frames. Every possible cut child has a parent entirely in the band. There are at most $16 C F/\tau$ such candidates in grid expectation at each fine scale. The number of possible roots anywhere in the band is $O(Sd/L^4)$. This proves (3), with the parent requirement retained in using (4).

## 4. Integrating out the selected variables

Fix the level and the entire grid. Temporarily fix one tree pattern $\mathcal T$ of the stops and splits, of size $N$. It splits the old measure into a portion with this pattern and the rest. All subsequent integration in the old law in this paragraph concerns that portion only. Each unit cell belongs either to a stopped cut tile or to a single-color remainder. A tile interior consists of all its nontangential links, equivalently the links off its boundary subcomplex. Every cell incident to an interior link belongs to that tile. Retain all links except the stopped tile interiors and links straddling the cut. Count a straddler in a tile interior only there. The other straddlers are walls, at most $C\sum_T l_T^2$ of them, where $T$ ranges over the stopped tiles. Indeed each three-dimensional wall has at most $C l_T^2$ edges crossing a specified maximum-radius level, by counting each varying direction at the two possible positions. Every cell incident to a straddler is cut. These facts still hold where a large wall meets several small ones.

Exchange the retained links with both ends below $j$ and keep the others. This is a fixed permutation at fixed geometry. The product of the two weights of all remainder cells, including complementary face fractions, is unchanged. The inner events exchange and the outer pins stay put. On each new boundary vertex use the old frame from the field supplying its color to that new copy. Thus in these frames the retained wall logs are the prescribed permutation. On the straddling wall links integrate over caps of log radius $\beta^{-1}$ about identity in the new frames. A shared link uses the same cap on all its incidences. The cost in negative log Haar mass is at most $C J\sum_T l_T^2\le C J\beta N$. Even for the new arrays $l\sum |b'|^4\le 2\tau+C l^3\beta^{-4}\le 10\tau$ on every nonunit tile. This is the only restriction needed for the lower in TC.

Here is a more explicit measure comparison. Write $z$ for old retained variables, $y$ for old straddling wall variables, and $I(z,y)$ for the old integral over interiors restricted to this pattern, with just the stopped-tile weights. Write $I'(z)$ for the unrestricted new integral over both straddling walls and interiors using the permuted $z$. For **each** old full draw realizing this pattern at $z,y$,
$$
                  I'(z)\ge I(z,y)\,\exp(-C J\beta N-\beta D_*).      \tag{5}
$$
Indeed $I(z,y)$ is bounded by the product of the old restricted tile integrals $Z(\mathcal G)$, since the pattern implies membership in each such event. Apply TC (1) to these integrals using the boundary frames from **that draw**. TC covers every good filling for each of those choices. Apply its lower to the new tile integrals throughout the caps. The factors $G_\beta$ cancel, and the sum of the two quadratic changes per tile is bounded above by $D_T$. On unit cells use only boundedness of the energy, at cost $C\beta$ each. No conditional independence of the chosen frames or of the stopping decisions is used.

The left side is independent of all old interiors and $y$. Average the right side in the conditional old interiors on the pattern when $I>0$, taking zero otherwise, then in probability Haar for $y$. Restore the common remainder weight and integrate $z$. The resulting exchanged-to-old partition ratio is at least
$$
        E_{\rm old}\big[1_{\mathcal T}\exp(-C J\beta N-\beta D_*)\big]
$$
with the ordinary normalized pair law of §2. To combine patterns, give a stop or split one bit per visited cube in a fixed traversal. Roots and cut children are known at this geometry, so the resulting binary descriptions are prefix-free and $\sum_\mathcal T 2^{-N}\le1$. Multiply each lower by $2^{-N}$ and add. This step avoids a data-dependent change of variables or free selection of a subdivision. Finally average the lower over grids and levels and apply Jensen. Interchanging the event names for the reverse sign gives the same estimates.

## 5. Width induction

From (2)–(5), with fixed log losses,
$$
 \Gamma(r,R)\lesssim \beta S/L^3+
          S\beta L(\beta^{-2+4\eta}+d^{-4})
                  +\beta^\eta (L/d)G .
$$
The middle term is absorbed by the first since $L^4\le\min(\beta^{2-4a},d^4)$ and $\eta<a$. Thus for any fixed $\delta>0$ at sufficiently large $\beta$,
$$
       \Gamma(r,R)\le C_{\epsilon,\delta} S\beta^\epsilon
                    (\beta^{-1/2}+\beta/d^3)+\delta G .             \tag{6}
$$
Indeed $3a<\epsilon$ and $L/d\le\beta^{-a}$. Both smaller widths are at least $d/5$ and both outer radii at most $R$. Take $250\delta<1/2$, increase the leading constant for the crude start and induct on integer width. This proves (1).

## 6. Impact on the entire endpoint record

Under the volume-first assumptions of [MA57 §1](match57.md) take records of widths at most $Am$ and gap at least $b_0m$ with $A,b_0>0$ fixed. Enclose one in a cube of comparable size with clearance comparable to $m$ before reaching the other. Use (1) with one event the whole space and average in the boundary pins. By the finite Gibbs property the conditional density on that record against its true marginal lies in $[e^{-U},e^U]$ almost everywhere, where
$$
               U=C_{\epsilon,A,b_0}\beta^\epsilon
                                    (m^3/\sqrt\beta+\beta).
$$
The density bound passes to every positive artificial lag. The conditional return of **every** record event of probability $p>0$ is at most $\min(1,p e^U)$ there. A raw unit supported on it has diagonal pairing bounded by the same expression by Cauchy and contraction.

At a putative growing last crossing at the levels of [LS160i §5](signal160i.md), $m\ge\beta^{1/2-e}$ eventually for every fixed $e>0$. Thus the log allowance is $O_{\epsilon,A,b_0}(m^3\beta^{-1/2+\epsilon})$ by using smaller internal margins. At $m\le\beta^{1/2-\eta'}$ it is $O_{\epsilon,A,b_0}(\beta^{1+\epsilon})$. This still permits probabilities below the floor in [RT163i (2)](return163i.md). The coefficient of [CR60 (2)](critic60.md), the existence of a crossing and the physical gap remain open.
