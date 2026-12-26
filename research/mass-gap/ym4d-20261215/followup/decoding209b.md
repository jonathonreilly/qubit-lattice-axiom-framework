# DC209b. Two neighbors can decode a row even with a physical gap

26 December 2026 UTC. Working comparison outside Wilson theory. The converse of the independent-site part of [SD209b](schedules209b.md) fails here even after a short physical wait. Its sufficient condition is unaffected. Redrawing a whole tube is outside the comparison.

## 1. Claim

There are finite stationary reversible chains with strictly positive entries and positive definite transfer $P=P_b$, indexed by integers $b\to\infty$, with
$$
                  \|P^b\|_{\mathbf1^\perp}\longrightarrow e^{-1}.
$$
For a centered unit $w=w_b$, put $v=P^kw$ **without** renormalizing. For every $k=o(b)$ and every list of $L=O(b^2)$ independent-site redraws of the stationary path, with product $Q$,
$$
 0\le 1-\operatorname{Re}\langle v(X_0),Qv(X_0)\rangle
                 \le C(k/b+L/b^3) .                              \tag{1}
$$
Each operation is conditional expectation given the complement of any fixed set of nonconsecutive times. This includes parity updates. A list may depend on the test vector. Mixing lists independently of the path preserves the estimate. The norms use the actual stationary law. For $k/b$ bounded below by a positive constant, the norm of $P^kw$ alone forces a positive deficit for any contraction $Q$.

## 2. A signed cover

Use the points of the projective plane over the field of order $q$, a power of two with $q\ge b^{12}$. They are the $N=q^2+q+1$ one-dimensional subspaces of the three-dimensional vector space over this field. Write $A_{xy}=1$ when representatives have dot product zero, including loops, and zero otherwise. There are $D=q+1$ neighbors of every point. Distinct points have exactly one common neighbor because their two orthogonal planes intersect in dimension one. Hence $A^2=qI+J$ with $J$ all ones, and the centered norm of $A/D$ is $\sqrt q/D$. This is the counting proof in Michael Tait's [2016 thesis, Lemma 2.2.1](https://www.math.cmu.edu/~mtait/thesis.pdf#page=22).

Give every unordered edge, including each loop, a sign $\tau_{xy}=\tau_{yx}$. For $\theta=1-1/b$ there is a signing with signed adjacency $B$ satisfying
$$
                       \|B-\theta A\|\le 32 D^{3/4}.              \tag{2}
$$
Indeed take independent signs of mean $\theta$. In the expected trace of the eighth power of $B-\theta A$, every walk with a singleton edge contributes zero. A surviving walk has at most four distinct edges. For an upper bound choose its initial vertex, the subset of steps introducing new edges and at most $D$ choices per new edge. Each old step has at most eight choices, including loops. Each product has magnitude at most $2^8$. Thus the expected trace is at most $2^{16}8^8 ND^4\le 2^{40}D^6$. For one signing the trace is no larger, and bounds the eighth power of the norm. Fix such a signing.

The walk $R$ sends $(x,s)$ to $(y,s\tau_{xy})$ with $s\in\{-1,1\}$ and $y$ a uniform neighbor of $x$. On even and odd functions of the sign its two operators are $A/D,B/D$. Write $U$ for uniform redraw on the $2N$ states and set, at large $b$,
$$
 h=34D^{-1/4},\qquad P=(1-D^{-1})[(1-h)R+hI]+D^{-1}U .
$$
The lower spectral bound $-33D^{-1/4}$ on $R$ proves positive definiteness of $P$. Its entries are strictly positive and its stationary measure is uniform by symmetry. On centered functions the norm is at most $\theta+O(D^{-1/4})$ by (2). For $w(x,s)=s$, (2) also gives $\|Pw-\theta w\|\le C D^{-1/4}$. This gives the matching lower, and $D^{-1/4}\le b^{-3}$ proves the claimed physical limit. In particular $\|P^kw-w\|\le k\|(P-I)w\|\le Ck/b$.

## 3. The bridge

Given $X_0=(x,s)$, the two neighbors are independent $P$-draws. Except for probability at most $2h+3/D$, both use $R$ and their two base points are distinct. Then the unique common neighbor recovers $x$ and either adjacent sign times the corresponding edge sign recovers $s$. Use the left sign for this predictor and output zero if the base points coincide. Its squared error is at most four on failure.

For each allowed projection $D_j$, either zero is held or both its neighbors are held. Consequently $\|(I-D_j)w(X_0)\|^2\le4(2h+3/D)$. For $f=w(X_0)$, the projection identity of [SD209b §4](schedules209b.md) gives
$$
  1-\operatorname{Re}\langle f,Qf\rangle\le 2\sum_j\|(I-D_j)f\|^2.
$$
Indeed telescope $f-Qf$, pair each increment against $(I-D_j)f$, and apply Cauchy using the sum of squared increments $1-\|Qf\|^2$. Replacing both arguments of the pairing by $v(X_0)$ costs at most $2\|P^kw-w\|$. This proves (1). The sign changes on infrequent marked edges of a rapidly moving base. Simply making the base wait for most steps would invalidate the two-neighbor decoding probability.

[Exact control](decoding209b.py) enumerates the signings at $q=b=2$, checks the eighth moment by both signs and walks, tests the decoder, then computes the stationary single-site bridge deficit before and after a one-step wait, keeping the original normalization. This small example uses $h=3/5$ and is outside the asymptotic size condition. No independent or formal verification.
