# SH67. Time averaging an electric face with the color frame retained

19 December 2026 UTC. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Input a4cd7acb0. Working proof, independent check open. No framework axioms.

Use the ordinary Wilson law in [VA67](variance67.md), including both temporal and spatial links. Let $R\ge4$ be dyadic, $s,d\ge 128 R$, $\beta\ge1$. Use a base vertex $o$ at time zero and spatial coordinate zero. The frame at $(t,x)$ uses the path from $o$ to $(t,0)$ along time, then from $(t,0)$ to $(t,x)$ in spatial coordinate order. A product from the root to a vertex acts by conjugation to bring a vector at that vertex back to the root. For $i$ spatial, put
$$
 E_t(x)=\sqrt\beta\,\operatorname{Im} U_{0i}(t,x),
 \qquad
 U_{0i}(t,x)=g_t(x) X_{t+1,i}(x)g_t(x+\hat i)^{-1} X_{t,i}(x)^{-1}
$$
in the original frame at $(t,x)$, with $g$ denoting forward temporal links. This is the scaled **forward** temporal contribution to $u_A/\sqrt\beta$ at that row. The reversed temporal contribution is $-\operatorname{Ad}_{g_{t-1}(x)^{-1}}E_{t-1}(x)$. This follows by differentiating the half trace under left multiplication of the spatial link, using $\operatorname{Re}(v q)=-v\cdot\operatorname{Im}q$ for imaginary $v$. Denote the scaled spatial half score by $b_t(x)$ in the same frame.

## 1. A bound for arbitrary time-dependent weights

Take deterministic real $w_t(x)$ supported in $1\le t\le 3R$, $|x|_\infty\le 3R$. At row $t$ form the vector
$$
 O_t(w_t)=\sum_x w_t(x)\operatorname{Ad}_{P_{t,x}}
  (E_t(x)+\operatorname{Ad}_{g_{t-1}(x)^{-1}} E_{t-1}(x)),
$$
with $P_{t,x}$ the spatial part of the path only. Write $L_t$ for the time part. Then
$$
 \left\|\sum_t\operatorname{Ad}_{L_t}O_t(w_t)\right\|_2^2
  \le C\sum_t\left(\|w_t\|_{\ell^2}+
                     R\|w_t\|_{\ell^1}/\sqrt\beta\right)^2 .         \tag{1}
$$
All random vector norms integrate the Euclidean norm. Also
$$
 \left\|\sum_x w(x)\operatorname{Ad}_{P_{0,x}}(E_0(x)+b_0(x))\right\|_2
       \le C(\|w\|_{\ell^2}+R\|w\|_{\ell^1}/\sqrt\beta).             \tag{2}
$$

Here are details of the single-row bounds. Divide the active $i$ links by the parity of their base in a second spatial direction $j$. In each group change the paths to avoid **all** active links of that group. Bypass any occurrence by three steps along $j$, across, and back, using the opposite parity for the crossing. The change of a transporter costs at most the sum of $O(R)$ face chords. Every face chord has fourth norm $O(1/\sqrt\beta)$ by [H17.3](heat17.md) and the bounded range for $1\le\beta\le4$. Each scaled score has bounded fourth norm by the same estimate. Hence the total second norm of the change is at most $C R\|w\|_{\ell^1}/\sqrt\beta$. With the modified paths each scalar component uses a direction fixed by the untouched links and of length at most $\|w\|_{\ell^2}$. Use the sum and difference estimates in VA67 §1, conditioning also on the opposite row. The difference cancels the two spatial terms, and the single forward score includes its spatial term. This proves (2) and the one-row version of (1). No direction containing a freely varied link is frozen.

