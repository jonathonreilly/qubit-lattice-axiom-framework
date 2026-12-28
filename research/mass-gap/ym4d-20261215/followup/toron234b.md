# TC234b. An actual low update projection with toron cancellation at other scales

28 December 2026 UTC. Use [TC234](toron234.md)'s periodic isotropic SU(2) Wilson probability, its $A,B,V,n,F,u_n$ and $W=\|\nabla u_n\|^2$. Keep [RG233](resolvent233.md)'s $P_i$ (one-link conditional mean), $h_i=1-P_i$, $H=\sum_i h_i$, $D(f)=\sum_i\|h_i f\|^2$ and six-staple lengths $s_i$. Here $F$ denotes the angle profile of TC234. Write $\mathcal F(f)=\sum_i E(6-s_i)|h_i f|^2$ for the deficit. Set
$$
 m=\beta^{1/10},\qquad t=1/m^2,\qquad b=\beta/\sqrt m,\qquad
 R_b=(1+A/b)^{-1}.
$$
One can take integer $m\to\infty$ with $\beta=m^{10}$ at each fixed side $n$, then $n\to\infty$. Thus the scaling differs from $\beta\asymp\log m$, and $n/m$ tends to zero in the inner limit.

There are invariant scalars $f\in1_{[0,t]}(H)L^2$ with $D(f)>0$ for large enough $\beta$ at each $n$, satisfying
$$
 \frac{6\beta D(f)}{W}\longrightarrow1,\qquad
 \frac{\mathcal F(f)}{D(f)}\longrightarrow0,\qquad
 \frac{\|\nabla(R_bf-u_n)\|^2+\|\nabla^2(R_bf-u_n)\|^2
               +\|A(R_bf-u_n)\|^2}{W}\longrightarrow0              \tag{1}
$$
at fixed $n$. In particular, taking $a=\nabla R_bf/(6\sqrt\beta)$ as in [HH234](horizontal234.md) on a torus,
$$
 \lim_{n\to\infty}\lim_{\beta\to\infty}
 \left(\frac{\|a\|^2}{D(f)},\
       \frac{\|\nabla a\|^2}{\|a\|^2},\
       \frac{\beta E B[a,a]}{\|a\|^2}\right)
       =(1/6,\ 24I-2,\ -24I).                                      \tag{2}
$$
This realizes the cancellation after a true spectral restriction followed by the scalar diffusion resolvent. The proof of the last component uses the exact Bochner identity with (1), since replacing a velocity in the signed term based only on convergence of its norm would be insufficient.

## 1. A second normal correction for the update

Use the regular flat manifold $M$, normal bundle $N$, angle gradient $a_0=\operatorname{grad}_M F$, $K=\operatorname{Hess}u_n$ on $M$ and $S=K|_{N,N}$ of TC234. Write $\Pi$ for orthogonal projection of matrices onto their same-link blocks. On each tangent space of the ambient configuration manifold at $x\in M$, define $\mathcal T$ on symmetric matrices in a $B$-eigenbasis of eigenvalues $d_j\ge0$ by
$$
 (\mathcal T Y)_{jk}=\frac{d_j d_k}{6(d_j+d_k)}Y_{jk},
$$
with value zero at zero denominator. This is a smooth map on the regular patch. Equivalently its output is supported in the normal block and solves $B\mathcal T Y+(\mathcal T Y)B=BYB/6$ there. On link-diagonal $Y$,
$$
 0\le\langle Y,\mathcal T Y\rangle
 \le\langle Y,BY+YB\rangle/24=\tfrac12|Y|^2 ,
$$
by $4d_jd_k\le(d_j+d_k)^2$ and $B_{ii}=6{\bf1}$ at flat links. Each link belongs to six unit curl squares. Hence the equation
$$
      Y=\Pi(K+\mathcal T Y),\qquad U=\mathcal T Y                     \tag{3}
$$
has a unique smooth gauge-equivariant solution on the link-diagonal subspace. Moreover
$$
  \operatorname{tr}U=\operatorname{tr}(BY)/12=\tfrac12\operatorname{tr}Y
                   =\operatorname{tr}K,\quad
  \tfrac12\operatorname{tr}(K+U)=\operatorname{tr}K .
