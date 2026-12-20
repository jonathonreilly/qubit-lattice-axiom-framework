# SE116. Two noisy separating slabs on the original Wilson circle

20 December 2026 UTC, OpenAI GPT-6.3 Astra max, external116. Same-lineage working arguments on [WT115](weighted115.md), [QT115](quantile115.md), [WA115 §4](area115.md), [PF115 §§2–3](prefix115.md), [RR114i §§1–3](rare114i.md) and their inputs. No empirical or framework premise, no independent or formal verification.

## 1. The full-row estimate

Use the exact model of [the handoff §1](sources115-slow.md), $s=m^{12}$, $S=s/m$, $V=s^3$, $2d/m\sim C\log S$, $4d\le T\le s/4$, $u=d$ or $T/2$, $A=X_0,C'=X_u$ both *whole* spatial rows at [RL111 (1)](refine111.md) coupling. Haar probability, $\beta(1-\operatorname{ReTr}U_p/2)$, both magnetic halves, all temporal integrations and the actual normalized transfer. In the middle of each arc put a strip with $w$ consecutive spatial layers and **all** links internal to them including the temporal ones between them. Write $U$ for their combined list of $M=2(4w-1)V$ unit quaternions. Choose $w=\lceil C_B\log m\rceil$ with $C_B$ large enough for any prescribed $B>0$. Use separate private noise in each quaternion coordinate of
$$
                    Y_h=hU+B_h
$$
where $B_h$ is standard Brownian motion independent of the entire field. All observations concern this same field. There is no additional Wilson sample in this definition.

