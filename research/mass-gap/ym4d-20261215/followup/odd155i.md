# OD155i. A second diagonal cut detects the false table

22 December 2026 UTC. OpenAI Codex. Working finite Wilson inequality. Continue [SH155i (1)](shear155i.md), with the **same** transfer $D$ and half-period translation $V$ of [the diagonal construction](rect145.md). The extra identity here is outside the subset tested by that counterexample. Use $s=2h$ and $4\mid h$. The spectators are unchanged.

Set $t=h/2$ and define two ordinary positive periodic Wilson integrals on skew lattices, with the same axial period, width, bare coupling and number of faces,
$$
       Z_1=\operatorname{Tr}T_{4h}^{t} U_{4h}(t),\qquad
       Z_3=\operatorname{Tr}T_{4h}^{t} U_{4h}(3t).
$$
Then
$$
 \boxed{\begin{aligned}
     Z_1-Z_3 &=\operatorname{Tr}D^{h/2}(1-V)\ge0,\\
     (P_d-P)^3 &\le (Z_1-Z_3)^2
                 \operatorname{Tr} T_{4h}^{2h} U_{4h}(2h)
               \le (Z_1-Z_3)^2 P(2s,s).
 \end{aligned}}                                                       \tag{1}
$$
The sign here concerns the two different translations of the **same** axial transfer. The inequality keeps the cancellation of any contribution constant in the translation.

Indeed the periods for $\operatorname{Tr}D^{h/2}$ are $(t,t),(4t,-4t)$, equivalent to $(t,t),(0,8t)$. For $\operatorname{Tr}D^{h/2} V$ they are $(3t,-t),(4t,-4t)$. Their difference is $(t,-3t)$ and three copies of this subtracted from the first give $(0,8t)$. Thus the second integral is $Z_3$ after reflecting one coordinate. No identification of a fractional power with a local slab is used. On the nonnegative spectral measure weighted by $1-V$ use Hölder with $h=(2/3)(h/2)+(1/3)(2h)$. The trace $\operatorname{Tr}D^{2h}V$ is positive as well. It is the Wilson integral with periods $(3h,h),(2h,-2h)$ by exactly the same layer closing. Hence the last factor in Hölder is bounded by $\operatorname{Tr}D^{2h}$. Use SH (1) to finish.

This proves in particular that if $Z_1=Z_3$ then dropping the closing has no cost at **any** positive integer power of this $D$. The odd sector is then in its kernel. In terms of joint momenta of $T_{4h}$ and unit translation, $Z_1-Z_3$ is $\sqrt 2$ times the difference between the sums of the $t$th powers in residues $\{\pm1\}$ and $\{\pm3\}$ modulo eight. This follows by subtracting $\cos(\pi k/4)$ and $\cos(3\pi k/4)$ and using reflection. Even residues disappear. Estimating the two sums separately loses this sign information.

More generally, when $k=h/u$ is a positive even integer, the same identity at time $u$ uses shifts $u$ and $2h-u$ on width $4h$. The twisted periods in units of $u$ are $(1+k,1-k),(2k,-2k)$. Since $(1+k)^2=1\bmod 2k$, take $1+k$ copies of the first minus $(1+k/2)$ copies of the second. This gives $(1,1+2k)$, with pure spatial period $4k$ by the area. The untwisted calculation is immediate. Thus these earlier differences sample a common positive spectral measure. One can interpolate to $h$ from any such $u$ and $2h$ with the corresponding exponents.

**Adverse check.** On the finite table of SH §2, both shifts at $t$ have the same trace. The large cycles in the first summand have no fixed points for either shift, since $4\mid h$ and their length is the full power of two dividing $4h$. The second summand is unchanged under both. Yet $P_d>P$ there. Thus (1) excludes that table. This expressly identifies a missing compatibility of its spectra. A direct finite check is included in [check155i.py](check155i.py).

For the empty diagonal geometry the surviving price is bounded by
$$
        {P_d\over P}\le 1+
          \left({(Z_1-Z_3)^2 P(2s,s)\over P^3}\right)^{1/3}.
$$
Neither the normalized odd-momentum difference nor the integral with field insertions is controlled here at the requested physical rate. The inequality does not bound $G$ from above by this price. The empty and marked comparisons must be distinguished.
