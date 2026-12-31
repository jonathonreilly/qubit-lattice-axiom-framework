# SW316. A positive mixture of two Wilson sewings at one physical time

31 December 2026 UTC. Working proof with [controls](switch316.py). Continue [ZF315](zeros315.md) and [SD311 (1)](drift311.md). A sufficient weighted zero bound at one size is open. A direct real majorant fails on the actual Wilson measure. No empirical premise, independent verification or interacting matched construction.

## 1. What to count

Use isotropic pure Wilson SU(2) in four dimensions, probability Haar and action $\beta S$ with $1-\operatorname{Tr} U_p/2$ once per positive face in $S$. Use both half actions, integrated time links and the full invariant row space. Write $D_j(z)=\operatorname{Tr} T_z^j$ for the raw periodic integral at spatial side $s\ge5$. For real $\beta>0$ set $R=T_\beta/\|T_\beta\|$, $Z_j=\operatorname{Tr} R^j$. At even $b\ge4$ consider
$$
 A=D_b^2,\qquad C=D_{2b},\qquad F=A-C,\qquad W_t=(1-t)A+tC .
$$
Here $A$ uses two independent circles, $C$ joins them by transposing the ends. Both use $V=2bs^3$ sites. At fixed $0\le t\le1$ the prior joins with probability $t$ before weighting. Its **posterior** joining probability is $tp/(1-t+tp)$ at $\beta$, where
$$
 p=C(\beta)/A(\beta)=Z_{2b}/Z_b^2 .
$$
By [WT315 §2](wilson315.md) at fixed side, $F(z)$ vanishes to order at least $4b$ at zero. The normalized excited transfer starts in degree four and $F$ contains at least one excited factor to power $b$. The real transfer has at least two positive levels by positivity of the character coefficients and invertibility of the spatial half weights. Thus $0<p<1$.

Let $f$ be bounded holomorphic on the unit disk, $f(0)=0$, $f(q)=\beta$, $0<q<1$. Sum over zeros of each $L(f(w))$ with multiplicity:
$$
 J(L)=\sum_{|w|<1}\log\left|\frac{1-qw}{q-w}\right|,
 \qquad J_*(F)=J(F)-4b\log(1/q)\ge0 .
$$
For the arcsine probability $d\omega(t)=dt/(\pi\sqrt{t(1-t)})$,
$$
 \boxed{\quad \log\frac{1-\sqrt p}{1+\sqrt p}
 \le -4b\log(1/q)+\int J(W_t)\,d\omega(t)-J_*(F).\quad}             \tag{1}
$$
In particular at $s=2b$ it suffices to prove
$$
 \int J(W_t)\,d\omega(t)-J_*(F)
 \le 4b\log(1/q)-\log\frac{10+\sqrt{79}}{10-\sqrt{79}}               \tag{2}
$$
for the ordinary .79 seed of SD311. One may discard $J_*$ or use just a certified lower on it. Common scalar zeros cancel with their common multiplicities in (1).

**Proof.** For complex $A,C$ write $a=\sqrt A$, $c=\sqrt C$ with either sign. With $t=(1-\cos\theta)/2$, $4W_t$ is the product of $(a+c)+(a-c)e^{i\theta}$ and $(a+c)+(a-c)e^{-i\theta}$. The circle mean of each log modulus is $\log\max(|a+c|,|a-c|)$ by scalar Jensen. Hence
$$
 \int\log|W_t|\,d\omega(t)
 =2\log\max(|a+c|,|a-c|)-\log4\ \ge\ \log|F|-\log4 .
$$
At the positive point the middle expression is $2\log(\sqrt A+\sqrt C)-\log4$. Apply Poisson–Jensen centered at $q$ on disks of radius $q<r<1$. The boundary mean of $\log|L|$ against harmonic measure is its value at $q$ plus the Green sum with summand $\log|(r^2-qw)/(r(q-w))|$. This follows by removing zeros by disk Blaschke factors. At boundary zeros use the integrable logarithmic limit. Positive parts are bounded, and the lower by $\log|F|-\log4$ ensures integrability for the double mean. Subtract the formulas and let $r\uparrow1$. Each sum increases to a finite value by the bounded raw kernels and the strictly positive values at $q$ (uniformly in $t$ for $W_t$). This proves (1).

