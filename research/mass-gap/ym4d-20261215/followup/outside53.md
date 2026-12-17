# OS53. Collective loss and the cost of weakly observed stars

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, outside53. Same-family exploratory proof on the [pinned input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/29b3d43015b5cd771f594332a80aa457aef812df). [CR52 (2)](critic52.md) tests all the information at a private occurrence, including what survives every exterior in [PO52](posterior52.md). We give a sufficient test involving ordinary conditional covariances on a bounded range of precisions. A fourth-power allowance removes many large covariance directions on the true tilt at zero additive cost. Its order is necessary for this pointwise removal under symmetry and support alone. The remaining collective estimate is open.

## 1. Fresh observations on the tilted law

Use [CR52 §1](critic52.md), $\tau=0$, constant mark, either parity $j\ge3$. Ordinary isotropic pure four-dimensional Wilson SU(2), half trace, probability Haar, even spatial side $n\ge4$, spacing $a$, $L=na$, $\beta>0$, stationary time first. The raw pair has its actual Perron normalization. Use the projected long columns and the joint law
$R(dw,dy)=F(w,y)G(w,y)\rho_0(dw)\pi(dy)/B_j$
there, with symmetry including vertex gauges. In particular $W=\sqrt\beta(X_0+\widehat X)$ uses the **private** completion. Write $I=I_R(W;Y)$. Given this pair take an independent Brownian motion and observe $Z_s=sW+B_s^{\rm noise}$. The loss $\mathcal L=I_R(W;Y\mid Z_2)$ is exactly CR52's loss, since $Z_2/2$ gives its fresh observation. The noise is separate from the original expansion. Both posterior laws below use $R$.

Let $m,C$ be the conditional mean and covariance of $W$ given $Z_s=z$, and $m_Y,C_Y$ those given also $Y$. Put $D=m_Y-m$, $H=C_Y-C$. For $S>2$, $M\ge0$, set
$$
 \kappa_s=\frac M{1+sM},\qquad
 w_s=(1+sM)\min\{s,2(S-s)/(S-2)\}.
$$
For any integrable quantities $A_s$ majorizing $D^\top C D-\tfrac12\|H\|_{\rm HS}^2$ one has
$$
 \boxed{\quad I\le \frac{S(1+2M)}{S-2}\mathcal L+ e,\qquad
 e=\int_0^S w_s [ E_R(A_s-\kappa_s |D|^2)]_+\,ds .\quad}                \tag{1}
$$
The average includes the new noise. Section 2 gives a majorant requiring only $C$ on a subset and the mean differences. There is no moment-generating-function comparison over additional linear tilts.

**Proof.** Put $J(s)=I_R(Y;Z_s)$, $f(s)=E_R|D|^2/2$. Then
$$
        J'=f,\qquad f'=\tfrac12 E_R\|H\|_{\rm HS}^2-E_R D^\top C D .    \tag{2}
$$
Indeed for the input law $\nu$ given $Y$ or unconditionally, the likelihood against $N(0,s I_{\rm amb})$ is $p=\int e^{z\cdot w-s|w|^2/2}d\nu(w)$. Its logarithmic gradient and Hessian are the respective mean and covariance. Both $p$ and $\nabla p$ solve the backward heat equation. Acting with $\partial_s+\Delta/2$ on $p\log p$ gives $p|\nabla\log p|^2/2$, and on $|\nabla p|^2/p$ gives $p\|\nabla^2\log p\|_{\rm HS}^2$ by the quotient rule. Integrate against the forward normal. Bounded inputs give exponential domination on compact positive time intervals and continuity of the expectations at zero. Subtract the unconditional version from the conditional one averaged over $Y$, using $E(H\mid z)=-E(DD^\top\mid z)$. This proves (2).

