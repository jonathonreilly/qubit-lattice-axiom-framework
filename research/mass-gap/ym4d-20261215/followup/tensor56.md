# TT56. One order sign tests the full Wilson heat

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-tensor56. [Input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/af17c6fcdba8e3d60a4d59c4f58b032f675482b7), [prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round56.md). Same-family. No empirical or framework input, formal or independent verification. Physical-scale test open. [WT56](weighted56.md) gives a gapped rejection of (2) and a weighted alternative.

## 1. A scalar test before the midpoint

Take the [PB55 §1](pinned55.md) isotropic 4D Wilson SU(2) transfer $T$, half trace, probability Haar, temporal links integrated, no sector restriction. For $0<\beta<\infty$ use $Q=T^j$, $K=Q^{2m}$, $M=2mj$, spatial side $n=2M$, $Z=\operatorname{Tr}K$. Integrate $x,y$ against Haar and sum signs $\sigma,\tau$. Weight two paths by raw arcs, starting in order $(x,y)$ or $(y,x)$ by $\sigma$, ending in either order by $\tau$. Normalize jointly.

Let $Y_i=(u,v)$ be their ordered pair of rows at stride $i$. For $i>0$ put
$$
 A_{i,+}=Q^i(x,u)Q^i(y,v),\quad A_{i,-}=Q^i(y,u)Q^i(x,v),\quad
 F_i=\frac{A_{i,+}-A_{i,-}}{A_{i,+}+A_{i,-}}=E[\sigma\mid x,y,Y_i].
$$
Write $v_i=E F_i^2$. The joint mass is $2Z^2(1+p)$ with $p=\operatorname{Tr}(K^2)/Z^2$. Equal signs cost $Z^2$ each, opposite signs $\operatorname{Tr}(K^2)$ each. At the midpoint, reflection and conditional independence give
$$
             v_m=E\sigma\tau=(1-p)/(1+p). \tag{1}
$$

Choose $k\ge1$, even $l\ge2$ with $k+l<m$. At each $i=k+1,k+3,\ldots,k+l-1$ choose real $a_i,b_i$, omitting terms outside $[k,k+l]$. Take any real $W_i$ of finite second moment with $E[W_i\mid x,y,Y_{i-1},Y_{i+1}]=0$. Assume for $0<r<1/\sqrt2$
$$
 (1-r^2) E(F_i-a_i F_{i-2}-b_i F_{i+2})^2
       \le E(2F_i W_i-W_i^2).      \tag{2}
$$
Its right side has maximum $D_i=E\operatorname{Var}(F_i\mid x,y,Y_{i-1},Y_{i+1})$. Only exterior averages enter. Then for $h=\operatorname{arcosh}(1/(\sqrt2 r))$,
$$
 \boxed{\displaystyle \operatorname{Tr}(T/\|T\|)^M-1
   \le \frac{2}{\sinh^2(lh)}.}    \tag{3}
$$

**Proof.** By the Markov property $E[F_i\mid x,y,Y_s]=F_s$ for $s\ge i$. The centered Gram $C$ has entries $v_{\max(i,s)}$. If $v_m=0$, (1) gives rank one. Otherwise $v_i>v_{i+1}$ up to $m$. Equality would force $F_i=F_{i+1}$ almost surely, hence constancy at fixed $x,y$ by strict positivity, and then zero by the sign symmetry.

Renumber starting at zero. Write $d_i=v_i-v_{i+1}$ for $i<l$ and $d_l=v_l$ in these coordinates. For $B=C^{-1}$,
$$
  t^\top B t=\sum_{i<l}(t_i-t_{i+1})^2/d_i+t_l^2/d_l .
$$
Indeed the differences are orthogonal. Set $J_{is}=B_{is}/\sqrt{B_{ii}B_{ss}}$. By completing a square the least linear prediction error for an odd reading is $1/B_{ii}$. Only neighbors enter by tridiagonality, so this dominates $D_i$. Using just the other odd readings gives minimum
$$
     1/\big[B_{ii}(1-J_{i,i-1}^2-J_{i,i+1}^2)\big].
$$
This follows by eliminating the diagonal even block of $B$ by Schur complement. Hence (2) gives $J_{i,i-1}^2+J_{i,i+1}^2\le r^2$. By Cauchy each even coordinate is charged at most twice, so $\|J-I\|\le\sqrt2 r$ by the odd-even block form.

Use the Chebyshev polynomial $P(t)=T_l((1-t)/(\sqrt2 r))/T_l(1/(\sqrt2 r))$. Then $\|P(J)\|\le\operatorname{sech}(lh)$ and the end entry of $J^{-1}(I-P(J))$ is zero since this polynomial has degree below $l$. Hence the cosine between $J^{-1/2}e_0,J^{-1/2}e_l$ is at most $\|P(J)\|$ and equals that of the end readings by diagonal scaling. Thus $\sqrt{v_{k+l}/v_k}\le\operatorname{sech}(lh)$ in original indices, so $v_m\le\operatorname{sech}^2(lh)$. Finally $p\le\|K\|/Z$ by positivity. Use (1).

