# LY172i. All fixed local histories recover the force exponent

22 December 2026 UTC. OpenAI Codex. Working proof for the homogeneous Wilson law of [ST172i §1](star172i.md). Independent verification open. The argument below uses layers **beyond** the observation. It improves [RC76 (2)](recovery76.md) and [AQ172i (1)](angular172i.md) for every fixed support when the distances to the pins grow. The gain comes from applying the inverse to a difference at the following layer, instead of paying separately for the two probabilities.

## 1. Statement

Use $x=X_0,z=X_a,y=X_j$, $a=j-k$, $n=2j$ and $J=E|d_e|^2$ of ST. Transport the first $l$ spatial rows into the starting frame along their vertical lines, writing them as $V_1,\ldots,V_l$. Use a fixed finite spatial cube about $e$, with all its internal links, and retain these links at each of the $l$ times. Write $p_a^{(l)},p_j^{(l)}$ for the two densities of this record given $x,z$ and $x,y$ respectively. All norms below use probability Haar. The two densities are evaluated at the pins of the **same ordinary path**. Put
$$
                  B_l=E\|p_a^{(l)}-p_j^{(l)}\|_2^2.
$$
For each fixed record and $0<q<1$, for all sufficiently large $a,s$ with thresholds depending only on the record and $q$,
$$
 \boxed{\qquad I((V_1,\ldots,V_l)_{\rm record};z\mid x,y)
                   \le C B_l,\qquad B_l\le C_q J^q .\qquad}         \tag{1}
$$
Constants depend on the record and $\beta$, independently of both torus sizes and the split. Smaller records follow by projection. At $l=1$ even one specified transported link gives $B_1\ge J/\beta^2$ by the force formula and Cauchy. Thus the limiting powers match. For the single starting link costs of ST and [OL171i §1](link171i.md), at every **fixed** $R\ge2$,
$$
             \boxed{\quad c_\beta J^2\le\Delta_*
                    \le\Delta_R\le C_{\beta,R,q}J^{1+q} .\quad}     \tag{2}
$$
There is no observation near the far end in (2). In particular the ratios on the root scale satisfy, as $a,s\to\infty$ at fixed coupling,
$$
          \Delta_R^{1/(4a)}-J^{1/(2a)}\longrightarrow 0,
       \qquad \Delta_*^{1/(4a)}-J^{1/(2a)}\longrightarrow 0 .        \tag{3}
$$
This includes arbitrarily slow decay and requires no existence of either limiting root. Use (2) on each convergent subsequence of the bounded roots, then send $q$ to one.

## 2. A local interpolation with two moving inputs

When a fixed number of rows are strictly inside both bridges, their time links in transported coordinates are independent Haar, also independent of the transported rows. Indeed gauge each internal slice successively, leaving the pin fixed. The last changed time links can be absorbed by Haar in the next step. Spatial weights are unchanged and the temporal exponent up to those rows is $\beta\sum_{i,f} V_{i-1,f}\cdot V_{i,f}$, with $V_0=x$. At each interior spatial link at most six faces vary. Thus every fixed record of such links has a conditional density between two positive constants, even after fixing any of the other interior links. Integrating out the exterior preserves these bounds. This gives the information inequality in (1) by chi-squared and the bridge property.

We prove the following rule for bounds uniform on **every** fixed cube, allowing a different constant and size threshold for each. Include the boundary value $B_0=J$. If
$$
              B_{l-1}\le C J^{q_-},\qquad B_{l+1}\le C J^{q_+}
$$
then for any $0<r<1$,
$$
              B_l\le C_r J^{(r q_-+q_+)/(1+r)} .                   \tag{4}
$$
The two input cubes may be larger than the output cube. All records use the original $x,z,y$, even at large $l$. The index $l$ advances the end of the displayed path, never the base of a pin.

First take $l\ge2$. Let $S$ be the spatial links of the desired cube. Retain $V=(V_l)_S$, $t=(V_{l-1})_S$ and $H$, the rest of the history through $l-1$ in a cube enlarged by one spatial layer. This includes all other links in spatial faces meeting $t$ and the preceding time slice on $S$ when $l>2$. Let $A_i(H,t,V)$ be the two densities, $i=a,j$. They dominate the required observation in the sense that their projections give the requested densities. Define
$$
 K(t,V)=e^{\beta\sum_{f\in S}t_f\cdot V_f},\qquad
 U(V)=\beta\sum_{p\ {\rm spatial},\,p\subset S}\operatorname{ReTr}U_p(V)/2 .
$$
Here $K$ without a subscript also denotes the integral operator in these variables. Separate from the action all terms meeting $t$ or $V$. Besides $K$ and $e^U$, there are two positive bounded factors with bounded reciprocals.

* $W(H,t)$ contains the spatial terms meeting $t$ and its incoming temporal terms, using $x$ if $l=2$.
* $L(V,D)$ contains spatial terms going out of $S$ at time $l$ and the temporal terms from $V$ to time $l+1$. Include in $D$ exactly the additional transported links these terms need. Each such term is linear in **one** link of $V$. Indeed two edges of a unit square inside a rectangular grid force all its vertices into the grid, whether those edges are adjacent or opposite.

Take $a>l+1$ and a spatial side with room for the enlargement. The density $A_i^+(H,t,V,D)$ retaining $D$ as well has the exact factorization
$$
 A_i^+=W(H,t)K(t,V)e^{U(V)} L(V,D)\,b_i(H,D),\qquad
 A_i=W K e^U h_i,\quad h_i(H,V)=\int L(V,D)b_i(H,D)\,dD.             \tag{5}