Write $l_s=1+sM$, $K=2(1+SM)/(S-2)$. The primitive from zero of $(\mathbf1_{s<2}-K\mathbf1_{s>2})/l_s^2$ on $[0,S]$ is $w_s/l_s^2$, zero at both ends. Integrate by parts against $l_s^2 f(s)$. By (2),
$$
 J(2)-K(J(S)-J(2))
 =\int_0^S w_s E_R[D^\top C D-\tfrac12\|H\|_{\rm HS}^2-\kappa_s |D|^2]\,ds .
$$
Now $I=J(2)+\mathcal L$ and $J(S)\le I$. This gives (1). Fresh noise increments accumulate precision on the same input. Copying observations gives no increment. Mutual information adds across independent whole experiments.

## 2. An allowance from gauge rotations

Partition all links by the stars at one parity of vertices. Each star consists of the six incident links. At $s>0$ write $r_v=\sqrt\beta |z_v|$ for the norm on a star in these units. Pick any $\delta>0$, $\eta=\delta/(1+\delta)$, and any measurable subset $B$ of these stars satisfying
$$
                   \sum_{v\in B} r_v^4 \le \eta^2/1024.               \tag{3}
$$
Write $G_*=B^c$. One may take
$$
 A_s=(1+\delta)D_{G_*}^\top C_{G_*G_*} D_{G_*}
       -\frac32\sum_{v\in G_*}\frac{|D_v|^2}{|z_v|^2}.                 \tag{4}
$$
The factor can be one for $B$ empty. Take minima over permitted choices if desired. All observations remain in the conditioning. In particular this removes the corresponding cross terms at multiplicative cost $1+\delta$.

To prove (4), $W$ given $Y$ is invariant by simultaneous vertex gauge rotations, by the separate invariance of both long columns. Thus $D$ is equivariant in $z$ and $\partial_zD=H$. At each vertex let $T_{vk}$, $k=1,2,3$, be the infinitesimal actions of the three imaginary quaternion units. They act by left multiplication on outgoing links and negative right multiplication on incoming links. The vectors $T_{vk}z/|z_v|$ over this parity are orthonormal almost surely. Differentiate along them to get $HT_{vk}z=T_{vk}D$. Hence
$$
             \|H\|_{\rm HS}^2\ge 3\sum_v |D_v|^2/|z_v|^2 .            \tag{5}
$$
Zero denominators have probability zero. The sum is bounded at fixed cutoff by the left side.

For the posterior given $z$ alone defining $C$, condition further on the orbit under these parity rotations. Before observation the rotations have product Haar law on the orbit. After observation the star laws still factor, each weighted by $e^{z_v\cdot W_v}$. Their covariances have norm at most $24\beta$ by support, and their means have length at most $24\beta |z_v|$ by integrating that derivative from zero, where the mean vanishes. Thus for any vector $d$ on $B$, by total variance and Cauchy,
$$
 d^\top C_{BB}d\le 24\beta |d|^2+(24\beta)^2(\sum_B |d_v||z_v|)^2
 \le [24\max_B r_v^2+576\sum_B r_v^4]\sum_B |d_v|^2/|z_v|^2 .
$$
The bracket is at most $3\eta/2$ by (3). In $D^\top CD$, the two diagonal blocks with factors $1+\delta$ on $G_*$ and $1/\eta$ on $B$ bound the entire quadratic form by Cauchy. Equation (5) pays the second term, proving (4). This pointwise argument allows selection after seeing the data.

## 3. Many large directions actually covered

For this paragraph use full vertex projection alone, even $j\ge4$, $\beta\ge1$. There are numerical $c,C_0>0$ such that for every star
$$
                  R\{|W_v|^2<6\beta\}\le C_0 e^{-c\beta}.             \tag{6}
