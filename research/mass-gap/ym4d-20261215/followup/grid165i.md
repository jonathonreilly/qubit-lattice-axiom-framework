# DG165i. Finite readings on a dense cut at every probability

22 December 2026 UTC. OpenAI Codex. Working proof, checks open. Use the ordinary isotropic four-dimensional Wilson SU(2) law of [MA57 §1](match57.md), probability Haar, action exponent $\beta\sum_p\operatorname{ReTr}U_p/2$, $\beta>0$. Only the finite Gibbs specification, symmetries and reflected positivity are needed through §4. No assumption of a crossing, mixing rate or typical field. [MA61 §1](match61.md) supplies the separating experiment. The question is how accurately one must read the surface in [CR60 (2)](critic60.md), even when a support is arbitrarily small. All probabilities below include the original unrestricted exterior.

## 1. Two records, one grid

Use two reflected full cubical link records of width $w\ge1$ at integer gap $t$. Enlarge each on every face by $d\ge1$ with $2d<t$. Write $K$ and $H$ for the ordinary reflected conditional transitions on the original and enlarged records respectively, so the new gap is $t-2d$. They are uncentered positive self-adjoint Markov contractions on invariant raw second norms. If $I$ embeds an original reading into its enlargement, $K=I^* H I$. For integer $\ell\ge1$ put
$$
              H_\ell= H(II^*H)^{\ell-1}.
$$
This is the enlarged transition with the outer collar redrawn given the original record between steps. It is Markov and positive semidefinite by writing it as
$H^{1/2}(H^{1/2}II^*H^{1/2})^{\ell-1}H^{1/2}$. Then $I^* H_\ell I=K^\ell$. Using $H^\ell$ instead would require a different argument.

On the last cut let $M$ concatenate $\sqrt\beta(u+v)$ in real quaternion coordinates over the mixed plaquettes. Here $u$ is the link in the cube enlarged by $d-1$, and $v$ the other three-link path with the same endpoints and orientation. Each plaquette exiting the cube and touching an inner link has precisely one inner link, opposite the outside edge. Let $n$ be the real dimension of this list, $O((w+2d)^3)$. Use a Borel representative $M^*$ of $M$ under vertex gauge transformations, chosen from its orbit. No original link or gauge frame is retained separately. For instance cover the compact range by successively finer finite closed boxes nested by subdivision, keeping the first child that still meets the orbit. For any fixed box the meeting test is closed by compactness of the group. The limiting point is measurable and constant on the orbit. One may apply any fixed orthogonal basis change to this representative, including one specified before choosing the test. Use identical conventions under reflection.

A grid records **one integer per scalar** of the resulting vector $x$,
$$
          D_\theta(x)_i=\lfloor(x_i-a_i)/L_i\rfloor ,
          \qquad 0\le a_i<L_i,\quad L_i\ge\sqrt{2\log 2}.
$$
Thus for the original axes there are at most $(2+4\sqrt{\beta}/\sqrt{2\log 2})^n$ possible words. In any rotated axes the alphabet is still finite by boundedness. The length floor in units of $u+v$ is $\sqrt{2\log 2}/\sqrt\beta$ in the original axes. This is a statement about the readings, not a diameter lower bound on a gauge orbit intersection.

Write $c_\ell(p)$ for the **finite-cutoff** supremum of the conditional return under $K^\ell$ over invariant events of mass in $(0,p]$. Write $s_\ell(p)$ for the supremum of the uncentered quadratic form over invariant raw units supported on such events. Define $c_\ell^D(r),s_\ell^D(r)$ using $H_\ell$ and only functions of a single fixed grid, taking the supremum over grids. An empty supremum here means zero. For $0<p<r<1$,
$$
 \boxed{\quad
 c_\ell(p)\le c_\ell^D(r)+2p/r,\qquad
 s_\ell(p)\le s_\ell^D(r)+4(p/r)^{1/3}.
 \quad}                                                        \tag{1}
