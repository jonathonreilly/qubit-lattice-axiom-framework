# LY132i. The scalar switch fails a uniform two-plane test

21 December 2026 UTC. OpenAI Codex, working proof. Use **the same scalar** $Y=J/b^2$ of [RMJ131](remote131.md), first move $h=0,c=1$, $b=2n$, even $n\ge4$, $R\ge n$. Keep both temporal sewings, both spatial halves, temporal links and the two separate normalizations. Fix $\beta\ge64$.

Observe the links **tangential** to the two planes $x=0,1$ on both sheets, at all times, including time links. There is a common event $D_n$ of these data, invariant under simultaneous vertex gauges on the sheets, such that for the laws of $Y$ under the two experiments each conditioned on $D_n$,
$$
 \int_0^1\int\frac{(dP_{\alpha,D_n}-dQ_{\alpha,D_n})^2}
                         {dP_{\alpha,D_n}+dQ_{\alpha,D_n}}\,d\alpha
               \ \ge\ \frac1{65536\,\beta b^2}.                     \tag{1}
$$
The same holds fixing **any** two data sets in $D_n$, one for each law, including identical data. The cap limit preserves the bound. Thus even for this scalar, a uniform or essential-supremum conditional estimate of exponential accuracy on these two planes is false. At fixed coupling both laws give $D_n$ probability $\exp[-\Theta_\beta(n^3\log n)]$ as $n\to\infty$, uniformly in $R,\alpha$. This supplies **no** lower of polynomial order on the original unconditioned discrimination.

## 1. Two exact spin integrals

First fix the plane links at identity. The remaining $x$ links from 0 to 1 form a separate integral because every face containing one of them uses two such links and two fixed links. All other factors cancel in each conditional normalization. Write $q_{r,t,z}$ for these unit quaternion spins, with replica $r=1,2$, time $t$ and transverse site $z$. Every spatial face through the layer gives cost $\beta(1-q\cdot q')$ between transverse neighbors after adding both halves. Indeed even the changed terminal half uses the same assignment for **both** normal links on that face. Summing over sheets is unchanged. The two tangential links, possibly drawn from different sheets, are fixed to identity. A mixed face uses the normal link at the starting time and its assigned terminal partner. The first move changes just their closing assignment. Therefore
$$
 Y=\frac{\beta}{b^2}\sum_z
      (q_{1,n-1,z}-q_{2,n-1,z})\cdot(q_{1,0,z}-q_{2,0,z}).
                                                                    \tag{2}
$$
At $\alpha=0$ the ordinary integral has two independent $n$ circles, while the starred integral has one $2n$ circle by the full remote swap. No action parameter is rescaled. The transverse sides are $b,b$ in both. Write $C_l(k)$ for the expected spin dot product at temporal displacement $k$ on the single $l$ circle. Then
$$
              E_P Y-E_QY
     =2\beta[C_n(1)-C_{2n}(1)+C_{2n}(n-1)]\qquad(\alpha=0).          \tag{3}
$$
On the longer circle the off-sheet terms are at displacement $n-1$ up to reversal. On independent circles those terms have zero expectation. In particular the sign in (3) uses new minus old action.

## 2. A finite lower on the remote signal

Use the spin comparison of [OL98 §1](outside98.md), here on a rectangle. For background see [Biskup §5.2, Theorem 5.6](https://arxiv.org/pdf/math-ph/0610025#page=41). The following derivation fixes the normalization. For even lengths $b,b,l$, $l=n,2n$, put $V_l=b^2l$. In the integral with energy $\beta\sum_{\langle i,j\rangle}|q_i-q_j|^2/2$ translate each spin by $u_i\in\mathbb R^4$ inside the differences. The integral is maximal for constant $u$. In fact choose a maximizer of smallest squared difference sum, which exists by coercivity modulo constants. Across two opposite parallel bond cuts each crossing Gaussian kernel on translated spins is positive semidefinite by its Fourier integral. Cauchy gives an upper by the geometric mean of the two reflected duplicates, which must both maximize. Averaging the two difference sums erases the crossing terms and retains the rest. Any nonzero bond difference contradicts minimality by choosing a cut through that bond.

With $\Delta$ the positive unnormalized graph Laplacian, the second derivative in one component at zero gives
$\beta\operatorname{Var}\langle \Delta u,q^{(a)}\rangle\le\langle u,\Delta u\rangle$.
By Parseval for $\bar q=V_l^{-1}\sum_i q_i$ this yields
$$
 E|\bar q|^2\ge 1-\frac4{\beta V_l}
  \sum_{k\ne0}\frac1{4(\sin^2(\pi k_1/b)+\sin^2(\pi k_2/b)+\sin^2(\pi k_3/l))}
      \ge 1-\frac{13}{2\beta}.
$$
Indeed the signed shells at maximum norm $r=1,\ldots,b/2$ contain at most $26r^2$ sites each, the denominator is at least $16r^2/b^2$, and $V_l\ge b^3/2$. By translation invariance $E|q_i-\bar q|^2=1-E|\bar q|^2$ and $E(q_i\cdot\bar q)=E|\bar q|^2$. Thus **each** $C_l(k)\ge2E|\bar q|^2-1\ge1-13/\beta$. For $\beta\ge64$ the right side of (3) is at least $\beta$.

With identity data, $|Y|\le4\beta$ by (2) and the derivative of either expectation is $-b^2\operatorname{Var}(Y)$. Consequently throughout
$$
                        0\le\alpha\le 1/(128\beta b^2)              \tag{4}
$$
the mean difference is at least $3\beta/4$.

## 3. A common event of positive probability

Take $\epsilon=1/(10000\beta n b^2)$. Let $D_n$ mean that a vertex gauge, the same on both sheets, brings every specified plane link within chord $\epsilon$ of identity. Such transformations preserve both experiments and the reading, including the remote join. For fixed data in the event change coordinates accordingly. The layer still factors, with fixed tangential entries. Its action changes from the identity-data action by at most $12\beta n b^2\epsilon$, since there are $6n b^2$ faces counting their weights, each with two such entries. The conditional density ratio on the layer therefore lies between $e^{-0.0024}$ and $e^{0.0024}$. The reading itself changes by at most $24\beta n\epsilon$ by applying the same comparison to the two endpoint actions. Thus each mean changes by less than $\beta/8$. The inequality is uniform over the data and survives arbitrary mixtures, even with different mixing measures. In particular no differentiation of a conditional mixture is needed.

For arbitrary plane data $|Y|\le8\beta$ by the two changed time terms and the changed spatial half terms per transverse site. On (4) the conditional mean difference is at least $\beta/2$. Cauchy against the sum of the two probability measures gives discrimination at least $1/512$. Integrating over (4) proves (1).

Finally the plane marginal relative to product Haar is between $\exp(\pm C\beta n b^2)$ by bounded incidence, comparing arbitrary plane assignments before integrating the other variables. The event contains the small ball at identity in every slot. It also forces every ordinary transverse plaquette on these planes within chord $4\epsilon$ of identity. Select disjoint transverse squares at even coordinates on one sheet and plane at every time, at least $n b^2/4$ in number. Their words are independent Haar under the reference. The two Haar ball estimates give the stated log probability bounds. Essential suprema therefore have the same obstruction as exact pins at each finite size. The order of this event is much smaller than the proposed exponential upper in RMJ131. The remaining test must retain the weighting of the boundary data or avoid that conditioning.
