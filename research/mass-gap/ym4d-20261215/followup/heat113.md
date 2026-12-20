# BH113. Long-circle heat from the changes of balanced bits

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, same-family exploratory argument at 86505186a7. Independent verification open. No empirical or framework premise. Use [FA112](activate112.md) and [FT112](fourier112.md), with the first periodic calibration of [CQ111](calibrate111.md). The indicator stays inside the reading. The early heat upper and the balanced flip lower remain **open**.

## 1. A replacement for the second thermal test

Use the ordinary isotropic four-dimensional pure Wilson SU(2) action with cost $\beta(1-\operatorname{ReTr} U_p/2)$, probability Haar, spatial side $s=m^{12}$, spacing $1/m$ and $S=s/m$. In $R$ include both spatial halves and all temporal integrations, dividing by its own Perron value. Put $Z_u=\operatorname{Tr}R^u$, $G_u=\log Z_u$. Assume the early test of FA112 along a common subsequence,
$$
        G_B\le S^{\gamma+o(1)},\qquad B/m\sim C\log S,\qquad 0\le\gamma<1.
                                                               \tag{1}
$$
Use even $B$. Choose $0\le\sigma<1-\gamma$, even $h\sim m S^\sigma$ and $T=s/4$. On the ordinary $T$ circle let
$$
 \Phi_b=\inf_{b\le P(a(X_0)=1)\le1-b}
                 P(a(X_0)\ne a(X_h)),\qquad 0<b<1/2 ,
$$
over measurable gauge-invariant binary functions of one whole spatial row, with the **same** function at both ends. The following suffices in place of FA112 (3),
$$
     \Phi_b\ge S^{-p}\ \text{eventually for every fixed } b,\qquad
                   0<p<(1-\gamma-\sigma)/2 .                       \tag{2}
$$
The starting index may depend on $b$. Section 2 gives a second option with just one fixed balance at a different period, including the endpoint $G_B=o(S/\log S)$. Section 4 gives a finite alphabet alternative. No condition on sets of vanishing probability is needed.

Then $Z_{s/4}\to1$. On the same inputs as FA112 this gives matching in variation on the inner half-side cell, simple vacuum and edge at least $3(1-\gamma)/C$ on the bounded buffered local completion. Thus after any wait the norm ratio over a further physical interval $D>0$ on its vacuum complement is at most $\exp[-3(1-\gamma)D/C]$. The two-delay calibration gives a nonempty complement on its stated Wilson comparison inputs. This concerns the matched completion. Cutoff levels that disappear and arbitrary rare readings need separate estimates. No identification with interacting continuum Yang–Mills is inferred.

## 2. A finite estimate with the actual thermal marginals

Write $A=X_0$, $Y=X_h$, $t=T-h$, and let $J$ be their joint law, $p_T$ their common density. For any even $0<h<T/2$ and even $T$ form
$$
 v_x(z)=R^{t/2}(x,z)/\sqrt{R^t(x,x)},\qquad c(x,y)=\langle v_x,v_y\rangle,\qquad
 d=Z_t/Z_T-1.
$$
These are positive unit vectors and $0<c\le1$. The pair density is $R^h(x,y)R^t(x,y)/Z_T$. Hence
$$
 E_J c^{-1}\le 1+d,\qquad E_{p_T\otimes p_T} c\le 1/Z_T .            \tag{3}
$$
Indeed the first numerator after cancellation is the quadratic form of $R^h$ on $\sqrt{R^t(x,x)}$, of squared norm $Z_t$. For the second, $R^T(x,x)\le R^t(x,x)$ by the spectral expansion, so
$$
        E_{p_T}|v_x\rangle\langle v_x|\preceq R^t/Z_T .
$$
Apply scalar Jensen in each direction to bound $\|E_{p_T}v_x\|^2$. All kernels are continuous at finite size. Positivity of the spectrum and entrywise positivity play different roles here.

In particular for any $0<b<1/2$ with $\Phi_b>0$,
$$
             1-e^{-G_T}\ \le\
                  4b+\sqrt{d/2}\,/\,\Phi_b .                       \tag{4}
$$
Take the sign of a common centered isonormal Gaussian on $v_x$. One can sum over a countable real orthonormal basis, defining an arbitrary sign on the null failure set. This gives measurable gauge-invariant cuts. By uniform polar angle in the span of two vectors the chance of separation is $\arccos(c)/\pi$. It is at least $(1-c)/2$ by concavity on $[0,1]$ and at most $\sqrt{(1-c)/2}$ by the chord bound. Thus independent rows separate with mean at least $(1-e^{-G_T})/2$ and the actual pair with mean at most $\sqrt{d/2}$. For an unbalanced cut the independent probability is at most $2b$, and for a balanced cut at most $1/2$. The chance of a balanced cut is at most $\sqrt{d/2}/\Phi_b$. This proves (4).

