# AS191. Removing high angular frequencies on the active link

26 December 2026 UTC. Working estimate on the **ordinary** Wilson circles of [SC191](scales191.md). Use the packets of [RC190 (2)](relative190.md), with RC190's original $K\ge\beta(1+L)$, one orientation and at most $N\ge1$ translated marks, $\sum c_i^2\le1$. The field can read the entire row, with no derivative restriction beyond smoothness. There is an absolute constant such that
$$
 \boxed{\quad E|Y|^2\le C\left({1\over s}+{\log(2+\beta)\over\sqrt\beta}
                       +\sqrt{\log(2+\beta N)\over\beta}\right).\quad}   \tag{1}
$$
Thus at $\beta,s\to\infty$ with $\log N=o(\beta)$ **every** original packet vanishes in raw and reflected norm, including the large-divergence case in [CO191](colour191.md). There is no constraint on temporal or spatial volume other than the stated torus hypotheses. The estimate uses the number of marks, including their times, rather than the number of links read by a mark. It does not suppress a general packet at $\log N\asymp\beta$, or apply with the reduced cost in [GD191](geodesic191.md).

## 1. One-link smoothing

For $2\le k\le\beta$ even and integral, write on the circle with probability Haar
$$
 F_n(t)={1\over n}\left|\sum_{m=0}^{n-1}e^{imt}\right|^2,\quad
 V_n=2F_{2n}-F_n,\qquad Q_k=2V_k-V_{2k}.
$$
Use right multiplication $X_e\mapsto X_e\exp(tA)$, averaged over unit imaginary quaternions $A$ with uniform probability and over $t$ with signed weight $Q_k(t)$. Denote the resulting convolution, applied to the frame coefficients, by $P_k$. The direction average is central, so covariance is preserved also when gauge transformations act on the right. Then
$$
 \|P_k W\|_\infty\le9,\qquad
 \|\partial_l P_k W\|_\infty\le9d_l,\qquad
 \|\partial_e P_k W\|_\infty\le C k .                                 \tag{2}
