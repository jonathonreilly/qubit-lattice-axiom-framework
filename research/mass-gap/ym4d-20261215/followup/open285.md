# OP285. An open interval and every surviving direction

30 December 2026 UTC. Working consequence of [PP285 (2)](patch285.md). Keep its two geometries, using **open** time of length $M$ and normalized transfer on Wilson rows. The following comparison has no entropy condition on either end vector. [Finite check](open285.py).

Let $K=R^M\otimes R^M$, $U$ exchange the ordered row pair and $P_-=(I-U)/2$. Keep the full ordered pair of rows at each end. In the interior keep only the unordered binary squares of PP285. Define a positive measure kernel $B$ by taking the ordinary two-path kernel with all these observations and flipping the final pair of rows with a fresh fair coin. Its marginal kernel is $K(I+U)/2$. No normalization by boundary rows and no Perron density substitution are made.

Use the positive decoder $D$ of PP285 §6 with the following changes.

* Identify the final and initial time vertices **only for the unknown ordering bits**, with $g=0$ on these vertices. At the two physical ends use the ordered arrays obtained from the displayed rows, even when the arrays agree. Use horizontal edges at times zero through $M-1$ and vertical edges ending at times one through $M$. The last vertical edges use the actual final arrays. The candidate $b$ still enters only on these edges.
* Sum over the free interior bits. For the observed signed kernel put $H=\int (1-2D)\,dB$, integrating the interior observations at fixed displayed ends.

Then for some $c>0$,
$$
 \|H-KP_-\|_{\rm HS}\le e^{-cV},\qquad
 \big|\|H\|_{\rm op}-\|R^M|_{\mathbf{1}_{\rm vac}^{\perp}}\|_{\rm op}\big|\le e^{-cV}.             \tag{1}
$$
Here $\mathbf{1}_{\rm vac}$ is the normalized Perron vector in the Haar row space. The second formula holds because the norm on the alternating square of a compact positive self-adjoint contraction with simple top one is its second eigenvalue. Indeed the products of two distinct eigenvalues are the eigenvalues on the alternating basis, with zero included as necessary. All statements concern finite cutoffs before any matching limit.

## Proof and boundary correction

In the difference between a wrong word and truth the horizontal boundary edges at time zero are zero. A dual crossing path as in PP285 §5 can therefore never use one of those edges. Toggling the path stays admissible even with pinned ends. After subtracting the seam, integrate to get a gradient and set its common time-zero value to zero by a constant shift on each strip. Equivalently the dual paths run on an open rectangle with no wrap across that boundary. Their count only decreases. The true word uses the actual coin, independently of whether the endpoint arrays separate the sheets.

Sample the first $M$ steps of two **ordinary** circles of length $2M$. The tail (2) holds for all the physical edges used here by applying the spatial and time proof at length $2M$. Only the growth conditions and $\log Z_{2M}=o(V)$ are used. At the last edge the displayed swap and the true coin cancel. No identification of the physical rows takes place. The same all-strip injection of PP285 §6 now gives
$$
             E\left|(1-2D)-(-1)^{\rm coin}\right|^2\le e^{-cV}
$$
for either fixed coin in this experiment.

At fixed original endpoints $X,Y$ the marked integral error is $K(X,Y)$ times the conditional mean of this difference in the two bridges. By Jensen its squared Hilbert-Schmidt norm is bounded by the integral of the conditional squared error against $K(X,Y)^2\,dX\,dY$. This is precisely the experiment above times $Z_{2M}^2=e^{o(V)}$ by reflection. Permuting the output rows preserves this norm. Average the two coin values with their ideal signs and obtain $K(I-U)/2$. This proves (1), reducing $c$.

## Tests and next estimate

One may therefore test **all** centered directions at fixed physical time via a signed integral on a positive symmetric kernel, with exponentially small error even on unit vectors concentrating on rare rows. For arbitrary previous wait $w$ the resulting upper is
$$
 \|R^{M+w}u\|\le (\|H\|_{\rm op}+e^{-cV})\|R^w u\|,\qquad u\perp\mathbf{1}_{\rm vac}.
$$
The normalization is relative to the surviving vector. A uniform bound strictly below one for $\|H\|$ would give contraction on the indicated finite geometries. A fixed aspect alone does not supply arbitrary larger volumes or a matched continuum.

This removes the need to estimate an exponentially small winding frequency for this operator test. It also exposes the missing cancellation. Absolute values only give one. With a tensor factor carrying a second eigenvalue whose $M$th power tends to one, keep the full enlarged ordered ends and use only Wilson interior bits. The same proof applies when the added $\log Z_{2M}=o(V)$, since conditional Wilson path laws stay unchanged. The norm then tends to one. A gapped two-state factor with $M$th power below one instead takes the maximum of that power and the original edge. Decode accuracy alone cannot force cancellation. Seek an estimate on the signed pairing for arbitrary alternating ends, retaining the full paired-row distribution and comparing the two signs **after** integrating the interior. No vacuum uniqueness, interacting match, SU(2) mass gap or general solution is claimed.