## 2. An obstruction on the true interacting ensemble

Take even $s$. The triangle inequality $|W_t(z)|\le W_t(\Re z)$ in the Poisson boundary mean produces the following cost. With $g=\log W_t$ on the real axis and $\omega_{q,r}$ harmonic measure on $|w|=r$, uniformly over $b,s,t,f$ at sufficiently large $\beta$,
$$
 \liminf_{r\uparrow1}\left[\int g(\Re f(w))\,d\omega_{q,r}(w)-g(\beta)\right]
 \ \ge\ c\,\frac{1-q}{1+q}\,V\log\beta .                               \tag{3}
$$
For $q$ bounded below this exceeds the entire $4b\log(1/q)$ budget by a factor growing at least as a constant times $s^3\log\beta$. This rules out this majorant alone, without a compensating estimate for $J_*(F)$. Subtracting the real part of any holomorphic scalar from both logs leaves the cost unchanged.

Take the probability $P_0$ with the switch of prior $t$ and all independent Haar links on the resulting circles. Write $dP_\beta=e^{-\beta S}dP_0/W_t(\beta)$. Subtract the tangent at $\beta$ from $g$. The remainder is convex, nonnegative, and its integral against harmonic measure is the bracket in (3). The density of that measure relative to uniform angle is at least $(r-q)/(r+q)$. Under uniform angle the real part of $f$ has mean zero. Jensen therefore bounds the bracket below by
$$
 \frac{r-q}{r+q}\bigl(g(0)-g(\beta)+\beta g'(\beta)\bigr)
 =\frac{r-q}{r+q}\operatorname{KL}(P_\beta\Vert P_0).
$$
The entropy has order $V\log\beta$. Restrict every link to distance at most $\beta^{-1/2}$ from identity in the round unit quaternion metric. Each Haar ball has mass at least $c_0\beta^{-3/2}$ and each face costs at most $8/\beta$ by the triangle inequality and $1-\cos x\le x^2/2$. Thus $-g(\beta)\le C_0 V\log\beta$, bounding both the entropy and $\beta E_\beta S$ above. For the lower, use nonnegative relative entropy against $P_{\sqrt\beta}$:
$$
 \operatorname{KL}(P_\beta\Vert P_0)
 \ge -\sqrt\beta\,E_\beta S-g(\sqrt\beta).
$$
In each sewing keep just the $V/4$ faces in directions 1 and 2 based at even first and second coordinates. They use disjoint links and their holonomies are independent Haar under $P_0$ conditional on the switch. A single face factor has mean at most $C_1 u^{-3/2}$ at $u\ge1$, by integrating $e^{-u(1-x)}(2/\pi)\sqrt{1-x^2}$ on $[-1,1]$. Dropping the other nonnegative costs gives $-g(\sqrt\beta)\ge(3/16)V\log\beta-O(V)$. This proves (3) with uniform constants. No independence of interacting plaquettes was used.

## 3. Cost of direct phase sampling

For each fixed $0<y_0<Y$, all $y_0\le|y|\le Y$, all large $x$ and the same even sides,
$$
 |W_t(x+iy)|/W_t(x) \le \exp(-c_{y_0,Y}V/x^2).                       \tag{4}
$$
Condition on the switch and all but the direction-1 links whose three transverse coordinates are even. There are $N=V/8$ such links and no face meets two. Each remaining link is independent conditionally, with total cost on its six incident faces $6-a u$, $0\le a\le6$, $u$ one coordinate of a unit quaternion after rotation. This follows by linearity in the link or its inverse. If fewer than $N/2$ links have $a\ge3$, then $S\ge 3N/2$. This event costs at most $\exp(-3xN/2+C_0 V\log x)$ in $P_x$ by the preceding Haar ball lower bound.

For $a\ge3$ put $h=xa(1-u)$. Its conditional density is proportional to $e^{-h}\sqrt h\sqrt{2-h/(xa)}$ on $[0,2xa]$. Both $[1/4,1/2]$ and $[1,3/2]$ have absolute positive lower probability for large $x$. With $h'$ independent, $1-|E e^{iyh/x}|^2=E[1-\cos(y(h-h')/x)]\ge c y_0^2/x^2$ by retaining just these separated intervals. Multiply the conditional moduli. For clarity, if the good event has probability at least $1-e^{-c_1xV}$, the total is at most $e^{-c_2 V/x^2}+e^{-c_1xV}$, at most $e^{-c_2V/(2x^2)}$ for large $x$ uniformly in $V\ge1$. This proves (4).

