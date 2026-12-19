# JP88. Both ends of the bridge and the covariance created by heating

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof after [CT88](tail88.md) f5eea75631. Independent verification open.

Use exactly the ordinary isotropic four-dimensional SU(2) Wilson circles of [QR88](rate88.md), any fixed $0<\beta<\infty$, even side $s\ge8$, period $4d$, $d\ge2$. Heat **all** links of both opposite rows independently for duration $t$ by the sphere Laplacian. Write $J=(X,Z)$, $O_t=(U,V)$, $n=2N=6s^3$, $\Lambda(r)=\log\log(e^e+r)$. Concatenate the half forces at the two ends in each arc, obtaining $a,c$ with common conditional mean $m$ given $J$, and let $\Sigma=\operatorname{Cov}(a\mid J)$. Use ordinary invariant frame derivatives $D$ on both rows and $\|b\|^2=E|b|^2/n$, with the analogous inner product and matrix norm. Define
$$
       C_t=\operatorname{Cov}(m\mid O_t),\qquad
       \widehat m_t=E[m\mid O_t].
$$
The following bounds hold for $0<h\le1$, uniformly in **both** sizes.
$$
 \boxed{\displaystyle
  \left|\frac{\|m-\widehat m_h\|^2}{2h}-\|Dm\|^2\right|
      +\frac1h\int_0^h \|C_t\|^2\,dt
              \le \frac{C_\beta}{\sqrt{\Lambda(1/h)}} .}          \tag{1}
$$
For $H_t=D(2\widehat m_t)$ the matrix of frame derivatives of the joint display score, an additional bound is
$$
 \boxed{\displaystyle
 \frac1h\int_0^h\|H_t(O_t)-2Dm(J)\|^2\,dt
            \le \frac{C_\beta}{\sqrt{\Lambda(1/h)}} .}            \tag{2}
$$
This also bounds the symmetric Hessian difference by symmetrization. Here the two matrices are evaluated in the **same heat experiment**, in the chosen invariant frames. At zero we have, in the normalization per row,
$$
 \boxed{\displaystyle
    \frac1N E\|D_Z m_X\|_{\rm HS}^2
      =\frac1N E\|\operatorname{Cov}(a_X,a_Z\mid J)\|_{\rm HS}^2
                 \le C_\beta/\Lambda(d) .}                       \tag{3}
$$
The suffix on a vector denotes the end. For the gain $f$ of [OP86](opposite86.md) we also have
$$
 \boxed{\displaystyle
    f(h)-f(0)
      \le C_\beta h\left(\frac{1}{\Lambda(1/f(0))}
                      +\frac{1}{\sqrt{\Lambda(1/h)}}\right).}     \tag{4}
$$
Take the first summand as zero at $f(0)=0$. By CT88 (3) it costs at most $C'_\beta/\Lambda(d)$. This separates the two errors in QR88 (1). It does not give a vanishing bound at fixed positive duration and increasing separation.

## 1. Joint approximations

For $0<\epsilon\le1/2$ construct $g(J,A),v(J)$ satisfying [BX88](boxes88.md) (1), (2) in the joint norms, with the same bounds on the first three individual derivatives and the same spatial range $R'=C\epsilon^{-4}$ in **either** row. Here $A$ is the first open arc. If $d\ge4\epsilon^{-2}$ each output needs starting coordinates from its own end only.

For these large $d$ use BX88 separately from the two ends. To check the joint covariance order, retain the common record consisting of the middle portion of the arc starting at depth $\lceil\epsilon^{-2}\rceil$ from each end, the rims at each end, and the auxiliary measurements in the two end portions. Given the middle portion and the pins the ends are independent. Including the rest of the other end, as in the individual BX88 experiments, does not change either posterior. Thus the combined covariance $\Gamma=\operatorname{Cov}(g,a\mid J)$ is the conditional covariance given $J$ of a **single** posterior mean vector, so $0\preceq\Gamma\preceq\Sigma$. Use the two separate plane predictors of BX88 for $v$.

For $d<4\epsilon^{-2}$ hide the whole open arc except for the tile rims of BX88. Apply [GP88 §1](gaussian88.md) to the concatenated signals. The two reflected **arcs** are independent given $J$. No independence of the two ends of one arc is used. The temporal links at each end and the next spatial row are disjoint from the pins at the other end. The Laplacian ratio coloring, Gaussian estimates and derivative formulas (3)–(8) there work without change with both lists present. The noisy signals at wall links cost $C_\beta n\epsilon/R$, the rest at most $C_\beta nd/R$ by the conditional rim divergence, with $R=\lceil\epsilon^{-4}\rceil$. Thus (2) there holds. Average back both channels. BX88 §1 gives the derivative and conditional covariance assertions.