For a common weight $w$ write $B_l(w,v)$ for the expectation of the dot product of $O_0(w)$ with $O_{2l}(v)$ transported to time zero at spatial position zero. For $1\le l\le 8R$ the form $-B_l$ is symmetric positive semidefinite. Indeed place the two observations at times $-l,l$ and transport to the middle. Given the middle and opposite rows, the two arcs are independent and reflected copies. The observations exchange with **opposite sign**, including the parallel transport. Thus $-B_l$ is the mean product of their forward conditional means with weights $w,v$. This includes $l=1$ since neither reading needs a link strictly across the middle. Products of the time paths cancel on their shared portions, so these are also the cross terms for any two readings at this separation transported to $o$.

Put $B_0(w,w)=E|O_0(w)|^2$. Nonnegativity of the squared norm of the **constant-weight** sum at $8R$ consecutive even times gives
$$
          2\sum_{l=1}^{8R-1}(8R-l)(-B_l(w,w))\le8R B_0(w,w).
$$
Consequently $\sum_{l\le 3R}(-B_l(w,w))\le B_0(w,w)$. For varying weights and one time parity use
$2|B_l(w,v)|\le -B_l(w,w)-B_l(v,v)$, and sum for each fixed endpoint first. This bounds the squared norm by $3\sum_t B_0(w_t,w_t)$. Combine the two parities by Cauchy to get (1). The sign for an identical weight alone would not justify dropping all the mixed terms.

## 2. A shell that is compatible with the reflection

On $\mathbb Z^4$ use the positive componentwise Laplacian $\Delta=d_{\rm c}d_{\rm c}^*+d_{\rm c}^*d_{\rm c}$, where $d_{\rm c}$ is forward cubical coboundary and the star is counting adjoint. Take the scalar Green kernel $G$ with Fourier symbol $(\sum_j |e^{ip_j}-1|^2)^{-1}$ and a smooth radial cutoff $\chi$ equal to one to radius one and zero from radius two. Write
$$
 g(z)=\chi(z/R)G(z),\qquad
 \psi=\mathbf1_{\{0\}}-\Delta g,\qquad
 H(t,x)=g(t,x)+g(t+1,x).
$$
Regard $H$ as the sole $0i$ component of a two-form. Then
$$
 \begin{split}
 (\Delta H)_{0i}(t,x)&=(\mathbf1_{\{t=0\}}+\mathbf1_{\{t=-1\}})\mathbf1_{\{x=0\}}
                   -\psi(t,x)-\psi(t+1,x),\\
 \|\psi\|_\infty&\le C R^{-4},\qquad
 \|d_{\rm c}^* H\|_{\ell^1}+\|d_{\rm c} H\|_{\ell^1}\le C R .       \tag{3}
 \end{split}
$$
Indeed $G$ and its first differences are bounded by $C(1+|z|)^{-2}$ and $C(1+|z|)^{-3}$ by the dyadic Fourier estimate of [W10](ward10.md) under compactly supported tests. Use the discrete product rule on the annulus, with the second differences of the cutoff of order $R^{-2}$. The support of $\psi$ lies between radii $R-1$ and $2R+1$. The coefficient of every **spatial** link at time zero in $d_{\rm c}^*H$ vanishes since $H(-1,x)=H(0,x)$. Thus a variation using this one-form never differentiates a pinned spatial link at zero.

In the nonnegative-time part of the two-form sum with weights $\psi_t+\psi_{t+1}$, write $\psi_t(x)=\psi(t,x)$. Pair successive temporal faces at row $t\ge1$ with weight $\psi_t$. Use the path of that row to transport both, with the individual incoming temporal edge used first for the earlier face. This gives (1). For the unpaired weight $\psi_0$ use (2), adding the indicated spatial half score. The resulting vector has second norm at most
$$
                        C(R^{-2}+R/\sqrt\beta).                     \tag{4}
$$
Indeed each $\ell^2$ norm is $O(R^{-5/2})$, each $\ell^1$ norm $O(R^{-1})$, and there are $O(R)$ times. The added spatial half term is known on $X$. Its role and the cost of changing the paths are treated in the pin calculation. No decay hypothesis on the Wilson law was used.
