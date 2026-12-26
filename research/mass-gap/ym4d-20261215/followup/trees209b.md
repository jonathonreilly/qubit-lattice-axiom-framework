# TR209b. Decoding over any prescribed finite temporal range

26 December 2026 UTC. Working comparison outside Wilson theory. The mechanism of [DC209b](decoding209b.md) extends to conditioning on more distant endpoints. Here the state space grows with the allowed range.

## 1. Order of choices

Prescribe **any** positive integer sequence $M=M_b$. For each sufficiently large integer $b$ there exists a finite, strictly positive, symmetric stochastic matrix $P=P_b$ with positive spectrum. In its stationary law,
$$
                  \|P^b\|_{\mathbf1^\perp}\longrightarrow e^{-1}.
$$
There is one centered unit $w$ at each size with the following property. Put $v=P^kw$ with $k\ge0$, without rescaling. For every list of $L$ conditional expectations on the stationary path, with product $Q$,
$$
 0\le 1-\operatorname{Re}\langle v(X_0),Qv(X_0)\rangle
                  \le C(k/b+L/b^7).                                \tag{1}
$$
Each expectation must observe either $X_0$ or the **two full rows** $X_{-a},X_c$ at deterministic positive distances with $a+c\le M+1$. It can observe anything else too. This covers redraws of whole intervals of at most $M$ times separated by at least one retained row. The list can depend on the test vector. For $L=O(b^2), k=o(b)$ the deficit vanishes. The construction chooses the chain after the maximal range, before all the schedules. It gives no claim for unlimited redraw ranges on one fixed chain.

## 2. A finite signed graph

Put $H=b+M+2$, $r=M+1$, $d=H^{20}$, $N=d^{10(r+2)}$, $p=d/N$, $j=\lceil\log N\rceil$ and $\theta=1-1/b$. On $N$ vertices take each unordered pair of distinct vertices independently with probability $p$. Give present edges independent signs of mean $\theta$. Write $A,B$ for the ordinary and signed adjacency and $d_x$ for the degrees. A realization exists with
$$
 \begin{split}
 \|A-p(J-I)\|,\ \|B-\theta p(J-I)\|&\le16j\sqrt d,\\
 \max_x |d_x-d|&\le4j\sqrt d,\\
 N^{-1}\#\{x:\text{the induced radius-}r\text{ ball at }x
                  \text{ contains a cycle}\}&\le H^{-8}.
 \end{split}                                                     \tag{2}
$$
Here $J$ is all ones. We give the estimates because the dependence on $r$ matters.

For either centered matrix $Z$, expand the expected trace of $Z^{2j}$ in closed walks. As in Laurent Massoulié and Ludovic Stéphan, [§2.1, proof after (2.2)](https://www.di.ens.fr/laurent.massoulie/material_course_mda/lecture_notes_Orsay.pdf#page=19), each surviving unordered edge occurs at least twice. With $u$ distinct edges there are at most $u+1$ vertices by connectivity and $u\le j$. The walk pattern, labeling vertices in order of first appearance, has at most $(2j)^{2j}$ choices in all. Each pattern allows at most $N^{u+1}$ assignments. Each entry has modulus at most two and variance at most $p$, so its walk contributes at most $2^{2j}p^u$ in absolute expectation. The trace mean is at most $N(4j)^{2j}d^j$. Thus each norm failure has probability at most $N4^{-2j}$.

For $|z|\le1$, the centered degree has exponential moment at most $e^{dz^2}$ by $1+y\le e^y$ and $e^z-1-z\le z^2$. Apply at $z=\pm j/\sqrt d$ and use $|E d_x-d|=p$ to bound the degree failure by $2Ne^{-2j^2}$. These choices are valid since $j=O(H\log H)$.

For a fixed root, an extra edge outside a shortest-path tree in its ball gives two tree paths from the root and the extra edge. The paths have lengths at most $r$ and share an initial segment. Their union with the edge has $m\le 2r+1$ distinct edges and $m$ vertices. The two lengths and the common length give at most $(r+1)^3$ shapes. Each permits at most $N^{m-1}$ choices of other vertices and costs $p^m$. Thus the mean exceptional fraction is at most $(r+1)^3d^{2r+1}/N$. Markov's inequality at $H^{-8}$ and the earlier bounds prove simultaneous existence. Fix a realization.

## 3. A short bridge typically follows the unique shortest path

On the $2N$ signed states $(x,s)$ take each incident edge $xy$ with probability $1/D$, $D=d+40j\sqrt d$, moving to $(y,s\tau_{xy})$ for its fixed sign $\tau_{xy}$. Hold with remaining probability $1-d_x/D$. Mix this walk with uniform redraw of weight $1/d$ to obtain $P$. On functions even and odd in the sign, before the mixture the matrices are
$$
              [A+\operatorname{diag}(D-d_x)]/D,\qquad
              [B+\operatorname{diag}(D-d_x)]/D .
$$
Both are positive definite by (2), since the added diagonal is at least $36j\sqrt d$ and the two lower spectral bounds before adding it are at least $-16j\sqrt d-p$. The mixture preserves positive definiteness and symmetry, with uniform stationary law and positive entries. In this decomposition its distance in operator norm from $(J/N)\oplus(\theta J/N)$ is $O(j/\sqrt d)$ by (2). Hence the centered norm is $1-1/b+O(j/\sqrt d)$, proving the limit. For $w(x,s)=s$ this also gives $\|P^kw-w\|\le Ck/b$.

In stationarity take a segment from $-a$ to $c$ of length $t=a+c\le r$. The start has a tree ball except for probability $H^{-8}$. At each step the probability of holding or using the uniform mixture is at most $44j/\sqrt d+1/d$. The probability to use the edge just traversed in reverse is at most $1/D$ on an ordinary next step, counting its unconditional choice weight. Thus except for probability
$$
 H^{-8}+r(44j/\sqrt d+1/d+1/D)\le C H^{-7},                   \tag{3}
$$
the base walk is a path without backtracking inside the tree. It is the unique shortest path of length $t$ between the base endpoints, since every competing path of length at most $t$ also stays in this ball. From the left sign and the first $a$ edges recover $w(X_0)$. Use zero if no unique shortest path of the required length exists. The squared error is at most four on the exception. Every allowed conditional prediction has squared error at most $C H^{-7}$ by optimality. The projection product estimate and the two substitutions of $v$ in [DC209b §3](decoding209b.md) prove (1).

## 4. A two-column variant

One can add a binary coordinate at each time, independently given the path, equal to the sign with error probability $H^{-8}$. The resulting row transition draws the original state by $P$ then its extra reading from that state's channel. Its reversible operator is the isometric lift of $P$ on original-state functions and zero on their orthogonal complement, by averaging the extra reading. Thus the entries are strictly positive and the spectrum now includes zero. The same estimate allows operations observing just the extra coordinate at zero, by its squared prediction error $4H^{-8}$. This includes redrawing either of the two entire columns while holding the other fixed. There is no assertion for a joint redraw of both columns with neither a retained reading nor the specified endpoints.

[Exact finite controls](trees209b.py) test the distance, both endpoint roles, a cycle, a backtrack and the extra-coordinate lift. The examples do not certify the asymptotic graph estimates. Neither this high-alphabet model nor its two-column variant has the Wilson action. Independent verification remains open.
