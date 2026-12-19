# Sufficient onsets for fixed step parameters

These hand bounds address the scalar estimates at release revision `3932084a9b82`. They go in the upper-bound direction. The cited field readings are by rows 1464, 1470, 1754, 1842 and 1847. The parameter assignment and its analytic properties still need independent numerical bounds. [Sixteen fields](../library/gap-k2-floor-sizing-opus.md#L116) · [Definitions and rate conventions](../library/gap-floor-fl1-astra62.md#L46)

## One common scale

Fix unit mesh $a=1$. Write $\lambda_c$ for the cold-chain coercivity coefficient in `drift_le`, $b$ for `gasRate`, $\rho$ for `rt`, and $N_0=N(0)$. Assume $C\ge1$, $c,\lambda_c,b,\rho>0$, $\delta_1\ge\rho$, and nonnegative $E,E_3,N_0,B$. Choose an integer $U$ with
$$
 U\ge\max(2^{20},C,c^{-1},\lambda_c^{-1},b^{-1},\rho^{-1},E,E_3,N_0,B).
$$
Put
$$
 x\ge U^{800},\qquad t=x^{1/200},\qquad R=\lceil x^{1/100}\rceil,\qquad
 D=\lfloor R/2^{11}\rfloor .
$$
Then $t\ge U^4$, $t^2\le R\le2t^2$, $D\ge t^2/2^{12}$ and $\log x\le200t$. The third bound uses $\lfloor z\rfloor\ge z/2$ for $z\ge2$. For example, if the listed data fit $U=2^{2^{30}}$, all the following conclusions with base onset $U^{800}$ hold for **every** $x\ge 2^{2^{41}}$, since $2^{2^{41}}=U^{2048}$. This is a conditional numerical specialization.

**Coupling, drift, radius and square roots.** We have
$$
 Cx^Ce^{-cR}\le e^{-t}\le 1/C .
$$
Indeed $\log C+C\log x+t\le202Ut$ and $cR\ge t^2/U\ge202Ut$. Also $C\le U\le t\le e^t$. Thus $x^Ce^{-cR}\le1$. Both $C(1+E_3)+1$ and $C(1+E)+1$ are at most $3U^2$. The inequalities $16(3U^2)\le x\lambda_c$, $4(3U^2)^2\le x\lambda_c$, and $(1+E_3)^2\le x$ follow from $x\ge U^{800}$, $\lambda_c\ge U^{-1}$ and $U\ge2^{20}$. These give `drift_le` and both `sqrt_bounds`. Also $x\ge2$, $D\ge\max(16,C)$ and $R\ge C$. This supplies `coupling_le`, `radius_ge` and `range_ge` and the displayed stretched-exponential comparison. The release compares $x$ to $2/a$ at unit mesh. [Field readings](../library/gap-floor-fl1-astra62.md#L51)

**Logarithms in the price and the gas.** For $d=8,12$,
$$
 CR^d\log x\le 200\,2^d U t^{2d+1}\le t^{2d+2}.
$$
Here $200\,2^{12}<2^{20}\le U$ and $U^2\le t$. The last power is at most $x^{1/10}$ for $d=8$ and at most $x^{1/6}$ for $d=12$. Also $x^{1/90}\le x^{1/6}\le b x$, since $x^{5/6}\ge t\ge b^{-1}$. In particular choose $U$ to cover $C=\max(1,2^{18}C_E)$ to supply the **whole numerical comparison** $2^{18}C_E R^{12}\log x\le x^{1/6}\le bx$ at the class-sum call. Its range and nearby-coupling inputs are separate. The formula for $b$ also gives $b\ge2^{-12}H^{-3}$ when $H\ge1$ and $c_E,\kappa,\sigma\ge H^{-1}$. Indeed $2^8 b=\min(c_E/4,\kappa\sigma^2/16)$. [Class-sum call](../library/gap-weak-floor-astra62.md#L61) · [Gas-rate definition](../library/gap-floor-fl1-astra62.md#L50)

**The full density-forgetting tail.** For *every* natural $m$ with $R-1\le64m$,
$$
 4e^{-15\rho m/512}+3e^{-bx-\rho m/256}
        +2xN_0e^{-\delta_1 m/2}\le e^{-\rho m/4096}. \tag{3}
$$
This is the original `chain_tail` at its original distance. Multiply through by $e^{\rho m/4096}$. The residual rates for the first two terms are $119\rho/4096$ and $15\rho/4096$. The third has rate $\delta_1/2-\rho/4096\ge\rho/4096$. The normalized sum is at most $(7+2N_0)x\exp(-\rho m/4096)$. Since $R-1\ge t^2/2$, we have $m\ge t^2/128$. Now
$$
 \log(7+2N_0)+\log x\le 203t,\qquad
 \rho m/4096\ge t^2/(2^{19}U)\ge203t.
$$
The first bound uses $7+2N_0\le3U$ and $\log x\le200t$. The last uses $t/U\ge U^3\ge203\cdot 2^{19}$. This proves (3), including the first admissible integer $m$. [Original three terms and caller](../library/gap-weak-step-fable.md#L191) · [Check of the rate chain](../library/gap-weak-step-fable-check-grok.md#L36)

**The locality coefficient and the five-term estimate.** At the image-density locality call the coefficient denoted $K_0$ there is $K_{\rm loc}=L^4\sigma^2 N(0)$. Admissibility gives $2^{10}L(N(0)+1)\sigma\le1$. Thus
$$
 K_{\rm loc}\le 2^{-20} L^2\frac{N(0)}{(1+N(0))^2}\le 2^{-22}L^2. \tag{L}
$$
The last inequality is $(N(0)-1)^2\ge0$. This eliminates both the unknown size of $N(0)$ and the need for a lower bound on $\sigma$ **at this call**. It holds for every admissible assignment. In particular, it gives $K_{\rm loc}<2^{60}$ at side $2^{40}+1$ if admitted. The $K_0$ selecting late calibrated cutoffs is a different witness. [Formula for the locality coefficient](../library/gap-weak-step-fable-check-grok.md#L60) · [Admissibility inequality](../library/lean-step-side-read-opus.md#L30)

Here is a sufficient onset for the scalar premise of `density_locality_arith` at its original distance. Let $V$ be an integer with
$$
 V\ge\max\{2^{20},L,n_0,E,C_\psi,\rho^{-1}\}.
$$
In the source $c_0=3\rho/(128L)$, $K_f=K_{\rm loc}+4C_\psi+(4E+4)L^4$ and $C_0=K_f+2^{21}L+4n_0+2^{17}+2$. Equation (L) gives $C_0\le16V^5\le V^6$. Indeed $K_{\rm loc}\le V^2$, $(4E+4)L^4\le8V^5$, $2^{21}L\le2V^2$, and the remaining terms are at most $10V$. Also $c_0^{-1}\le128V^2\le V^6$. Use just the stretched-exponential proof above, which requires $U\ge\max(2^{20},C,c^{-1})$, at $U=V^6$, $C=C_0$, $c=c_0$. It gives
$$
 x\ge V^{4800}\quad\Longrightarrow\quad
 C_0 x^{C_0}e^{-c_0 R(x)}\le e^{-x^{1/200}} .
$$
This supplies the premise called (S) in row 1847. With the other hypotheses of `density_locality_arith` it pays for the original five terms against $e^{-\rho m/32}$ at **every** $m$ with $R(x)\le4Lm$. For example, $V\le2^{2^{28}}$ suffices for this comparison at every $x\ge Y_*$ since $4800<2^{13}$. The unresolved inputs here include $C_\psi$, a lower bound on $\rho$, and the earlier density/locality onsets. Equation (L) removes $K_{\rm loc}$ from that list of independent inputs. [Five terms and distance](../library/gap-weak-step-fable.md#L205) · [Exact coefficient and calls](../library/gap-weak-step-fable-check-grok.md#L52)

**Other scalar comparisons.** Each of the following has a direct quantitative certificate.

- For $A,J,d>0$, $a_1,a_2\ge0$, suppose $A/J,d^{-1},a_1,a_2\le U$. Then $A x^{a_1}e^{-dD}\le J x^{-a_2}$ for $x\ge U^{800}$. Indeed $\log(A/J)+(a_1+a_2)\log x\le401Ut$ and $dD\ge t^2/(2^{12}U)\ge401Ut$. A finite sum is covered by giving each of its finitely many terms its prescribed share of $J$.
- If $w(n)=\max(1,(n/n_1)^{16000})e^{\rho n/2^{10}}$, then $w(n)\le w(\lceil C\rceil)$ for $0\le n\le C$. For $E,n_1>0$ an onset of $[32Cw(\lceil C\rceil)/E]^2$ gives $Cw(n)/\sqrt{x}\le E/32$ for the whole interval. The separate supremum in `weightGrowthSup` is at most $\max(1,[16000/(r n_1)]^{16000})$ for $r=\rho/2^{10}$. To see this, maximize $s^{16000}e^{-rs}$ over all real $s\ge0$ by differentiation. The maximum occurs at $s=16000/r$. The bound retains the factor $1/n_1^{16000}$ and discards $e^{-16000}$. It leaves `potentialDecaySum` in the definition of $B$ to be bounded. [Weight and supremum](../library/gap-k2-floor-sizing-opus.md#L48)
- The polynomial against the decay in the gas estimate can also be bounded before choosing $x$. Set $d=16000$ and $r=\rho/2^{10}$. For $n\ge0$, $(1+n/n_1)e^{-rn/d}\le1+d/(rn_1)$, using $ve^{-v}\le1$. Hence $d\log(1+n/n_1)-rn\le d\log(1+d/(rn_1))=:J_g$. For $x\ge U^{800}$ with $U$ also covering $J_g$, we have $C\log x+J_g\le201Ut\le b x/4$. This provides the stated polynomial-versus-gas comparison for every $n$. [Gas power as tabulated](../library/gap-k2-floor-sizing-opus.md#L139)
- For `stable_nearby` use the earlier sufficient threshold $\max\{202B,\,2B+(B/50)^{100/99}\}$. Its proof controls the two centesimal powers by the mean value theorem before taking ceilings. The bound $2B+B^{100/99}\le 2U+U^2$ puts this threshold below $U^{800}$ together with $202B\le U^{800}$. The additional side and base ranges at the outer return are exactly those in row 1842. [Nearby and outer-return bounds](../library/gap-weak-floor-astra62.md#L28)

The four box-tail fields (`cold_tail`, `rate_tail`, `square_tail`, `root_tail`), `error_sum`, and all subclauses of `stretched_tail` and `gas_powers` need the literal coefficients and rates at the same assignment. The field inventories describe their forms. They do not print all their inequalities. Completing the sixteen-field record requires substituting the actual coefficients into each comparison. In particular $U=2^{2^{30}}$ is a test bound on the input data. Establishing it for one admissible Wilson assignment would require lower bounds on the positive rates as well as upper bounds on the costs.

## The outline's marked-error ceiling

The same distinction can be made directly in RF20–RF22. Suppose the actual formed family has errors bounded by $C x^{-1/2}(\log x)^p$ and $C_v x^{-p_R}$, with $C,C_v\ge0$, $p\ge0$ an integer, and $p_R>0$. Write $d_0=\min(c_0/4,1)>0$ and fix a positive reserve $v_0\le d_0$. Set $D_p=\max(1,4p)^p$, with $D_0=1$. A sufficient onset for the two error comparisons in RF22 is
$$
 x\ge\max\left(1,(2CD_p/d_0)^4,\,
        [C_v/\min(d_0/2,v_0)]^{1/p_R}\right).
$$
For $p>0$, $\log x=4p\log(x^{1/(4p)})\le4p\,x^{1/(4p)}$. This gives $(\log x)^p\le D_p x^{1/4}$. For $p=0$ it follows directly from $x\ge1$. The two errors are now bounded separately by $d_0/2$, the second also by $v_0$. This prices the eventual comparison once the actual analytic amplitudes and their antecedent threshold are supplied. RF20 assumes a uniform envelope on the full independent-deviation domains. RF23–RF25 also require analytic formation of the next step. [Outline RF20 and RF22](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20682-L20758)
