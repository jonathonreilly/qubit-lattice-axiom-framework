# FT183i. A larger range for the single-split strip estimate

23 December 2026 UTC. OpenAI Codex. Working argument on the same four-dimensional isotropic Wilson SU(2) tori as [RP183i](pins183i.md). Keep the spatial limit first or use even sides divisible by the new $L$. Throughout $1\le k=o(n)$. Set
$$
 J=\log(2\beta),\qquad
 L=\left\lfloor(\beta/(n J^2))^{1/7}\right\rfloor,\qquad V=L^3,\qquad
 e=n J/L .
$$
Replace $\beta\ge n^{84}$ in [SL183i (1)](loss183i.md), [TT183i (1)](tips183i.md), [MV183i (1)](move183i.md) and the second range of [SC183i (1)](score183i.md) by
$$
                  n^{57}J^9=o(\beta).                               \tag{1}
$$
In particular $\beta\ge n^{58}$ suffices. SL allows all its strip widths, TT and MV use $1\le h=o(n)$. In SL (5) and MV's last application take (1) at $2(n+r)+2$ and use space first. In particular after the inner spatial limit the estimates for either duplicate are
$$
  D_i/s^3\sim(8\pi^2/5) k^2 n^{-5},\qquad
  d_i(h)/s^3\sim 8\pi^2 k^2 h n^{-6}
       \qquad (k,h=o(n)).
$$
We give the changes to all uses of the large power. In particular one cannot simply insert the larger tile in RP (6). We use $n^7 e=o(1)$ and $n L^7 J/\beta\le 1/J$.

## 1. Which coordinates can be large together?

Use the ordered tree of RP. Write $z=(a,v)$ for the list of scaled triples and $D_v=A v$ for the list of head-minus-tail differences of temporal deviations. Let $H$ denote internal Wilson action in one tile and $Q$ the linear energy with the actual root rotations. Periods are $n$ or $m$ as in RP. For $E=Q$ everywhere in linear coordinates or $E=H$ on the principal chart,
$$
         \max_i |z_i|^2\le CL E,\qquad \|a\|^2\le CL^3 E .            \tag{2}
$$
The first is RP §4. For the second use Cauchy on the same spatial width-one strips. Any particular face occurs at most $C L^2$ times. In moving a spatial edge in direction $r$ through a later run, the coordinate in direction $r$ is fixed by the face. Only the other two coordinates of the original edge can vary. Thus the fourth powers of spatial entries sum to at most $C L^4 E^2$.

The second bound would be unjustified for the whole list. A temporal deviation can use a tree edge on the first run shared by order $L^3$ endpoints. In the mixed face it suffices to control the maximum of the temporal deviations and the second norm of their **differences**. Define
$$
        Z(z)=\sqrt L\max_i |z_i|+
                      L^{-1/2}(\|a\|+\|D_v\|).
$$
For the linear energy $\|D_v\|\le C(\sqrt Q+\|a\|)$. Hence $Z\le C L\sqrt Q$. On $H\le C_0 nVJ$ by (2) all logs are $o(\sqrt\beta)$. On this set $\|D_v\|\le C(\sqrt H+\|a\|)$ as well. Indeed take the chord between the two neighboring temporal factors after cancelling the root link. By the product inequality it costs the mixed face chord and the two spatial chords. The log is Lipschitz on these small balls. Thus also $Z\le C L\sqrt H$ there.

Let $F$ be the list of scaled face products minus identity, in the sense $\sqrt\beta(U_p-1)$, and $F_0$ the linear list. For logs in the small balls,
$$
 \|F-F_0\|\le C\beta^{-1/2}(\max_i |z_i|)(\|a\|+\|D_v\|)
              \le C\beta^{-1/2} Z^2 .                               \tag{3}
$$
For a mixed face the nonlinear remainder vanishes with both spatial entries zero and the two temporal deviations equal, for every common value. Interpolate from that configuration to the actual entries. The derivative of the scaled remainder is bounded by $C\max_i |z_i|/\sqrt\beta$ by the bounded second derivative of the product in unscaled variables. Use spatial incidence bounded by a constant, and the usual Taylor bound for spatial faces. In particular on either $H\le C_0 nVJ$ or $Q\le C_0 nVJ$ both energies are $O(nVJ)$, because $L^2\sqrt{nVJ/\beta}=o(1)$. There
$$
       |H-Q|\le C\sqrt{nVJ/\beta}\, Z^2 .                            \tag{4}
$$

## 2. Integrating the error under each inserted Gaussian

In the moment comparison of RP §3 or TT §1, fix all the rotations, including choices on any nets. Before clipping, each required Gaussian has precision at least half the original precision at those roots for $k=o(n)$. To see this, denote the added quadratic on a retained pair $u,z'$ by
$$
     -d(|u|^2+|z'|^2)/2+b\,u\cdot R z'
      =-b|u-Rz'|^2/2+(b-d)(|u|^2+|z'|^2)/2 .
$$
The coefficients are differences of $A'_t,B_t$ at lengths comparable to $n$ times the same bounded multiplier. Differentiating $B_t$ and $A'_t-B_t=\sinh\omega\,\tanh(t\omega/2)$ gives
$$
                |b|\le C k/n^2,\qquad
                |b-d|\le C k\omega^2 e^{-c n\omega}.
$$
If $b<0$ use exactly the arm rotation prescribed by RP or TT. Its squared discrepancy is bounded by $Cn$ times the mode energy by telescoping on that arm. For $b\ge0$ drop the first term for this upper. Either endpoint square is at most $C(n+1/(n\omega^2))$ times the mode energy by telescoping and averaging over the circle, working at fixed roots. Hence the addition is bounded above by $C(k/n)Q$ summed over modes. This includes single, half and two-tip insertions and the negative tilt. The determinant comparisons in RP and TT are unchanged.

