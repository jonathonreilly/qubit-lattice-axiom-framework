# BK316. A volume cost for zeros of one Wilson trace

31 December 2026 UTC. Same-lineage working argument with [finite checks](bulk316.py). Use [WT315 §§1–2](wilson315.md) and the bounded-source estimate of [VA316 §2](vacuum316.md#2-counting-zeros-with-sharp-annular-boundaries). These bounds concern the ordinary trace before subtracting any common zeros. They give no physical spectral upper or lower on their own.

Let $V=bs^3$ on a periodic Wilson SU(2) torus of spatial side $s$ and time period $b$. Take independent probability Haar links, $X_p=\operatorname{Tr}U_p/2$ on each positive face and
$$
 Z(z)=e^{6Vz} D_b(z)=E\exp\big(z\textstyle\sum_p X_p\big).
$$
It has exactly the zeros of the raw integral, counted with multiplicity, and $\log|Z(z)|\le6V|\Re z|$. For the mapped tests write
$$
 k=4H/\pi,\quad f(w)=k\operatorname{arctanh}(tw),\quad
 t=\tanh((\beta+\Delta)/k),\quad q=\tanh(\beta/k)/t
$$
with $H,\beta,\Delta>0$. Count zeros of $Z(f(w))$ in $|w|<1$ by $N_b$ and sum their weights $\log|(1-qw)/(q-w)|$ by $J_b$.

## 1. The first closed surface

For **all** $s,b\ge5$,
$$
 V^{-1}\log Z(z)=\tfrac34 z^2-\tfrac1{64}z^4+\tfrac7{1536}z^6+O_{s,b}(z^7).       \tag{1}
$$
A link occurring in just one distinct face integrates its entire power to the Haar moment of that face, independently of the other links. Peel such faces successively in each joint moment. Up to total degree six the only possible nonempty remainder is the six faces of one elementary cube, each once.

Indeed every remaining face needs four distinct neighbors sharing edges since two distinct faces share at most one edge. Pick a face $P$ and neighbors $A,B,C,D$ across its four edges in cyclic order. Opposite neighbors have disjoint vertices since all periods are at least five. Thus a sixth face is necessary and each neighbor must share edges with both consecutive neighbors, $P$ and the sixth face. At a corner of $P$, the two consecutive neighbors can share an edge only by extending in the same signed direction transverse to $P$. This follows by listing the extensions of each edge, either outward in the plane or along a transverse axis. All four extensions therefore coincide in direction. The sixth face has to close the four opposite edges.

Orient the cube coherently, permissible since traces are real. Each link is used once in each direction. Fundamental Haar orthogonality identifies the two indices at each end of that edge with factor $1/2$, leaving one free index per vertex. The product moment is $2^{8-12-6}=2^{-10}$ including half traces. There are $4V$ such cubes. Thus through degree six $Z$ is the product of the $6V$ single-face moment generating functions plus $4V2^{-10}z^6$. The same additive correction applies to its log. The one-face density $(2/\pi)\sqrt{1-x^2}$ on $[-1,1]$ gives moments $1/4,1/8,5/64$ of orders two, four and six. The sixth cumulant is $5/64-15/32+30/64=5/64$, yielding $6(5/64)/6!+4/1024=7/1536$.

## 2. A fixed width

For every fixed $H\ge9\pi/8$ and all sufficiently large $\beta$, uniformly in $s,b\ge5$ and $\Delta>0$,
$$
              N_b\ge c_H V,\qquad J_b\ge c_H(1-q)V .                 \tag{2}
$$
In fact the zeros needed lie in a fixed smaller disk $|w|<r_H<1$.

Here is a Fourier estimate. Let $L$ be holomorphic near $|w|\le r$, $L(0)=1$, with no zeros on the boundary, and $\log|L(re^{i\theta})|\le M(\theta)$. Divide by the radius-$r$ Blaschke factors for all interior zeros $a$, taking a holomorphic log $h$ of the quotient. Then $\Re h(0)=\sum_a\log(r/|a|)\ge0$. Write $E_\theta$ for uniform angular mean. Fourier extraction and nonnegativity of $M-\Re h$ give
$$
 r^6\Re[w^6]h=2 E_\theta[(\Re h)\cos 6\theta]
   \le 2E_\theta[M(1+\cos6\theta)].
$$
Each factor contributes $(-a^{-6}+(\bar a/r^2)^6)/6$ to the local log coefficient, of modulus at most $1/(3|a|^6)$. If the radii of all zeros are bounded below by a fixed $r_0>0$, a positive excess of $r^6\Re[w^6]\log L$ over the right side of order $V$ thus forces at least a constant times $V$ zeros.

For instance in the coupling variable $L=Z$, $M=6Vr|\cos\theta|$, the upper is $6Vr(4/\pi+4/(35\pi))$. The uniform disk at zero is given by the bounded-degree face argument of WT315 §2 on periodic integrals. Consequently every disk centered at zero of radius
$$
 R>\left[6(4/\pi+4/(35\pi))\,1536/7\right]^{1/5}
$$
contains at least $c_R V$ zeros, using a slightly smaller circle if needed.

For (2) take $L=Z\circ f$. Its zero radii are uniformly bounded below at fixed $k$ since $|f(w)|\le k\operatorname{arctanh}|w|$. By (1) the sixth log coefficient before removing zeros, divided by $V$ and multiplied by $r^6$, is
$$
 (rt)^6(23k^2/60-k^4/48+7k^6/1536).
$$
Use $M=6Vk|\Re\operatorname{arctanh}(rt e^{i\theta})|$. As $rt\uparrow1$, the Fourier upper divided by $V$ increases to
$$
 12k E_\theta[(1+\cos6\theta)|\Re\operatorname{arctanh}(e^{i\theta})|]
 =12k(2G+13/45)/\pi,
 \qquad G=\sum_{n\ge0}(-1)^n/(2n+1)^2 .
$$
Indeed the absolute real part increases pointwise by the logarithm formula. On the first quadrant its limit is $\frac12\log\cot(\theta/2)$. The integral of $\log\cot(\theta/2)$ there is $2G$ by substituting $x=\tan(\theta/2)$ and integrating the geometric series for $1/(1+x^2)$ against $-2\log x$. With the cosine inserted the integral is $\int_0^{\pi/2}\sin(6\theta)/(6\sin\theta)\,d\theta=13/45$ by parts.

After division by $k$, the limiting coefficient $23k/60-k^3/48+7k^5/1536$ is increasing for $k\ge9/2$ and already strictly exceeds the upper there by $G<0.92$ from the first nine alternating terms and $\pi>3.14$. Choose $r$ in a fixed interval close to one avoiding boundary zeros and take $t$ sufficiently close to one. The excess persists uniformly. Finally
$$
 \log\left|\frac{1-qw}{q-w}\right|
 \ge \frac{(1-q^2)(1-|w|^2)}{2|1-qw|^2}
$$
by $-\log(1-x)\ge x$. This proves (2). In particular the raw condition $\liminf_b J_b/b\le(2-\eta)\log(1/q)$ with fixed $\eta>0$ fails for these widths at large $\beta$ and large sides, since $q\to1$. No estimate on the difference of zero costs in [SW316 (2)](switch316.md) follows.

## 3. Growing width

For **even** $s\ge 6$ and any integer period $b\ge2$, uniformly as $R\to\infty$,
$$
 \frac{\#\{Z(z)=0:|z|<R\}}{VR}\longrightarrow\frac{12}{\pi}.                   \tag{3}
$$
The same statement holds for closed disks. Index directions with time last. Multiplying each direction-$j$ link at $x$ by $(-1)^{\sum_{i<j}x_i}$ flips every face, since every earlier axis has even period. This preserves Haar and makes $Z$ even. Thus in VA316 §2 use the reading $|\sum_p X_p|/(6V)\in[0,1]$, volume parameter $6V$ and tilt $R$. The associated entire source is exactly $Z$. Its deficit satisfies
$$
 0\le D=1-\frac{\log Z(R)}{6VR}\le C\frac{\log R}{R}.
$$
Indeed restricting the $4V$ links to Haar balls of round radius $R^{-1/2}$ about identity costs at most $C V\log R$ in negative log probability and ensures $X_p\ge1-8/R$ as in SW316 §2.

By VA316 (2), $\lambda_R=(6VR)^{-1}\sum_{Z(a)=0}\delta_{a/R}$ therefore tends against compactly supported smooth tests to $\pi^{-1}dy$ on the imaginary axis. Smooth upper and lower approximations to the unit disk prove (3) since its boundary has zero limiting measure. Constants for each fixed test are uniform in the finite sizes. This use of VA316 requires no vacuum hypothesis.

One can also retain a rate using the sharp annular part of VA316 §2. For $L\ge2$ that estimate and the same deficit bound give
$$
 \#\{L\le |z|<2L: Z(z)=0\}=12VL/\pi+O(V\sqrt{L\log L}).
$$
Sum over $L=R/2,R/4,\ldots$ down to the last $L\ge2$. The remaining bounded disk has $O(V)$ zeros by Jensen at zero on radius eight. The errors sum geometrically after bounding $\log L$ by $\log R$, so (3) has error $O(\sqrt{(\log R)/R})$. The endpoint variants follow in the same way.

For $H\to\infty$ and $t\to1$, the mapped image contains $|z|<k\arctan t\sim H$ since $|\tanh(z/k)|\le\tan(|z|/k)$ there by the Taylor series with absolute coefficients. The inverse is $w=\tanh(z/k)/t$ on this disk. Consequently
$$
 \liminf \frac{N_b}{VH}\ge\frac{12}{\pi},\qquad
 \liminf \frac{J_b}{(1-q)VH}\ge\frac{24}{\pi^2}
 \quad\text{if additionally }q\to1 .                              \tag{4}
$$
For the second bound use $R=H$ and restrict first to $|z/H|\le r<1$. The inverse images stay in a fixed subdisk. The weight divided by $1-q$ converges uniformly there to $(1-|w|^2)/|1-w|^2$ evaluated at $w=\tanh(\pi z/(4H))$. On $z/H=iy$ this equals $\cos(\pi y/2)$. Integrate against the limiting measure and let $r\uparrow1$, giving $(6/\pi)\int_{-1}^1\cos(\pi y/2)\,dy=24/\pi^2$. For example $k=2\beta/\log s$, $\Delta=\beta/\log s$ with $s\to\infty$ even and $\beta/\log s\to\infty$ satisfy these conditions.

**Scope.** The volume lower obstructs an unsubtracted ordinary-trace test in these domains, including at fixed width where (2) applies. Smaller fixed widths and cancellation against other traces require separate estimates. The finite checks concern geometry and coefficients, with no empirical input or independent verification.
