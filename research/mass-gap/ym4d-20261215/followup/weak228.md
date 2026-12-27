# WS228. An inverse staple moment on the entire low space

27 December 2026 UTC. Same-family working proof on the pinned cubes and periodic tori of [PC227](alternate227.md). Use probability Haar, isotropic four-dimensional pure Wilson SU(2), action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$, $\beta\ge1$, retaining every incident face. Write $s_i$ for the norm of the sum of the six staples at link $i$ **before** multiplication by $\beta$. Keep the actual pins. With $P_i$ the conditional redraw, $h_i=I-P_i$, $H=\sum_i h_i$, $D(f)=\sum_i\|h_i f\|^2$, there are absolute $p>0,C<\infty$ such that
$$
 \boxed{\quad \sum_i \mathbb E\, s_i^{-p}|h_i f|^2\le C D(f)
              \qquad(f\in\operatorname{ran}1_{[0,1/2]}(H)).\quad}       \tag{1}
$$
This is uniform in the pin, size, and linear combination, with no invariance requirement. Each link here has an updated neighbor sharing exactly one face, so $s_i=0$ has measure zero. Apply (1) before sending the volume to infinity and refining, including $t=A/m^2$, $\beta\asymp\log m$. The suppressed event is a weak staple **at the link whose update cost is charged**. There is no assertion that all staples in the box are strong.

## 1. The neighboring mean

Use [AC228](active228.md)'s ordered pair $i,j$ with coordinates $x,y\in S^3$ and density proportional to $\exp(\beta(x\cdot y+a\cdot x+b\cdot y))$, $|a|,|b|\le5$, given the rest. Thus $s=s_i=|a+y|$. Write
$$
 b'=P_i f-\mathbb E(f\mid\text{pair exterior}),\qquad
 g=P_j b',\qquad u=h_j b'=b'-g,\qquad U=\|u\|^2 .
$$
Here $b'$ depends only on $y$ and $g$ only on $x$. All norms in this section are conditional on that exterior. The key estimate for a sufficiently small fixed $p>0$ is
$$
                       \mathbb E\,s^{-p}|h_i g|^2\le C U.                \tag{2}
$$
It is important to estimate the projected mean. A function of $y$ alone could concentrate arbitrarily close to $s=0$.