$$
The first two follow by isometry and $\|Q_k\|_1\le9$. For the last, the density on the unit 3-sphere relative to Haar is $Q_k(t)/(2\sin^2 t)$, $0<t<\pi$. This follows from the evenness of the kernel and the radial Haar density $2\sin^2 t/\pi$. It extends smoothly since $Q_k$ vanishes at both endpoints, is even about both, and is a trigonometric polynomial. Indeed $V_n(0)=3n$ and $F_n(\pi)=0$ for even $n$. The integral of the norm of the Haar density gradient is bounded by
$$
           C\int_0^\pi(|Q_k'|+|Q_k|/\sin t)\,dt\le C k.
$$
For the derivative, differentiate the squared sum in $F_n$ and use Cauchy and orthogonality. For the second term use the $L^1$ bound off the two endpoint intervals of length $1/k$ and $|Q_k(t)|\le C k^3\operatorname{dist}(t,\{0,\pi\})^2$ on them by its Fourier coefficients. Differentiating the convolution kernel proves (2).

For the unsmoothed remainder $U=W-P_kW$ and the outgoing minus incoming bare step score $R_i$ at the active link $i$, **conditionally on every other spacetime link**,
$$
                |E[U_i\cdot R_i\mid X_{\ne i}]|
                        \le C\beta^4\exp(-c k^2/\beta).                 \tag{3}
$$
Here and below subscripts on $U$ and $W$ translate the formula to the marked position and time. To prove (3), the one-link conditional law has density $f(x)=\exp(h\cdot x)/Z$, $x\in S^3$, $|h|\le6\beta$. It has maximum at most $C\beta^{3/2}$ by integrating on a cap of radius $\beta^{-1/2}$ about a maximum. The frame coefficients of $R_i$ are linear functions of $x$ with norm bounded by $C\beta$ because the spatial halves cancel and each incident temporal plaquette is linear there.

For each fixed $x,A$, the function $g(t)=(fR_i)(x\exp(tA))$ extends to an entire periodic vector. At imaginary displacement $|a|\le1$ its norm is at most $C\beta^{5/2}\exp(C_0\beta a^2)$. Indeed the real part of the rotated quaternion acquires the factor $\cosh a$ in the real four-dimensional coordinates. Shift the Fourier integral in the decaying direction by $|a|=c_0 k/\beta$, choosing a sufficiently small absolute $c_0$. The sum of absolute Fourier coefficients at $|m|>k$ is at most $C\beta^{7/2}e^{-c k^2/\beta}$ by a geometric series. Now $\widehat F_n(m)=(1-|m|/n)_+$, so $\widehat Q_k(m)=1$ for $|m|\le k$. The same Fourier tail bound up to an absolute factor therefore applies to $(I-P_k)(fR_i)$ in supremum norm. Transfer this symmetric convolution from $W$ to $fR_i$ under Haar to get (3).

## 2. Keep the other mark in the estimate

Write $Z_i=U_i\cdot R_i$. We have
$$
 E\left|\sum_i c_i Z_i\right|^2
       \le C\big(\beta+\sqrt\beta L+N\beta^5 e^{-c k^2/\beta}\big).     \tag{4}
$$
By [UT188i (2)](uniform188i.md), $\|R_i\|_4\le C\sqrt\beta$ uniformly. The self pairs and pairs one time step apart at the same spatial link cost $C\beta$ in total by bounded degree and $2|ab|\le a^2+b^2$. For any other ordered pair $i,j$, $R_j$ does not use $X_i$. The multiplier $U_j$ can use $X_i$ only if the marks have the same time. In that case, replace this input in $U_j$ alone by the product of the other three links of one spatial plaquette incident to $i$, oriented to predict $X_i$. Denote the resulting mark by $Z_j^{(i)}$. It is independent of the **coordinate** $X_i$ as a function, with no assertion about statistical independence. The chord difference between that staple and $X_i$ has second norm at most $C/\sqrt\beta$ by UT188i, and geodesic distance costs at most $\pi/2$ times chord. Thus for same-time pairs
$$
            |E[Z_i(Z_j-Z_j^{(i)})]|\le C\sqrt\beta\,d_{e+i-j}
$$
using (2) and Hölder with exponents $4,4,2$, where $i-j$ denotes the spatial offset. For different times use $Z_j^{(i)}=Z_j$. The errors sum to at most $C\sqrt\beta L$ since for each offset the sum of absolute coefficient products is at most one. The remaining pairs cost at most $C\beta^5 e^{-c k^2/\beta}$ each before coefficient weights, by (3) and $|Z_j^{(i)}|\le C\beta$. Use $(\sum |c_i|)^2\le N$. This proves (4). Applying (3) directly against an unchanged same-time mark would omit the derivative cost.

## 3. The low frequencies and the limit

For $P_kW/9$, (2) gives derivative sum at most $L$ and active divergence of second norm $D'\le C\min(k,1+L)$. Apply the optimized unnormalized estimate following [CO191 (3)–(4)](colour191.md) to this field. Keep the original denominator $K$ when restoring the factor nine. The low-frequency contribution to the normalized second moment is at most
$$
 C{\beta+(D')^2+L(\sqrt\beta+D')\over\beta(1+L)}
          \le C\left({1\over1+L}+{1\over\sqrt\beta}+{k\over\beta}\right).
$$
For a sufficiently large absolute $A$, choose $k$ by rounding $A\sqrt{\beta\log(2+\beta N)}$ up to the next even integer. If this exceeds $\beta$, (1) follows from the uniform raw estimate in RC190 (2) by increasing its constant. Otherwise (4) divided by $K$ costs $O(\beta^{-1/2})$. Add the last display and use Cauchy on the two parts. For $L\ge\sqrt\beta$ this proves (1). For $L<\sqrt\beta$, SC191 (5) suffices directly since $L_2^2\le L^2$. All these estimates are on the original circle before any limit.

The **number** $N$ enters at only one place, through the sum of the conditional means against the other frozen marks in (4). To reach a scale with positive $\liminf \log N/\beta$ one must still control that sum or change the test. A unit raw norm alone does not show a positive separated return. The [finite control](smooth191.py) tests the kernel, its endpoint cancellation and the transfer to a one-link tilt. No independent verification or matching is claimed.
