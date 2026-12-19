# AT91. A finite entropy bound after removing the tied cells

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument after 4d737c692. Independent review open.

Use a stationary infinite four-dimensional isotropic Wilson SU(2) Gibbs law at fixed $0<\beta<\infty$. Use [two-slab][two] (708), (721)–(724), (1068), (1070) and (1206) as inputs. All fields are completed. In the notation of (1068) take rectangular spatial cells of volume $v$, their outgoing spatial links in lexicographic cell order, and let
$$
   W_j=X_{j,0},\quad P_j=\sigma(X_{j,i}:i<0),\quad W=W_0,\quad P=P_0,
   \qquad b=v h_3(X_0),\quad a=v J_\eta(\infty).
$$
Here $X_j$ is a full spatial row. Use nats, with probability Haar for the links. Let $\mathcal E_r$ be the full four-dimensional exterior at radius $r$,
$C=\bigcap_r(P\vee\mathcal E_r)$ and $F=\mathcal L(W\mid C)$, a probability-measure-valued random variable. For a set of nonzero integer times $S$ put
$$
 D(S)=\bigcap_r\left(P\vee\bigvee_{j\in S,\ |j|\ge r} P_j\right).
$$
None of the remote readings in this field use the current cell. Let $T$ be **any** infinite subset of the integers and $S=(T-T)\setminus\{0\}$. Then
$$
 \boxed{\quad H_{\rm disc}(F\mid D(S))\le a,\qquad
                  I(W;D(S)\mid P)\ge e^{-36\beta v}\,a .\quad}       \tag{1}
$$
The first bound is on the Shannon entropy of the prediction itself given the strict readings. In particular its conditional law there is countably atomic almost surely, even for the continuous Wilson alphabet. The bound is independent of the precision used to describe the prediction. In contrast, $I(W;F\mid D(S))\le a$ by itself would not imply atomicity.

## 1. A budget shared by all current cells

Use $n$ times $t_1<\cdots<t_n$, recentering all times by a common shift as needed. Write $B=\bigvee_i P_{t_i}$ and $V=(W_{t_i})_i$. With ties ordered by increasing time, (1206) gives
$$
 H(V\mid B)=n b-v\sum_{i=1}^{n-1}J_\eta(t_{i+1}-t_i)
                         \le n(b-a)+a .                            \tag{2}
$$
Indeed the entropy rate per spatial cell of the vector of rows is the conditional entropy of its current vector given all earlier cells. Expand the joint spatial entropy in temporal order first, using the whole preceding row to screen all the earlier rows in the rate by (708), (723). This gives the equality. Conditional entropies of links are finite here by the finite Gibbs bounds.

Put $\epsilon_r=b-a-H(W\mid P,\mathcal E_r)\ge0$ for radii beyond the cell. It tends to zero by (1068). Choose the times in $T$ with gaps at least $2r$, taking $r=r_n\to\infty$ so that $n\epsilon_r\to0$. Such a choice is possible for any infinite $T$. Some row has entropy at most $b-a+a/n$ given $B$ and the preceding tied cells, by (2). Recenter that row at zero. All other times now belong to $S$. Denote those conditioning data by $A$. We have
$$
  A\subset P\vee\mathcal E_r,\qquad
  E\,D_{\rm KL}\big(\mathcal L(W\mid P,\mathcal E_r)
                    \,\Vert\,\mathcal L(W\mid A)\big)
                           \le a/n+\epsilon_r .                    \tag{3}
$$
This uses just the difference of the two conditional entropies. The first kernel tends to $F$ in mean TV by decreasing projection of the conditional densities, bounded by $e^{36\beta v}$ against product Haar. Thus $\mathcal L(W\mid A)$ tends to $F$ in probability, even though $A$ can change with $n$.

For any fixed finite quantization $Z$ of $F$ with null boundaries in the weak topology, (3) implies $H(Z\mid B,V)\to0$. Apply the quantizer to the second kernel, and use the error probability and the finite alphabet size. Now for **every** row $i$, including those far from the chosen one,
$$
       H(W_{t_i}\mid B,V_{\ne i},Z)\ \ge\ b-a-\epsilon_r .         \tag{4}
$$
In the recentered notation $Z$ is a function of $P_0$ and the exterior of any prescribed finite set. To use this at the $i$th cell choose that finite set to include the radius-$r$ box centered there. The zero-time earlier cells are in $B$. All data of other rows are outside this box. Hence the entire conditioning lies in $P_{t_i}$ joined with its own translated exterior. Translation invariance proves (4). No cost proportional to the precision of $Z$ is needed.

Summing (4) in the chain for $V$ given $B,Z$ and using (2) gives
$$
         H(Z\mid B)\le a+n\epsilon_r+H(Z\mid B,V).
$$
For every **fixed** $R$ the strict field before the intersection in $D(S)$ at radius $R$ contains $B$ eventually. First increase $n$, then $R$, using decreasing projections for the fixed finite alphabet. This proves $H(Z\mid D(S))\le a$. Increase a nested generating sequence of such quantizers, for example interval partitions of integrals against a countable dense list of continuous functions with thresholds avoiding their atoms. For a conditional law $\nu$ of $F$, the information $-\log \nu(\text{cell containing }F)$ increases to $-\log\nu(\{F\})$. Monotone convergence gives the entropy assertion including absence of any diffuse mass.

## 2. What is lost by requiring strict precedence

We have $P\subset D(S)\subset C$ and $I(W;C\mid P)=a$. The conditional law of $W$ given $D(S),F$ is $F$. Since $C$ is measurable off the current cell, this kernel dominates $c=e^{-36\beta v}$ times probability Haar, by varying the $3v$ links in the Gibbs rule and averaging. Given $D(S)$ produce a draw by a fresh Haar coin of probability $c$ and otherwise the normalized remainder of the kernel. Disclosing the coin yields
$$
       a-I(W;D(S)\mid P)=I(W;F\mid D(S))
                     \le (1-c) H_{\rm disc}(F\mid D(S)).
$$
This proves (1). [ST67](strict67.md) gave a different finite-circle strict bound. The new entropy bound is on the infinite-law prediction with a sparse list of times. There is no interchange of $P$ with the intersection. Even two different strictly positive densities selected by a finite hidden symbol can have finite conditional entropy and positive information. It remains to exclude the signal in the strict readings as well as any such remaining choice.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