$$
In the last two equalities use $\operatorname{tr}Y=\operatorname{tr}(K+U)$. Define $u_*$ by the tube construction of TC234 with $S$ changed to $S+U|_N$. Since $U$ is purely normal, the value and gradient on $M$ are unchanged and the new Hessian there is $K+U$.

For the rest of the proof $O_n$ for a second norm is relative to $\sqrt W$. This is equivalent up to positive constants depending on $n$ to the square root of $\beta^{-\dim N/2}$ divided by the square root of the full Wilson partition function, by TC234 §2. In particular
$$
        \|u_*-u_n\|/\sqrt W=O_n(\beta^{-1})
$$
by the quadratic correction. All cutoff supports can be taken inside a smaller tube, with closure inside a larger regular tube. Shrink the tube if needed so $s_i\ge5$ there for every link.

## 2. The one-link expansion and its tails

Set $g=\nabla V$. For each smooth scalar $w$ used below with support in the smaller tube, and a configuration $\exp_x r$ in the larger tube, the one-link optimizer is the direction of the staple. Its logarithmic displacement at the current link is
$$
                    -g_i/6+O_n(|r|^3).
$$
Indeed the distance $\alpha$ to the optimizer is $O_n(|r|)$ and the force has norm $s_i\sin\alpha$. The smooth staple length has maximum $6$ on $M$, so $6-s_i=O_n(|r|^2)$. Around the optimizer the conditional law is spherically symmetric, proportional in radial distance $\eta$ to $e^{\beta s_i\cos\eta}\sin^2\eta\,d\eta$. Its tangent covariance is $(\beta s_i)^{-1}{\bf1}+O(\beta^{-2})$ and its absolute third moment is $O(\beta^{-3/2})$ uniformly for $5\le s_i\le6$. For the covariance set $y=\sqrt{\beta s_i}\eta$. Replacing $\sin^2\eta$ by $\eta^2$ and $\exp[-\beta s_i(1-\cos\eta)]$ by $\exp(-y^2/2)$ in the scaled zeroth and second moments costs $O(\beta^{-1})$ after the leading powers are removed. Taylor remainders are dominated by $C\beta^{-1}(1+y^8)e^{-cy^2}$ using $1-\cos\eta\ge c\eta^2$, and the limiting radial second moment is three.

Expand $w$ first around the optimizer and then along its displacement from the current link. With the derivatives below at the current configuration,
$$
 h_i w=\tfrac16\langle g_i,\nabla_i w\rangle
        -\tfrac1{72}(\nabla_i^2w)[g_i,g_i]-\tfrac1{12\beta}\Delta_i w
   +O_n(|r|^3+\beta^{-1}|r|+\beta^{-3/2}).                           \tag{4}
$$
All quantities may be parallel transported to $x$ along the radial geodesic for comparison. Outside the larger tube, the squared norm of $h_iw$ is at most
$$
 \int_{\rm outside}P_i|w|^2\,d\mu
             = \int |w|^2 P_i 1_{\rm outside}\,d\mu .
$$
This is exponentially small relative to $W$. To see it, restrict the last integral first to points of the smaller tube within a sufficiently small fixed radial distance of $M$. Their optimizers remain a positive distance inside the larger tube by compactness of the supported base patch and continuity. The conditional tail outside it is exponentially small by the angular density. On the rest of the support $V$ is bounded below by a positive constant. This also covers transitions into the support from configurations with small staples.

## 3. Cancel the quadratic fluctuation before projecting

Let $w_0$ be a smooth compact tube extension of $-\operatorname{tr}K$ constant on short normal rays with a radial cutoff. By (4), $\|H w_0\|/\sqrt W=O_n(\beta^{-1/2})$. The TC234 drift cancellation and $g=Br+O_n(|r|^2)$ give
$$
 \langle g,\nabla u_*\rangle
    =\langle Br,U r\rangle+O_n(|r|^3).
$$
Thus, locally where the cutoff is one,
$$
 6\beta Hu_*
 = \beta\langle Br,Ur\rangle-\tfrac{\beta}{12}\langle Br,YBr\rangle
    -\tfrac12\operatorname{tr}(K+U)
    +O_n(\beta|r|^3+|r|+\beta^{-1/2}).
