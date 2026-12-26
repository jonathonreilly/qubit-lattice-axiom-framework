# 199. How much survives a common disclosure and a rare selection?

26 December 2026 UTC. [Prior work and recovery](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round199.md). Working research on supplied four-dimensional pure isotropic Wilson SU(2), action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$ and probability Haar. Keep both spatial half weights, temporal links integrated, and divide each transfer by its own Perron value on the indicated volume. No empirical data, simulations or framework axioms. The mass gap remains open.

## 1. Lower tails after the additional bridge pins

[AL199](alternative199.md) 702b9ebb1e and [TL199](tail199.md) 1990e1862b control rare selections before extra disclosure. [RD199](redraw199.md) c039340bf6 gives the **mean** price with extra rows. A reference using those rows can exploit redundancies that are completely missed by the old first pin. Here are probability bounds **uniform over these new references**. They do not result from interchanging the two orientations of an information channel.

On the ordinary circle of height $H=2j$, $j=r+t$, use full spatial rows $X=X_0$, $U=X_r$, $Y=X_j$. Write $K=k_{XU}=P_{Y\mid X,U}$ as in RD199. Take $0<a<r$, $0<b\le t$, and put
$$
 V_0=X_{r-a},\qquad W\sim
 \frac{K_b(U,w)K_{j+t-b}(w,X)}{K_{j+t}(U,X)}\,\pi(dw),
 \qquad C=(X,V_0,W).
$$
Draw $W$ independently of the field given $X,U$. It is a reading from a second copy of the return bridge conditional on its endpoints. The case $b=t$ includes a new posterior sample of the opposite row. For an arbitrary probability kernel $\gamma_C$ on that row write $D_\alpha=D_\alpha(K\Vert\gamma_C)$ in nats as in TL199, with KL at order one. In particular $\inf_{\gamma_C} E D_1=\mathcal R_{a,b}$.

Assume the power window of AL199 §3, with all its earlier Wilson chart, harmonic comparison, pressure and magnetic-signal inputs. Thus $s\ge H$ even, $t\to\infty$, $\beta\ge t^{2+\epsilon}$ for fixed $\epsilon>0$, $\beta^{1/5}=o(t)$ and $V=(s/t)^3\to\infty$. Suppose $a/t$ and $b/t$ are bounded below by fixed positive constants. It suffices that $r>a$ even if $r-a$ is short, since both earlier pins are exterior to each fixed test after the change of resolution. Then for some $c,C_0,\kappa>0$ along this sequence, eventually for every integer $d\ge2$ and $B\ge0$,
$$
 \boxed{\begin{aligned}
 \sup_{\gamma_C}P\{D_{d/(d-1)}\le c V\}&\le e^{-c V/d},\\
 \sup_{\gamma_C}P\{D_1\le B\}&\le C_0\left[(B/V)^\kappa+e^{-\kappa V}\right].
 \end{aligned}}                                                     \tag{1}
$$
The probability is for the actual circle **and** the independent conditional draw. Omitting either extra pin is permitted by ignoring that argument of the reference. This is a statement about the specified power trajectory, without an assertion that it is interacting continuum Yang–Mills.

### Proof at finite cutoff

Use one flag $G=G(X,U,V_0,W)$ of mass $p>0$ with $D_\alpha\le B$ on it, $\alpha=d/(d-1)$. Draw the original private signs $S$ of [AL199 §1](alternative199.md). In its second sign channel use the predictors
$$
                p_i=E[S_i\mid C,S_{<i},G=1].
$$
The resulting string $A$ is uniform conditional on $C,G=1$. This follows inductively since the coins making earlier $A$ signs use only $C$ and the earlier $S$ signs. Translate the grid and order together and recompute the predictors under that selection, keeping the flag fixed.