$$
There is no dependence of $b_i$ on $t,V$. This follows before marginalizing by the list of touching faces. All normalization factors of the pin laws stay in $b_i$. Integrate the squared difference of the two extended densities divided by the common bounded factors. Projection from a sufficiently large cube through $l+1$ is contractive in Haar second norm, so
$$
                    E\|b_a-b_j\|_2^2\le C B_{l+1}.                \tag{6}
$$
Here and below the right sides designate suitable enlarged records. In particular one must use the **difference** of extended laws when removing the faces.

Let $h=h_a-h_j$, $f=e^U h$. Then
$$
             E\|K^{-r}h\|_2^2\le C_r B_{l+1},\qquad
             E\|K f\|_2^2\le C B_{l-1}.                           \tag{7}
$$
For the first, $L(\cdot,D)$ is a product over $S$ of exponentials with single-link coefficients bounded by $6\beta$. Its one-link degree $m$ norm is at most $e^{6\beta}(6\beta)^m/m!$ by Taylor expansion and orthogonality. The multiplier of $K$ at that link is at least $(\beta/2)^m/(m+1)!$ by AQ §4. Thus $\sup_D\|K^{-r} L(\cdot,D)\|_2<\infty$ by the factorial series at $r<1$. Integrate against $b_a-b_j$ by Cauchy and use (6). For the other bound integrate the difference of $A_i$ over $V$ and divide by $W$.

For $l=1$ use the following modification. Now $t=x_S$ and there is no $H$. Given the pins delete $K(t,V)$ and **normalize** the resulting laws. This gives densities $\mu_i(V)$ independent of $t$, as in RC76 §1. On retaining $D$ the deleted densities factor as $e^U L b_i(D)$. They are obtained from the observed joint densities on $V,D$ by multiplying by $1/K(t,V)$ and dividing by their new integrals. This map is Lipschitz in Haar second norm on these densities, by boundedness above, positive normalizers and Cauchy. Hence (6) still holds, now with $B_2$. For $f=\mu_a-\mu_j$ the first inequality of (7) follows as before. For the second, $\nabla_t\log(K\mu_a/K\mu_j)$ consists of the $d_e$ on $S$. The ratio has mean one with respect to normalized $K\mu_j$. Product Poincaré and comparison of the density of $t$ given the other starting links and both pins to Haar give $E\|Kf\|_2^2\le C |S|J$ as in AQ (2). The norm integrates a fresh $t$ and the expectation averages the actual pins. Restoring the temporal factors and normalizing costs at most $C\|f\|_2$ in second norm at every $t$.

Finally pair $h$ with $f$ in the $V$ variables as in RC76 §3, including $H$ when present. Positivity of $e^U$ and spectral Hölder give
$$
 c\|f\|_2^2\le \langle h,f\rangle
 \le \|K^{-r}h\|_2\|K^r f\|_2
 \le \|K^{-r}h\|_2\|Kf\|_2^r\|f\|_2^{1-r}.
$$
Divide when nonzero. For $l\ge2$ use (5) and the bounded multipliers $W,K(t,V)$ to pass to the observed density. Square, average over pins and apply Hölder with (7). This proves (4), including the base case.

## 3. Propagation in the depth index

Fix any integer $M>l$. Start with exponent zero at every level $1,\ldots,M$ by the uniform bounds on finite records. Keep exponents one and zero at $0,M$ respectively. Iterate (4) simultaneously on $1,\ldots,M-1$. After $u$ iterations the exponent at level $l$ is the probability a walk started there hits zero before $M$ and by time $u$, taking left steps with probability $r/(1+r)$. This follows by conditioning on the first step. At $r=1$ the eventual probability is $1-l/M$ by the linear recurrence, since the probability to avoid both endpoints for $mM$ steps is at most $(1-2^{-M})^m$. Choose $M$, then **finite** $u$, then $r<1$ sufficiently near one by continuity of that finite probability, to exceed $q$. Each iteration needs just two finite enlargements and the assumptions are for every fixed cube. Thus all enlarged cubes are finite and fit eventually. No bound at $r=1$ or limit of constants over iterations is used. Since $J$ is bounded, (1) follows.

## 4. The one-box cost

Retain both histories of depth $R$ on a cube large enough for the whole box, their time links, and the time-zero spatial links $X$ of the enlarged cube. These determine the box. In these coordinates the time links are independent Haar. The reference one-link conditional is unchanged since its six faces are observed. The proof of AQ (5) applies with the two history densities in place of the two single-link densities. In particular, with $p_i=p_i^{(R)}$, the negative relative score of the retained record multiplied by its conditional density of both histories given $X$ is
$$
            E[d_e (p_a\otimes p_a-p_j\otimes p_j)\mid X] .
$$
The density is bounded below. By conditional Cauchy and the uniform upper bounds, the squared norm of this numerator in the two histories is at most
$$
           C E[|d_e|^2\mid X]\, E[\|p_a-p_j\|_2^2\mid X] .
$$
The second factor without $C$ is at most $C_q J^q$ uniformly in $X$. Indeed use (1) at $q'>q$ and the compact interpolation in AQ §4 with ratio $q/q'$. At fixed remaining starting links and both pins the history densities are smooth functions of $X$ valued in Haar second norm, with every fixed derivative bounded uniformly. Only a finite bounded tilt of the first step varies, with the spatial starting factor canceled by normalization. Comparing the conditional law of $X$ with Haar costs a fixed factor. This justifies the same interpolation for histories. Integrate and apply the one-link entropy inequality of ER171i §3. Projection can only decrease the cost. Together with ST (1) this proves (2).

Contrary to a one-sided iteration of RC76, an arbitrarily small power loss suffices for each fixed record. Taking the record to grow or adding the other end needs separate estimates. No bound exponential in time follows from (1)–(3) alone.