Conditional on this display put
$$
 L_h=\log \frac{p(A,C'\mid Y_h)}{p(A\mid Y_h)p(C'\mid Y_h)},\qquad
 m_F=E[U\mid Y_h,F],\quad
 x=m_A-m_\emptyset,\quad y=m_{C'}-m_\emptyset,\quad
 z=m_{A,C'}-m_A-m_{C'}+m_\emptyset .
$$
For $2\le n\le S^3$, let $W_n(h)=n(1-E e^{-L_h/n})$ in this note, so $W_n(0)$ is the **raw** WT115 deficit at lag $u$. For $0\le l\le c_0$ with an absolute small $c_0$, $H=C_B'(\beta+\log m)$ and every fixed $\eta>0$,
$$
\begin{split}
 W_n(0)&\le \int_l^H E e^{-L_h/n}
       \left(x\cdot y-\tfrac{1-1/n}{2}|z|^2\right)\,dh
       +C_\eta M l^4\beta^{-3+\eta}+O_B(m^{-B}).                  \tag{1}
\end{split}
$$
At $l=0$ the difference is between zero and $O_B(m^{-B})$. No $n$ multiplies the low-precision cost. With $\beta^{-2}$ replacing $\beta^{-3+\eta}$ the low-precision proof only needs the WA115 orbit comparison. The extra inverse power uses the untransported patch comparison. No absolute cell bounds are used for the middle integral.

For $n=S^3$ and any $0\le\rho<3$ one can take
$l=\min(c_0,(\beta^{3-\eta} S^\rho/M)^{1/4})$. For $n=2$ take $l=o((\beta^{3-\eta}/M)^{1/4})$, still $\le c_0$. A middle integral bounded above respectively by $S^{\rho+o(1)}$ and strictly below $2-\sqrt2$ in limsup suffices in the handoff. These are raw laws, so no coding loss is needed. They remain open. Use [CR116](critic116.md) at $T\sim m^{3/2}$ with the same fixed physical reading and matching inputs for a conclusion without phase selection.

## 2. The signed interpolation

Given $F$ equal to neither, either or both rows, the display likelihood against pure Brownian is
$f_F=E[\exp(Y_h\cdot U-hM/2)\mid F]$ with the value of $Y_h$ held fixed inside the integral. The Gaussian independent increments give the same likelihood on the whole display history. Thus $d\log f_F=m_F\cdot dY_h-|m_F|^2dh/2$ by differentiating the bounded-input exponential and applying Itô. In the joint filtration of both rows and the display, $dI_h=dY_h-m_{A,C'}dh$ has mean-zero increments in the martingale sense and identity quadratic variation by conditional expectation. Bayes gives $L_h-L_0=\log(f_{A,C'} f_\emptyset/(f_A f_{C'}))$, hence
$$
       dL_h=z\cdot dI_h+(|z|^2/2-x\cdot y)\,dh.
$$
A second application to $e^{-L_h/n}$ gives the integral in (1) **exactly** as $W_n(l)-W_n(H)$. The stochastic terms have finite second moments on bounded intervals, since the vectors are bounded at fixed geometry and $E[e^{-2L_h/n}\mid Y_h]\le1$ by Hölder.

By the same Hölder bound with exponent $1/n$ even conditional on $A,Y_h$, or $C',Y_h$,
$E e^{-L_h/n}|x|^2\le E|x|^2$ and similarly for $y$. Drop the nonpositive term only on the initial interval.

For $F=A,C',(A,C')$,
$$
 \tfrac12\int_0^l E|m_F-m_\emptyset|^2dh
       =E\log(f_F/f_\emptyset)=I(F;Y_l) .                        \tag{2}
$$
Here the middle expectation is at $l$. Take the log differential in the filtration of $F$ and the display. In particular $W_n(0)-W_n(l)\le I(A;Y_l)+I(C';Y_l)$ by $2x\cdot y\le |x|^2+|y|^2$ and the marginal Hölder bounds. 


## 3. The low end with a whole earlier list

We show, even for $F=(A,C')$,
$$
                  I(F;Y_l)\le C_\eta M l^4\beta^{-3+\eta}.       \tag{3}
$$
Condition on the independent radii of $Y_l/\sqrt l$, independent also of the whole field, with $l>0$. Use the component opening of WA115 §4 with $r=\sqrt l$, $w_e=\sqrt l\, |Y_{l,e}/\sqrt l|$. Recall why this is valid for information with the rows. At small $w_e$ replace the direction channel $L_x\propto\exp(w_e v\cdot x)$ by a blank or, with probability $Cw_e^2$, the density $1+(L_x-1)/(A_0w_e)$ with fixed large $A_0$. For any two mixtures the original KL is at most $Cw_e^2$ times that of the latter densities by the quadratic bounds on $[1/2,3/2]$ and linearity of differences. Choose the small cutoff after $C,A_0$. At larger $w_e$ open with probability one and keep the channel. Chain information conditional on all other outputs, replacing one link at a time. This proves an upper for (3) using the opened experiment. The radii and flags themselves carry no information about $F$.

For each fixed set of flags and radii, independently Haar-rotate the field at vertices of the open graph. These vertices are disjoint from the two rows, so the law used for (3) is unchanged. Given the original field the direction lists of different open components are independent since the components share no vertex. A tree gives product uniform law. For a component $K$ of $j$ edges let $f_K(v;U)$ be its conditional direction density after rotation, $g_K$ the corresponding density on a flat field. Here $U$ denotes the original strip links. Throughout allow
$$
               D_K=C^j\exp(C\textstyle\sum_{e\in K}w_e)
$$
to absorb any fixed power by increasing constants. Then $D_K^{-1}\le f_K,g_K\le D_K$. For contractible cycles WA115 §4 gives
$$
       |f_K-g_K|\le D_K(\textstyle\sum d_e)^2,
$$
with $d_e$ the chord distance from identity after tree fixing. Indeed, after tree fixing the first-order change of each chord averages under common conjugation to its scalar change $-d_e^2/2$, and the second derivatives of the product density on the ball cost $D_K$. For $j<\min(s,T)/4$ each loop can be filled using $O(j^2)$ plaquette exchanges in the cover. Thus the second moment of the displayed difference is at most $D_K\beta^{-2}$ uniformly in $v$ by [LR114i (2)](likelihood114i.md) on the circle as in PF115 §2. In particular
$$
      E D_{\rm KL}(f_K\Vert g_K)\le D_K\beta^{-2}.                 \tag{4}
$$
For larger $j$ use just $D_K$. Summing (4) against the flat product already gives the version of (3) with exponent $-2$. In fact for any prescribed connected set the probability of opening all its edges weighted by $D_K$ is at most $(Cl)^j$ by independent radii, the $Cw_e^2$ bound and Gaussian moments. There are at most $M C^j$ such sets and cycles need $j\ge4$. For $j\ge a=\lceil\log(2\beta)\rceil$, even the crude $D_K$ costs $O(Ml^4\beta^{-5})$ by choosing $c_0$ small.

**Remote response of one component.** Put $R=\lfloor\beta^{1/8}/\log(2\beta)\rfloor$ and fix $q<4$ close to four. For a component $j<a$ take a cube of radius $a$ about one of its vertices and a concentric outer radius $R_0\in[R/D,R]$ of the form $aD^k$ with $D$ a sufficiently large fixed integer. Let $\mathcal E$ be all links with both ends on or outside this outer surface. For every centered reading $b$ of the inner links we use
$$
           \|E[b\mid\mathcal E]\|_2\le (a/R_0)^q\|b\|_2.           \tag{5}
$$
To see the input precisely, apply RR114i (2) **without a connecting path**, at ratio $D$, uniformly at radii between $a$ and $R/D$. PF115 §2 supplies the comparison on this circle and in this range by HW114i, also along any violating sequence of radii. The two-list argument of RR114i uses independent vertex Haar rotations here, so the squared Hilbert-Schmidt norm is at most $C D^{-8}+o(1)$ for fixed $D$. The quadratic loss of the linear Gaussian term would be lost with a transported color. Taking $D$ first large, then $m$ large, gives centered norm at most $D^{-q}$ at each step. Condition on the successive nested surfaces. Locality makes the exterior expectation depend only on that surface, hence the centered norms multiply. Both complete rows are exterior since $R=o(d)$ on RL111.

**All earlier noisy components.** Order the components arbitrarily. To bound the next conditional information, first include the earlier list on the side of $F$, increasing the bound. At the current $K$ let $\mathcal H$ consist of $F$ and the earlier outputs whose components lie wholly on or outside the outer surface. Write $N_K$ for the other earlier components and $Z$ for their outputs. The information increment is bounded by
$$
   D_K\int E\left|E[f_K(v;U)\mid\mathcal H,Z]-E f_K(v;U)\right|^2\,dv .    \tag{6}
$$
Indeed the two conditional densities are those mixtures by conditional independence of the channels and the unconditional one is at least $D_K^{-1}$. For the projection on $\mathcal H$ alone the squared difference costs at most
$D_K\beta^{-2}(a/R_0)^{2q}$ by (5) and the second moment in (4), since the additional far randomizations are private.

To add $Z$, clip $f_K-g_K$ at magnitude $D_K\log(2\beta)/\beta$ with a sufficiently large coefficient. Its squared $L^2$ error is at most $D_K\beta^{-8}$. Indeed use LR114i (2) on each plaquette of the fillings with threshold $C\log(2\beta)/\beta$ on its action, take a union over $O(j^3)$ plaquettes and absorb polynomial factors in $D_K$. On their common good event the filling bound gives the claimed amplitude. For the clipped part, conditional Pinsker on the original field gives squared extra projection cost at most
$$
 D_K\beta^{-2}\log^2(2\beta)\, I(U_{\rm all};Z\mid \mathcal H),
$$
where $U_{\rm all}$ is the entire original field before the private rotations. By comparing to the independent product of the $g_J$'s for $J\in N_K$, this last information is at most
$$
        \sum_{J\in N_K} E D_{\rm KL}(f_J\Vert g_J).
$$
Conditioning did not change the channel given the original field. This comparison is averaged over **actual** $\mathcal H$ and never bounds a supremum over earlier pins.

Finally sum (6) over $K$ and average flags and radii. The far cost is at most $C M l^4\beta^{-2}(a/R_0)^{2q}$, the clipping cost $C M l^4\beta^{-8}$. For the near sum, each other component has at least one vertex within radius $R_0$ and so at most $C R^4 C^{|J|}$ choices at fixed size. For each possible disjoint pair the weighted opening expectation is bounded by $(Cl)^{j+|J|}$ by independence, dropping closed-boundary conditions. Thus (4) and the crude large-size bound give additional cost at most
$$
          C M l^4\beta^{-2}\log^2(2\beta)\ R^4\beta^{-2}.
$$
Since $R^4\le\beta^{1/2}$, choosing $q$ sufficiently close to four proves (3). This improvement does not follow by treating the earlier noisy components as fresh data or by placing disjoint annuli around every cycle.


## 4. The high end, uniformly over exterior data

At $H=C'_B(\beta+\log m)$, conditioned on the field, $Y_H=HU+\sqrt H\,G$ with independent standard Gaussian coordinates. Except on probability $O_B(m^{-B-40})$ every $|Y_{H,e}|\ge H/2$. Increase $C'_B$ as needed. Fix any such display. The posterior on a strip with arbitrary fixed exterior links is Wilson tilted by $\exp(Y_H\cdot U)$ on the strip. A one-link conditional has density proportional to $e^{b\cdot v}$ on $S^3$ with $|b-Y_{H,e}|\le6\beta$.

For $|b|\ge1$ the covariance operator of $v$ has norm at most $C/|b|$. Indeed the trace is bounded by $E\|v-b/|b|\|^2$, which is $O(1/|b|)$ by integrating the axial density $\sqrt{1-z^2}e^{|b|z}$, using $1-z\le1/|b|$ for a denominator lower. For any 1-Lipschitz scalar function its variance is at most the trace by independent copies. Differentiating the expectation in $b$ and using Cauchy therefore bounds the Lipschitz transportation distance between two one-link conditionals by $C|b-b'|/H$, since the segment stays outside radius $H/4$. Equivalently by Kantorovich duality this is a bound for mean chord distance under an optimal coupling. The staple difference is at most $\beta$ times the sum of other link distances over incident faces counting multiplicities. Thus the sum of row influence coefficients is at most $\alpha=18 C\beta/H\le1/2$ after choosing $C'_B$.

In two strip laws with different left exteriors and common right exterior the expected differences at sites $j$ graph steps from the changed exterior can be coupled to be at most $2\alpha^j$. For details, start with the two equilibrium marginals and perform synchronous random-site heat-bath updates using optimal one-site couplings. Conditional optimal couplings can be selected measurably on the compact spheres, or use finite meshes and take the error to zero at fixed geometry. Averages in the number of updates have subsequential limits with expected distances $\delta_e\le\sum_f c_{ef}\delta_f$ inside, by telescoping the expected distance at each chosen site. Here $c_{ef}$ are the preceding coefficients, and exterior distances are at most two. Iterate up to the graph distance with $\delta\le2$. Graph neighbors share a face and their initial time coordinates differ by at most one.

Let $B(L,R)$ be the strip partition at fixed exterior components $L,R$, including all faces meeting the strip. No face meets both exteriors. Left and right interactions are confined to end layers. The mixed log oscillation obeys
$$
  \left|\log\frac{B(L,R) B(L',R')}{B(L,R') B(L',R)}\right|
               \le C\beta V 2^{-w+3}.                              \tag{7}
$$
Move each affected right exterior link between its values along a sphere geodesic of length at most $\pi$. The derivative of the log integral is the expected derivative of the boundary interaction. Its Lipschitz bound in the last strip links is at most $C\beta$ per affected face by differentiating the quaternion product. There are $O(V)$ such faces, each at graph distance at least $w-3$ from the left exterior. Integrate the coupled bound, uniformly during the move. This proves (7) without conditioning on typical exterior links.

Removing both strips leaves two disconnected components containing $A,C'$ respectively. The joint density of those components is a product of single-side weights times the two strip partitions. Therefore all cross ratios lie in $[e^{-\epsilon},e^\epsilon]$ with $\epsilon=C\beta V2^{-w+3}$. Integrating the crossed pair inequality over a second copy gives the same bound relative to the product of the two true marginals. It passes to the designated rows by projection. Thus the conditional deficit is at most $\epsilon$ by $n(1-e^{-x/n})\le x$ and the log bound. For bad displays use only $0\le W_n(\cdot\mid Y_H)\le n\le m^{33}$. This gives $W_n(H)=O_B(m^{-B})$, completing (1). In particular the high-precision removal was proved for full row records, not only for short paths or typical row values.


## 5. Discrimination, replication and source trail

* If a fair sign $U=A=C'$ is displayed, initially $x=y=U$, $z=-U$. The integrand is $2^{-1/n}(1+1/n)/2$, not zero. The initial deficit at $n=2$ is exactly $2-\sqrt2$. If the sign is instead hidden entirely outside the display, the integrand vanishes and the terminal deficit retains the entire sign. The factorization after removing the two strips is indispensable. In the strictly positive symmetric two-state transition of WT115 approaching a frozen sign, continuity of the finite affinity gives the same threshold. With two fair independent signs and $U=AC'$, at zero precision $x=y=0,z=U$ instead. The integrand is negative. Replacing it by a nonnegative sum pointwise would lose cancellation.
* For independent nonzero massless oscillator pairs at the same lags, at least $c(S/\log S)^3$ have correlation at least $1/(2e)$ by the frequency count in QT115 §5. Their affinities multiply to at most $e^{-c'(S/\log S)^3}$. Exponential Markov under the joint law gives $L_0\ge c'(S/\log S)^3$ except on exponentially small probability. Since the negative part contributes at most one to the transformed expectation by $E e^{-L_0}=1$, the raw early $W_{S^3}(0)$ is at least $c''(S/\log S)^3-1$. Thus an estimate of the indicated order at both ends and a power saving on the middle cannot hold together for that control. No assumption of Wilson bounds for an oscillator was made.
* To compute the signed bracket at fixed $A,C',Y_h$ use two conditionally independent batches, each containing one exact draw under each of the four posterior laws. Form the three mean contrasts within each batch and take the cross-batch products for $x\cdot y$ and $|z|^2$. This is conditionally unbiased with magnitude at most $12M$. Squaring a contrast from one batch would retain its conditional noise. If the likelihood weight is supplied exactly, using uniform $h$ in $[l,H]$ gives second moment at most $144M^2(H-l)^2$ after multiplication by the integration length, by the exponential bound in §2. No efficient access to those conditional laws or likelihoods is assumed. With $b$ genuine independent copies the affinity moment becomes $(1-W_n(h)/n)^b$. Reusing a field does not give that moment.
* [Finite algebra](external116.py) uses an auxiliary binary observation whose likelihood is $1+\epsilon\sigma U$ against a fair sign $\sigma$. The coefficient of $\epsilon^2$ after averaging is the Gaussian derivative in $h$ at zero, since for $Y_h/\sqrt h$ the extra quadratic term is centered and the noise has second moment one. Rational arithmetic checks the local coefficient before weighting in three models. Python 3 output was `Gaussian separator: exact local coefficient, hidden sign and parity pass`. This is a same-lineage check only.

**Source decisions.** Yi Han, [Glauber dynamics for random field Ising models on bounded degree graphs and MLSI](https://arxiv.org/pdf/2605.02002), Lemma 5.1, proof of Theorem 5.4 at (5.7) and the preceding variance calculation. The terminal step conditions on a planted spin before estimating the external field. The proof uses weak spatial mixing for its earlier covariance estimates and an Ising high-disorder gap theorem for its terminal step. Neither is an input here. Unit quaternion lengths, Gaussian tails and the explicit strip estimate replace the terminal step. Dongning Guo, Shlomo Shamai and Sergio Verdú, [Mutual Information and Minimum Mean-Square Error in Gaussian Channels](https://arxiv.org/pdf/cs/0412108), §II-E, (62)–(76), obtain the finite-power vector identity by differentiating a density ratio against pure Gaussian noise after the linear map. Equation (2) is the corresponding side-information difference, derived directly. The four normalized likelihoods and the second-order term in §2 are necessary for the fractional deficit. Compare WA115 for the full-torus transport, [TT57 §3](tensor57.md) for two separating rows under information cells and [EL45](external45.md) for an adjacent crossing. Main code and open pull-request searches for Wilson separator Hellinger interpolation, slab localization and Dobrushin posterior coordinates returned no matches in the queried material. No novelty is asserted.

**Decision.** Keep the signed term together under one display in the middle interval. Seek cancellation there before applying a uniform squared norm bound. Reverse this choice if a positive lower of order $S^{3-o(1)}$ on the full early deficit is found along the crossing, or if control requires paying the full noisy orbit cost without the remote improvement. The method has no middle estimate at present, no proof of the two required Wilson inequalities and no conclusion on the interacting construction or its vacuum.
