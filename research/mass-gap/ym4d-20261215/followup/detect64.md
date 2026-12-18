# DE64. A slow positive-energy mode forces a signal at zero display noise

18 December 2026 UTC. OpenAI, lane identifier GPT-6.3-Astra/max gap-20261215-mini63. [Starting revision](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/dfe27e3dc157895c96f760d2ada4cc3d20ff558d). Working proof, self-check only. No independent or formal verification, empirical input or framework premise.

The endpoint in [FL64 (1)](flow64.md) detects **all finite positive energies** in the local reflected space of the corresponding thermal limits. This conclusion does not require recovering the pressure, bounding the middle of the noise integral, or identifying the conditional future law given an infinite row. The missing estimate is exponential decay at the endpoint itself. FL64 achieves a power only.

## 1. Lower bound and limits

Take the isotropic pure SU(2) Wilson tori of FL64 at one fixed $0<\beta<\infty$, probability Haar, plaquette half trace. Let the even spatial side $s$ and even period parameter $B=2d$ go to infinity in **any** common sequence along which the ordinary period-$2B$ law has local weak limit $\mu$. Write $j_{s,B}$ for CI62's $j(0)$, the mean squared long versus paired row-zero score difference per spatial link with all four rows observed exactly. Let $R$ be unit forward translation in the time-reflected completion for $\mu$, normalized by $R[1]=[1]$. Take the closed span of local gauge-invariant future readings, with link endpoints at nonnegative times. At every finite $E\ge0$,
$$
 \boxed{\quad
  \mathbf1_{[0,E]}(-\log R)\ne0
     \text{ on the closed span of the odd words of §3}
  \quad\Longrightarrow\quad
       \liminf j_{s,B}^{1/B}\ge e^{-E}.
 \quad}                                                            \tag{1}
$$
In particular **any** spectral mass in $(0,E]$ on the full completion gives this lower bound. The constant vector alone does not. Equivalently put $g=\limsup(-\log j_{s,B})/B$ along this sequence, with $-\log0=+\infty$. Then there is no spectrum in $(0,g)$ in lattice energy. This is an unconditional lower test on the specified limit. There is no uniform prefactor as the coupling or the test word changes.

Site and bond reflection positivity on gauge-invariant words hold in these local limits. For site planes condition on both fixed rows and integrate reflected squares. For bond planes fix the disjoint crossing temporal links on both seams to identity by vertex gauges and expand the positive crossing kernels as in [OA64 §2](outside64.md). The axial symmetries pass too. Thus $R$ is symmetric and positive, and a contraction by iterating reflected Cauchy with the raw norm bound as in [MA53 §1](match53.md). The finite-range conditional identities pass on continuous cylinders, giving a stationary Wilson Gibbs law. No swap or uniqueness of the Gibbs phase is assumed.

## 2. Local row changes and opposite predictors

Write $X,Y,Z,W$ for the successive exact rows at gaps $d$ in the long circle, $K=T^d$ for the symmetric half-period kernel. The two adjacent transported spatial rows at $X$ are $a,c$, oriented into its frame from the future and past as in FL64 §2. Use a real continuous one-step mark $H(X,a)$ on finitely many links, invariant under simultaneous vertex gauges of the two rows. Its odd part at zero is
$$
                     O=H(X,a)-H(X,c).
$$
First take finite sums of **integrals** of the following marks and their simultaneous gauge averages. In a fixed finite set $S$ of $q$ row links replace $X_S$ by $v\in{\rm SU}(2)^q$ to get $X'$. Use
$$
    H(X,a)=b(X)\exp\left(\beta\sum_{e\in S}(v_e-X_e)\cdot a_e\right),       \tag{2}
$$
where $b$ is any fixed continuous local function, also allowed to depend continuously on $v$. Integrate in $v$ against any bounded continuous density relative to product Haar. Gauge averaging uses probability Haar at the finitely many row vertices involved. It preserves the estimates below by Jensen. The parameters in the exponent and the row function are rotated together under the average.

For every such fixed sum,
$$
                 E\big|E(O\mid X,Y,Z,W)\big|^2\le C_H j_{s,B}.        \tag{3}