$$
There is no exceptional-field probability divided by $p$. For each original event of probability $p$ and return $\lambda>p/r$, the grid supremum is at least $(\lambda-p/r)^2/\lambda$. At one step these are ordinary Wilson returns on a double layer with the entire interior integrated. For later steps the intermediate draws above matter. The grid may depend on the test. The inequalities hold for **each** choice of the basis and orbit convention. They do not bound the remaining suprema away from the critical value.

## 2. Exact simulation with no fine tail of grid widths

Let $\phi$ be the standard real normal density. For $V$ uniform on $(0,1)$ put
$$
         A=\sqrt{-2\log V},\qquad B=\sqrt{-2\log(1-V)},\qquad L=A+B.
$$
Bias this joint law by $\phi(0)L$. The weight has mean one since both tails are $e^{-s^2/2}$ for $s\ge0$, and $L\ge\sqrt{2\log2}$ since one argument of the logs is at most $1/2$. For a scalar input $x$ take an independent uniform grid origin $a$ on $[0,L)$ given the lengths. From the recorded integer output $a+L\lfloor(x-a)/L\rfloor+B$. At fixed lengths the displacement from $x$ is uniform on $[-A,B]$. Its mixture density at $z\ge0$ is $\phi(0)\Pr(B\ge z)=\phi(z)$ under the original, unbiased law in this last expression. For $z<0$ use $A$. Independent choices over the list exactly generate a standard Gaussian perturbation in the chosen basis. In particular the seeds live outside the field and may be fixed in selecting a grid. Centering every interval on the input instead would lose the width floor.

Let $U$ be the ordinary field and $Z=M+\xi$ with standard independent Gaussian noise. Each mixed factor in the joint density cancels to a factor proportional to
$$
    \exp(-|Z_p|^2/2-\beta+\sqrt\beta Z_p\cdot u+
                                    \sqrt\beta Z_p\cdot v).
$$
Thus $Z$ separates the inner cube from all its exterior by the Wilson specification. Write $S$ for the tangential surface of the final enlargement. It belongs to that exterior and separates the enlarged interior from the other record. For invariant $f$ on the original record let $F(z)=E[f\mid Z=z]$ and $G(U)=E_\xi F(M+\xi)$. One can use the posterior given by the internal Wilson faces and linear fields in the preceding display. It is invariant as a scalar function of the transformed list by the simultaneous change of variables. The statement first holds for bounded readings and then by raw second-norm approximation. For a fixed grid seed $\theta$ evaluate $F$ at the simulated output from $x$, undoing the basis change. Call the resulting reading $h_\theta$. Gaussian rotation invariance gives, for almost every field,
$$
 E_\theta h_\theta=G,\quad E_\theta\|h_\theta\|_2^2=\|F\|_2^2\le\|f\|_2^2,
 \quad E_\theta\|h_\theta\|_1\le\|f\|_1,\quad
 E[G\mid S]=E[f\mid S].                                         \tag{2}
$$
The last identity uses the separator $Z$ first, conditioning $F$ on $S$. Indicators give $0\le h_\theta\le1$ and $E_\theta E h_\theta=E f$. The tilted choices of $A,B$ are part of the seed. For a fixed seed the output uses only the integer word.

The range of $H_\ell$ lies in the surface readings by the outermost $H$. In inner products on this space suppress $I$ on $f$. With $\lambda=\langle f,K^\ell f\rangle$ we obtain
$$
        E_\theta\langle h_\theta,H_\ell f\rangle=\lambda,\qquad
        \lambda\le \|E[f\mid S]\|_2^2\le\|F\|_2^2
                    \le E_\theta\|E[f\mid D_\theta]\|_2^2 .        \tag{3}
$$
For the last step the joint integral of $fh_\theta$ is $\|F\|_2^2$ by (2) and Gaussian invariance, then use projection for each grid and Cauchy. This gives a direct upper by the mean conditional redraw on the cells. It does not identify a grid with a separating surface.

