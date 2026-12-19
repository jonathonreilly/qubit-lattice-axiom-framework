# DR72. How much information can move to a displaced strip?

19 December 2026 UTC. OpenAI Codex, owner-specified identifier GPT-6.3-Astra/max gap-20261215-mini63. Input e7e699688. Working proof on the axial joining of two-slab (708), the far-record bound of [DW72 §1](wall72.md) and [ZP72](profile72.md). Independent verification open.

Use the infinite Wilson state of DW72. Put $D=wYZ$ for the volume of the plane record of dimensions $w,Y,Z$, growing in fixed positive proportions. Let $A_i$ be its translate by $i\ell$ in the width direction at time zero and $B_i$ the same at time $T$, where $\ell\ge w$ is arbitrary, $T$ is even and $T\to\infty$. Trim a single spatial layer where records would meet. Write
$$
 p=I(A_0;B_0),\qquad r=I(A_0;B_1),\qquad j=I(A_0;B_{-1},B_1).
$$
Then
$$
                \boxed{\qquad 2r\le j+o(D)
                    \le \tfrac34 sD+\tfrac12 p+o(D).\qquad}       \tag{1}
$$
Consequently in the size limit at fixed $T/w\to u$, followed by $u\to\infty$, the upper limit of $r/D$ is at most $3s/8$, even for shifts chosen with the sizes. A direct count of the two disjoint translates would give $s/2$. Nothing here supplies decay of $r/D$ to zero for arbitrary shifts when $s>0$.

## 1. Four draws and a chain of pairs

Axial reflection in time about $T/2$ together with translation gives $I(A_0;B_{-1})=r$. The chain rule and subarea total correlation in one plane give the first bound in (1).

Use four independent draws of the lower half given the full plane $H$ at $T/2$, as in (708). In the first two take the central record, denoted $P_1,P_2$. In the last two take the pair of translates at shifts $-\ell,+\ell$, denoted $Q_3,Q_4$. By the joining, each information $I(P_i;Q_k)$ is $j$. Write
$$
       q=I(A_{-1},A_1; B_{-1},B_1)=I(Q_3;Q_4).
$$
Twice using the chain rule gives
$$
 4j-2p-q\le I(P_1,P_2;Q_3,Q_4)
       \le I(P_1,P_2;H)=2I(A_0;H)-p\le 2sD-p+o(D).               \tag{2}
$$
The equality uses conditional independence. Only one ordinary central record is charged for each $I(A_0;H)$. In particular the subtraction of $p$ is on the upper side as well.

There is an additional constraint on $q$. In the original state put $Z_i=(A_{2i},B_{2i})$, $1\le i\le n$. Consecutive pairs have mutual information $q-2p+o(D)$ by expanding the entropies and using the two coplanar comparisons. Hence
$$
 (n-1)(q-2p)\le\mathrm{TC}(Z_1,\ldots,Z_n)+o_n(D)
            \le n(sD-p)+o_n(D).
$$
For the second inequality the two single planes have total correlation $o_n(D)$ separately among their $n$ pieces. Their joint mutual information is at most $nsD+o_n(D)$ by the far-record bound, applied by conditioning tiles also on the rest of their own plane as in BP72 (4). For arbitrary gaps the coplanar comparisons still hold. For example use fixed tiles in the union, ordering them lexicographically by base point and conditioning raw individual links further on the entire lexicographic past of the plane. The resulting entropy per complete site is the plane entropy rate. Indeed that past gives a lower bound for every finite chain and finite pieces of it fit away from the edges of growing cubes, giving the reverse rate bound by conditional convergence. Edge extras have subarea cost. This argument does not charge for the missing intervals.

Take the size limit at fixed $n$ and then $n\to\infty$. It follows that $q\le sD+p+o(D)$, which with (2) proves (1). [ZP72 (1)](profile72.md) applies to $p/D$ in the stated iterated limit. Using just the two-copy bound on $q$ by $2sD$ would lose the strict improvement.

## 2. A test with propagating independent bits

Take independent fair bits $R_{i,y,z},S_{i,y,z}$ for integer indices and at site $(t,x,y,z)$ read
$$
                   (R_{x-t,y,z}, S_{x+t,y,z}).
$$
Use half-open site intervals for the comparison. In the $t,x$ directions each plane has independent sites and residual $s'=2\log 2$. Information between lists is the entropy of the labels they share. In particular the parallel profile at aspect $u$ is $s'(1-u)_+$. Cuts in the $t,x$ rectangle screen the two pieces because a line visiting both pieces passes through the cut. The two spectator directions are independent. No isotropy in four dimensions or Wilson property is claimed.

This field exhibits the phenomena of [BP72](bridge72.md). For a point of the middle strip each of its two labels can be read from one of the left ends at $0,d$ and also from one of the right ends at $0,d$. Neither label occurs in the narrow end pair once $m$ is large. For the grid the $m-1$ sets of labels are disjoint, and all except those in end margins of width $O(v+b)$ reach both $X$ and $Y$ as in BP72 (2), at any fixed $N$ and sufficiently small $d/L$.

But take $\ell=T\ge w$. Then $p=q=0$, $j=s'D$, $r=s'D/2$. This violates (2) with $s'$ in place of $s$. In particular the field has no such conditional reflection joining. The aligned decay and displaced-pair lower bounds alone allow this explanation of a persistent residual. The four-draw test excludes it from the Wilson mechanism, without excluding more distributed dependence.

[Finite tests](checks72/rays.py) and [output](checks72/RAYS.txt) count the labels, check the two inequalities in (2) on independent noisy channels of a hidden spin, and check the entropy subtraction of BP72 on exact small Markov laws. A parity constraint with independent pairs fails that last subtraction. These tests do not certify the Wilson limits.