For the plane predictor in this short case the joint tile prediction
$b=D\log T_0^{2d}(U,V)$ satisfies
$$
              \|m-b\|^2\le C_\beta(t+\sqrt{d/R}) .                \tag{5}
$$
Indeed take the law $P$ after heating just the two pins, retaining both arcs. Its divergence to the full cut law $Q^0$ is at most $C_\beta n(t^2+d/R)$ by [TZ88 (4)](tangent88.md) and the bound on the log ratio counting deleted plaquettes. Replace either, both or neither of the arcs by fresh independent cut bridges conditional on $O_t$. These operations preserve $Q^0$. Under that reference the test
$\operatorname{div}a^0+(a^0+c^0)\cdot a^0$
has log moment at argument $\lambda$ at most $C_\beta n\lambda^2$ for $|\lambda|\le1$ by the local flow of [RF84 §3](refresh84.md) on both ends. Superscript zero means the cut force. Each of the four means divided by $n$ is therefore bounded in absolute value by $C_\beta(t+\sqrt{d/R})$. The alternating sum cancels the one-arc terms. By conditional iid arcs at the **original** pins the result divided by $n$ is
$\|E[a^0(O_t,A)\mid J,O_t]-b\|^2$.
Returning $a^0$ to $a(J,A)$ costs $C_\beta(t+1/R)$ in squared norm by local displacement and the number of deleted faces. This proves (5). Now use the conditional means of the forces on each tile given both heated tile lists and average back the noise at a common selected time in $[\epsilon/2,\epsilon]$ as in BX88 §3. Equation (5) is the required initial error bound. All derivatives there can be taken in either starting list by differentiating the full density. This finishes the short case.

Average the pairs on the first $k$ scales $\epsilon_i=2^{-64^{i-1}}$ as in QR88 §3. Keep $g,v,\Gamma$ for the averages and $B=C\epsilon_k^{-12}$ for the column count. That comparison of scales gives
$$
                  \|g-v\|^2+\|D(g-v)\|^2\le C_\beta/k .
$$
The mixed projection of the weighted divergence in CT88 §2 now uses the entire concatenated vector, hence
$$
      \|\Gamma\|^2\le C_\beta/k,\qquad
      \|Dm-Dv\|^2\le C_\beta/k .                                  \tag{6}
$$
For the second bound use $Dm=E[Dg\mid J]+\Gamma$. The same double centering with $a$ alone gives $\|\Sigma\|^2\le C_\beta$ and therefore $\|Dm\|^2\le C_\beta$ by $Dm=E[Da\mid J]+\Sigma$. For (3) use the largest $k$ with $4\epsilon_k^{-2}\le d$. The block $D_Zg_X$ is zero, so $D_Zm_X=\Gamma_{XZ}=\Sigma_{XZ}$. Use the full square for bounded $d$. Likewise CT88 (1) holds on the joint index set with spatial distance between bases irrespective of the two ends. Indeed $\Sigma-\Gamma=E[Dg-Da\mid J]$ has the same finite spatial range. The near count in CT88 (2) increases by at most a factor two.

## 2. Upper estimate and recovery of the derivative square

For small $h$ choose $k$ maximal with $\epsilon_k^{-1}\le h^{-1/512}$, so $k$ is comparable to $\Lambda(1/h)$. Put $z=\|m-\widehat m_h\|^2$. Use QR88 (3), (5) with $X$ replaced by $J$, both heat displays, $\lambda=\sqrt k$ and the above bounds on $g-v$. For precision, these two calculations require just the two copies given $J$, the clean law divergences (TZ88 (4)), the component and support bounds in §1, and the single-link tilted rotation. With $D$ now in the whole pair, the expansion uses the increments of **both** lists wherever the test depends on them. The full local forces are $a+c$ on both. The crude test $a$ gives $z\le C_\beta h$ without choosing $k$. Writing $B_g=E[Dg\mid J]=Dm-\Gamma$ and $B_a=E[Da\mid J]=Dm-\Sigma$, one gets
$$
 \begin{split}
   z/(2h)
     &= (Dm,B_g+B_a)-(B_g,B_a)+O_\beta(k^{-1/2})\\
     &= \|Dm\|^2-(\Gamma,\Sigma)+O_\beta(k^{-1/2}).
 \end{split}                                                       \tag{7}
$$
Indeed $B^4\le C h^{-48/512}$ so all component Taylor errors fit this bound. By (6) the subtracted term is nonnegative and costs at most $C_\beta/\sqrt k$. This proves the first estimate in (1).