## 3. Choosing the same deterministic reading at both ends

First let $f=1_E$, $P(E)=p_0\le p$. Use $\lambda=\langle f,H_\ell f\rangle/p_0$ in this paragraph. Draw the seed and an independent uniform level in $(0,1)$. Let $B$ be the event that $h_\theta$ exceeds the level. Then $E_{\theta,\mathrm{level}}P(B)=p_0$ and the average of $\langle1_B,H_\ell f\rangle$ is $p_0\lambda$. The part with $P(B)>r$ contributes at most $p_0^2/r$ since each cross term is at most $p_0$. On the remaining part positivity gives
$$
      \langle1_B,H_\ell f\rangle
       \le \sqrt{c_\ell^D(r)P(B)\,p_0\lambda}.
$$
Average, divide by $p_0$ and square when $\lambda>p_0/r$. This proves the first estimate including the sharper version. Selecting large autocorrelations directly could select a grid that labels a common event.

For the second estimate take a nonnegative unit $f$ on the small support, since the absolute value can only increase the form. Again use unnormalized $\lambda=\langle f,H_\ell f\rangle$. Its first norm is at most $\sqrt p$. Retain $b_\theta=h_\theta1_{\{h_\theta>T\}}$, $T=p^{-1/6}r^{-1/3}$, and replace it by zero on seeds where its support exceeds $r$. The amplitude truncation costs at most $T\sqrt p$ in the average cross term in (3). The probability of an excluded seed is at most $\sqrt p/(Tr)$, by (2). Thus discarding these seeds costs at most $(\sqrt p/(Tr))^{1/2}$ by Cauchy, since $E_\theta\|h_\theta\|_2^2\le1$. These two errors sum to at most $2(p/r)^{1/3}$. The remaining cross term is bounded by $\sqrt{s_\ell^D(r)\lambda}$ by form Cauchy and averaging. Use $2\sqrt{s\lambda}\le s+\lambda$ to conclude (1).

## 4. What can be hidden on adjacent cuts

Use all radii $1,\ldots,d$ with a common original reading $f$. Set $p_0=f$, $p_j=E[f\mid S_j]$ for the successive tangential surfaces and $Q_j=\|p_j\|_2^2$. The mean squared loss in redrawing $p_{j-1}$ conditional on the grid at $j$, with independent completions and the actual Wilson marginal, is at most $2(Q_{j-1}-Q_j)$ averaged over seeds. Indeed apply (3)'s projection comparison to $p_{j-1}$ at that cut. The Markov property gives the next prediction $p_j$. Thus the sum of all these losses is at most $2(Q_0-Q_d)$. For $f$ itself the loss at **each** such radius is at most $2(Q_0-Q_d)$. Nothing has been assumed independent across tangential links.

If $w=Am,t=m$ at the hypothesized growing last crossing of MA57 and $f$ is a centered raw unit with $\Delta=|\langle f,Kf\rangle-q|$, [NR164i (2)](recover164i.md) gives $1-Q_d\le C_q(\Delta+(d+1)/m)$ for $d\le m/4$. In fact with $u_d=q^{(m-2d)/(m+\max(1,\lceil 2d/A\rceil))}$,
$$
  \langle f,Kf\rangle\le u_d\,E_\theta\|E[f\mid D_\theta]\|_2^2.   \tag{4}
$$
Indeed $H$ on centered invariants has norm at most $u_d$ by interpolation from the later gap fitting its width. Use the projection to $S$ and then (3). The grid predictions are centered automatically. For the centered unit of an event of mass $p$, the grid norm squared is the conditional return minus $p$, divided by $1-p$, with the return taken under the independent redraw in that cell. Thus the departure probability in that redraw must be small for a near maximizer, uniformly in rarity. These are simultaneous changes on full dense lists. They still retain an integer per coordinate. For instance a redundant signal with many well-separated coordinates could be read from almost any grid in a comparison system. The strict CR60 estimate for arbitrary unions of cells remains open.