By convexity of $G$ and (1),
$$
      \log(1+d)\le hG_B/(t-B)\le S^{-(1-\gamma-\sigma)+o(1)}.       \tag{5}
$$
Use (2), then take $b$ down to zero in (4). This yields $Z_T\to1$. In particular on the $s^4$ torus one can discard non-ground outer indices for bounded marks consuming $o(s)$ steps. Matching follows as in FT112 §5 using $G_{s/4}\to0$ and its pressure and Gibbs comparison inputs. Alone this step gives no lower of the form $S^{-a}$ with fixed $a<1$ on the first physical energy.

**One balance at a different period.** For use with [CR113 (1)](critic113.md) or [MC113 §§3–5](match113.md), keep $B/m\sim C\log S$, but allow $0\le\gamma\le1$, $G_B\le S^{\gamma+o(1)}$, $G_B=o(S/\log S)$. Take
$$
    h=m,\qquad T=4\lfloor s/(384\log S)\rfloor,\qquad
    \frac{\Phi_{1/16}}{\sqrt{(1+G_B)\log S/S}}\longrightarrow\infty .
                                                                    \tag{5a}
$$
Only this last lower is needed in place of (2). Indeed the first inequality in (5) gives $d=O(G_B\log S/S)$. By (4), $\limsup Z_T\le4/3$. Summing powers of the excited eigenvalues now gives
$$
    Z_{s/4}-1\le (Z_T-1)^{s/(4T)}\le 2^{-24\log S}=o(S^{-16}).
$$
This meets the small-error input of CR113 (1) for bounded marks. It also gives zero pressure excess in the limit by [PV109 (1)](phase109.md). On MC113's additional phase inputs, (9) there has $\alpha=0$. Its volume-first phase therefore agrees with the entire diagonal limit for the bounded smoothed algebra, with simple vacuum and lower edge $(3-\gamma)/C$, including $\gamma=1$. For that phase argument alone one can keep $T=s/4$, replace the denominator of (5a) by $\sqrt{(1+G_B)/S}$ and ask for the ratio to diverge at **every** fixed balance. Equations (4)–(5) again give $Z_{s/4}\to1$. This use of MC113 is separate from the direct proof below.

## 3. The same circle controls bounded local predictions

Put $D=X_{(T+h)/2}$, halfway along the long arc. Its density given $A,Y$ is $v_Av_Y/c(A,Y)$. Let $L$ denote the whole closed arc from $Y$ forward to $D$, including its temporal links. Given $Y,D$ the rest of $L$ is independent of $A$. In fact there is an information estimate in nats,
$$
 \begin{aligned}
 I(A;L\mid Y)+E_Y D_{\rm KL}(\mathcal L(D\mid Y)\Vert v_Y^2)
   &=E_J D_{\rm KL}(v_Av_Y/c\Vert v_Y^2)\\
   &=E_J[-\log c]\le \log(1+d).
 \end{aligned}                                                     \tag{6a}
$$
The first equality is the conditional entropy chain with reference density $v_Y^2$ for the last row. In the second the integral of $\log(v_A/v_Y)$ cancels by exchangeability of $A,Y$ and symmetry of the conditional density of $D$. Use (3) and Jensen for the inequality. At each finite size the positive kernels on compact spaces bound the logarithms. Compare the different pin order in [PA66 §3](pair66.md).

For every real $|W|\le1$ measurable on $L$, conditional Pinsker therefore gives
$$
   E|E(W\mid A,Y)-E(W\mid Y)|^2\le 2\log(1+d)\le2d .              \tag{6}
$$
This bound keeps the actual joint pins even for a growing mark. Replacing the whole long arc directly by a stationary law would give only an unspecified $o(1)$ after (4).

For a real gauge-invariant bounded local mark $|F|\le1$ supported from time zero through $O(m)$, set $q_k(x)=E[\tau_k F\mid A=x]$ under the $T$ circle. Take $\sigma+2p<\tau<1-\gamma$, $K\sim m S^\tau$ integral. For $K\le k<2K$, apply (6) to $\tau_k F$. Its prediction at $Y$ is $q_{k-h}(Y)$. The squared distance of the joint predictor from $q_k(A)$ equals its squared distance from $q_{k-h}(Y)$ plus $\|q_{k-h}\|_2^2-\|q_k\|_2^2$ by orthogonality. The squared triangle bound and a telescoping sum therefore give
$$
   \frac{1}{K}\sum_{k=K}^{2K-1} E_J |q_k(A)-q_k(Y)|^2
                       \le 8d+2h/K .                              \tag{7}
