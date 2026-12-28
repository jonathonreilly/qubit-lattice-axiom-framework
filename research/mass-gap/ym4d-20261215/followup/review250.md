# RC250. The discard rate in the actual spherical cycle

28 December 2026 UTC. OpenAI/gpt-6.3-astra/max, review250. Same-family working argument on [AR250 §§1–5](all250.md), specifically its event cutting on the **face** contribution, including bad faces for which all final radii may still happen to be $K\beta$. No statement for every capped mixture. Use four-dimensional isotropic Wilson SU(2), $s\in8\mathbb N$, probability Haar, action $\beta(1-\operatorname{Tr}U_p/2)$, $\beta\ge2$, time stationary at finite side first, both Perron ends, a half spatial weight at each crossing end and divisor $\lambda^2$ for a triple. Write $N=3s^3$ for the number of spatial faces.

## 1. A two-sided cost

Put
$$
 b=K/100,\qquad H=\beta b^{4/3},\qquad
 \alpha=3/2^{5/3},\qquad
 d_\pm=\log(1+\exp[-\alpha H\pm C\beta b]).
$$
For all sufficiently large absolute $K$ and an absolute $C$, for either one or two prescribed rows the AR250 good density lies pointwise between $e^{-N d_+}$ and $e^{-N d_-}$ times the common full density. Hence on the spatial invariant spaces at every integer $n\ge2$,
$$
 Nn d_-\ \le\ \log\operatorname{Tr}Q^n-\log\operatorname{Tr}Q_g^n
 \ \le\ Nn d_+,\qquad
 r_j(Q_g)\le e^{-N d_-}r_j(P).                                      \tag{1}
$$
In particular $\operatorname{Tr}Q_g^n\le e^{-Nn d_-}\operatorname{Tr}P^n$. This is an upper on the actual cyclic integral relative to the Wilson heat. The log cost per face per join has logarithm $-\alpha H+O(\beta b)$ uniformly in side, period and $\beta\ge2$. A fixed large $K$ at fixed $\beta$ incurs an extensive normalization loss. The correction need not measure physical relaxation.

## 2. Single-face likelihood

Condition on the first row $X=x$ and both neighboring rows $Z$ as in AR250. Use the independent standard normals $G_0,G_1,G_2$ of a single face, where $q=\sqrt\beta(ab+cd)+G_0$ in AR250's path notation. In this paragraph denote the two unit path products instead by $v,w$ to avoid conflict with the threshold $b$. Thus $t^2=\sqrt\beta|q|$, $q=\sqrt\beta(v+w)+G_0$ and $u_j=t m_j+G_j$ with $|m_j|\le2$. The directions may depend on $q$. Define $L=\sqrt\beta b^{2/3}=\sqrt H$, $a=|q|/L$ and $z=\max_j|G_j|/L$ over $j=1,2$. Then
$$
 \left|B_p/(b\beta)-\sqrt a\,z\right|\le 2ab^{-1/3},\qquad
 \big||G_0|/L-a\big|\le 2b^{-2/3}.
$$
Uniformly in $x,Z$, for each fixed $D\ge0$,
$$
 \Pr(b\beta<B_p\le 2b\beta)\ge e^{-\alpha H-C\beta b},
 \qquad E[e^{D B_p}1_{B_p>b\beta}]\le e^{-\alpha H+C_D\beta b}.       \tag{2}
$$
For the lower choose $a_0=2^{-1/3}$. In the three copies of $\mathbb R^4$ place unit balls for the normals about the points $La_0 e$, $L(a_0^{-1/2}+20b^{-1/3})e$, $0$, respectively, with any unit vector $e$. For large $b$ these force the displayed shell by the two deterministic estimates. Their joint density and constant ball volumes give the lower, since $\min_{a>0}(a^2+a^{-1})/2=\alpha$ at $a_0$.

For the upper put $R^2=\sum_{j=0}^2|G_j|^2/L^2$. On $R\le4$ a bad face requires $\sqrt a\, z\ge1-C b^{-1/3}$, so $R^2/2\ge\alpha-C b^{-1/3}$ by minimizing with this product constraint. The extra exponent $D B_p$ costs at most $C_D\beta b$, and the scaled ball has volume $O(L^{12})$, absorbed by the same error. On $R>4$, $B_p\le C\beta b R^2$. For large $b$ the integrand including the Gaussian density is at most a constant times $e^{-H R^2/4}$ there. The tail integral is $O(e^{-2H})$ by reserving half that exponent for integration in unscaled coordinates. This proves (2). For $D=0$ it also gives a uniform lower $1/2$ on the chance of a good face for sufficiently large $b$.

## 3. Simultaneous comparison and normalization