Consequently each of these normalized Gaussians has coordinate variances $O(L)$ by (2) and the face projection bound on a strip in RP §4. The same holds for entries of $D_v$. Thus
$$
             E Z^2\le C(L^2 J+nV)
$$
by the Gaussian union bound on the maximum. As a function of the standard Gaussian input $Z$ is $CL$-Lipschitz, by the linear version of (2), the triangle inequality and the precision comparison. For clarity, for any $K$-Lipschitz function $f$ of a standard Gaussian $g$, the centered log moment at $t$ is at most $C t^2 K^2$. Subtract an independent copy by Jensen. Write the difference as the integral of the derivative along $g\cos r+g'\sin r$ for $0\le r\le\pi/2$. Use Jensen over $r$. At fixed $r$ the velocity is an independent standard Gaussian, giving the estimate by conditioning on position. Smooth approximation with the same Lipschitz bound suffices. This is the Gaussian rotation proof discussed in [David Pollard, §6.3](https://www.stat.yale.edu/~pollard/Books/Pttm/Pttm26-11-08.pdf#page=123).

Take $t_*=C\sqrt{nVJ/\beta}$. Applying the resulting tail bound to $Z-E Z$ and using $t_* L^2=o(1)$ gives
$$
       \log E\exp(t_* Z^2)
          \le C+ C t_*(L^2 J+nV)\le C V e.                          \tag{5}
$$
These constants can depend on the fixed action threshold $C_0$. Use (4) on the good chart in each integral and extend the resulting Gaussian with this insertion to all coordinates. Thus RP (5) and TT (2) cost at most $O(Ve)$ additionally in log. For terms from clipping in TT use Cauchy between the full and empty single-pair integrals on the chart, with the same error allowance. On $H>C_0 nVJ$ use probability Haar as in RP, with no Gaussian extension there. The determinant lower and the bound on the inserted moment needed to discard this tail are the same as in RP and TT.

For the ordinary lower in RP §4 use the same penalized Gaussian. It has smaller covariance, so the same second-moment bound on $Z$ holds. Restrict simultaneously to $Q$ plus penalty at most a sufficiently large constant times $nV$ and $Z^2\le C(L^2 J+nV)$ for mass at least $1/2$ by Markov. Restrict roots and crossing links as before. Changing the identity rotations to these roots changes the linear face vector by at most $C\|a\|/\beta$, which costs $O(Ve)$ in energy by (2). Use (4) for the remainder and (2) for the Haar price $O(nV\cdot LnVJ/\beta)=O(Ve)$. Boundary costs are $O(nL^2J)=O(Ve)$. This proves both ordinary bounds and all inserted bounds with the new $e$. Hence RP §5, SL and TT go through, taking $\theta=(n^5 e)^{1/2}$ as before.

## 3. True-law costs and the displacement

In CF §1 use the same exceptional probability. For ordinary Wilson expectations the one-face exponential bound there and a union bound over the tile imply
$$
       E\max_i|z_i|^2\le C L^2 J,\qquad E Z^2\le C nV L J .          \tag{6}
$$
Indeed every strip is bounded by $CL$ times the maximum scaled face chord. The number of internal faces is polynomial in $\beta$ and $\|D_v\|^2\le C nV\max_i|z_i|^2$. Therefore $t_* E Z^2\le C V e$. On the exceptional set use the principal balls and its exponentially small probability. This proves the full CF entropy comparison by (4), with $e$ as here. In SC use $\eta=e/n$. For the individual mixed score the fourth moment of the maximum scaled log is at most $C L^4 J^2$ by the same tail. Its squared Taylor error in expectation is $O(L^4 J^2/\beta)=O(\eta)$. This verifies the second set of SC inputs.

In MV §3 the success or failure of the displacement is still decided by the **linear** energy before shifting. On each ordinary arm the event bound follows from (4) and CF's action tail, by taking the linear threshold sufficiently large. The bounds (2) for the linear energy on the duplicated strip hold on the two arms together, since each spatial row is covered with full weight and all mixed faces are present. They keep original and shifted variables strictly in the chart on success. The linear change has
$$
      Z(\Delta z)^2\le C L^2 Q_{\rm shift}.
$$
Here the vector on the two arms uses the common endpoints once, and either incident orientation for temporal links. Equations (3)–(4) apply with the duplicate linear energy on success. By the triangle inequality for $Z$, the expected absolute error in the action difference on success is at most
$$
     C V e + C t_* L^2 E Q_{\rm shift}
                   = O(V e)+o(1)E Q_{\rm shift}.                     \tag{7}
$$
Use (6) for each original arm separately by its ordinary marginal. The mean of the unrestricted linear shift energy is $O(V k^2 h n^{-6})$ directly from MV (2),(4) and the CF band second moments for the two pins. This is before any entropy conclusion. The Haar error is as in §2. All polynomials on failure are still dominated by the exponential probability. The rank loss $L^2=o(V/n^3)$ and the condition $(e n^3)^{1/2}+(V/n^3)^{-1/2}=o(n^{-2})$ persist. Thus (7) suffices in MV §4. No pointwise replacement of the old RP (6) by an $O(Ve)$ error was used.

**Scope and checks.** [Prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round183i.md). Additional screen for Gaussian concentration, fourth norms and Wilson tree gauges in lane and plain main research, open PRs and literature. The concentration proof above is included for the required scale. The effective restriction is still the cut price $nJ/L$ and absorption of the mixed-face Taylor error in (5). This does not reach the $n^{2+\epsilon}$ question of 182i or any fixed-coupling tail. Independent check requested.