$$
Choose a minimizing $k$. If $\operatorname{Var}_{p_T}q_k\ge v>0$ on a subsequence, threshold $q_k$ uniformly on $[-1,1]$. Its independent separation probability averaged over thresholds is at least $v/2$ since $|x-y|\ge (x-y)^2/2$. The actual probability averages at most $\sqrt{8d+2h/K}/2=o(S^{-p})$. As in (4), with any fixed sufficiently small $b$, this contradicts (2). Hence the selected variance vanishes.

Here are details of the remaining spectral step. In periodic time at length $T$, $R^{T/2}$ at the opposite row can be used to pin both halves. For a direct comparison of the **prediction**, write $M_x$ for the row of the marked half-transfer from $x$ to that opposite row, containing $\tau_k F$. Entrywise $|M_x(z)|\le R^{T/2}(x,z)$. If $\psi$ is the positive unit Perron function then
$$
 q_k(x)\sqrt{p_T(x)}
  =Z_T^{-1/2}\langle M_x, R^{T/2}(x,\cdot)/\sqrt{R^T(x,x)}\rangle
  =Z_T^{-1/2}(R^k K_F\psi)(x)+o_{L^2}(1).                          \tag{8}
$$
Here $K_F$ is the normalized original marked slab. The squared error is bounded by $2(Z_T-1)/Z_T$, since the row norm of $M_x$ is at most $\sqrt{R^T(x,x)}$, and normalizing a nonzero vector $u$ toward a unit vector $\psi$ costs $\|u\|^2\|u/\|u\|-\psi\|^2\le2\|u-a\psi\|^2$ for $a\ge0$ and $\langle u,\psi\rangle\ge0$. Use $u=R^{T/2}(x,\cdot)$, $a=\psi(x)$ and integrate. Also $\sqrt{p_T}\to\psi$ in second norm by the same diagonal expansion. For marks centered on the $s^4$ law, $\langle\psi,K_F\psi\rangle=o(1)$ by the outer trace estimate. Consequently $\|R^{2K}K_F\psi\|\to0$ by (8) and contraction. Rescale after centering to keep the bound one.

Now apply FA112 (6) on the $s^4$ law to $X=(I-\tau_{2K})^2F/4$. Its spatial transfers use one transverse difference of width $O(K)$, allowed since $\tau<1-\gamma$. In the reflected norm $\|F-4X\|\to0$ since the ground outer contributions of the two translates are bounded by $\|R^{2K}K_F\psi\|$, and the outer tail costs $O(Z_T-1)$ in squared norm. This remains true after any spatial orthogonal projection. Thus the three exceptional spatial frequency strips of FA112 have vanishing reflected weight for $F$ in the stated iterated limit. Apply FA112 (4) with three spatial differences to the **original** $F$, of fixed physical time width. Off those strips the spatial multiplier stays away from zero at each fixed strip width. As in FA112 §3 this excludes every closed inner band $[0,E]$ for $E<3(1-\gamma)/C$ on the centered families. This step excludes static local weight even if a slow cutoff level is extremely rare.

## 4. A finite observation option

Assume [QS73 (1)](slabs73.md) at period $T$, $N=3s^3$, with $w=\lceil\log_2((1+\beta)NS^3)\rceil=O(\log S)$ by CQ111. Report the specified cells of diameter $1/(512\sqrt{1+\beta})$ on a closed strip of half-width $w$, allowing the independent holes there. There are $O((1+\beta)^{3/2})$ symbols per link. Instead of (2) one may test **all bits of this finite record** at centers $0,h$ with the same fixed balances and exponent. Indeed for a row bit of flip probability $u$, let $\widehat a(O_0)$ be its optimal binary decoder. Its error is at most
$$
 u+\sqrt{C\beta N2^{-w}/2}.
$$
By QS73, $I(X_0;X_h\mid O_0)\le C\beta N2^{-w}$ since $h>w$. Replace the second bit by an independent draw conditional on $O_0$, at the displayed Pinsker cost, and use optimality. Thus the decoder changes balance by at most its error and has flip at most $3u+O(S^{-3/2})$ by a union bound. This excludes fixed-balanced row bits with $u=o(S^{-p})$, exactly the contradiction needed in §§2–3. Equivalently slacken $p$ slightly for (2). For (5a) it suffices to use the strip version at balance $1/32$. A row flip within a bounded multiple of its vanishing denominator would give a strip flip within a bounded multiple at this smaller balance. The record remains large. A fixed list of test observables would give no such guarantee.