For $t\le h$ put $A_t=E[Dm\mid O_t]$. By testing this matrix prediction against $Dv(O_t)$,
$$
       \|Dm-A_t\|^2\le C_\beta(k^{-1}+B^3 t)\le C'_\beta/k .
$$
Use (6) at the clean pins. Each nonzero derivative entry changes by at most a constant times the sum of at most $B$ chord displacements by the second derivative bounds. There are at most $B$ such entries per output. The matrix of the conditional mean satisfies
$$
 D\widehat m_t=A_t+2C_t,\qquad
        z=2\int_0^h \|D\widehat m_t\|^2\,dt .                       \tag{8}
$$
Indeed differentiate the convolution of the numerator $m$ times the pin density and the denominator by commuting the frame derivatives. The pin density has score $2m$. The second identity is the heat calculation of BX88 §3. Now $\operatorname{sym}A_t\succeq-C_\beta I$ by the local operator bound on $Da$ and positivity of $\Sigma$. Thus $(A_t,C_t)\ge-C_\beta E\operatorname{tr}C_t/n\ge-C'_\beta t$ by the crude prediction test. Consequently
$$
   \frac{z}{2h}\ge \|Dm\|^2-C_\beta(k^{-1}+h)
                              +\frac4h\int_0^h\|C_t\|^2\,dt .
$$
This proves (1), and (8) proves (2). For $h$ bounded away from zero use (8), the crude bound and $\|A_t\|\le\|Dm\|$. In particular the square in (1) is taken **before** averaging over the two displays.

## 3. The two exact intermediate rows

Put $m'=E[(a+c)/2\mid J,Y,W]$, $P=\operatorname{Cov}(m'\mid J)$ and $z'=\|m'-E[m'\mid O_h,Y,W]\|^2$. By symmetry the gain on the pair in this normalization agrees with $f$. In particular
$$
      f(h)-f(0)=4(z-z'),\quad
      E\operatorname{tr}P/n=f(0)/4,\qquad 0\preceq P\preceq\Sigma/2 .
$$
It suffices to treat $z'\le z$ and small $h$. In QR88 (6) test as there against $-Dv(J)\xi$, now using both noise lists. At the replacement after the conditional single-link tilt **use $m'$ itself**, since its difference from its displayed prediction has norm $\sqrt{z'}\le C_\beta\sqrt h$. It is bounded componentwise and the two rows held as labels are off the heated links. Thus the original integration by parts uses $Dm'$ and gives
$$
          z'/(2h)\ge 2(Dm',Dv)-\|Dv\|^2-C_\beta B^4\sqrt h .
$$
The derivative of the clean conditional law of the labels given $J$ uses score $2(m'-m)$, hence $E[Dm'\mid J]=Dm-2P$. Use (6) and $\|P\|\le C_\beta$ to obtain
$$
          z'/(2h)\ge \|Dm\|^2-4(P,Dm)-C_\beta/\sqrt k .
$$
Since $Dm=\Sigma+E[Da\mid J]$, $(P,Dm)\le (P,\Sigma)+C_\beta f(0)$. The joint version of CT88 (2) applies to $P$ by its order bound, with $u=f(0)/4$. Comparing with (7) proves (4). In this calculation the reduction to the derivative of the **averaged** clean prediction is exact only with the subtraction of $2P$.

Even the integrated control of (2) is local to the origin in noise time. For example, in the finite analogue of [two-slab (894)](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md), take the eigenvalues of $\operatorname{sym} H_t$. Then for any fixed $c_\beta>0$,
$$
 \frac1h\int_0^h\frac1n E\sum_{\lambda>K}\lambda(\lambda+c_\beta)\,dt
       \le C_\beta\left(\Lambda(K)^{-1}+\Lambda(1/h)^{-1/2}\right)
                     \qquad(K\ge 1).                              \tag{9}
$$
Indeed $\operatorname{sym}2Dv$ has operator norm at most $C_\beta\epsilon_k^{-12}$ by bounded entries and the support count for both rows and columns. Use (6) with a separate maximal $k$ making this at most $K/2$. On each normalized eigenvector of $\operatorname{sym} H_t$ above $K$, the difference from this approximation has length at least half the eigenvalue. Sum their squares and use (2). Bounded thresholds follow from (1), (8). This estimate does not yield tail costs $O(e^{-l})$ at thresholds $K_l$ with $\sum_l 1/K_l=\infty$ on a fixed interval. Nor does it allow restarting at a noisy pin as though the arcs there were independent.
