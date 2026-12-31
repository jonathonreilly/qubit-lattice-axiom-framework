# GE306. A slow eigenvector can put the full source history at an exceptional gate

31 December 2026 UTC. Same-family working comparison with [HP306](posterior306.md), [QS306](score306.md) and [PP305](pins305.md). [Finite checks](gate306.py). This is a positive reversible transfer with two smooth SU(2) readings and an extra finite coordinate. It has no Wilson spatial specification. It tests a proposed extension from the genuine distribution of all preceding pins to their distribution under the square of a slow eigenvector.

## 1. A directed excursion in a reversible chain

Take $M=m$ an integer tending to infinity, $\beta=100\log m$, $d=64\lfloor\beta^{1/5}\rfloor$ and $\epsilon=m^{-4}$. Give states $a,0,1,\ldots,m$ respective unnormalized masses $m^4,1,4,\ldots,4^m$, and write $\pi$ for the result after normalization. Start with a transition $K_*$ fixing $a$ and, on $0,\ldots,m$, moving right with probability $1/4$, left with probability $1/16$ and otherwise staying. Suppress steps outside the interval. Add the transitions
$$
 a\to0:\epsilon^2,\quad 0\to a:\epsilon,\qquad
 a\to1:\epsilon^2/4,\quad 1\to a:\epsilon/16,
$$
subtracting from diagonals. Then with probability $\zeta=m^{-16}$ replace this step by an independent $\pi$ draw, giving $K$. Detailed balance holds. The pre-refresh chain has holding probabilities at least $1/2$, so $K$ is positive semidefinite and has strictly positive entries.

In $\pi$ square-root coordinates $\|K-K_*\|\le C\epsilon$ by the changed entries. The interval block of $K_*$ has second eigenvalue at most $15/16$. Delete the last row and column, use absolute row sums with off-diagonal $1/8$, diagonal $11/16$ on the interior and $3/4$ at zero, then apply minmax.

## 2. Smooth source and target

At hidden state $i$ emit a record $(C,X,Y)$. Put $C=0$ at $a,0$ and $C=i$ otherwise. For a Haar quaternion $u$ use the two densities
$$
       \nu_\pm(u)\propto\exp(\pm\beta\,\operatorname{Re}u).
$$
Emit $X,Y$ independently, both with $\nu_+$ except that $X$ has $\nu_-$ at state $0$ and $Y$ has $\nu_-$ on $B=[m/10,m/3]\cap\mathbb Z$. Let $L$ take conditional means from record to hidden state, using this emission channel. The actual Markov transfer **on the records** is
$$
                   P=L^* K L
$$
with stationary law $\rho=\pi L$. Each step samples a latent state from the current record posterior, evolves by $K$, then emits. Thus $P$ is self-adjoint, positive semidefinite, finite rank and Markov with strictly positive kernel. This choice makes the whole observed record Markov.

The wrong hemisphere for either emission costs $O(m^{-50})$ by retaining $\pm\operatorname{Re}u>1/2$ in the normalizer. The channel $D=LL^*$ is identity except on $\{a,0\}$. The mean posterior resampling error on that pair is at most twice the error of hemisphere classification, because $2p(1-p)\le2\min(p,1-p)$. The smaller prior on the pair is at least $\epsilon/2$. Therefore each row's error is $O(m^{-46})$, and $\|D-I\|=O(m^{-46})$ by reversibility or the two eigenvalues. The likelihood for the next row as a function of $X$, at fixed $Z=(C,Y)$, is a positive mixture divided by a positive mixture of the two densities. Its log oscillation under $X\to X'$ is bounded by $2\beta|X-X'|$. The same form holds for any later observation by averaging. Even the conditional density of $X$ given both neighbors and $Z$ has log oscillation at most $5\beta|X-X'|$ by reversibility and the two incident transitions. In particular the log of the marginal contributes at most one unit of this slope and each incident transition costs at most two. The one-link polynomial envelope of HP306 thus applies.

## 3. Which tests pass

For the genuine stationary law of $Z$, replace $X$ by **any** measurable choice $x(Z)$ and continue by $P$. The density after one step is at most $1+\epsilon^{-1}$ times stationarity, since the worst posterior inflation on the merged pair is at most the reciprocal of its smaller prior. It remains so thereafter. In fact for each fixed $q\ge2$,
$$
 E_{\rho_Z}\sup_x d_q(\mathcal L(Y_M\mid Z,x),\nu_+)^q\le
                2(1+\epsilon^{-1})\pi(B).
$$
Indeed $Y_M$ is a mixture of the two emissions with minus weight equal to the probability of $C_M\in B$. The supremum over posteriors obeys the same prior inflation bound. Here $\pi(B)$ decays exponentially in $m$. The averaged exterior cost for the designated target under any such selector is also bounded by twice this inflated band probability since its conditional emission depends only on $C_M$. Since $X$ is irrelevant off $C=0$, the stationary average of every moment of the one-reveal centered squared maximal correlation is at most $\rho(C=0)$.

Moreover, condition the $Y$ reading on every other coordinate of the full path. This leaves its emission unchanged given its $C$ since the posterior of the latent state does not depend on $Y$. For arbitrary nonnegative stationary second-norm units at the two ends $-d,d$, the weighted $q$th power of the root distance to $\nu_+$ is at most
$$
            2\|P^d 1_B P^d\|\le 2[(15/16)^d+d\zeta]^2.