## 5. Scope and adverse cases

* For a symmetric two-state sign of physical energy $e$ with transfer $R=P+e^{-e/m}(I-P)$, $P$ the projection onto constants, the exact flip is
$$
       \frac{(1-e^{-eh/m})(1-e^{-e(T-h)/m})}{2(1+e^{-eT/m})}.
$$
This follows by multiplying both off-diagonal transition entries before summing both orientations. For $e=S^{-2}$ it tends to zero faster than (2) permits, despite (1). For fixed $e>0$ both tests pass.
* For a massive free oscillator field with mass $\mu>3/C$ on the usual spatial torus, (1) holds by [MC107 §4](match107x.md). The Gaussian coordinate at frequency $\omega$ has ordinary circle correlation $\rho=\cosh((T/2-h)\omega/m)/\cosh(T\omega/(2m))$, by summing the two geometric tails of the periodized exponential covariance. For $\omega\ge\mu$ this is uniformly bounded away from one. Expanding in product Hermite polynomials, all nonconstant correlations have modulus at most $\sup\rho$, since a degree $j$ factor contributes $\rho^j$ by the Gaussian generating function. Hence every fixed-balanced bit has flip bounded below. For the massless field with zero oscillator removed the lowest $\omega\asymp S^{-1}$ gives $1-\rho=O(S^{\sigma-1})$. Its sign has flip $\arccos(\rho)/\pi=O(S^{-(1-\sigma)/2})$, violating (2). The momentum cube also violates (1).
* To distinguish the scope, fix $0<\gamma<1$ and $1-\gamma<r<1$. Tensor a fixed fast sign with a two-state factor of energy $S^{-r}$, now taking $P$ to project on $(\sqrt{1-S^{-2}},S^{-1})$. The latter row has rare-state probability at most $S^{-2}+e^{-S^{1-r}/4}$ at period $T$. Any fixed-balanced bit must separate the fast states on the common slice. By independence and the fast flip formula it passes (2). Yet $Z_{\lceil m S^a\rceil}$ has lower limit at least two for all $0\le a<1-\gamma$ and FA112 (3) fails at this $\gamma$. Choosing a smaller admissible $\gamma$ in (1) for this toy can change that comparison. For the converse take an equiprobable sign with $\sigma+p<r<1-\gamma$. It passes FA112 (3) and fails (2). These controls concern transfer spectra and rows outside the Wilson identification.

**Method and decision.** The projection comparison uses [Anand Louis, Prasad Raghavendra, Prasad Tetali and Santosh Vempala, §3.1 and Lemma 3.5](https://tetali.math.gatech.edu/PUBLIS/LRTV2.pdf#page=8) and [Mark Braverman and Dor Minzer, ITCS 2023, end of §2 and §3.1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol251-itcs2023/LIPIcs.ITCS.2023.26/LIPIcs.ITCS.2023.26.pdf#page=13) as motivation. The former estimate separated projections by orthogonality of eigenvector columns. Here (3) uses the longer thermal diagonal. The latter preprocess on a small-set expander before rounding. Such expansion is unavailable here, so (4) and (7) retain a square root. No graph result is imported. The main code search for small-set expansion and open PR search for Wilson hypercontractivity returned no hits. The mass-gap PR screen included #10133 and #10114. Earlier [TN51](tensor51.md) uses a stationary crossing and [CR112](critic112.md) bounds purity by fitting a thermal kernel to cells.

Keep (3), (4), (6a), (6) and (7) as finite Wilson estimates. Test (2) first at $h=m$, retaining the whole noisy strip if using §4. A fixed-balanced bit changing with probability $o(S^{-p})$ rejects the proposed lower at that exponent. A single-link or a rare-set bound alone cannot validate it. The early heat upper and the balanced lower remain unresolved. [Finite check](heat113.py) and [output](HEAT113.txt) enumerate the $2^{12}$ closed paths of a nonuniform two-state transfer, compare to the powered kernels in (3) and (6), and separate both a wrong marginal and a dropped return arc. The overlaps involving square roots and angles use floating point. All path weights and conditional predictions use rational arithmetic. These are algebra tests only. Independent proof and continuum identification remain open.