$$
Indeed integrate out $Y$. By [PO52 §§1,3](posterior52.md) the actual adjacent slices $X_0,X_1$ come from the Wilson torus with the seam elsewhere and $V=\sqrt\beta(X_0+X_1)+G^V$ with independent standard Gaussian noise. With probability $1-O(e^{-c\beta})$ each of the six temporal plaquettes has half trace at least $23/24$ and $|G^V_v|\le\sqrt\beta/2$. Hence $|V_v/\sqrt\beta-2X_{0,v}|\le2$. If $|W_v|^2<6\beta$ then $X_{0,v}\cdot\widehat X_v<-3$, so $V_v\cdot\widehat X_v/\sqrt\beta<-6+2\sqrt6<-1$. Given $V$ and the actual slices, the private density is proportional to $h_0(x)e^{\sqrt\beta V\cdot x}$ by [HS51 §1](static51.md), [LB51 §2](labels51.md). Flipping the whole star preserves the one-end weight by the central vertex gauge. Comparison with the flipped integral bounds this last event by $e^{-2\beta}$. This proves (6).

Let $n,\beta\to\infty$. At **each** deterministic precision with
$$
              1\le u=\beta s\le \min\{(\log n)/96,c\beta/24\}
$$
the following holds with probability tending to one, uniformly in that choice. The set $B=\{v:r_v\le b=n^{-1/9}\}$ satisfies (3) at $\delta=n^{-1/30}$ and contains at least $c_1 n^{5/24}/(\log n)^{12}$ stars with $\lambda_{\max}(C_{vv})\ge\beta/16$. On failure take $B$ empty. The majorant remains valid pointwise. Bounding the charge must include those failures.

Indeed, given $W$, the vectors $\sqrt\beta Z_{s,v}$ are independent normals of covariance $u I_{24}$ with means of norm at most $\sqrt{24}\,u$. Their small-ball probabilities are between $p_-=c_2 b^{24}u^{-12} e^{-12u}$ and $p_+=C_2 b^{24}u^{-12}$ by bounding densities on the ball. Thus $|B|\ge n^3p_-/4$ with high probability by conditional variance. The expectation of $\sum_B r_v^4$ is $O(n^3b^{28})=O(n^{-1/9})$, proving admissibility by Markov. By (6) the expected sum over $B$ of the posterior probabilities of $|W_v|^2<6\beta$ is at most $C_0 n^3 p_+e^{-c\beta}=o(n^3p_-)$. Hence for all but $o(n^3p_-)$ stars there in probability, the posterior second moment is at least $3\beta$. The posterior mean squared is at most $576\beta b^2$ by the orbit estimate above. Divide the covariance trace by 24. This proves the assertion. In particular a raw covariance supremum sees large directions as in [EL45 §2](external45.md). Many others can remain after (3).

## 4. Adverse tests and physical use

**A phase shared by all stars.** To see why (3) has a sum, use only gauge symmetry and support at $\beta=1$, outside Wilson theory. A fair bit $Y$ chooses all $W_e=0$ or all $W_e=2U_e$ for independent Haar $U_e$. With $N=n^3/2$ stars, set $|z_e|=r/\sqrt6$ for all links, $r=N^{-1/6}$ and $s=\tfrac12\log Z_1(2r/\sqrt6)$, $Z_1(t)=\int_{S^3}e^{t x_1}dx$ for probability Haar. Each active likelihood factor $e^{-2s} Z_1(2r/\sqrt6)$ is one. Thus the posterior is balanced. Let $d,V_*$ be active mean and covariance at $z$. Substitution of $C=V_*/2+dd^\top/4$, $D=\pm d/2$ gives
$$
 E_R[D^\top CD-\tfrac12\|H\|_{\rm HS}^2\mid z]
  =\tfrac18 d^\top V_* d+\tfrac1{32}|d|^4-\tfrac18\|V_*\|_{\rm HS}^2 .