Use [CS196 (7) and the iteration after (8)](crit196.md). By (7) with coordinates exchanged for $b'$, and the iteration in its original orientation for $g$, for an absolute small $\delta>0$,
$$
 \|g\|^2\le\|b'\|^2\le C\beta^{11}U,\qquad
 \mathbb E1_{s\le3\delta}(|g|^2+|b'|^2)\le C U.                        \tag{3}
$$
Indeed $h_i g=-h_i u$, and $b'=g+u$. Choose $3\delta$ within the iteration's range. We strengthen this for $T_g(d)=\mathbb E1_{s\le d}|g|^2$ to
$$
             T_g(d)\le C d U,\qquad \beta^{-1/16}\le d\le\delta .       \tag{4}
$$

Put $n=1+\beta|b+x|$ and take $y_0$ a pole for the $j$ conditional. First on $n\le\beta^{1/4}$, $\mathbb E1_{n\le\beta^{1/4}}|g|^2\le C\beta^{-1/4}U$. For details take $A=\{s-x\cdot(a+y)\le\beta^{-1/2}\}$. Project $a+y$ onto a two-plane orthogonal to $x,y_0$. On $A$ its projected squared norm is at most $12\beta^{-1/2}$, and the projected density is at most $Cn$ by the disk calculation of CS196. Thus $P_j1_A\le C\beta^{-1/4}$. Using $P_j b'=g$ gives
$$
      (1-P_j1_A)g=P_j(1_A u)+P_j(1_{A^c} b').
$$
The first term costs $C\beta^{-1/4}P_j|u|^2$ in squared norm. The second costs at most $Ce^{-c\sqrt\beta}\|b'\|^2$ upon integration since $P_i1_{A^c}\le Ce^{-c\sqrt\beta}$ by halving the Haar tilt at fixed $y$. Apply (3). Bounded $\beta$ is absorbed using (3) alone.

On $n>\beta^{1/4}$ the probability for $|y-y_0|>d$ given $x$ is at most $Ce^{-c\beta^{1/8}}$ by the tilted cap estimate. If $|a+y_0|>2d$, this bounds the probability of $s\le d$ and (3) suffices. Otherwise replace $g$ by $P_j(1_{s\le3d}b')$, paying $Ce^{-c\beta^{1/8}}\|b'\|^2$ in mean square by conditional Cauchy. Now use precisely [CS196 (4)](crit196.md), with
$$
 W=\exp\big(\beta|\operatorname{proj}_{y^\perp}(b+x)|^2/48\big),\quad
 P_jW\le C,\qquad P_iW^{-1}\le C(s+\beta^{-1}).
$$
After this replacement drop the event and integrate
$$
 \|P_j(1_{s\le3d}b')\|^2
 \le C\mathbb E W^{-1}1_{s\le3d}|b'|^2
 \le C(d+\beta^{-1})\mathbb E1_{s\le3d}|b'|^2\le C d U .
$$
Here the last integration is over $x$ first. This proves (4).

For $0<d<\beta^{-5}$ use $P_j1_{s\le d}\le C\beta^{3/2}d^3$, since the density relative to round probability is at most $C\beta^{3/2}$ and the cap has volume $O(d^3)$. This gives $T_g(d)\le C\beta^{25/2}d^3U$. For $d\in[\beta^{-5},\beta^{-1/16}]$ use $C\beta^{-1/16}U$ from (4), increasing the constant for bounded $\beta$. Summing dyadic shells through $\delta$ proves $\mathbb E1_{s\le\delta}s^{-p}|g|^2\le CU$ when $0<p<1/80$, since the middle range costs $O_p(\beta^{5p-1/16})$ and the bottom $O_p(\beta^{25/2-5(3-p)})$ in units of $U$. The weight and restriction commute with $h_i$ as they depend only on $y$. Above $\delta$ use $\|h_i g\|^2\le U$. This proves (2) even at arbitrarily small distances from cancellation.

## 2. Closing on the entire spectral space

For $0<\epsilon\le1$ set $w_i=(s_i+\epsilon)^{-p}$. Uniformly in the pair and $x$,
$$
                       (P_j w_i)(P_j w_i^{-1})\le 1+C p^2.              \tag{5}
$$
Indeed take $\sigma=n^{-1/2}$, $S=|a+y_0|$. Except on conditional probability $Ce^{-cM^2}$ one has $|y-y_0|\le M\sigma$ for $M\ge1$. Hence $s/(S+\sigma)\le 1+M$ there. For $0<r<1/4$ take $M=r^{-1/4}$. If $S>2M\sigma$ the ratio is at least $1/3$ on this event. Otherwise $s\le r(S+\sigma)$ implies membership of a translated disk of radius $3rM\sigma$ in the projection used above. Its probability is at most $Cr^2M^2$. Thus the logarithm of $(s+\epsilon)/(S+\sigma+\epsilon)$ has uniform two-sided exponential tails, since adding $\epsilon$ moves the ratio toward one. Subtract an independent conditional copy of this logarithm. The difference is symmetric with a uniform small exponential moment, so Taylor's inequality gives (5).

Write $v_i=h_i f$, $X(f)=\sum_i\mathbb E w_i |v_i|^2$. Pair $w_i v_i$ against $h_i Hf$ and sum real parts as in [AC228](active228.md). Since $w_i$ is independent of $x$, $h_i(w_i v_i)=w_i v_i$. Diagonal terms give $X(f)$. Nonneighbors give the nonnegative squares $\|\sqrt{w_i} h_j v_i\|^2$ by conditional independence. On ordered neighbors use $h_j f=h_j v_i+u$.
By conditional Cauchy, (5) bounds the first contribution below by $-Cp^2\|\sqrt{w_i}v_i\|^2$. In the second $b'$ drops out by $P_i v_i=0$. The remaining $-g$ may be replaced by $-h_i g$, costing at most $C\|\sqrt{w_i}v_i\|\|u\|$ by (2). Since $\|u\|\le\|v_i\|+\|v_j\|$ and the degree is at most 18, first choose $p$ sufficiently small, then apply Young's inequality. This gives
$$
 \tfrac34 X(f)-CD(f)\le
        \operatorname{Re}\sum_i\langle w_i v_i,h_i Hf\rangle
                     \le\sqrt{X(f)X(Hf)} .                              \tag{6}
$$
The supremum $L$ of $X(f)/D(f)$ over the indicated band with $D(f)>0$ is finite for each $\epsilon$. Since $Hf$ stays in the band and $D(Hf)\le D(f)/4$, (6) gives $3L/4-C\le L/2$. Empty bands modulo constants are trivial. Monotone convergence proves (1). In particular no eigenbasis, pointwise choice of a maximizing vector or lower bound on a selected event is needed.

## 3. Remaining countercontrol

For the pinned scalar Gaussian of [PC227 §5](alternate227.md) multiply the precision by $\beta$. Its analogue of the local curvature $s_i$ is the constant $8+\mu^2$, so (1) is automatic. For a linear reading $h_i f$ is a multiple of the single centered innovation. Its standardized conditional value $Z$ is normal, and the action excess at that site is $Z^2/2$ in the exponent. Thus the positive moment of AC228 relative to its update cost is also bounded by $\mathbb E Z^2(1+Z^2/2)^p$ uniformly. The choice $\mu=4/m$ has a positive physical edge, while $\mu=m^{-2}$ has vanishing physical edge and the lowest sine violates PC227 (2) for $t=m^{-2}$, $R\ge100m$. The common moments do not rule out a coherent mode in favorable local fields.

**Next test.** Restrict the charged links in PC227 (2) to $s_i\ge d$ and bounded action excess, for a sufficiently small fixed $d>0$ and sufficiently large fixed excess bound. The omitted weighted core costs are uniformly small relative to $(W/M)D$ by (1), AC228 and PC227's $\max_i w_{zi}=O(W/M)$. The core fraction on the retained links, nontrivial physical match and vacuum remain open. Main code search on Wilson weak staples returned no hit. The open Wilson heat-bath PR query returned #10126. Reused CS196 and AC228, with a targeted comparison search on weighted conditional expectations. No external weighted-operator theorem is needed.