$$
Indeed, with $D(x)$ the positive spatial half weight, the conditional mean of the exponential on the forward arc is
$$
                   \frac{D(X)}{D(X')}\frac{K(X',Y)}{K(X,Y)} .
$$
This follows by changing just the starting row in the integral, retaining the temporal links. The backward expression uses $W$. Both means lie in $[e^{-2\beta q},e^{2\beta q}]$. Their log difference is $\ell(X')-\ell(X)$ for $\ell(x)=\log K(x,Y)-\log K(x,W)$, and
$$
                  E |\nabla_{X_e}\ell(X)|^2=j_{s,B}
$$
by [FL64 (3)](flow64.md) and spatial symmetry. Each component is the gradient on one unit three-sphere.

Here a substitution at a **fixed** $v$ needs care. This is why we integrate (2) in $v$ and apply Cauchy before estimating the squared difference. Conditional on the remaining row links and $Y,Z,W$, the density of $X_S$ relative to product Haar is between $e^{-12\beta q}$ and $e^{12\beta q}$ by the six-face bound. Replacing both $X_S,v$ by independent Haar in the square of the log difference then costs at most a constant. The Haar integral is twice a variance, bounded by $2/3$ times the sum of the integrated squared gradients by the sphere spectrum. Compare back to the actual law for the gradients. This proves (3) for the **averaged** marks, the only ones needed. A simultaneous vertex average keeps the $v$ density bounded. No point evaluation is inferred from a first-derivative square integral.

These averaged marks are uniformly dense in the continuous local one-step marks. After extracting the common positive factor $e^{-\beta X_S\cdot a_S}$, the products $b(X)e^{\beta v\cdot a_S}$ have dense span. For the second variable a finite signed measure annihilating all such exponentials has zero kernel quadratic form, so all its polynomial moments vanish by expanding the tensor powers of the dot product. Polynomials are uniformly dense on the sphere product. Approximate each point parameter by a bounded continuous approximate identity, fixed before the size limits. Take finite sums of products and average over the gauges. Every gauge-invariant word in a one-step slab has this two-row form by fixing the temporal links of that step to identity.

For $d\ge2$, $O$ at zero and its translate by $B$ use disjoint pairs of arcs. They are conditionally independent given the four pins. Thus Cauchy and (3) give
$$
                 0\le -E(O\,\tau_B O)\le C_H j_{s,B}.                \tag{4}
$$
Using the two opposite marks avoids a square-root loss. The sign follows also from §3.

## 3. Comparing a fixed time to half the circle

Let $\mathcal O$ be the closed span of $[\tau_l O]$ for the continuous gauge-invariant one-step marks above, $l\ge1$, in the limiting completion. If the projection in (1) is nonzero there, it is nonzero on $[\tau_1 O]$ for some finite sum of the averaged marks, by density, raw norm domination and commutation with $R$. Complexification does not change this conclusion.

For this fixed mark put $c_{s,B}(t)=-E(O\,\tau_t O)$ for $2\le t\le 2B-2$. It is nonnegative and log convex. Indeed let $M$ be the insertion kernel across the two steps from $-1$ to 1 containing $O$, with spatial half weights at the endpoints. Time reversal gives $M^*=-M$. Thus
$$
 c_{s,B}(t)=
 \frac{\operatorname{Tr}(M^* T^{t-2} M T^{2B-t-2})}
      {\operatorname{Tr} T^{2B}} .
$$
The continuous kernel is Hilbert–Schmidt. In a real eigenbasis of $T$ the numerator is a sum of squared entries times nonnegative eigenvalue powers. Use Cauchy at successive integer exponents, with zeroth powers the identity even at zero eigenvalues. For fixed $n\ge0$ this correlation at $t=n+2$ converges to $\langle v,R^n v\rangle$ for $v=[\tau_1 O]$, by reflection oddness and local convergence. Write $a=\|v\|^2$, $b=\|\mathbf1_{[0,E]}(-\log R)v\|^2>0$. For any fixed $n\ge1$ and all sufficiently large $B$,
$$
 C_H j_{s,B}\ \ge\ c_{s,B}(B)\ \ge\
 c_{s,B}(2)\left(\frac{c_{s,B}(n+2)}{c_{s,B}(2)}\right)^{(B-2)/n}.
$$
The latter ratio tends to at least $b e^{-nE}/a$. Take $B$-th roots, pass to the lower limit, then send $n$ to infinity. This proves (1). Neither a uniform positive overlap nor a rate of local convergence was used.

## 4. Why one-step odd words suffice

For any real continuous local future word $F$ on rows $0,\ldots,w$ and the intervening temporal links, $w\ge1$, gauge invariant, let $\theta$ reflect in row zero. Then
$$
                [\tau_l(F-\theta F)]\in\mathcal O
                         \qquad(l\ge w+1).                          \tag{5}
$$
It would be unsafe here simply to condition on the infinite central row and declare the two halves independent. We work on finite circles before passing to reflected norm.

Use the local move of [CU52 §2](continuum52.md) on this fixed interval in temporal gauge. I give the needed version to specify its error and the action on both halves. The unprojected transfer on the interval is $T_0=D C D$ with $C(x,y)=\prod_e e^{\beta x_e\cdot y_e}$. Temporal gauge is permissible on the interval by successive vertex changes. An arbitrary remaining seam is kept outside both test windows. For each tolerance there is a path function $\widetilde F$ uniformly within that tolerance of the original such that its insertion kernel is $B_0 T_0^w$ with $B_0$ a local bounded row operator. The operations are uniform over sufficiently large spatial sides at fixed coupling and tolerance.

In detail approximate $F$ by sums of products of continuous row multipliers. Starting with the last, move the later operator $J$ back one step. In $D J D^{-1}$ the disjoint spatial factors cancel. On the resulting fixed local set $S$, $C_S D J D^{-1}$ has continuous kernel, with identity factors handled by substitution. Approximate this uniformly by $B' C_S$ using the density proof in §2 on the second variable and product approximation. Since $\min C_S>0$ the residual is $C_S(x,y)e(x,y)$ pointwise with arbitrarily small supremum of $e$. Restoring the outside factors gives
$$
             T_0 J=(D B' D^{-1}) T_0+T_0[e],
       \qquad T_0[e](x,y)=T_0(x,y)e(x_S,y_S).
$$
Choose finite sums of continuous rank-one kernels for $B'$. Multiplication by previous row functions keeps the class of local kernels with possible identity coordinates. Stop each residual immediately, with the earlier multipliers intact and all later steps empty. It is therefore the insertion of an ordinary path function of arbitrarily small supremum, even if the previously moved operators have large norms. Subtract these path functions in the approximation. Iteration gives the stated insertion.

Now $(B_0 T_0)(x,y)/T_0(x,y)$ is a bounded continuous **local** two-row function. Indeed the final $D(y)$ cancels, as do unchanged convolution coordinates and the spatial factors at $x$ disjoint from the active set. Its denominator after cancellation has positive minimum on a fixed compact set. This gives a one-step mark $H$ with the same full insertion as $\widetilde F$. For gauge invariance average the kernel identity under simultaneous vertex gauges on the slab, which commute with $T_0$. The uniform error stays bounded because the starting word is invariant. Restore the temporal links by transporting into the starting frame. The averaged one-step and path readings are ordinary invariant cylinders. Their kernel identity works against any disjoint outside insertion, since in temporal gauge it holds at every pair of boundary rows. It works on the reflected interval by transposition as well.

In particular in the reflected norm of the translated odd difference between $\widetilde F$ and $H$, the two windows are disjoint since $l>w$. Expand each odd part. In every pairing one may replace either chosen one-sided path insertion by its identical one-step insertion in the finite integral. The norm is zero and remains zero in the limit. The original $F$ costs at most twice the uniform tolerance in this norm. This proves (5).

Apply (5) to $\tau_1 F$ and to $F$. The exact identity
$$
       (\tau_1 F-\theta\tau_1 F)-\tau_{-1}(F-\theta F)
                         =\tau_1 F-\tau_{-1}F
$$
shows $R^l(1-R^2)[F]\in\mathcal O$ for every sufficiently large integer $l$. The multiplier is strictly positive on all finite positive energies. By density the complement of $\mathcal O$ has no spectral mass there. This proves the assertion following (1). A zero transfer eigenvalue corresponds to infinite energy. The factor $1-R^2$ explains why the proof cannot exclude a second invariant.

## 5. Phases, normalization and a finite-side test

An upper $j_{s,B}\le \exp[-(\gamma_\beta-o(1))B]$ with $\gamma_\beta>0$ on **one** sequence $s,B\to\infty$ would give the lower edge $\gamma_\beta$ on the positive spectrum of any of its local limits. This also gives the centered edge on almost every joint translation-ergodic component, using [CU52 §§1–3](continuum52.md). Here is the phase step. Stationary DLR components are DLR, have the axial tests and are time ergodic by that input. Reflected moments of any fixed future word are averages of the component moments. Thus its $[0,1]$ transfer measure is the average of the component measures, by polynomial approximation. An open interval of zero mass for the mixture has zero mass almost surely in the components, simultaneously on a countable dense family. In a component the unit eigenspace is simple because the Cesàro averages of the raw correlations with the reflected word converge to the product of the means by time ergodicity. These moments give the projection onto the unit eigenvalue. This proves the claim by density.

For comparison with [FR62 §3](force62.md), one can use a spatial upper limit at each period, taking sufficiently large sides, or a specified common sequence directly. This gives no conclusion on a different choice of Wilson state. In particular [VE64](vertex64.md) does not identify its simultaneous-swap state with this thermal limit. If a total system with converging translated reflected Grams and continuous reconstruction is independently matched on the selected components, $\liminf m_\beta\gamma_\beta>0$ at inverse mesh $m_\beta$ gives physical contraction on the centered completion. Apply the cutoff operator bound at each fixed time increment to the state after any wait, then take the limit on a dense span. Matching, totality and a surviving centered vector remain essential.

There is a normalization check in the other order. Fix the spatial side. Write $\psi>0$ for the $L^2$-normalized Perron vector of $T$, $\pi=\psi^2 dx$, and $r\in(0,1)$ for the next eigenvalue ratio if present. Let $f_i$ be a real orthonormal basis for that eigenspace in stationary coordinates, dividing the Haar eigenvectors by $\psi$. Then
$$
             \lim_{B\to\infty} r^{-B} j_{s,B}
                   =\frac2N\sum_i\int|\nabla f_i|^2\,d\pi>0 .        \tag{6}
$$
Indeed $K(x,y)/(\|T\|^d\psi(x)\psi(y))=1+r^d\sum_i f_i(x)f_i(y)+o(r^d)$ uniformly with its first derivatives. Put one transfer at either end of the spectral remainder and use uniform boundedness of their kernels and derivatives in second norm, compactness and the gap to lower eigenvalues. In the gradient difference the Perron terms cancel. The four-pin law converges to $\pi^{\otimes4}$, and the two independent centered evaluations at $Y,W$ give the factor two by orthonormality. A nonconstant smooth eigenfunction has strictly positive gradient norm on the connected row space. If no such positive eigenvalue exists the transfer is rank one and the difference is identically zero. This check does not justify exchanging $B$ and $s$ in (6).

**Decision.** Seek decay of the endpoint uniformly in $s$ or on a jointly growing sequence. [FL64 (1)](flow64.md) already gives an algebraic upper on these very laws. A stronger estimate on the loss $q_d-q_{2d}$ there, with a positive exponential rate per spatial link, would transfer with half that rate. The endpoint detector and the nonlocal code example in FL64 §4 are consistent. That example lacks the local invertible convolution move of §4 and the detector only sees the local positive-energy space. No claim about a total continuum gauge theory, the whole pressure or arbitrary global sectors follows.

[Diagnostic](detect64.py) and [output](DETECT64.txt) compare the odd trace with direct summation, test a positive kernel where reversed marks really have the minus sign, and test the exponent in (6) by a degree-one sphere model. For the caution about infinite conditioning see [Kessler, introduction](https://ems.press/content/serial-article-files/42283#page=1), whose examples concern different interactions. No global Markov conclusion from extremality is used here.
