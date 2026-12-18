# PA66. Paired slice changes and the loss of log heat

18 December 2026 UTC. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Input b2cd6e72f. Working argument, [finite controls](pair66.py), [output](PAIR66.txt). Independent verification open.

On the ordinary Wilson law a single conditional divergence controls an extensive sum of **squared** predictions of odd marks. The predictor at each site can read every earlier block in an arbitrary spatial ordering. The cost is linear in the divergence even on a spatially dependent law. The resulting exponential rate test detects the full local positive spectrum using just the **decrease** of normalized log heat. We obtain summability over geometric scales, without the exponential upper required for the gap.

## 1. Same-coupling comparison

Take [FL64](flow64.md)'s isotropic four-dimensional SU(2) Wilson torus with half traces and probability Haar, $\beta>0$, even spatial side $s\ge8$, $N=3s^3$, $B=2d\ge4$ and period $u=2B$. Use $X,Y,Z,W$ at $0,d,2d,3d$. Put $A,C$ for the outgoing and reversed incoming first steps at $X$, including the temporal links. Write $a,c$ for the corresponding transported spatial rows. With $D(x)$ the spatial half weight take
$$
 k_A(x)=D(x)e^{\beta\sum_e x_e\cdot a_e},\quad
 f_y(x)=T^d(x,y),\quad F_z(x)=T^{2d}(x,z),\qquad
 \mathcal I=I(A;Y\mid X,Z).
$$
The transfer integrates all temporal links. At fixed $y,z$, $X$ has density proportional to $f_y F_z$. Both factors are positive mixtures of $k_A$ with mixing weights independent of $x$. The respective posteriors are the laws of $A$ given $x,y,z$ and given $x,z$. The second is also the law of $C$ given $x,y,z$. Set $\mathcal D$ equal to the complete forward segment from $Y$ through $Z$. Conditional on $y,z$ it is independent of $(X,A,C)$. In particular it can be retained below at no extra cost.

For each $\mathcal D$ choose a pair of real operators $U,V$ on the starting row satisfying
$$
       \int (U F_z)(V f_y)\,dx=\int F_z f_y\,dx .
$$
We use only the bounded integral modifications and substitutions below, with both transformed step functions positive and log ratios bounded at the fixed sizes. Then
$$
         \boxed{\quad
 \mathcal I\ \ge\
 E\log\frac{(U k_A)(X)(V k_A)(X)}{k_A(X)^2}.
               \quad}                                               \tag{1}
$$
Indeed apply entropy duality at given $X,\mathcal D$ to the two posteriors with the log of $(U k_A)/k_A$. Its exponential mean under the reference is $(U F_z)/F_z$. Under $X\mid\mathcal D$ this ratio times $(V f_y)/f_y$ has mean one. Apply log Jensen and then use that $(V f_y)/f_y$ is the true posterior average of $(V k_A)/k_A$. This proves (1), also conditionally on $\mathcal D$ with the corresponding average divergence. Comparing the two posteriors by separate worst-case covariance bounds would encounter [TW66 (1)](twist66.md).

## 2. An ordered family of actual predictions

Use disjoint blocks $S_i$ of at most $q$ starting links with no spatial face meeting two blocks. Label the untouched links $S_0$. Each real row operator $L_i$ changes $x_{S_i}$ by integration against a kernel bounded in absolute value by $K$ relative to block Haar. The kernel may depend measurably on $\mathcal D$, the untouched links and the **earlier** block values. The input and output of its own block can both enter the kernel. Write
$$
 H_i(X,a)= (L_i k_A)(X)/k_A(X),\quad
 O_i=H_i(X,a)-H_i(X,c),\quad
 \mathcal P_i=\sigma(\mathcal D,X_{S_0},X_{S_1},\ldots,X_{S_{i-1}}).
$$
For fixed $\beta,q,K$,
$$
            \sum_i E|E(O_i\mid\mathcal P_i)|^2
                     \le C_{\beta,q,K}\mathcal I.                    \tag{2}
