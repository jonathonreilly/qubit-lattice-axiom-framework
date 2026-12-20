# PX105. A four-step Wilson column estimate

20 December 2026 UTC. Working proof, OpenAI GPT-6.3 Astra max. Same-lineage collaboration with the [TC105](tensor105.md) author, including the random midpoint projection suggestion. No independent verification. We use TC105 §1 through its pointwise estimate (3), and its passage from a cross ratio to conditional variance. No framework or empirical premise.

## 1. The bound

Use precisely the independent spatial columns of TC105 §1, conditional on their whole complement. After the open-chain rotations the four-bond kernel on the unit sphere in $\mathbb R^4$ is, up to endpoint factors,
$$
 K(x_0,x_4)=\int\exp\left\{\beta\left(
  \sum_{i=0}^{3}x_i\cdot x_{i+1}+\sum_{i=1}^3 f_i\cdot x_i\right)\right\}
 \prod_{i=1}^3 dx_i .
$$
The $dx_i$ are probability Haar. The fields obey $|f_i|\le4$ since each spatial edge has four spatial staples, and $\beta>0$. Then every cross ratio is at most
$$
 R_4=e^{36}16^6(1+\beta)^{18}\exp(2.71\beta).                       \tag{1}
$$
In particular with $q_4=(\sqrt{R_4}-1)/(\sqrt{R_4}+1)$,
$$
 (1-q_4)E\operatorname{Var}(h(X_m)\mid\mathcal F_D)
 \le\langle h,(I-P^4)h\rangle.                                      \tag{2}
$$
This improves the exponent of TC105 for sufficiently large $\beta$. The polynomial and constant in (1) are costly. One can continue to use TC105 unchanged where it is stronger.

## 2. Compare the two maxima

Fix two starting and two ending spins. The direct product has two paths $m_i+d_i,m_i-d_i$ where $m_i\perp d_i$ and $|m_i|^2+|d_i|^2=1$. Divide the exponent by $2\beta$ and maximize, writing
$$
 M=\sum_{i=0}^{3}(m_i\cdot m_{i+1}+a_i)+\sum_{i=1}^{3} f_i\cdot m_i,
 \qquad a_i=d_i\cdot d_{i+1}
$$
at a maximizer. Let $M_*$ be the analogous maximum with the final spins exchanged. Define
$$
 s_i=1-a_i,\quad S=\sum_{i=0}^3s_i,\quad W=S+s_1+s_2,\quad
 \xi_i=|m_i|^2,\quad A=\xi_1+\xi_3,\quad Y=\xi_2 .
$$
The identity $2s_i=\xi_i+\xi_{i+1}+|d_i-d_{i+1}|^2$ gives
$S\ge A+Y$ and $W\ge 1.5A+2Y$.

Apply TC105 (3) to the first three bonds, retaining its middle term $5c/4-3r_1r_2 w_1\cdot w_2/4\le c/2$ since $r_1r_2 w_1\cdot w_2\ge |c|$. Here $c$ is the original middle dot product. Swap both remaining spins at time 4 as well as at time 3, leaving the last bond unchanged. This costs at most $(a_0+a_1+a_2)/2$ in the divided exponent. Applying the same construction to the last three bonds instead and averaging yields
$$
 M-M_*\le1.5-W/4 .                                                   \tag{3}
$$
The deformation is pointwise at the maximum with no entropy charge. Zero difference radii allow arbitrary unit directions perpendicular to the corresponding midpoints. Thus if $W\ge0.58$ the desired bound $M-M_*\le1.355$ holds.

Suppose now $W<0.58$. Every $a_i>0$, so all $d_i\ne0$. Write $r_i=|d_i|$, $n_i=d_i/r_i$. At the direct maximum, with neighbors fixed, each spin maximizes a linear functional. Thus for $1\le i\le3$,
$$
 f_i+m_{i-1}+m_{i+1}\ \pm(d_{i-1}+d_{i+1})
     =\lambda_i^\pm(m_i\pm d_i),\qquad \lambda_i^\pm\ge0.
$$
This includes zero local field by taking zero multiplier. Add and subtract, then project onto $m_i$ and $d_i$ respectively. With $L_i=(\lambda_i^++\lambda_i^-)/2$ one obtains
$$
 f_i\cdot m_i=L_i\xi_i-m_i\cdot(m_{i-1}+m_{i+1}),\qquad
 L_i=(a_{i-1}+a_i)/r_i^2\le 2/r_i.                                 \tag{4}
$$

### One random rotation for all four bonds

