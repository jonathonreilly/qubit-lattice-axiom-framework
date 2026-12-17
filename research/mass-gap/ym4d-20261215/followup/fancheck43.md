# FC43. Rectangle tails on an ordinary Wilson torus

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, fancheck43. Working extension of [FK36 §§1–3](fock36.md) for the spread winding argument [FW43](fan43.md). The physical trace may be large. We keep the gauge projection at all vertices except the two endpoints of one open path. No input on the normalized heat, small fields, or a continuum law.

## 1. Uniform estimate

Use the four-dimensional isotropic pure Wilson action with half trace and probability Haar, at $\beta\ge2$ on an ordinary rectangular torus of integer sides at least four. Read a direction of **even** period $N$ as transfer time. Choose an open path of $m\ge1$ distinct unoriented links in a transverse slice, $m\le\beta$, and take its copy $1\le h\le N/2$ steps later. Join corresponding endpoints by the two straight temporal sides and traverse the copy in reverse. For the resulting holonomy $U$,
$$
 \Pr\{|1-U|\ge s\}\le\min(1,C\beta^3 e^{-c\beta s^2/(mh)}),\qquad s>0,
 \qquad
 \|1-U\|_{2p}\le C\sqrt{\frac{mh}{\beta}(p+\log(2\beta))},\quad p\ge1.   \tag{1}
$$
All constants are absolute. In particular the side lengths perpendicular to the rectangle may be arbitrarily large. We use the quaternion chord. This is an upper bound on fluctuations.

## 2. A tilted link between slices

Write $T=MKM$ in temporal gauge with spatial half weights $M$ and $K(X,Y)=\exp[\beta(X\cdot Y-L)]$ for $L$ slice links, as in [WS36](strip36.md). Let $F$ be one quaternion coordinate of the open product, $r=m/\beta$. Write $P$ for the full slice gauge projection and $P_H$ for the projection averaging only the subgroup $H$ fixing the two endpoint sites, meaning the transformations there are identity. Put $T_H=TP_H$ and $T_0=TP$. Both are positive symmetric transfer operators with positive kernels. The real function $F$ is $H$-invariant.

For every real $\lambda$ there are two real Hilbert space features $v_\pm(X)$ satisfying pointwise
$$
 \begin{split}
 \langle v_+(X),v_-(Y)\rangle
 &\ge T_H(X,Y)e^{\lambda(F(Y)-F(X))-C_1 r\lambda^2},\\
 0\le\langle v_\pm(X),v_\pm(Y)\rangle
 &\le T_H(X,Y)e^{C_1 r\lambda^2}.                               \tag{2}
 \end{split}
$$
First use $K$ instead of $T_H$. In [FK36 (3)–(4)](fock36.md) set $b=(1+4/\beta)^m-1\asymp r$, $J=\max(1,\lfloor\delta/r\rfloor)$ for the small absolute $\delta$ there, and $s=\lambda/(2J)$. For $|s|\le1/(4\sqrt{1+b})$ use the Gram features obtained by applying the frozen rules
$$
 q_{\pm,X}(z)=\left(\frac{1\pm s F(z)}{1\pm s F(X)}\right)^J
$$
to the ambient derivative of the exponential feature, exactly as in FK36. Before integration the equal-sign endpoint factors cancel. The opposite-sign factors multiply to the exponential of
$$
 2J(\operatorname{arctanh}(s F(Y))-\operatorname{arctanh}(s F(X))).
$$
Its exponent differs from $\lambda(F(Y)-F(X))$ by at most $C J|s|^3\le C r\lambda^2$, using $J^{-1}\le C r$. In both cases the remaining normalized contraction sum is positive with absolute log at most $C J^2s^2b\le C r\lambda^2$ by FK36 (4). For excluded $s$ one has $|\lambda|\ge c/r$ since $r\le1$. Use the ordinary feature of $K$ for both signs and $|F|\le1$. This proves the two bounds for $K$.

Average each feature over $H$ separately and multiply it by its own $M$. The double Haar average of $K$ is $KP_H$ by simultaneous gauge invariance. All endpoint factors in (2) are unaffected. This proves (2), including nonnegativity of the diagonal pairings at *different* configurations. The feature need not have a controlled norm independent of volume.

## 3. Reflection of a whole circle

For arbitrary real parameters $\lambda_j$ on the links of the $N$-circle, put
$$
 W(\lambda)=\int\prod_{j\bmod N}
 T_H(X_j,X_{j+1})
 \exp\big(\lambda_j(F(X_{j+1})-F(X_j))\big)\prod_j dX_j .
$$
We claim
$$
 W(\lambda)\le \operatorname{Tr}(T_H^N)
              \exp(C_2 r\textstyle\sum_j\lambda_j^2).              \tag{3}