The direct sample mean of $e^{-iyS}$ from $k$ independent draws of $P_x$ has relative mean square error $(|W_t(x)/W_t(x+iy)|^2-1)/k$ at nonzeros. Hence even constant relative accuracy there costs exponentially many draws in $V/x^2$. This excludes the cost of generating each exact independent sample. Conditional integration, comparisons of two sewings before taking absolute values and other estimators are outside this lower bound. Raising both sewings as a single comparison to power $k$ multiplies log costs and zero multiplicities by $k$. Using the same observation $k$ times supplies no new independent sample.

## 4. Physical discrimination

Take inverse spacing $m$, even $b$ with $b/m\to B>0$, $s=2b$ and $\beta=A_0\log m+O(1)$ with $A_0>0$. This is a chosen scaling hypothesis. Use the map of [ZF315](zeros315.md), $c_*=1/(2A_0)$, fixed $\Delta>0$,
$$
 u=\tanh(c_*(\beta+\Delta)),\quad f(w)=c_*^{-1}\operatorname{arctanh}(u w),
 \qquad q=\tanh(c_*\beta)/u .
$$
Then $4b\log(1/q)\sim8b(1-e^{-2c_*\Delta})e^{-2c_*\beta}$. Thus (2) can allow a strictly positive constant cost for sufficiently large fixed $B$. It needs only this box and this period at each sufficiently late cutoff. The expensive phases from §3 occur on its boundary even close to the target. For $\theta=k e^{-2c_*(\beta+\Delta)}$ with $1\le k\le2$, $f(e^{i\theta})=\beta+\Delta-(2c_*)^{-1}\log(1-ik/2)+o(1)$ uniformly. This arc has harmonic measure bounded below at $q$ since its length is comparable to $1-q$.

On the working geometric inputs of [SD311](drift311.md) and [UD311](unique311.md), (2) gives [GA30.5](activation30.md#limits-and-discrimination) for large enough logarithmic coefficient and
$\|R^{w+h} v\|\le e^{-c' h/b}\|R^w v\|$
on every larger periodic cube at the **same** coupling, every centered vector and every integer $w,h\ge0$. Take stationary time, then spatial limit at fixed cutoff, then convergence of means and translated positive-delay Grams on a total match with constants and strongly continuous time translations. Compare two positive delays first, then decrease the earlier to zero. The result would give a simple vacuum and edge at least $c'/B$ there. Neither (2) nor such an interacting construction is established.

For a control use the positive two-state transfer $P+v^4(I-P)$ where $P$ projects onto the square root of any strictly positive probability pair and $v=\tanh(c_*z)$. At $z=f(w)$ write $y=(uw)^{4b}$. Then $W_t=1+2(1-t)y+y^2$ has roots only at $|y|=1$ and $F=2y$. Both costs in (2) vanish. This gapped control passes at sufficiently large $B$. Replacing $v^4$ by $v^4(5-4v)$ retains order four at zero but $1-v^4(5-4v)\sim10(1-v)^2$ at one. On this path the physical energy goes to zero and $p\to1/2$, so (2) must fail. The smaller stationary weight may go to zero arbitrarily fast. The even massless grid in SD311 §6 fails the real consequence $p\ge.79$ on the same aspect. No analytic Wilson extension of that grid is assumed.

**Decision.** Compare the zeros of the two sewings against the extra exterior zeros before bounding the loss. An absolute-value bound even after scalar rescaling fails by (3), and direct independent phase sampling is expensive by (4). The lower for [CT315 (6)](cycle315.md) remains a separate real route. The obstructions concern the methods, without implying a small physical mass.
