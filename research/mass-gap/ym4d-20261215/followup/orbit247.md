# OR247. Simultaneous local readings and the cost of revealing an exterior

28 December 2026 UTC. Use the model, running, limit order, all assumptions and notation of [LL247](local247.md). The following extension concerns **one joint orbit**, with arbitrary interactions in the reading. Choose any deterministic collection of its disjoint outer boxes on a grid, with one central spatial box of side $1\le r_i\le B/100$ in each. In LL247 (1) and its squared Hellinger comparison one may use
$$
 D=\sum_i\min\{r_i^4/B^4,\ r_i^8 B^{-7}\sqrt{\log B}\}.              \tag{1}
$$
Thus $o(B^7/\sqrt{\log B})$ separated unit boxes are allowed jointly, including normalized rare events. The first cost in the minimum already follows by adding LL247's conditional costs. The second requires better control under the tilt.

## 1. Bound the second moment of the harmonic cost

Use one outer box. On its cells choose weights $w_c\in[0,1]$ equal to one on the central half, zero off the central three quarters, with neighboring differences $O(1/B)$ by linear taper. Set $v_p=\frac14\sum_{c\ni p}w_c$, $V=\operatorname{diag}(v_p)$ on scalar faces, $S=\sum v_p |h_p|^2$, and $\ell(x)=-\log(1-tx)$ for $0<t\le1/2$. Here $h$ is LL247's conditional minimizing curl on good exteriors. Write $E_e$ for unnormalized expectation with weight $|f(X_{-4B}) f(X_{4B})|$. Then
$$
 E_e\exp(t\sum w_c F_c)
 \le \exp\{\tfrac92\sum_c\ell(w_c)+O(t B^4\beta^{-0.55})\}.          \tag{2}
$$
Multiply the one-bond operator bounds of LL247 (2) between the two unit functions. For several labels in a bond use the same reflection proof with the finite alphabet of actual weights including zero. Subtract from the log moment of a labeling the sum, over its cells, of each label's full-occupation log moment divided by the number of cells of the torus. Reflection preserves this subtraction on average and cannot decrease the log moment on average by Cauchy. A maximizing pattern with fewest unlike neighbors must be constant, by cutting through any disagreement and its opposite and reflecting both halves. Thus the difference is nonpositive. Replicate that bond in the trace as in LL247 and integrate the same mean estimate. This gives (2).

On each good exterior the conditional exponential inside (2) is at least
$$
 c\,e^{tS/2}\det_{\operatorname{ran}P_D}(I-tP_D V P_D)^{-3/2}.
$$
Indeed in LL247 (4) restrict the **centered** free Gaussian fluctuations to the symmetric coordinate cube of radius $M$. Both signs give points in the enlarged chart since the means are bounded by $3M$. Pair the two signs to drop the linear cross term using $\cosh\ge1$. The remaining centered quadratic tilt increases the covariance by at most a factor two since $V\le I$. The cube retains at least half its tilted Gaussian probability by the same coordinate tails. The chart probability, density comparison and total action error for the weighted faces cost at most a constant factor. The end weights are exterior.

Put $P'=P_D$. The deterministic difference satisfies
$$
 \tfrac92\sum_c\ell(w_c)-\tfrac32\operatorname{Tr}_{P'}\ell(P'VP')
 \le C(t+t^2B^2).
$$
First $\sum_p\ell(v_p)=6\sum_c\ell(w_c)+O(t^2 B^2)$ by Taylor at each four-cell average. Also $\operatorname{Tr}P'\ell(V)=\frac12\sum_p\ell(v_p)+O(t)$ by LL247 (5). Taylor about each eigenvalue in its eigenvector of $P'VP'$ bounds the remaining Jensen loss by $Ct^2\|(I-P')VP'\|_{\rm HS}^2$. This squared norm is $O(B^2)$. Replacing $P'$ by $P_\infty$ costs $O(1)$ in Hilbert–Schmidt norm by $\|(P_\infty-P')V\|_{\rm HS}^2=\sum v_p^2(P_\infty-P')_{pp}=O(1)$. For the infinite commutator sum squared entries of the kernel times $|v_p-v_q|^2$, using $O(B^4)$ active locations per displacement $x$ and $C(1+|x|)^2/B^2$ for the squared difference. The kernel's second weighted square sum is finite by Parseval as in [CC247 §5](critic247.md), since the curl projection symbol has derivative $O(1/|q|)$ near zero in four dimensions.