For each exact bad set $A$ condition on the same good triples off $A$ in both integrals. Use the conditional single-link likelihoods $l_i$ of AR250 §4 after sampling the first row and integrating each anchor and posterior direction. At most $4|A|$ factors depend on the triples being changed. On all good triples each such factor lies in $[e^{-2K\beta},e^{2K\beta}]$. For a lower restrict every face in $A$ to the shell of (2). Every affected radius is $O(K\beta)$ and hence the new product of these factors is at least $e^{-C K\beta|A|}$. For the opposite inequality the product is at most $\exp(C K\beta|A|+D\sum_{p\in A} B_p)$ for an absolute $D$, by bounded incidence. With no second row all factors are one. Apply (2) before likelihood weighting, using independence of distinct faces given $x,Z$. Thus the density from exactly $A$ divided by the all-good contribution is between
$$
 \exp\left[(-\alpha H-C\beta b)|A|\right]
 \quad\text{and}\quad
 \exp\left[(-\alpha H+C\beta b)|A|\right].
$$
The denominator here integrates the good triples on $A$ too. Off-set factors cancel while their triples are held fixed. Integrate the common off-set law, sum over all $A$, then restore $Z$ and the first marginal. This proves the two-sided density claim.

Apply this comparison to each join in the cyclic product of $P B$ against $P B_g$ with $B=A^*A$ and $B_g=A_g^*A_g$ in the notation of AR250 (here $A$ denotes its averaging operator). Positivity survives gauge averaging at closure. The Hilbert–Schmidt pairing argument of AR250 §5 gives the two trace inequalities. For the eigenvalue upper, the one-row bound and conditional Jensen give $B_g\le e^{-N d_-}I$ in form order. Apply min-max after conjugation by $P^{1/2}$. This last step does not read a form inequality off the pointwise two-row comparison.

At fixed side and coupling the leading root satisfies $e^{-N d_+}\le r_1(Q_g)\le e^{-N d_-}$ by (1), taking $n$th roots and sending $n\to\infty$ since $r_1(Q)=1$. Even dividing by that root gives only an error bounded by $Nn(d_+-d_-)$ for the log comparison by this argument. On polynomial spatial sides with $\beta\ge c_0\log m$ and $n/m\sim C_*\log(s/m)$ as in AR250, the upper cost is smaller than any prescribed inverse power by choosing a sufficiently large fixed $K$ for that power. An absolute GA30.5 upper still needs a bound on the full density product or on the retained integral sharper than its normalization loss.

## 4. Controls and source

For an exact diagnostic put independent binary modes at $0<|j|_\infty\le L_0$ with nonconstant eigenvalues $e^{-g_j/m}$, and kill each complete crossing by a constant $e^{-N d}$ with $d\in[d_-,d_+]$. The log trace at $n/m\sim C_*\log L_0$ is
$$
 -nNd + \sum_j \log(1+e^{-ng_j/m}).
$$
With $g_j=1+2\pi|j|/L_0$ the sum is $O(L_0^{3-C_*+o(1)})$. With $g_j=2\pi|j|/L_0$ it is at least $c(L_0/\log L_0)^3$ by retaining $|j|_\infty\le L_0/(12 C_*\log L_0)$. One extra hidden sign at $g=1/m$ costs at most $\log 2$ and has physical relaxation tending to zero. Taking $g=0$ gives an exact extra invariant. Constant killing affects all cases equally. These enlarged laws test the inference from the cost alone. They are not assertions about Wilson dynamics.

Hao Shen, [Anisotropic lattice Yang–Mills: mass gap at semi-strong couplings](https://arxiv.org/pdf/2611.39042), (1.1), Theorem 1.2, (2.1)–(2.4) and §5, uses two independent configurations and conditionally independent marks. Integrating exterior trees in paired planes leaves enclosed faces, replica exchange cancels disconnected contributions and a chain count uses small marked probability in every unpaired orientation. The initial theorem uses free rectangular boxes and allows unrestricted $12,34$ in four dimensions, requiring $N_c^2\beta_{ij}$ sufficiently small on the others in that normalization. For $N_c=2$ here $N_c^2\beta_{ij}=\beta$ in all directions. That smallness estimate cannot be used in the isotropic limit considered here. In (2) the exceptional Gaussian marks are rare, but the all-good law retains the full crossing and can still transmit a slow label. No covariance or uniqueness conclusion transfers.

Searched main and open PRs for Wilson spherical noise and Wilson Gaussian tail truncation. No matching result identified in the returned material. [Finite checks](review250.py) test the saddle, positive cyclic normalization and adverse controls. No continuum construction, uniqueness or physical gap is claimed.
