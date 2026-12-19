# DB75. Two tests for squaring the alternating cost

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on the supplied Wilson action. No framework axiom, empirical input, independent check or standing claim.

Use [AP75](alternate75.md), $N=3s^3$, and $\mathcal A_B=\Lambda_B/N$ with the side and coupling suppressed. Test the bound
$$
                 \mathcal A_{2B}\le K_\beta \mathcal A_B^2 .       \tag{1}
$$
It matters **when** this bound is proposed to start. We test the whole scalar in AP75, without selecting a single direction by postprocessing. Compare [LT74 §3](late74.md) for conditional mutual informations of different records.

## 1. A growing range of periods

If (1) is asserted through the window in [AW75 (3)](window75.md) for large $\beta$, then
$$
                K_\beta\ge c\beta^{9/8}/J^{2P},\qquad
                   J=\log(2\sqrt\beta).                           \tag{2}
$$
Indeed use an even $B$ just below $\tfrac12\beta^{3/8}$, $s\ge2B$. The numerator at $2B$ is at least $c B^{-3}$ and the denominator at most $C J^{2P}B^{-6}$. More generally a multiplier $K B^a$ with **fixed** $K$ and $a<3$ fails there. This remains true with an added $o(B^{-3})$ error on the same family. This is a failure on the original tori using the indicated magnetic and log heat inputs.

## 2. Arbitrarily late times

Fix a finite side and $\beta>0$ with nontrivial positive spectrum below the Perron top. Write $\rho\in(0,1)$ for the largest remaining eigenvalue of $R=T/\|T\|$ and $g$ for its multiplicity. Then
$$
  \boxed{\ \mathcal A_B\sim\frac{2g}N\rho^B,\qquad
       \lim_{B\to\infty}\frac{\mathcal A_{2B}}{\mathcal A_B^2}
                                        =\frac N{2g}.\ }           \tag{3}
$$
The spectral condition holds in particular on the large-coupling, large-side range of AW75 (2), since a rank-one kernel would give $h=1$ everywhere.

Indeed the positive continuous Wilson kernel on the compact row has a unit Perron vector $\psi$ bounded away from zero at this fixed side. The remaining spectrum is nonnegative and square summable. Thus for $b\to\infty$,
$$
 \operatorname{Tr}R^b=1+g\rho^b+o(\rho^b),\qquad
                R^b(x,z)=\psi(x)\psi(z)+O_{s,\beta}(\rho^b).
$$
For the trace bound use the strictly smaller spectral radius after removing the first two eigenspaces and the trace at exponent two. For the uniform kernel error put one kernel on each side of the power on the vacuum complement, and bound the inside operator norm by $\rho^{b-2}$, using the bounded row $L^2$ norms. This gives
$q(x,z)/(\mu_B(x)\mu_B(z))=1+O_{s,\beta}(\rho^B)$ uniformly in the notation of AP75. The surviving divergence in AP75 (3) is therefore $O_{s,\beta}(\rho^{2B})$ by the chi-squared bound. The leading term of $2G_B-G_{2B}$ is $2g\rho^B$. This proves (3).

Consequently even with a starting time depending on the side, (1) with an error $o(\mathcal A_{2B})$ at each fixed side requires $g\ge N/(2K_\beta)$ there. This test does not determine the growth of $g$ on the Wilson tori. A late-time counterexample at fixed coupling would require more. For example, if exactly $k$ of $N$ independent signs transmit with transition $(1+\rho xy)/2$ in counting measure and the rest redraw independently, the same calculation gives $N/(2k)$, since the one-coordinate functions of those $k$ signs span the leading nonconstant eigenspace. This last illustration is outside Wilson theory.

The fixed-volume asymptotic also says that the surviving divergence is of lower order there. Its implied constant depends on the spatial volume, including the lower bound on the Perron vector. It cannot be dropped at that order in a spatial-first argument on this evidence. A comparison retaining individual spatial contributions through the second time interval would need to control their sum before dividing by $N$.