It follows that $E_e 1_{\rm good} e^{tS/2}\le C\exp[C(t+t^2 B^2)]$. Take $t=\sqrt{\log B}/B$. The event $S>C_N B\sqrt{\log B}$ on good exteriors has arbitrarily small polynomial mass by choosing $C_N$. Only now pass to the single tilt of LL247. Its density differs in first norm by $O_b(\sqrt{B/m})$ by spectral calculus, applied to the event, never to the exponential. On good exteriors $S$ is polynomially bounded in $B$ by the chart means. By LL247 (5) its first moment there is bounded. Thus
$$
 E_f 1_{\rm good} S^2\le C_b B\sqrt{\log B}.
$$

## 2. Remove the linear term before multiplying the comparisons

The curl $h$ is harmonic in the interior by linear minimization and closedness. The harmonic evaluation in LL247 §4 gives $\sup|h|^2\le C B^{-4} S$ on the central quarter. The primitive and cutoff construction there gives squared whitened shift $d=(Lh)^t\Sigma^{-1}Lh\le C r_i^4 B^{-4} S$ for the observation in box $i$.

Use the rotation averaging idea of Afonso Bandeira, Ben Blum-Smith, Joe Kileel, Jonathan Niles-Weed, Amelia Perry and Alexander Wein, [Proposition 6.9, pp. 47–49](https://arxiv.org/pdf/1712.10163#page=47), comparing Gaussian mixtures with matching low moments. Here the exact argument is short. After whitening, randomize the shift by a common Haar color rotation in this box. The covariance commutes with that rotation and the orbit observation is unchanged, including the identity convention for chart overflow. For independent rotations $z,z'$ of the shift, the mixture has chi-squared divergence from the standard normal equal to
$$
 E\exp(z\cdot z')-1 ,
$$
by integrating the two Gaussian likelihoods. The linear term vanishes, whereas using the same rotation twice would leave $e^d-1$. Since $|z\cdot z'|\le d$, squared Hellinger costs at most $Cd^2$ for $d\le1$ by Taylor and trivially for $d>1$. Section 1 now gives the second cost in (1). LL247's squared chart errors and exceptional probabilities are absorbed per box. Sum these conditional costs before averaging over the shared exterior, then polarize as there. Rotation copies are auxiliary integrations, not independent Wilson paths.

## 3. What changes if the observer sees exterior data

In the ordinary law let $D_0$ be the full exterior, $T$ any subrecord, $F=f(X_{-4B})$, $Y$ the joint observed orbit, $p_D$ its conditional law on $D_0$, $p_T=E[p_D\mid T]$ and $q$ the common reference. Put $e=\mathsf H^2(p_D,q)$. Then
$$
 \|E[F\mid T,Y]-E[F\mid T]\|_2^2
 \le4 E F^2 \mathsf H^2(p_D,p_T)
 \le8 E F^2(e+E[e\mid T]).
$$
Indeed factor $p_D-p_T$ into the difference and sum of square roots in $E[F(p_D-p_T)\mid T]$. Conditional Cauchy bounds the mean square of the sum by $4p_T$ pointwise, and the density denominator cancels. Use the triangle inequality and convexity. The true conditional laws have densities against the common orbit Haar law at finite cutoff, or one can add the reference to that dominating measure.

The first charge is $O_b(D)$ by the proof above. The second is at most $R E e+2E[F^2 1_{F^2>R}]$ for $R\ge1$, by splitting on $F^2$ and using $e\le2$. Here $E e=O_b(D)$ by the constant tilt. Returning to row zero costs $O_b(\sqrt{B/m})$ in norm. This controls the increment for uniformly integrable squares when $D\to0$. For a counterexample to omitting the second charge let $T$ have probability $p$ of one, let $J$ vanish off $T=1$ and be fair there, and take $D_0=(T,J)$, $Y=J$, $q=\delta_0$. For the standardized indicator of $T=1,J=0$, $E e=p$, $E F^2 e=p^2/(2-p)$ but the conditional increment tends to $1/2$.

**Decision.** Test the cross term $E F^2 E[e\mid T]$ on genuinely slow Wilson units before allowing arbitrary exterior gates. LL247's delocalized gapped and gapless controls pass (1) in its small-error range because the number of observed coordinates is polynomial in $\beta$. Neither a total interacting match, unique unselected vacuum nor physical edge follows. [Finite checks](orbit247.py) cover the cancellation and exterior counterexample. Same-family research only.