$$
The zero-field active covariance per link is identity, so $|d|^2\sim N r^2$ and $\|V_*\|_{\rm HS}^2\sim24N$. The right side dominates even $\kappa_s |d|^2/4$ for $M=O(N^{1/3})$, persisting on an open set. More generally as $r\downarrow0$, $N r^4\to\infty$ suffices to defeat the pointwise majorant (4) with every star deleted and the budget ignored. This tests the order at fixed $\delta$, without claiming a sharp constant. The global loss is also small. At $Z_2/2$ the means of the independent squared link norms given the bit are 2 and 6, with moment generating functions finite near zero. Thresholding the empirical average at 4 gives error $O(e^{-cN})$ by exponential Markov, hence exponentially small conditional binary entropy. But $I=\log 2$.

**Physical discrimination.** Without symmetry use $A_s=D^\top CD$ in (1). For scalar $W\sim N(0,v)$, $Y=W+N(0,v)$ with independent noise, $C=v/(1+sv)$, so $M\ge v$ gives zero charge. Here $I=(\log 2)/2$, $\mathcal L=\tfrac12\log(1+1/(1+2v))$ directly. At $v=2/(e^{aE}-1)$ and $ja\to t>0$, fixed $E>0$ permits $M\ge v$ at any given positive slope $M/j$ for sufficiently large fixed $t$. For $E\downarrow0$, $j\mathcal L\to0$. A static bit would cost zero pressure density by itself. A positive uniform edge $E_*$ on a specified matched vacuum complement would bound squared norms after any further fixed physical time $b>0$ by $e^{-2b E_*}$ times their values after every wait. For a two-mode return $(1-\epsilon)e^{-2w}+\epsilon e^{-2wE}$, $0<E<1$, the ratio at $w+b,w$ tends to $e^{-2bE}$ as $w\to\infty$ for each $0<\epsilon<1$, however small. Fixed waits as $\epsilon\to0$ miss this. No assertion that a disappearing mode survives matching.

**Next obligation.** On one parity of each [CR52 §3](critic52.md) dyadic pair take $S>2$ fixed, $0<\alpha<1/3$ and $2M=(1-2/S)(1+2\alpha j)-1$ for sufficiently large $j$. Since $h_j\le I$ and $\mathcal L\le c_j$ there, (1) supplies the precise required coefficient. Bound $(aj/L)^3 e$ with the prescribed uniformity or weighted summation there, tending to zero at late dyadic times. This requires control of the undeleted posterior covariance in the direction $D$ under the **full** conditioning. For either application assume the initial heat and matching hypotheses of [BP51 §2](bridge51.md) on the same trajectory and full gauge sector. Refine at fixed physical cubes and times first, keeping each pair on one cube and coupling, then take the specified aspect sequence for A or thermodynamic limit for B before late time. The latter still needs the pressure identification and a separate vacuum test. No continuum construction or mass gap follows here.

**Method readings.** Following the [prior search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round53.md), targeted searches covered 2026 stochastic localization, Gaussian information derivatives and heat-flow Hessians. Anming Gu, Bobby Shi and Kevin Tian, [Functional Stochastic Localization, v3, §3, (8) and Lemma 2 with proof, printed p. 9](https://arxiv.org/pdf/2602.03999v3#page=11), use a “shared sample” in an exponential family. The posterior normalizer cancels in the joint increment density and convolution gives the new likelihood. Here Gaussian increments give all real precisions by that same density product. No general mixing theorem imported. Andre Wibisono and Varun Jog, [Convexity of mutual information along the heat flow, Appendix B, Lemmas 4–6 and proofs](https://arxiv.org/pdf/1801.06968#page=6), split the backward Hessian square from its interaction with the marginal Hessian before using a log-semiconcavity bound. We keep the square in (2) for gauge rotations, rederiving the identities for a side target and possibly singular input. Unlike [EX52 §2](external52.md) there is no future likelihood drift because the observation here is fresh given the already tilted pair.

[Finite diagnostics](outside53.py) use rational arithmetic for the weights, numerical quadrature for the Gaussian identity and a truncated floating-point series for the phase control. No Wilson simulation, independent review or formal verification.