For the reflected pair at gap $l$, draw $W$ separately on each arm. Every coefficient of the generating polynomial in AL199 is the reflected return of an actual arm mark: integrate $W$ and all coins jointly within that arm, including the flag. Thus $q_l=P(G=G'=1)\ge p^2$ and the same spectral interpolation applies. Sharing the new draw across the two arms would change this return.

At gap $2t$, fix $X=x$ and take $\lambda=P_{Y\mid X=x}$ as baseline, with all true $K$ absolutely continuous by strict positivity at fixed cutoff. For $C=(x,v,w)$ write $p_C=P(G=1\mid C)$ and $g_C$ for the density of the absolutely continuous part of $\gamma_C$ against $\lambda$. Only this part enters $D_\alpha$. On the uniform binary cube, put
$$
 f_C(z,y)=p_C E\left[\frac{dK}{d\lambda}(y)\ \middle|\ C,G=1,A=z\right],
 \qquad f(z,y)=E[f_C(z,y)\mid X=x].
$$
Use zero on fibers with $p_C=0$. Conditional on $X,U$ the opposite observation is independent of the first arm and the separate draw. Hence $f(\cdot,y)$ is the density of the flagged sign subprobability conditional on $X=x,Y=y$. In particular $\|f(\cdot,y)\|_1\le1$, even though **individual** $f_C$ need not satisfy that bound. On each fiber, Jensen and Hölder give
$$
 \int \|f_C(\cdot,y)\|_\alpha^\alpha g_C(y)^{1-\alpha}\,d\lambda(y)
 \le p_C^\alpha e^{(\alpha-1)B},\qquad
 \int\|f_C(\cdot,y)\|_\alpha\,d\lambda(y)\le p_C e^{B/d}.
$$
Indeed $\int g_C\,d\lambda\le1$, and where it vanishes finite divergence forces the selected density to vanish. Take the triangle inequality **after** this separate reference comparison. Integrating over $X$ now bounds $E_X\int \|f\|_1\|f\|_\alpha\,d\lambda$ by $p e^{B/d}$. This is exactly the far endpoint needed in TL199. In particular the order of mixing the references and taking the cube norm is fixed. For $0<w_0<1$, $\theta=l/(2t)$ and $z_0=w_0^{1-\theta}(2d-1)^{-\theta}$ it yields
$$
 E\left[n^{-1}\sum_i A_i A_i'\mid G=G'=1\right]
 \le
 \frac{(1-\theta)\log(1+w_0)-\tfrac12\log(1-z_0^2)
       +[\log(1/p)+\theta B/d]/n}{\operatorname{arctanh} z_0}.       \tag{2}
$$

### Three ordinary-field comparisons for the bias

Let $Q$ be the augmented law conditional on both flags. Restore three ordinary full-field laws by keeping respectively

1. the complete original field,
2. the entire first arm and its $W$, then filling the rest according to the ordinary conditional law with the row at $r+b$ fixed to $W$,
3. the reflected arm and its own draw, filled by the reflected prescription.

Each retained marginal has the ordinary base law before selection, by bridge disintegration. Consequently each of the three extended laws has relative entropy at most $h=\log(1/q_l)$ against the ordinary law, by data processing and equality for identical conditional fillings. These laws are independent of the choice of grid offset. Filling from only the prefix of each grid separately could lose this common-law property. The fillings need not be independent of one another.

Use the disjoint enlarged boxes of AL199 §2, avoiding all predictor pins, with the corresponding reflected boxes on the other side. Put $D_l$ equal to the maximum of the following three expectations, each averaged over the grid and all spatial offsets. On law 1 use the original conditional error $|E_P[T_i\mid O_i]-B_F(l)|$ of the reflected product. On laws 2 and 3 use $|E_P[F_i\mid O_i]|$ for the respective centered single marks. As in AL199 these kernels are evaluated under the original ordinary probability $P$, using boundary-layer versions. Then
$$
 B_F(l)\le E_Q\overline{A_iA_i'}+5D_l+9\sqrt{2h/n}.               \tag{3}
$$
For the first arm, the entropy of its $(C,S)$ under $Q$ against the law conditioned on the first flag alone is at most $\log(p/q_l)\le h$. The private coins remain fresh under selection. Thus the mean absolute change in predictors costs at most $\sqrt{2h/n}$ by the binary chain rule. On law 2 disclose the exterior of all boxes, then the signs in order. Under $P$ the predictors are the single-box conditional means by plaquette factorization. Another binary chain rule costs at most $\sqrt{2h/n}$, and dropping the extra disclosure by Jensen bounds the original selected predictors in mean by $D_l+2\sqrt{2h/n}$. Law 3 gives the other side. Each sign channel changes its conditional mean by at most twice the predictor magnitude. On law 1 use new binary signs of means $T_i$ to compare the product average at cost $D_l+\sqrt{2h/n}$. This proves (3). We used three laws here because $W$ is not an actual exterior row of the original selected field.

### Limits and discrimination

The proof of [AL199 (5)–(6)](alternative199.md) uses only the relative entropy upper $o(V)$ against the ordinary field for its translated boundary statistic. In detail the entropy price divided by the number of spatial cells is $o(V)/B_{\rm grid}^3=o(1)$ at fixed enlargement, since $B_{\rm grid}^3\asymp Vq^3$ at resolution $m=t/q$. Every fixed enlarged test is disjoint from the pins eventually. Apply this argument on each of the three full-field laws for a putative violating sequence of [TL199 (2)](tail199.md). Here $h\le2\log(1/p)=o(V)$. At fixed large $v$, $l=\lfloor mv\rfloor$, the successive limit of $D_l$ is zero after the enlargement tends to infinity. Equation (2) tends to zero for $w_0=\sqrt{c_i}/d_i$ with $c_i\downarrow0$ and $q=o(\log(1/c_i))$ subject to TL199's two caps. This contradicts (3) and the positive magnetic return. The KL conversion of TL199 applies unchanged: mix the proposed $\gamma_C$ with $P_{Y\mid X}$ and use the order-two exceptional tail on the original $(X,U)$ marginal. This proves (1). At $b=t$, reusing the actual $Y$ in place of a fresh $W$ makes $Y$ observable. It destroys the conditional independence needed to keep $K$ as its law in the proof.

On an interacting candidate with $m,L=s/m\to\infty$, $j/m\sim C_*\log L$, $r/j\to\xi\in(0,1)$ take a common sequence and $n=L^{3+o(1)}$ disjoint spatial placements as in AL199. It suffices that $D_l\to0$ for every tested difference at every fixed positive physical gap, allowing an outer enlargement limit, and that for one common choice of rows, reference, flag and integer $d\ge2$ (possibly varying),
$$
        1+B+d\log(1/p)\le L^{\delta+o(1)},\qquad 0\le\delta<3.     \tag{4}
$$
Indeed take $ndw_0=L^{\delta+o(1)}$ exceeding the left side by a diverging subpower. Equations (2)–(3) yield the same open edge $\gamma=(3-\delta)/(2(1-\xi)C_*)$ as AL199 for the matched bounded words. With the Laplace match, totality and vacuum simplicity of RD199 §2, this gives $\|e^{-(T+h_0)\mathcal H}u\|\le e^{-\gamma h_0}\|e^{-T\mathcal H}u\|$ for all $u\perp1$, all waits $T\ge0$, $h_0>0$. The proof excludes arbitrarily small nonzero overlaps by taking the cutoff and volume limits at fixed physical times before sending the testing time to infinity. It does not require convergence at moving times. No such common interacting estimates or construction have been proved.

Independent massive sites pass by ignoring both new pins as in AL199 §4, with the uniform boundary bound there valid for all three fillings. A separate static sector still passes for differences. On the massless Wilson power trajectory with $a,b$ comparable to $t$ and fixed aspect ratio of $r,t$, $V=L^{3+o(1)}$ for logarithmic periods. Equation (1) forces failure of (4), even if the order tends to one arbitrarily fast. The extra input concerning the three biases cannot be replaced by an ordinary concentration claim, as shown by AL199's two-block control.

## 2. Source comparisons and decisions

The separate [OpenAI reading](reading-openai.md) and [Alpöge reading](reading-alpoge.md) supplied the search paths. We tested which disclosures can be mixed on one law and which require a genuine extra sample.

* In the [OpenAI sources](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints), Euclidean build/intro.tex 12–53 assigns the shared label a width times log alphabet and makes independent costs additive. Arithmetic build/main.tex 446–496 obtains an identity subblock with small relative squared error before testing a surviving minor for divisibility. Lines 2013–2037 charge the locations of corrections and assume a modular spectral flat. Adelic build/main.tex 372–417 uses local functionals with a scale and a weighted global inequality. Simultaneous build/main.tex 686–755 uses integrality for the finite deficits against the archimedean height before extracting compatible laws. Dedekind build/main.tex 124–145 distinguishes the two projects. Lines 440–483 distinguish a still free second digit from a complete disclosure, 2171–2195 group legs at common positions, and 5813–5868 account for the choice of rare positions and the dummy contribution before passing to simultaneous limits. Our counterpart to the free digit is the independent draw on a fixed input, with the survival cost (2). Disclosing the actual target row makes that calculation false. Real normalized Wilson weights supply no arithmetic height, integral error or divisibility premise for these arguments.
* Separately, [Levent Alpöge's original note](https://alpo.ge/remark.pdf), pp. 1, 3–4, items 8–10, 12, 14–16, describes the proposed multiplicity from iterated theta lifts at square-root depth, the individual norm and divisibility terms and a common Bessel period before averaging characters. In the [November mirror](https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SeeSawPeriodsLinearRelationsDoubleStep.lean#L41-L108), invsupp cancels reciprocal nonzero scalars. The vanMany step requires local finiteness, rapid decay of both the function and its lift, and a vanishing linear combination at the quotient integrals. No corresponding arithmetic multiplicity has been obtained on the slab. The transferable step here is to integrate the additional leg within **each** arm and use one reflected period across all coefficients.
* The December Alpöge–Anonymous–Claude [distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [verification report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) concern a distinct release. The [unofficial December mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P) was used for the modules. M40988 defines the integrated quartic profile, M29208 the normalized prime shares and the two finite-sum statements. M71675 w354439 imposes simultaneous approximation and ideal-norm restrictions. M56340 w621260 takes that and four further inputs for the square scale. M62381 w525077 takes a ceiling at the square root, pricing the log loss against a strict positive exponent margin and bracketing the displacement. M98999 w979540 separates the shifted cutoff from the tail on changing the finite prime set. No archive comparison or Lean replay. In (1) the order is chosen **before** testing the exceptional set, with the loss of $d$ in the selection price. The KL estimate needs a separate likelihood truncation. No number-theoretic result is a premise.

Each additional independent circle multiplies the Perron normalizations and adds the information costs for product references. The reflected experiment here uses one circle and two extra bridge draws, one on each arm, plus private coins. To implement the channel with mean $(S_i-p_i)/(1+|p_i|)$ exactly one may keep a sign agreeing with the minority outcome and randomize on the majority outcome using its true selected prefix probability. For example for $p_i\ge0$ keep $-1$ and output $+1$ with probability $1/(1+p_i)$ on input $+1$. Use the reflected rule for $p_i<0$. Such conditional probabilities are assumed available in this description. A fresh Bernoulli draw of mean $p_i$ alone does not provide that probability exactly. Rejection for a flag of probability $p$ on independent exact experiments takes $1/p$ trials in mean. Sampling both flags on one pair instead costs $1/q_l$. No polynomial algorithm for these samplers is asserted.

### What to continue

* **Physical heat.** The predictor in RD199 needs only an ordinary single-field marginal even after two additional rows. Under the power-window assumptions, (1) shows that choosing cheap references on a few histories cannot rescue (4) there. At a common interacting tuning estimate the minimum of the conditional divergence against a reference using both pins, first in (4) of RD199 and then with a common low-cost selection. Test the three bias terms by a translated exponential moment of the actual boundary statistic, as in AL199 (6). A positive limiting bias on every such selection defeats this proof. The logarithmic running regime does not satisfy the power-window chart hypothesis.
* **Independent matching test.** [CA199](coherent199.md) 5c9e42085f replaces unrestricted coherent arrays by at most eight classes of homogeneous sums and gives a bound even at exact zero momentum in the three-odd class. Continue with the even terms of CA199 (4), measuring the raw normalization as well as the fixed-band projection. A single nonvanishing homogeneous projection already obstructs the proposed exclusion. A surviving signal would still need all matched products, a common limit, totality and an analysis of every time-invariant direction.
* **Verification.** Ran Python 3 with warnings as errors on the five same-stem files including [this comparison](sources199.py). Early controls were corrected where a deterministic sign hid the prefix dependence, insufficient decimal precision hid a negative log ratio, and a proposed factor five for the finite erasure example failed (actual costs about 1.140 and 0.658). The unbounded ratio concerns increasing alphabet, not that instance. The wrong exchange of channel orientations was rejected before use in RD199. All arguments remain same-lineage working deductions. No independent or formal verification, nontrivial interacting construction, full vacuum theorem, SU(2) gap or general-group result.
