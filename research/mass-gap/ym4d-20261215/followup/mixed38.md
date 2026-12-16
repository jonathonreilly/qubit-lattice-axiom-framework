# MX38. Different time scales in a charged triangle

16 December 2026 UTC. Losscheck38 and lead37, OpenAI GPT-6.3 Astra at max. Working proof. The input is the normalized transfer and real center characters of [AR38 §1](artin38.md). The control has no gauge action.

## 1. Mixed bound

Let $\alpha,\eta$ be two characters with $0<d_\eta\le d_\alpha\ll\Gamma$, where $\ll$ here means at most a sufficiently small absolute multiple. Then
$$
 d_{\alpha\eta}\le d_\alpha+d_\eta
 \exp\left(C\frac{d_\alpha}{\Gamma}\log\frac{\Gamma}{d_\eta}\right).       \tag{1}
$$
If the exponent tends to zero this bounds the triangle error by $O((d_\alpha d_\eta/\Gamma)\log(\Gamma/d_\eta))$. The larger individual error in AR38 (4) need not be paid. No lower bound on $d_\eta/d_\alpha$ is required.

Use $k=\lceil1/\Gamma\rceil$, $Q=P^k$, $x=1-(1-d_\alpha)^k$, $y=1-(1-d_\eta)^k$. Take unit real first eigenvectors $f,h$ in these characters. Put $u$ equal to $h$ clipped to $[-1,1]$, which preserves its character. For $\mathcal E(v)=\langle v,(I-Q)v\rangle$ one has $\mathcal E(u)\le y$, and $\pi(1-u^2)\le 2\pi\big||h|-1\big|=O(y\log(e/y))$ by the individual median bound and its integrated tail in AR38 §2. Also $\||f|-1\|^2=O(x)$ by neutral contraction. Thus
$$
 \|fu\|^2\ge1-C(x+y\log(e/y)).
$$
By reversibility and the eigenvector equation, at $Q$ endpoints $X,Y$,
$$
 \mathcal E(fu)=x\|fu\|^2+\tfrac12\mathbb E[f(X)f(Y)(u(X)-u(Y))^2]
 \le x\|fu\|^2+\pi(|f|^2 w)
$$
where $w=\tfrac12\mathbb E[(u(X)-u(Y))^2\mid X]$, $0\le w\le2$, $\pi w\le y$. Since $g=|f|$ is neutral and $Qg\ge(1-x)g$, at $l=\lceil 2\log(1/y)\rceil$,
$$
 \|\sqrt w\,g\|\le(1-x)^{-l}\|\sqrt w\,Q^l g\|
 \le (1-x)^{-l}(\sqrt y+\sqrt2\,y^2).
$$
This uses norm contraction at most $e^{-l}$ on centered neutral vectors. Testing $fu$ in the product character and absorbing the normalization cost gives $1-(1-d_{\alpha\eta})^k\le x+y\exp(Cx\log(1/y))$. The second term is $y^{1-Cx}\le x^{1-Cx}=O(x)$. The inverse function $v\mapsto1-(1-v)^{1/k}$ has derivative at most $(1+O(x))/k$ here. Use $y/k\le d_\eta$, $x\le2d_\alpha/\Gamma$, $y\ge d_\eta/(2\Gamma)$ and enlarge $C$. This proves (1). If a zero loss is allowed, then $|h|=1$ by the neutral gap and $h$ is preserved almost surely across a step. Multiplication by $h$ commutes with $P$ and gives $d_{\alpha\eta}=d_\alpha$ exactly.

## 2. Why the amplification can be necessary

Take the two-arm example of AR38 §4 with unequal lengths $M\le N$, both large, and tip masses $p=\pi_0 2^{-M}$ and $q=\pi_0 2^{-N}$. Use unscaled nonnegative generator eigenvalues $x,y,E$ for the first tip, second tip and both. Here these letters are independent of §1. Then
$$
                       E-x\ge y\exp(c x N).                        \tag{2}
$$
The discrete losses equal these values divided by ten. In particular a bound by a constant times the smaller loss cannot hold uniformly just from symmetry, neutral mixing and reversibility.

Use the symmetric orthonormal matrix coordinates for the neutral generator $L_0$. Write $R(z)$ for its reduced resolvent on the constants' complement, zero on constants. Let $A(z)=1+R_{aa}(z)$, $B(z)=1+R_{bb}(z)$ and $C(z)=R_{ab}(z)$ at the tips. The proof by weighted paths in AR38 gives a uniform neutral gap, so these are bounded with bounded derivatives near zero. By the one-potential equation $x=p/A(x)$, $y=q/B(y)$, and $x\le E\le p+q$. In particular $x\asymp p$, $y\asymp q$. More precisely $A(0)=2+O(Mp)$ and $B(0)=2+O(Nq)$. For the first identity use the zero-mean solution of the centered tip indicator on each arm. The edge from depth $i$ to depth $i+1$ has conductance $C_i=\pi_0 2^{-i}$ and mass beyond it $b_i=C_i-p_{\rm tip}$, where $p_{\rm tip}$ is the mass of that arm's endpoint. The solution increments outwards are $p(1-b_i)/C_i$ on the first arm and $-pb_i/C_i$ on the second. Subtracting its mean gives $R_{aa}(0)=p\sum_{\rm first}(1-b_i)^2/C_i+p\sum_{\rm second} b_i^2/C_i$, whose leading term is $1-2^{-M}$. Exchange the arms for the other identity. Thus $x\ge y$ for large $M$, with equality for equal lengths.

Let $\lambda_i$ be all positive eigenvalues of $L_0$. The off-diagonal inverse entry between the two tips of the tridiagonal path has constant cofactor. The pole at zero of the full inverse has coefficient $-\sqrt{pq}$ in this entry. Hence
$$
 C(z)=-\sqrt{pq}\,\frac{\Phi(z)-1}{z},\qquad
 \Phi(z)=\prod_i(1-z/\lambda_i)^{-1}.
$$
Projecting the two-tip eigenvector equation at mean one gives $E=v^t T^{-1}v$ with $v=(\sqrt p,\sqrt q)^t$ and $T$ having diagonal $A(E),B(E)$ and off-diagonal $C(E)$. This follows by restricting the reduced-resolvent equation for the eigenvector to the tips. The matrix is positive definite since the reduced resolvent is positive at this parameter. Schur complementation gives
$$
 E=\frac p{A(E)}+
 q\frac{[1+p(\Phi(E)-1)/(E A(E))]^2}{B(E)-C(E)^2/A(E)} .
$$
Now $|p/A(E)-x|\le C p(E-x)$, $B(E)\le B(y)+O(x)$ and $p/(E A(E))\ge c_0>0$. With $0<c_0\le1$, the last square is at least $\Phi(E)^{2c_0}$ by weighted arithmetic-geometric mean. Since the exit rates are at most three, $\lambda_i\le6$ and $\Phi(E)\ge\exp((M+N)E/6)$. Therefore $E-x\ge y(1-O(x))\exp(c_0(M+N)E/3)$, proving (2) for large $M,N$ after reducing the constant. This accounts also for the logarithm when $M=N$.

[Sturm bisection](mixed38.py) and [log](MIXED38.txt) test the unequal-arm effect with high-precision arithmetic. The needed Wilson input remains actual loss estimates sufficiently precise to resolve such a mixed difference.
