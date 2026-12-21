# Seven faces recover the residual information of the eighth

21 December 2026 UTC. Working argument on the infinite Wilson inputs [BX71 (4)–(5)](box71.md), [MC71 (1)](cuts71.md), [DW72 §1](wall72.md). No independent verification. Pure four-dimensional isotropic SU(2), probability Haar, exponent $\beta$ times the plaquette half traces, fixed $0<\beta<\infty$. For a stationary Gibbs law in those inputs let $h$ be the entropy of a tangential plane per three-dimensional site and $s$ its common late information density. In the ordinary torus limits of MI125i, $s=s_*$ on the cited two-slab hypotheses.

## A face with all the other faces given

Take any fixed positive aspect ratios with all sides diverging. Write $F$ for one face of three-volume $a$ and $C$ for the other seven. Use all tangential links in closed faces, removing shared edges from $F$, so readings are disjoint. Entropies use product Haar, natural logs. Then
$$
 I(F;C)=s a+o(a),\qquad H(F\mid C)=(h-s)a+o(a).                 \tag{1}
$$
The same assertions hold for any subset of $F$ consisting of a fixed finite union of macroscopic rectangles, with its own volume, with no need to disclose the omitted portion. This follows by the entropy chain and the uniform upper on the conditional information of omitted pieces in DW72 §1. The recovery concerns the information density only. It gives neither pointwise recovery nor small total variation.

For the proof put the normal coordinate first, with length $d$. Denote the other lengths by $l_1,l_2,l_3$, $a=l_1l_2l_3$. Tile $m^3$ copies in just those three directions, with $m$ fixed. Write $U$ and $V$ for the merged initial and terminal faces. Divide $V$ into the terminal tiles $F_q$, removing their rims. Changes in entropy are $o_m(a)$ by bounded incidence and the finite Gibbs bounds. By BX71 (5),
$$
 I(U;V)\ge s m^3a-s m^2 a\sum_{i=1}^3 d/l_i-o_m(a).           \tag{2}
$$
In the chain for the left side each term is at most $I(F_q;U,V_{\ne q})$ where the second list contains all remaining terminal tiles. Let $C_q$ be the seven other faces of the corresponding box. We claim
$$
 I(F_q; U,V_{\ne q}\mid C_q)=o_m(a).                            \tag{3}
$$

Starting at this tile enlarge in one tangential direction at a time up to the outer box, skipping empty extensions. There are at most six extensions, each with a common finite face $M$ and both parts of diverging minimum side. Reveal each new closed strip except its common face. Before the step the entire $M$ is known from $C_q$ and strips already revealed. Indeed an original portion of $M$ lies on a lateral tile face. The revealed data stay in the old box and exclude the trimmed $F_q$, which is disjoint from every such $M$. By the chain rule the conditional information of $F_q$ with the new data given all previous data is at most that of the entire old box off $M$ with the strip off $M$, conditioned on $M$. This is $o_m(a)$ by MC71 (1). The order from inside out is essential. At the end the revealed lists and $C_q$ contain both lists in (3), up to removable rims.

Thus (2) is bounded above by $m^3 I(F;C)+o_m(a)$ by translation. Take the size limit and then increase $m$. For the upper in (1) trim a diverging sublinear margin from $F$, paying $o(a)$, then use the far observation upper of DW72 §1. The plane entropy limit yields the conditional entropy. In particular no interchange of decreasing fields is required.

## Four faces with long spectators

Use lengths $(b,Rb,Kb,Kb)$ in coordinates $(t,x,y,z)$ with rounding, fixed $R,K>0$, $D=b(Kb)^2$. Use $P$ for the pair at the two times, $M,N$ for the two $x$ walls, and $U$ for the other four faces. Assign shared links just once. Define
$$
 g=sR-I(P_0;P_b)/D,\quad r=I(M;P)/D,\quad j=I(M;N\mid P)/D.
$$
In the order $b\to\infty$ then $K\to\infty$ for each fixed $R$,
$$
                 r-g\to0,\qquad j-(s-g)\to0.                   \tag{4}
$$
In fact $I(M;P,N)/D=s+O(sR/K)+o_{R,K}(1)$ by (1). Removing $U$ costs at most $4sR/K+o_{R,K}(1)$ by the entropy chain, using the upper on each single face and the lower conditional entropy in (1). By BX71 (4) the entropy of the whole boundary minus $(h-s)$ times its total three-volume is $s(R+1+2R/K)D+o_{R,K}(D)$. Deleting $U$ changes this difference by between zero and $4sRD/K$ up to $o_{R,K}(D)$, by the same chain. On the four remaining faces the difference divided by $D$ is $sR+g+2s-2r-j+o_{R,K}(1)$ by reflection symmetry and the chain rule. Combine with $r+j=s+O(sR/K)+o_{R,K}(1)$. This proves (4).

In contrast, $I(M;N)/D$ has upper size limit at most $C_*sR^{-\log_2(3/2)}$ for $R\ge1$ by ZP72 (1). Conditional screening across long rectangles would therefore require controlling the actual $s-g$ term. The four-face entropy budget alone does not give that estimate. The independent diagonal streams of DR72 recover every side of a two-dimensional rectangle from the other three because every line crosses a second side. Their positive residual illustrates that three-side recovery by itself cannot prove zero. They fail the Wilson reflection joining in DR72.

**Decision.** Test reflection across a diagonal with the full three-face recovery constraint, retaining conditional information across the opposite walls. The raw exchange cost, $s_*=0$, a positive physical rate in FR62 (7), the continuum construction, totality and vacuum simplicity remain unresolved.