Identify $\mathbb R^4$ with the quaternions. Let $J$ be uniform on the unit sphere of imaginary quaternions. Use one $J$ for every site and put
$$
 v_i=(\cos(i\pi/4)+J\sin(i\pi/4))n_i,\qquad
 m'_i=m_i-(m_i\cdot v_i)v_i,\qquad d'_i=\sqrt{1-|m'_i|^2}\ v_i .
$$
The spins $m'_i\pm d'_i$ are an admissible crossed pair since $v_0=n_0$, $v_4=-n_4$. Also $r'_i=|d'_i|\ge r_i$ and $r'_i$ is **even** in $J$ by $m_i\perp n_i$. The adjacent rotations differ by $\pi/4$. Hence after pairing $J$ with $-J$,
$$
 E[d'_i\cdot d'_{i+1}]
 =\cos(\pi/4)(n_i\cdot n_{i+1})E[r'_i r'_{i+1}]
 \ge \cos(\pi/4)a_i.                                                \tag{5}
$$
The sign of $a_i$ is used here.

Write $t_i=\sin^2(i\pi/4)/3$, so $t_0=t_4=0$, $t_1=t_3=1/6$, $t_2=1/3$. Since $Jn_i$ is uniform in the unit sphere of $n_i^\perp$, the orthogonal projection satisfies
$$
 E m'_i=(1-t_i)m_i,\qquad
 E|m'_i-E m'_i|^2=t_i(1-t_i)\xi_i .
$$
For the second identity use $|m'_i|^2=m_i\cdot m'_i$. Bound each adjacent centered dot product by Cauchy. Subtracting the mean crossed score from the direct maximum and using (4)–(5) gives, with $c_0=1-1/\sqrt2$,
$$
 M-M_*\le c_0(4-S)+\sum_{i=1}^3 t_i L_i\xi_i
 +\left(\frac1{18}+\sqrt{\frac5{36}\frac2{9}}\right)
    \sqrt Y(\sqrt{\xi_1}+\sqrt{\xi_3}).                             \tag{6}
$$
Indeed the direct midpoint bond minus its product-of-means replacement has coefficient $t_i+t_{i+1}-t_i t_{i+1}$. The two field terms in (4) subtract $t_i+t_{i+1}$ on this bond, including at the boundary where one coefficient is zero. Only $-t_it_{i+1}$ and the covariance remain.

Now $A<0.58/1.5$, $Y<0.29$, so $L_1,L_3\le2.56$ and $L_2\le2.38$. Since $S\ge A+Y$, (6) is bounded by
$$
 1.172+0.14A+0.51Y+0.34\sqrt{AY}
 \le 1.172+0.31(1.5A+2Y)\le1.172+0.31(0.58)<1.355 .
$$
The middle inequality follows by completing the square, as
$(0.465-0.14)(0.62-0.51)>0.17^2$. This proves the claim on the maxima in both cases.

## 3. From the maxima to an actual scan

The numerator is at most $e^{2\beta M}$. In the crossed integral restrict the six interior spins to angular balls of radius $h=(1+\beta)^{-1}$ at a crossed maximizer. Each has Haar mass at least $h^3/16$ by integrating $2\sin^2 t/\pi$ and using $\sin t\ge2t/\pi$ for $t\le1$. Changing each spin loses at most $(2+4)\beta h$ in the original exponent, by sequential replacement. The denominator is thus at least $e^{2\beta M_*-36}(h^3/16)^6$. This gives (1). Endpoint factors cancel. The conditional variation calculation, tensor decomposition across columns and fixed-cutoff removal of outer pins of TC105 §1 apply verbatim with four steps, proving (2).

In [TC105 (5)–(6)](tensor105.md) replace $q$ by $q_4$ and the $3$ in the spectral cost by $4$. Thus a possible collapsing rare sector must survive order $j(1-q_4)$ spatial sweeps when this diverges and $L=o(j)$, using the same smoothing and independent conditional draws as there. Equivalently if after $k$ spatial moves the mean squared change exceeds $2\epsilon$ for all centered unit row tests, then $1-r\ge\epsilon(1-q_4)/(8k)$. The polynomial loss in (1) still permits order $j e^{-(1.355+\delta)\beta}$ sweeps for each fixed $\delta>0$ when $\beta$ is large. Neither a lower bound on scan motion nor a physical edge follows. The gapped redundant-bit and massless controls, replication costs and source comparisons are as in TC105 and [PS105](period105.md). [Finite checks](period105extra.py) test the scalar margins and the shared rotation.