$$
By (3) the two quadratic terms cancel identically. Integrate the remainder using TC234 §2 and the tails above. Because $\|H\|_{\rm op}\le4n^4$ this yields
$$
 \frac{\|6\beta Hu_*-w_0\|}{\sqrt W}=O_n(\beta^{-1/2}),\qquad
 \frac{\|H^2u_*\|}{\sqrt W}=O_n(\beta^{-3/2}).                       \tag{5}
$$
Also $\|Au_n-w_0\|/\sqrt W=O_n(\beta^{-1/2})$ by TC234. Pair (5) with $u_*$ and use $\langle u_n,Au_n\rangle=W$, $\|u_n\|/\sqrt W=O_n(1)$ and the bound on $u_*-u_n$. It follows that $6\beta D(u_*)/W\to1$. The link bound $h_i u_*=O_n(|r|+\beta^{-1})$ in (4) and $6-s_i=O_n(|r|^2)$ give $\mathcal F(u_*)/W=O_n(\beta^{-2})$.

Now take $f=1_{[0,t]}(H)u_*$, invariant since conditioning commutes with the free gauge action. By (5),
$$
    \frac{\|f-u_*\|}{\sqrt W}=O_n(\beta^{-3/2}t^{-2}),\qquad
    \frac{\|H(f-u_*)\|}{\sqrt W}=O_n(\beta^{-3/2}t^{-1}).             \tag{6}
$$
The first error squared is $o_n(\beta^{-1})$. Thus $D(f-u_*)/W=o_n(\beta^{-1})$ by boundedness of $H$ and $\mathcal F(f-u_*)\le6 D(f-u_*)$. This proves the energy and deficit assertions in (1). Furthermore
$$
 \lim_{\beta\to\infty}\frac{6\beta\|Hf\|^2}{D(f)}
   =\lim_{\beta\to\infty}\frac{\|Au_n\|^2}{W}=O(n^{-2})
$$
by (5), (6) and TC234 (4). Consequently a fixed positive fraction of the update energy already lies below $C/(6\beta n^2)$ for sufficiently large constant $C$ in these limits, by Markov's inequality on the energy-weighted spectral measure. The cancellation statement (2) uses the wider specified projection through $t$.

## 4. Retain the full derivative after the resolvent

By the spectral theorem and Bochner identity, using $\|B\|_{\rm op}\le24$, for any scalar $e$,
$$
 \begin{aligned}
 \|\nabla R_be\|^2&\le b\|e\|^2/4,\quad \|A R_be\|^2\le b^2\|e\|^2,\\
 \|\nabla^2R_be\|^2&\le(b^2+6\beta b)\|e\|^2.
 \end{aligned}
$$
Apply these to $e=f-u_n$. By (6) and the quadratic correction the squared costs divided by $W$ are
$$
 O_n\left(\beta b\,[\beta^{-2}+\beta^{-3}t^{-4}]\right)
      =O_n(m^{-1/2}+m^{-5/2}) .
$$
For $e'=(1-R_b)u_n$ the spectral multipliers instead give
$$
 \|\nabla e'\|^2\le b^{-2}\|\nabla Au_n\|^2,\qquad
 \|Ae'\|^2\le(4b)^{-1}\|\nabla Au_n\|^2 .
$$
Here $\|\nabla Au_n\|^2/W=O_n(1)$. In the TC234 tube the smooth drift $\langle\nabla V,\nabla u_n\rangle$ vanishes to third order in the normal coordinate at every base point, so its full first derivative is $O_n(|r|^2)$. The remaining third derivatives of $u_n$ are bounded at fixed $n$, and the cutoff errors are exponentially small. Another application of Bochner suffices since $\beta/b^2\to0$. This finishes (1) and (2).

**Scale obstruction.** The small difference between the two scalars in (6) is used against a second derivative cost of size $\beta b$. Even ignoring all dependence on the side, the high-frequency error estimate spends $m^{15/2}/\beta$. At logarithmic running this bound does not tend to zero, and the tube estimates have no stated uniformity as $n$ grows. Thus these controls block a strict surplus from scale-free use of the local identities, low projection and resolvent alone. They neither realize the physical limit nor refute an estimate using its scale relation. No transfer, vacuum or total matching assertion follows.

**Verification.** [Finite checks](toron234b.py) probe (3) on a Wilson background, the conditional expansion and failures from omitting the discrete correction or changing its sign. The argument uses TC234's sources and [RG233](resolvent233.md)'s conditional framework. Same-family derivation only.