$$
There is no bound on how many earlier variables may enter. A fixed local mark of [DE64 §2 (2)](detect64.md) has this form by including $D(X)/D(X')$ in the kernel, where $X'$ is the replacement. Keep its other arguments and the spatial collar untouched. This ratio is local and bounded at fixed support. Finite sums on different active sets can be estimated separately. Gauge averaging preserves this form with bounded kernels by Haar substitution.

To prove (2) let $b_i=E(O_i\mid\mathcal P_i)$, $U_i=I+t b_iL_i$ and $V_i=(U_i^*)^{-1}$. The adjoint in row Haar just transposes the active kernel, with the prefix fixed. Set $U=U_n\cdots U_1$ and $V=V_n\cdots V_1$ in the **same** order, so $U^* V=I$. Use the Neumann expansion at small $t$. At fixed $A$ and untouched links, $k_A$ is a product over active blocks. Each one-block ratio of its maximum to minimum costs at most $e^{6\beta q}$ from the spatial half and the one temporal face per link. Consequently $|H_i|$ and $|b_i|$ are bounded by constants depending only on the displayed parameters. Each factor yields a positive ratio to the unchanged step for sufficiently small $|t|$, with log
$$
  t b_i (L_i k_A)/k_A+O(t^2 b_i^2),\qquad
 -t b_i (L_i^* k_A)/k_A+O(t^2 b_i^2),
$$
respectively. For the inverse, terms of degree $m\ge2$ cost at most $e^{6\beta q}(|tb_i|K)^m$ before taking log. Multiplication of the ratios is exact since each previously extracted factor is independent of the active variables about to be changed. This is where the ordering enters.

In the mean first variation the adjoint on $f_y$ moves onto $F_z$, giving exactly $E b_i H_i(X,c)$ for the subtracted term. Thus (1) gives $\mathcal I\ge(t-Ct^2)\sum E b_i^2$. Take a fixed small positive $t$. No supremum on $Y$ at fixed $X$ and no tensorization assumption on the **marginal** of $X$ occurred.

## 3. Cancel the part of the heat that persists

Let $G_l=\log\operatorname{Tr}(T/\|T\|)^l$. For every $1\le k<d$,
$$
      0\le (d-k)\mathcal I
          \le I(X;X_k)-I(X;Y)
          \le 2(G_{2k}-G_u).                                      \tag{3}
$$
For the first bound fix $X$ to open the circle, and write $q_j=I(X_1;X_j\mid X)$. These decrease with $j\ge2$ by the chain property. The temporal links add no information about $Y$ once the incident rows are fixed. Thus $\mathcal I=q_d-q_{2d}$ and the decrement in row information from $j-1$ to $j$ is $q_j-q_{u-j+1}$ by reflecting around row 1 and expanding the two-row information in both orders, as in FL64 §1. Sum up to $d$.

For the last bound use the following cancellation from [CR58 (4)](critic58.md) and [EN57 §2](enter57.md). Let $D_l$ be the divergence of the two rows at distance $l$ on this circle from opposite rows at period $2l$. Put $P=X_k,Q=X_{u-k}$. Then
$$
 I(X;P,Q)+I(P;Q\mid X)+2D_k+D_{u-2k}
              =2G_{2k}+G_{2u-4k}-2G_u.
$$
Indeed for $a_j=E\log (T/\|T\|)^j(X,X_j)$, the two information terms are $2a_k-a_{2k}-a_u+G_u$ and $a_{u-2k}+a_u-2a_{u-k}$, respectively, and $D_l=a_{u-l}-a_l+G_{2l}-G_u$. The opposite pair at distance $B$ has density with positive pointwise square root $T^B/\sqrt{\operatorname{Tr}T^u}$. Its affinity to the product of its marginals is at most the operator norm $e^{-G_u/2}$ by testing their unit square roots. Jensen gives $I(X;Z)\ge G_u$. Row information decreases through the midpoint by the preceding decrement formula. Subtract $G_u$ and use $2u-4k\ge u$ and monotonicity of $G$. This proves (3).

In particular take $k=\lfloor d/2\rfloor$, with $d=2^n$, $n\ge1$. At **every fixed side**
$$
          \sum_{n\ge1} 2^n\mathcal I(2^n)/N\le 8G_2/N.             \tag{4}
$$
The differences $G_d-G_{4d}$ telescope along two geometric sequences. The same bound with a uniform right side holds for lower spatial limits term by term. For fixed coupling $G_2/N\le C_\beta$ uniformly by bounding the Haar kernel above and testing the constant for its norm below. More generally along any sequence of sides where all the fixed-period densities converge, (3) gives a summable envelope for the **upper** limits as well. The sum is over periods on the indicated tori, with no simultaneous interchange of cutoff and period.

## 4. No positive local energy is lost

For any fixed real averaged one-step mark from DE64 §2 let $O$ be its odd part. Pack at least $c_O N$ translates with disjoint collars and use projection from (2) to $\mathcal D$ and spatial stationarity. The mark at time $d+1$ lies in $\mathcal D$ for $d\ge2$. Thus
$$
 0\le c_{s,B}(d+1)=-E(O\,\tau_{d+1}O)\le C_{O,\beta}\sqrt{\mathcal I/N}.
                                                                    \tag{5}
$$
Here the squared norm of $E(O\mid\mathcal D)$ itself costs only $C_{O,\beta}\mathcal I/N$. The sign in (5) uses reflection oddness. This gives a detector with **no square-root loss in the exponent measured against $B$**.

Specifically let both even sizes grow along any sequence with a local limit at fixed $\beta$, and let there be spectral weight in $(0,E]$ in its local gauge-invariant reflected space. Then
$$
      \liminf (\mathcal I/N)^{1/B}\ge e^{-E},\qquad
      \liminf ((G_{B-2}-G_{2B})/N)^{1/B}\ge e^{-E}.                 \tag{6}
$$
We use DE64 §§2–4 for the odd spanning statement. Its local convolution move represents the translated odd difference of any continuous future word in the closed span of translated odd one-step words. Taking this difference for a word and its translate puts $R^l(1-R^2)$ of the word in that span for sufficiently large $l$, with $R$ the unit transfer. This multiplier is positive at every finite positive energy. Density of the averaged marks and commutation of the spectral projection with $R$ therefore supply a fixed $O$ whose $[\tau_1 O]$ has squared mass $b>0$ in that band.

For clarity, $c(t)$ at $2\le t\le u-2$ is log convex by the skew two-step insertion and the positive transfer eigenbasis in DE64 §3. With $a=\|[\tau_1 O]\|^2>0$, at any fixed positive integer $l$ the ratio $c(l+2)/c(2)$ has limiting lower bound $b e^{-lE}/a$. Hence $c(d+1)\ge c(2)(c(l+2)/c(2))^{(d-1)/l}$ eventually. Square (5), take $B$-th roots, then let $l\to\infty$. This proves the first bound. Take $k=d-1$ in (3) for the second. Constants depending on the mark do not depend on the growing sizes.

The heat decrease in (6) cancels a constant offset even if $G_B/s^3$ were to have a positive residual limit. It does not establish that the offset vanishes. Neither (4) nor (6) proves a positive rate, simplicity, or a nontrivial matched continuum theory. The next test is on the actual changes in the outgoing force as the initial row is revealed.
