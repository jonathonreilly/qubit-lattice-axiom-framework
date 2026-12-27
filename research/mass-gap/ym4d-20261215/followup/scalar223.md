# SP223. One scalar channel and a binary reading

27 December 2026 UTC. In [GP223](pilot223.md) keep the entire original prefix $H$, terminal row $Z$ and the same normalized isotropic Wilson SU(2) trace. Change only the active experiment. Pick **one fixed unit vector** $v$ in the quaternion coordinates. Set
$$
 L=v\cdot A_i,\quad C'=(H,\sqrt{s}L+N),\quad
 m_0=E[L\mid C'],\quad
 P_s=E|E[L\mid C',Z]-m_0|^2 ,
$$
with fresh scalar standard normal $N$ and $0<s\le1$. Use fresh randomness to report one bit $B$ with conditional probability of one
$$
           1/2+\operatorname{clip}_{[-4,4]}(L-m_0)/16.
$$
This centers using only the retained context. On Wilson the clipping never changes the value. The information $F_s=I(B;Z\mid C')$ satisfies, for every integer $d\ge1$,
$$
 \frac{P_s}{128}\le F_s\le\frac{P_s}{64},\qquad
 \frac{P_s}{10}\le J
 \le e^{C\beta}\left[
     (d+1)(8\beta/s)^d s P_s+
             (8e\beta/(d+1))^{d+1}\right].                         \tag{1}
$$
Here $J$ still uses all full four-component displays. The same degree choice as GP223 preserves the exponential upper test, including arbitrarily late waits, for this single bit. The scalar display itself and the prefix remain continuous side information.

## Directional tensor cost

For each fixed $i$ a common gauge change on $Y,W$ at the initial vertex of $i$ rotates $A_i$ by left quaternion multiplication, which acts transitively on unit directions. Rotate the earlier displays equivariantly. The law is unchanged by the separate invariance of the end kernels in GP223 §1, spatial gauge invariance, and isotropic Gaussian noise. $X,Z$ are unchanged, and the transformation of the prefix is invertible. Thus $P_s$ is constant in $v$ **after** averaging over the context, even for an arbitrary fixed order. This does not hold for general conditional laws at a specified prefix.

For a symmetric real tensor $D$ of degree $\ell$ in dimension four, normalized uniform measure on the sphere satisfies
$$
 \int |\langle D,v^{\otimes\ell}\rangle|^2\,d\sigma(v)
       \ \ge\ \frac{\|D\|^2}{2^\ell(\ell+1)}.                     \tag{2}
$$
Indeed, use a standard normal divided by its radius. Its radial moment of order $2\ell$ is $2^\ell(\ell+1)!$ by polar integration. In the Gaussian moment expansion by pairings (differentiate its exponential quadratic moment), $\ell!$ cross pairings give the tensor square. Every other pairing contracts equally many pairs on the two copies and gives a squared norm of a trace. Traceless tensors attain equality, including the real part of $(e_1+\mathrm i e_2)^{\otimes\ell}$. Thus a fixed degree-independent price for reconstructing arbitrary tensors by this argument would fail.

Use (2) for the tensor difference in GP223 (4), for the **same** $(H,Z)$ and with no active display conditioned yet. The scalar version of GP223 (3)–(5) bounds the scalar series at $s/2$ by $CsP_s$ after averaging. Its proof works verbatim in dimension one with the diagonal kernel factor $(1-1/4)^{-1/2}$. Integrate over directions and compare through degree $d$ with the four-dimensional series at $2\beta$. The maximum cost is $(d+1)(8\beta/s)^d$. The omitted tail is unchanged. This proves the upper. For the lower degrade the full active display to its $v$ coordinate and apply GP223 (2) in one dimension. Finally the bit given $C'$ is fair. At bias $b$ its KL from fair is between $2b^2$ and $4b^2$ by two derivatives and the chi-square upper. This proves (1).

For Wilson, with two independent replicas in the same $(C',Z)$, the product of the two centered bits $(B-1/2)$ has expectation $P_s/256$. The cost is two independent posterior draws per context, **plus** obtaining $m_0$. Alternatively estimate $P_s$ directly by GP223 §5 with four scalar posterior draws, avoiding access to $m_0$. Neither experiment is a cheap independent sampler for the Wilson conditionals. The exact lag difference and conditional variance lower in GP223 (6)–(7) apply to the scalar prediction. The remaining question is its relative loss over $\lceil Tm\rceil$ steps for all late waits at $\beta_m\asymp\log m$, with both spatial and time lengths taken to infinity first at fixed cutoff and lag.

## Discrimination

Use the Gaussian comparison of GP223 §5 with blocks of four and an independent uniform direction retained in the context. A fixed direction suffices for four independent identical copies with common spatial basis and complete preceding four-coordinate blocks, by global rotation symmetry. Under arbitrary orthogonal mixing retain the random direction. A fixed direction without symmetry can miss all slow modes in the other coordinates.

With $S,T$ from that comparison the conditional scalar prediction variance gain equals
$$
 \frac{v^\top(S-T)v}{(1+sv^\top S v)(1+sv^\top T v)}.
$$
Its directional average is at least $\operatorname{tr}(S-T)/[4(1+6s/\beta)^2]$. Thus the massless shell still gives $P_s\ge c/(\beta u^4)$ in the spatial limit. For the **same bit rule** let $D=L-m_0$, $D'=E[D\mid C',Z]$. Given $C'$ these are jointly centered normal with $\operatorname{Cov}(D,D')=\operatorname{Var}D'$ and $\operatorname{Var}D\le6/\beta\le3$. Regression and integration of the Gaussian density by parts give
$$
 E[\operatorname{clip}(D)D'\mid C']
     =\Pr(|D|\le4\mid C')E[(D')^2\mid C'] .
$$
The probability is at least $13/16$. Project onto $D'$ and use the binary KL lower. Hence $F_s\ge (13/16)^2P_s/128$. For the upper, given $C',Z$ the residual around $D'$ is a centered Gaussian of variance independent of $Z$. Oddness and the Lipschitz bound give $|E[\operatorname{clip}(D)\mid C',Z]|\le |D'|$. Thus $F_s\le P_s/64$, and the gapped comparison passes by the corresponding trace upper of GP223. A static independent label can still evade the conditional test. These controls make no approximation to Wilson dynamics.

## Loss of a uniform fraction even with a unique limiting vacuum

Strengthen [FP223 §3](fraction223.md) to all $u\ge2$. Use its one-sign notation and set $\tau=\lambda^{u-1}$. Conditional on $W$, the terminal sign has mean $\tau W$. For the sign pilot $C'=(X,g_s)$, regression onto the two-point variable gives
$
 P_s=\tau^2 E\frac{\operatorname{Cov}(A,W\mid C')^2}
                             {1-\tau^2 E[W\mid C']^2}
        \le C_s\frac{\tau^2 q^2}{1-\tau^2}
$
by the second moment estimate for $Q$ there. Comparing the terminal sign distributions with and without the full display and applying Pinsker gives $J\ge\tau^2 L(\phi)/2\ge\tau^2\lambda^2 q$ by FP223 (2). Hence
$
 P_s/J\le C_s\big[(u-1)^{-1}+e^{-2\beta}\big],\qquad \beta\ge2.
$
Indeed $1-(1-2q)^n\ge 2nq/(1+2nq)$. This is also an upper for $F_s/J$ up to a constant.

Take independent signs $k=1,\ldots,D$ at couplings $\beta_{m,k}=\tfrac12\log(2mk)$, with each full reading at its own coupling. Both informations and the pilot variances add before dividing by $D$, in any prefix order. Thus the ratio bound holds uniformly in $D$ with $1/m$ in place of the exponential. At fixed $k$, $\lambda=(2mk-1)/(2mk+1)$ gives physical energy $-m\log\lambda\to 1/k$. On the completion of the finite cylinder functions in the fair product law, the finite products of distinct signs form an orthonormal basis. Taking the limit on this basis gives energies $\sum_{k\in S}1/k$, since eigenvalues multiply. The vacuum is simple and the centered edge is zero. Equal couplings $\tfrac12\log m$ instead give a gap of two with the same loss of fraction. These are product controls outside the uniform Wilson model. A density alone may lose modes in the limit $D\to\infty$. The argument concerns a relative estimate before that limit.

**Decision.** A single component with a scalar Gaussian display suffices on the actual crossing. Retire further compression unless it gives a dynamical estimate. Target the surviving conditional scalar variance under simultaneous redraws. No physical upper, unselected vacuum theorem or total construction follows here. [Exact tensor and variance checks](scalar223.py). Same-family working argument.