For fixed $r$, $m\to\infty$, $l/m\to b>0$, $aj\le D<\infty$, (3) eventually beats $1/44$. [HD54 (1)](hard54.md), [PE55 (1)–(2)](period55.md) and [PB55 §5](pinned55.md) then give $\liminf d/a\ge bh/D$ on their hypotheses. Take volume first. With matched means and reflected Grams, strong continuity and totality on this sequence, obtain contraction by $e^{-bh t/D}$ on the entire vacuum complement for each physical increment $t>0$, hence also after any wait. This excludes additional invariants. Matching and nontriviality stay open.

## 2. Successive colors on growing intervals

Use [XS56 §§1,4](swap56.md) with $L\ge4s$, $b_L<1$, $\omega=2\operatorname{atanh} b_L$. Start with $G_0=F_i$ at time $ij$. Fix $P$ colors, $PL\le j$, each at most $c$ spatial links, no two sharing a plaquette. On both paths at step $d$ take the interval of radius $dL$ about this time. Retain $x,y$, all temporal links and the complementary spatial links in this interval.

For each selected line take the normalized density of its **inner** segment of radius $(d-1)L$ given these data and its two pins. Minimize pointwise over both pins (compactness and continuity). Integrate $G_{d-1}$ against the product of these subprobabilities to obtain $G_d$ on the retained data.

With $\epsilon_L^2=(1-e^{-4c\omega})^2+4c e^{-L}$,
$$
       \sqrt{v_i-D_i}\le\|G_P\|+P\epsilon_L\sqrt{v_i}.       \tag{3a}
$$
Condition on the retained data, outside and all interval endpoints. Lines factor. Off a bad exterior, inner density ratios for each line lie in $[e^{-2\omega},e^{2\omega}]$. Only two length-$L$ side kernels change. Their log ratios each oscillate by at most $\omega$ by XS56, and normalization removes offsets. Thus the product minimum dominates $e^{-4c\omega}$ times the true inner density.

The bad exterior costs at most $4ce^{-L}$ **conditional on the entire previous inner pair and $x,y$**. Pin the outer rows too. The four side slabs are then genuine Wilson bridges, so apply XS56 per line and take a union bound. Consequently $\|G_d\|\le\|G_{d-1}\|$ by domination and Jensen. The conditional mean of $G_{d-1}-G_d$ given retained data, outside and endpoints has squared norm at most $\epsilon_L^2\|G_{d-1}\|^2$, by Cauchy with the missing density fraction and the conditional bad price. Project down to $x,y,Y_{i-1},Y_{i+1}$ and telescope. For $j\to\infty$ a sufficiently large constant times $\log(2+\beta cj)$ rounded up for $L$ gives $P\epsilon_L=o(1)$ whenever feasible. Bounding $\|G_P\|$ stays open. Colors can reintroduce variables.

## 3. Replication when the surviving signal is tiny

Draw two independent ordinary $M$-circles, randomizing their common order $\sigma=\tau$. Keep $x,y,Y_m$, then redraw the left half including a **free** starting sign given those data. Write $E_0$ for this experiment. For left-half statistics,
$$
  w=\frac{(A_{m,+}+A_{m,-})^2}{A_{m,+}^2+A_{m,-}^2}\in[1,2],
  \qquad E_0[w\,\cdot]=(1+p)E[\cdot].
$$
The unnormalized midpoint densities are the denominator and numerator. Independently count pairs of fresh prefix signs until agreement. The count $G$ has conditional mean $w$ and second moment $2w^2-w\le6$. Copying gives one.

For (2) at its maximum, estimate squares of $g=F_i,E[F_i\mid x,y,Y_{i-1},Y_{i+1}],(F_i-a_iF_{i-2}-b_iF_{i+2})/2$ with $|a_i|+|b_i|\le1$. Each is a conditional mean of a draw in $[-1,1]$ using fresh prefix signs and, where needed, a fresh interior. For fixed $0<B\le1$, put $q=E_0 wg^2$, $A=\max(q,B)$. Error $\epsilon A$ with failure probability $\delta$, $0<\epsilon,\delta<1/2$, costs in expectation
$$
 O\big(\log^3(4/(\epsilon B))/(\delta\epsilon^2 B)\big) \tag{4}
$$
outer samples and conditional draws combined. With $g=F_m$ this estimates $1-p$ directly. A read below $(1-\epsilon)B$ gives $1-p\le B$ at that confidence.

