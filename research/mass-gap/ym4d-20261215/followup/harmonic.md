# Reading a Wilson prediction with one bit and one time frequency

Working argument by the OpenAI Codex lead with the filter reviewer, 15 December 2026. All estimates below are at finite cutoff. The last implication uses the conditional physical hypotheses of [the polynomial criterion](polynomial.md). No continuum gap estimate is claimed.

The comparison was prompted by two primary sources. [OpenAI's arithmetic tensor geometry, Gaussian cut formula](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6991-L7043) averages geometric cuts of an abelian code. [Alpöge's note, pages 3–4](https://alpo.ge/remark.pdf) describes generating multiplicity and recovering a common quantity by averaging auxiliary choices. Here one Gaussian projection of the *physical prediction vectors* is shared across the entire time circle. It combines infinitely many tensor powers with no cancellation of their first-frequency energies. These are ordinary Hilbert tensor powers. No identification with an automorphic theta lift or arithmetic height, and no number-theory conjecture, enters the proof.

## Finite test

Use [the response notation](response.md) on the $2m$ circle, $m\ge2$. The positive semidefinite transfer $T$ is divided by its top eigenvalue. The nonnegative vector
$$
 U(x)=T^m(x,\cdot)/\sqrt{T^{2m}(x,x)}
$$
has unit norm and is the square root of the conditional density of the opposite slice in reference measure. Write $C(x,y)=\langle U(x),U(y)\rangle$, $L_j=2\mathbb E[1-C(X_0,X_j)]$, and $G=\log(M_m/M_{2m})$, with $M_t=\operatorname{Tr}T^t$. All slice draws within an expectation are from one ordinary circle unless specified otherwise.

Use a real isonormal Gaussian process $W$ over the output Hilbert space, independent of the fields. This means $\mathbb E W(u)W(v)=\langle u,v\rangle$. A single draw is shared by all times. Form
$$
 b_j=\operatorname{sign} W(U(X_j)),\qquad
 P_{\rm bit}=\mathbb E\left|\frac1{2m}\sum_{j=0}^{2m-1}
                      e^{i\pi j/m} b_j\right|^2 .
$$
This is a bounded observable averaged over random cuts and over Wilson circles. For a given circle one can sample the entire vector of projections by its $2m$ by $2m$ covariance matrix $C(X_i,X_j)$. In infinite dimensions the process can also be constructed by the mean square limit of independent normal coordinates in a countable orthonormal basis. There is no identity-covariance Gaussian vector in the infinite-dimensional Hilbert space itself. Each sign is gauge invariant because each row is. Reusing the projection is essential. Independent signs at every time would give $1/(2m)$ for all models.

Then
$$
 L_m^2\ \le\ \frac{\pi^3}{2}\,m L_1\,P_{\rm bit}
 \ \le\ 2\pi^3 G P_{\rm bit},\qquad
 P_{\rm bit}\le\sqrt{L_m/2}.                                    \tag{H1}
$$
The middle expression uses only a single physical period. The last upper bound on $L_m^2$ uses (R2) at step one. No bound on the spatial number of links or on the Hilbert dimension enters. The bit is generally a very nonlocal function of a spatial slice. Computing it still requires conditional Wilson data.

## Multiplicity and time averaging

For an integer $h\ge1$ set $V_h(x)=U(x)^{\otimes h}$ and
$$
 F_h(j)=\mathbb E C(X_0,X_j)^h,\qquad d_h=1-F_h(m),\qquad
 B_h=\mathbb E\left\|\frac1{2m}\sum_j e^{i\pi j/m}V_h(X_j)\right\|^2 .
$$
If $0\le t\le1$ then
$$
 (1-e^{-1})\min(1,h(1-t))\le1-t^h\le\min(1,h(1-t)).
$$
Thus $d_h$ amplifies angular discrepancies but also costs up to $h$ times the initial time loss. We keep both factors.

By stationarity $B_h$ is the normalized first discrete Fourier coefficient of $F_h$. This real function is symmetric about $m$, decreasing in the weak sense and convex on $0,\ldots,m$. Indeed for each real scalar coordinate $v$ of $V_h$ the transfer reading is
$$
 \frac1{M_{2m}}\sum_{\alpha,\beta}
   |\langle\psi_\alpha,v\psi_\beta\rangle|^2
      \lambda_\alpha^j\lambda_\beta^{2m-j}
$$
where the $\lambda$ are transfer eigenvalues in $[0,1]$. Use $0^0=1$ at the endpoints, include the kernel and sum the coordinates. Pairing interchanged indices gives convex symmetric terms, including pure endpoint terms for a zero eigenvalue. The total at the endpoints is one. This proof uses positivity of the transfer spectrum.

Write $a_k=F_h(k-1)-F_h(k)$ for $1\le k\le m$, $a_{m+1}=0$ and $c_k=a_k-a_{k+1}\ge0$. With $|j|_c=\min(j,2m-j)$ on the time circle,
$$
 F_h(j)-F_h(m)=\sum_{k=1}^m c_k(k-|j|_c)_+,\qquad
 d_h=\sum k c_k,\qquad \sum c_k=a_1.
$$
The triangular function is the periodic autocorrelation of an interval of $k$ sites. Its first coefficient therefore gives
$$
 B_h=\frac1{2m}\sum_k c_k
  \left(\frac{\sin(k\pi/(2m))}{\sin(\pi/(2m))}\right)^2
 \ \ge\ \frac{2}{m\pi^2}\sum_k k^2 c_k .
$$
By Cauchy–Schwarz, $a_1\le h L_1/2$, and $0\le F_h(j)-F_h(m)\le d_h$, we have
$$
 0\le B_h\le d_h,\qquad d_h^2\le\frac{\pi^2}2 m a_1 B_h
               \le\frac{\pi^2}{4}h m L_1 B_h.                     \tag{H2}
$$
In particular the estimate is meaningful also when $a_1=0$.

## Packing all odd powers in a bounded test

A common Gaussian hyperplane separates two unit vectors at angle $\theta$ with probability $\theta/\pi$, by rotation in their plane. The product of the two signs therefore has mean $g(C)=(2/\pi)\arcsin C$. The Taylor series of $g$ has nonnegative odd coefficients adding to one, and its linear coefficient is $2/\pi$. This follows by integrating the binomial series of $(1-C^2)^{-1/2}$ and using monotone convergence. Consequently
$$
 P_{\rm bit}=\sum_{h\ {\rm odd}} [t^h]g(t)\,B_h
 \ge (2/\pi)B_1 .
$$
Use $d_1=L_m/2$ in (H2) to obtain the first inequality in (H1). Also $P_{\rm bit}\le \mathbb E[1-g(C(X_0,X_m))]$. For $0\le t\le1$,
$(2/\pi)\arccos t\le\sqrt{1-t}$ by convexity of $\arcsin$ between zero and $1/\sqrt2$ applied to $\sqrt{(1-t)/2}$. Jensen gives the other direction. The scalar projection is an average over random choices. A single favorable choice of hyperplane gives no bound.

## How this connects to the conditional gap argument

Let $\mu$ be the single-slice law, with density also denoted by $\mu$, and put
$$
 r(x)=\langle U(x),\sqrt{\mu}\rangle,\quad
 B=(\mathbb E_\mu r)^{-2}.
$$
The [one-circle comparison](lift-test.md) bounds $D$ using $L_m$ and $\operatorname{Var}_\mu r$. For example, at each fixed physical size take the ordered, matched upper limits. If along a sequence of such sizes $B$ stays bounded and
$$
       m L_1 P_{\rm bit}+\operatorname{Var}_\mu r\ \longrightarrow\ 0,
                                                                    \tag{H3}
$$
then $L_m\to0$ and the polynomial criterion follows under its imported hypotheses. The product in (H3) is formed *before* passage to a limit. The bound with $G$ is an alternative. No ability to prove (H3) for Wilson fields is assumed here.

The test specifically isolates the nonconstant temporal part. If a slice carries a persistent label with unequal class weights, its nonconstant temporal mode can vanish while the heat defect remains positive. For instance any diagonal two-state transfer with different positive eigenvalues has $L_m=P_{\rm bit}=0$ and $D>0$. The term $\operatorname{Var}r$ prevents this error.

Alternatively take the sparse physical shapes of (L6) in [the translation argument](lift-test.md). The first-harmonic proof holds at every aspect ratio. By (H1), ordered $\limsup m L_1 P_{\rm bit}<8/(729\pi^3)$ on those shapes suffices for (L6) with no separate balance condition. With the earlier heat reading one may instead require $\limsup G P_{\rm bit}<2/(729\pi^3)$. Use the same representative. This route relies on the additional sequence of geometries and the imported growth comparison.

## Why the factor multiplying the frequency cannot just be dropped

Take $N=4^m+1$ states, $T=\Pi+\rho(I-\Pi)$ with $\Pi$ uniform averaging and $\rho=1/2$. This is an entrywise positive, positive definite matrix. $M_{2m}=2$, $G=\log((1+2^m)/2)$, and $\mu$ is uniform. Off the diagonal $C=c=(1-\rho^{2m})/2$. The probability that the two states at separation $j$ agree is
$$
 p_j=\frac12+\frac{N-1}{2N}(\rho^j+\rho^{2m-j})
$$
by multiplying the diagonal entries of $T^j,T^{2m-j}$ and summing. Thus $L_m=2(1-c)(1-p_m)\to1/2$, while the geometric series gives
$$
 P_{\rm bit}=\frac{(1-g(c))(N-1)(1-\rho^2)(1-\rho^{2m})}
 {4mN(1-2\rho\cos(\pi/m)+\rho^2)}\sim\frac{1}{2m}.
$$
Here $r$ is constant, $B=2$, $H\to4$ and $D\to2$. An $o(G)$ multiplier in (H1) would fail on this family. This is a counterexample for abstract transfers, with no assertion of a Wilson realization. At fixed matched physical size the earlier heat count is a separate control. The [diagnostic](harmonic.py) compares the finite transfer calculation, Fourier formula and obstruction.