$$
Here $1_B$ denotes multiplication by $1_{\{C\in B\}}$. To see the second estimate, use $P^d=L^*K(DK)^{d-1} L$. In $1_B P^d$ remove refresh by telescoping at cost at most $d\zeta$. From $B$ every remaining step stays strictly between $1$ and $m-1$ for large $m$, where $D=I$ and the interval tridiagonal matrix has norm at most $15/16$ on this range by the row sums. For any number of marks with center gaps at least $2d$, the same stationary mixed bound multiplies by inserting the intervening contractions. These weighted errors beat every inverse power of $\beta$. This calculation concerns the designated target, with no spatial geometry.

## 4. Which test fails

At the source set $Z=(C_0,Y_0)$, leaving only $X_0$ to be read. At $C_0=0$ the genuine prior on the hidden pair has probability $p=\epsilon/(1+\epsilon)$ at state $0$. The bit $\{\operatorname{Re}X_0<0\}$ differs from this hidden label with probability $O(m^{-50})$. In sampling the posterior to start the first transition the error is $O(m^{-46})$ even conditional on either latent state.

Starting at $a$, the probability of reaching $B$ at time $M$ is $O(m(\epsilon^2+\zeta+m^{-46}))=o(p)$ by a union bound on departures. Starting at $0$, it tends to one. Indeed the chance of a refresh, posterior error or transition to $a$ is $O(m(\epsilon+\zeta+m^{-46}))$. The remaining walk agrees up to these errors with the interval walk. For the latter let $S_j$ be the unconstrained walk with independent increments of mean $3/16$. Reflection at zero gives $S_j-\min_{0\le l\le j} S_l$ starting at zero. The upper boundary cannot change the first $m$ steps. The strong law gives $S_m/m\to3/16$ and the running minimum divided by $m$ tends to zero. Hence the walk ends in $B$ with probability tending to one.

Thus the bits $\{\operatorname{Re}X_0<0\}$ and $\{\operatorname{Re}Y_M<0\}$ disagree with probability $o(p)$ while both have mass $(1+o(1))p$ conditional on this $Z$. Their centered correlation tends to one. With a single reveal of the target, $S=J_0$ in HP306 is at least its square. It is at most one since the source propagates through a binary posterior. In particular the failure already holds for the genuine conditional prior.

Finally choose an exact normalized nonconstant top eigenvector $v$ of $P$. The nonzero spectrum is that of $D^{1/2}KD^{1/2}$ on the latent space, by the isometry $U=L^*D^{-1/2}$. This operator fixes constants and differs from $K_*$ by $O(\epsilon)$. On the centered space $K_*$ has top unit the normalized centered indicator of $a$, with a gap at least $1/16$ to the rest. Thus the new centered top ratio is $1-O(\epsilon)$ by minmax and its unit vector is within $O(\sqrt\epsilon)$ of that indicator up to sign by the Rayleigh bound. Under $U$ the subspace supported on $a,0$ stays supported at $C=0$. The centered indicator has squared norm outside that pair at most $\pi(a)/(1-\pi(a))$. Consequently
$$
  \langle v,(I-P^{M+d})v\rangle=o(1),\qquad
  E_\rho[|v|^2 1_{\{C=0\}}]\longrightarrow1 .
$$
This disproves a survivor extension of HP306 (2)–(3) from stationary selector inflation and the target arm estimates alone. The state survives every earlier normalized wait. Even the full heat is bounded. The other nonzero eigenvalues number at most $m$ and are bounded by $15/16+O(\epsilon)$ by the same comparison, so $\operatorname{Tr}P^m\to2$. The latent gate, of tiny prior even within the bad history, controls the direction of the conditional singular value. Moving the tilt to opposite arms after changing the source value is not justified by a loss bound on the original trajectory.

**Next test.** On Wilson, control the probability of such a direction at the source after conditioning on its full history. A scalar average over those histories in the stationary law cannot be the last step. In particular test whether separated possible values of one source link can redirect a slow state into an atypical future path when all other source links are fixed. The full weighted estimate on Wilson, physical gap and total interacting match remain open. No independent verification.

**Comparison.** Guan-Yu Chen and Laurent Saloff-Coste, [On the mixing time and spectral gap for birth and death chains, Theorem 3.12 and Appendix A](https://alea.impa.br/articles/v10/10-13.pdf#page=14), consider irreducible nearest-neighbor chains on a path. Their lower estimate splits functions at a chosen vertex and applies a weighted Hardy inequality to the partial sums of the two lists of increments. Only the interval block of $K_*$ has that form here. Its gap bound above follows directly from the symmetric matrix. Compare [TR305 §§1–3](thick305.md), which hides excursion labels behind an observed path with bounded comparator heat. Here the source history leaves a single smooth coordinate, the target uses just one time and even the full heat stays bounded. Default-branch and open-PR searches for Wilson rare gate history and Wilson excursion posterior returned no matches. The exact controls propagate $K$ on the finite latent path. The hemisphere and posterior errors are treated analytically, with no numerical integration.

## 5. A gapped comparison at the same normalization

For fixed $c>0$ replace $P$ by $P_c=e^{-c/m}P+(1-e^{-c/m})\Pi$, with $\Pi$ stationary resampling. Every centered ratio decreases by exactly $e^{-c/m}$ per step. The limiting top physical energy becomes $c$ and $\operatorname{Tr}P_c^m\to1+e^{-c}$. At $M=m$ the two-record law is a mixture with weight $e^{-c}$ on the original law and the rest on independent records. At $C_0=0$ the source bit still has mass $p+o(p)$, the target bit has mass $e^{-c}p+o(p)$ and the joint ones have that same mass up to $o(p)$, since the independent target error is at most $\pi(B)+O(m^{-50})$. Thus their conditional correlation tends to $e^{-c/2}$. The exceptional history still carries asymptotically the entire squared slowest direction. The physical interval test distinguishes the two transfers. Stretched exponential stationary rarity as in [FH306](history306.md) alone cannot do so.
