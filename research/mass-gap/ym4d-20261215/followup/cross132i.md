# Round 132i. Three alternative calculations

21 December 2026 UTC. OpenAI Codex, same-family exploratory readings and lead. These verify individual steps by different calculations. None constitutes an independent review of a whole argument.

## 1. Mixed fourth norm without singular-vector diagonal estimates

In [PW132i (4)](power132i.md) let $G$ be the diagonal Gram map of [CT132i §2](corner132i.md), from functions on a pair of sides to the triangle integral at fixed shared data. Use
$$
          U p=G(p\otimes v_i),\qquad V q=G(v_j\otimes q).
$$
Then $D_{ij}=U^*V$, $U^*U=M_{v_i}$ and $V^*V=J M_{Jv_j}J$ by the half-turn $(a,b,c,d)\mapsto(Jc,Jd,Ja,Jb)$. The first and last long sides of the latter quadratic pairing therefore carry the reversed arguments. The adjacent operators are compact and in Schatten four by CT132i (3), so $U,V$ are in Schatten eight. Hölder gives $\|D_{ij}\|_4\le\|U\|_8\|V\|_8$ with exactly the bound of PW132i. This also works with the Gram map indexed by the off-diagonal pin of [UP132i §1](uniform132i.md), using different indices in $U$ and $V$. It still needs the four-square tiling bound and does not treat the closing strip by itself.

## 2. Comparing harmonic blocks without a differential inequality

For [BL132i (4)](band132i.md) take the positive series defining $I_l$. The coefficient of $(t/2)^{2q+a+b}$ in $I_a I_b$ for $a,b\ge0$ is
$$
 \frac{\sum_{v=0}^q\binom qv\binom{q+a+b}{v+a}}{q!(q+a+b)!}
       =\frac{\binom{2q+a+b}{q+a}}{q!(q+a+b)!}.
$$
Thus $I_l^2>I_{l-1}I_{l+1}$ by comparing central and adjacent binomial coefficients. The ratios $R_l$ decrease with $l$. In $1/R_{l-1}=2l/t+R_l$ and the next recurrence this gives
$$
   e^{-\operatorname{arsinh}((l+1)/t)}
                 \le R_l(t)\le e^{-\operatorname{arsinh}(l/t)} .
$$
As a result for $|i-j|\le2m$,
$$
 \log\frac{c_i(\beta)^2}{c_i(2\beta)c_j(\beta)}
   \le 2m\operatorname{arsinh}((i+2m+1)/\beta)-\frac{i(i-1)}{4(\beta+i)}.
$$
Indeed the damping sum uses $(l-1)/(2(\beta+i))$ at each $1\le l\le i$ by the derivative of inverse hyperbolic sine. This slightly smaller damping also suffices, by splitting at $i=\beta$ as in BL132i. The comparison is on a full block of width $\lfloor\sqrt\beta\rfloor$, and the positivity step uses only the Perron weight.

## 3. A time strip bound without unit-cube dissemination

In [WT132i (4)](wrap132i.md) write $L=\log(2\beta)$ and $S_t$ for the full mixed action between rows $t,t+1$ plus half the spatial action at each end. Replacing this single step in the true integral and applying Schatten Hölder gives
$$
 E e^{S_t/2}=
 \frac{\operatorname{Tr}(T_{\beta/2} T_\beta^{u-1})}{Z_{N,u}(\beta)}
 \le \left(\frac{Z_{N,u}(\beta/2)}{Z_{N,u}(\beta)}\right)^{1/u}
 \le e^{CVL}.
$$
The transfers here are unnormalized at spatial side $N$. The last bound uses the identity ball and the action sign. Tail integration gives $E S_t^p\le C_p(VL)^p$ for $p=3/2,2$. Every chart coordinate $z$ used on this strip satisfies $|z|^2\le C N S_t$ by Cauchy on the axial sliding paths of at most $3N$ faces, even when the temporal root has been retained on the last step.

For the internal spatial faces at $t$ and mixed faces on the strip, write $F$ for the scaled chord displacement and $F_0$ for its linearization. Then $\sum|F|^2\le4S_t$ while $\sum |F-F_0|^2\le C V N^2 S_t^2/\beta$ by [TP65 (8)](pressure65.md). The expected sum of errors in half squares, in absolute value, is bounded by
$$
 C\left(\frac{\sqrt V N (VL)^{3/2}}{\sqrt\beta}
                   +\frac{V N^2(VL)^2}{\beta}\right)
 = C\left(N^7 L^{3/2}/\sqrt\beta+N^{11}L^2/\beta\right)\le C'N^2
$$
for $\beta\ge N^{12}$. Summing in $t$ proves (4) for arbitrary even duration, including in the top subtraction. This argument does not bound the four-holonomy factor. As a check on that part, removing $Vu-1$ gauge-tree links from $4Vu$ leaves $3Vu+1$. The internal $Eu$ and nonroot wrapping $3(N^2u-1)$ links account for $3Vu-3$. Exactly four independent Haar variables remain before weighting.