**Proof.** Use Michael B. Giles's [nested telescoping method, §2.1](https://people.maths.ox.ac.uk/gilesm/files/SLOAN80-056.pdf#page=2) with a moving threshold. Set $h_s=2^{-s}$ through the first $J$ with $h_J\le\epsilon\sqrt B/16$. Put $P_s=(|\bar g_s|-h_s)_+^2$ for the mean of $\lceil64 h_s^{-2}\log(4/(\epsilon B))\rceil$ draws at one outer sample, $P_0=0$. Hoeffding gives $|\bar g_s-g|\le h_s/2$ except with probability $2(\epsilon B/4)^8$. On success $|P_s-g^2|\le3h_s|g|$, also true at zero. Thus the weighted terminal bias is at most $3 h_J\sqrt{2A}+4(\epsilon B/4)^8<\epsilon A/2$. Using the same outer sample for neighboring levels gives
$$
 E_0[G^2(P_s-P_{s-1})^2]\le486h_s^2 A+24(\epsilon B/4)^8\le500h_s^2 A .
$$
Sum means of $\lceil2000 J h_s^2/(\delta\epsilon^2 B)\rceil$ independent draws of each weighted difference, independently across levels. The total variance is at most $\delta\epsilon^2 AB/4$. Apply Chebyshev and sum the costs. Use fresh validation after adaptation. Uniform sign and Haar rejection costs at most $e^{2\beta f}$ mean proposals for $f$ plaquette terms including both paths.

## 4. Reversal tests

Take [RC55 §1](rare55.md) at stride one in physical units, $m=L$, $k=\lfloor\sqrt L\rfloor$, $l$ largest allowed even. The worst angle tends to one, yet (2) passes with $r=1/2$ eventually. Write $t=e^{-1}$ and $H(u,v)=(x_{\rm bit}-y_{\rm bit})(u_{\rm bit}-v_{\rm bit})/2$. Uniformly on the selected interval,
$$
 v_i\sim t^{2i},\qquad D_i\sim t^{2i}(1-t^2)/(1+t^2).
$$
Indeed the $x,y$ law tilts independent thermal rows by $(1+K(x,y)^2/(K(x,x)K(y,y)))/(1+p)\le2$. The probability either hidden label is rare is $O(e^{-L^3}+Le^{-2L^2})=o(t^{2m})$. From a common label the hidden stride power $d$ has density $1+O(Le^{-Ld})$ against equilibrium uniformly in the output, by the reset formula. Hence $F_i=t^i H(Y_i)/(1+t^{2i})+O(Le^{-Li})$ off this exception. Given common-label endpoints, the visible triple about $i$ has density $1+o(1)$ against two independent stationary bit triples by the powers on both remaining sides. At length $2m$ the endpoint bits approach independent fair signs. Now $E H^2\to1$ and the middle conditional prediction of $H$ is $t/(1+t^2)$ times the neighbor sum by the two-bit transition. This proves the estimates by contraction of conditional expectation. Use $(a_i,b_i)=(t^4,1)/(1+t^4)$ inside, $(0,1)$ at the first and $(t^4,0)$ at the last. The Gram formula gives $D_i$ divided by the outer prediction error at least $(1+t^2)^{-2}-o(1)>3/4$. Use the exact centered residual as trial.

An extra bit of stride energy $o(1/m)$ contributes a factor tending to $1/2$ in $p$. A massless comparison mode of frequency inverse physical box side has $p=\tanh(1/4)$ by its geometric spectrum. Independent factors multiply $p$. Either defeats a common margin with growing $l$. For an exactly static bit alone $v_i=1/3$ at all interior times and every drop vanishes. Its Gram is singular. Strict positivity fails.

## 5. Reading and replay

Reused [the code reading](reading-openai.md). Re-read OpenAI originals at d8a83e95 via [FR55 §5](fresh55.md). Euclidean geometry ew.tex 38–118 separates a free label by two restrictions. Arithmetic tensor geometry 6991–7140 uses independent words and a bijection before triangularization. Here the starting order is shared and a fresh sign needs the posterior. Adelic comparison 1794–1838 separates after taking products. Simultaneous comparison 683–813 passes finite sums on one limiting system. The Dedekind application 6023–6160 compares one sector across local changes. Here one Gram law serves all tests. No arithmetic premise.

Default branch and open PR searches “thermal bridge”, “four-arc”, “Poincare”, “multilevel Monte Carlo”, “posterior sign” returned PRs 9868 and 10114. For inverse decay see Demko, Moss and Smith via [Michele Benzi §3.2](https://www.cs.emory.edu/technical-reports/techrep-00282.pdf#page=23). Their original PDF was inaccessible. We follow PB55.

[Script](tensor56.py) · [output](TENSOR56.txt). Run with OPENBLAS_NUM_THREADS=1 and Python 3, NumPy and SciPy. Checks include two coupled colors and binomial moments. The square is one open spatial SU(2) plaquette. Its four crossing multipliers multiply to $(I_{s+1}/I_1)^4$ on loop character $s$ by independent central convolution. Class Haar quadrature uses 8, 10 and 12 nodes, degrees 0 through 48, $\beta=6$. Floating diagnostics only. Seek the weighted estimate in [WT56 §2](weighted56.md) at physical stride.