$$
Fix the finite alphabet consisting of $0$ and both signs of the given parameters. Maximize $W(\lambda)\exp(-C_2r\sum_j\lambda_j^2)$ on all words of length $N$ in this alphabet. If a maximizing word has a nonzero parameter, cut at that link and its antipode. Denote the sum of the two squared cut parameters by $d>0$. The two chains of remaining links have nonnegative integrands. Replace both cut kernels by the cross pairings in (2) with a total factor $e^{C_1rd}$. Each chain integral now gives a vector in the tensor product of the two cut feature spaces, using the appropriate sign at each end. Cauchy–Schwarz bounds their pairing by the product of the norms. For each squared norm use the equal-sign bounds of (2) at both ends. This gives
$$
 W(\lambda)\le e^{2C_1rd}\sqrt{W(\lambda^{(1)})W(\lambda^{(2)})}.
$$
Each new word contains the respective interior chain and its reversed, sign-negated copy, with both cut parameters zero. The average of their sums of squares is $\sum_j\lambda_j^2-d$. Thus $C_2>2C_1$ contradicts maximality. The all-zero word gives (3). There is no factor per time step independent of $\lambda$.

## 4. Restoring the physical return

In a temporal gauge on a marked arc of $h$ links the chord in (1) is the distance between the two open products. The other $N-h$ steps supply the projected return. This follows by gauging temporal links to identity except for the wrap, which is integrated over all vertex gauges. Place the wrap outside a half-circle containing the marked arc. The moment generating function of the coordinate difference, with parameter $\lambda$, is
$$
 \frac{\operatorname{Tr}(AB)}{\operatorname{Tr}(T_0^N)}.
$$
Here $B=T_0^{N/2}$ and $A$ is the product of $N/2$ kernels $T_H(X,Y)e^{\lambda_j(F(Y)-F(X))}$, with $\lambda_j=\lambda$ on the marked arc and zero otherwise. Inserting $P_H$ in that half is exact since it commutes with $T$ and multiplication by $F$ and satisfies $P_H B=B$. The exponents telescope over the marked arc. By Hilbert–Schmidt Cauchy, $\|B\|_{HS}^2=\operatorname{Tr}(T_0^N)$ and $\|A\|_{HS}^2=\operatorname{Tr}(AA^*)$ is the doubled circle of (3) with squared-parameter sum $2h\lambda^2$. Hence the physical moment generating function is at most
$$
  e^{C_2rh\lambda^2}
  \sqrt{\operatorname{Tr}(T_H^N)/\operatorname{Tr}(T_0^N)} .        \tag{4}
$$
To bound the ratio, use $T_H^N=T^NP_H$, $T_0^N=T^NP$. Each trace integral has one wrap with the indicated Haar average. Restrict the two extra vertex gauges in the full average to chord balls of radius $1/\beta$ about identity, of product measure at least $c\beta^{-6}$ by the Haar density on the three-sphere. With all other variables fixed this changes the wrap action from its value at identity by at most an absolute constant. Each of the two sites has six incident slice links and each affected endpoint changes the half trace by at most $1/\beta$. Gauge-invariant half weights stay unchanged. Thus the square root in (4) is at most $C\beta^3$, even on very large tori. Both signs of $\lambda$, optimization and a union bound over four coordinates give (1). For its moment statement the squared chord divided by $Crh$ has an exponential tail after a shift $O(\log(2\beta))$.

## 5. Use and limits

For [FW43](fan43.md) apply (1) with the even spatial axis of a detour as transfer direction on $n^3\times u$, $u\ge n$ arbitrary. In the bisection of a staircase the fixed-order cost is $C_p b\log(2b)\sqrt{\log(2\beta)/\beta}$. The added logarithm is harmless at $b\le\beta^{1/2-\epsilon/2}$ and $p>3/\epsilon$. The two-dimensional infrared integral there is uniform in $u$. Exclude the spatially constant line, write $x$ for the maximum absolute normalized residue in the two transverse directions, and use $x\ge 1/n$. The fraction with $x\le s$ is at most $9s^2$ for $s\ge1/n$. Integrating the bound $O(D/x^2)$ costs $O(D\log(2n))$. The finite expectations of the bounded slice errors pass to the stationary law at fixed $\beta,n$ as $u\to\infty$. Neither step requires bounded heat. This leaves the neutral and local spectral questions separate.

The Gaussian domination strategy by reflection follows the general method of Jürg Fröhlich, Barry Simon and Thomas Spencer discussed in [CW36 §7](charge36.md). Here (2) is the pointwise input and the maximization was proved directly. Targeted searches of main and open PRs for Gaussian domination with Wilson and for winding with reflection positivity gave no corresponding estimate. The latter open-PR query returned unrelated consolidation and recovery material. A literature search on Wilson rectangle concentration, Gaussian domination and reflection positivity did not supply (1) in this reading. No external theorem or priority claim is needed. [Finite diagnostic](fancheck43.py) and [output](FANCHECK43.txt) concern the cut, sign and projection algebra only.
