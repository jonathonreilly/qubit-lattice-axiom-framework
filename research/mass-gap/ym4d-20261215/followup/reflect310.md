# RB310. How much can two exact bands add to the Wilson swap cost?

31 December 2026 UTC. Working argument on [the band experiment](band310.md) §§1–3. [Finite controls](reflect310.py). Same-family work. No empirical input or independent review.

Use ordinary isotropic four-dimensional Wilson SU(2), cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive face, probability Haar, both spatial halves, integrated temporal links, periodic spatial side $s\ge4$, $0<\beta<\infty$. Let $p_j$ be the **kernel** of $R^j$ for the transfer divided by its actual Perron value, $Z_j=\operatorname{Tr}R^j$, $G_j=\log Z_j$, $D_t=2G_t-G_{2t}$. Kernels at positive integral powers are positive, bounded above and away from zero at each fixed cutoff and size. We need no uniform bound on that ratio.

The $t$-circle has two disjoint bands of widths $b_0,b_1\ge0$ in **steps**, with $a=b_0+b_1$ and connecting arcs of equal integral length $d=(t-a)/2\ge2$. A width zero means one exact row. At positive width take all the spatial rows of the band transported into its first frame as in FB310. On two independent copies compare the ordered band pairs to interchanging the two second bands. Write $A_{\rm ex}$ for their affinity with exact records and $A$ after independent channels on each band, identical on corresponding bands. The upper on $-\log A$ below holds for arbitrary such channels. For the lower assume widths either zero or at least two, with the cell experiment of [band310](band310.md) and its log cross ratio bound $\Delta_i$ for each positive width. Set $\Delta_i=0$ at width zero.

Put $T=2t$ and $J_j=E_T\log p_j(X_0,X_j)$ on the ordinary $T$-circle for $1\le j\le T$, with $X_T=X_0$. Then for $1\le j<d$, with the lower bound under the cell hypotheses as above,
$$
\begin{split}
 D_t-\Delta_0-\Delta_1
 &\le -\log A\le-\log A_{\rm ex}\\
 &\le D_t+4(J_d-J_{d+a})-(G_T-G_{T+4a})\\
 &\le D_t+\frac{4a}{d-j}\left(G_{2j}-G_T\right). \tag{1}
\end{split}
$$
Also $-\log A_{\rm ex}\ge D_t$. Errors are additive on the **log** scale, including for exponentially small affinities. For $a=o(t)$ and $j=\lfloor d/2\rfloor$, $G_{2j}=o(t/(1+a))$ suffices for the exact excess to vanish. We have no such earlier Wilson heat bound at the interacting tuning.

## 1. Exchange on four bands

Index bands $i=0,1,2,3$ cyclically, alternating the widths. Let $u_i,v_i$ be entry and exit rows. Use the measure $\mu_h(du,dv)=p_h(u,v)\,du\,dv$ for $h>0$ and diagonal Haar for $h=0$. Integrating out an exact band interior gives this measure because the same interior factor occurs on both sides of the affinity comparison. If temporal gauge was fixed only inside the band, use its ungauged transfer power first. All connecting kernels are separately invariant at each endpoint. Thus inserting the gauge projector on that power gives the same integral with $\mu_h$. We do not assume gauge invariance of any individual cell.

For two nonnegative symmetric row kernels put
$$
 B(f,g)=\int\prod_{i=0}^3
  f(v_i,u_{i+1})g(u_i,v_{i+1})\,\mu_{b_{i\bmod 2}}(du_i,dv_i).
$$
Take $f=\sqrt{p_d}$ and $g=\sqrt{p_{d+a}}$, both pointwise. The original pairing uses the two-way connections $01,23$ and the exchanged pairing $03,21$. Their geometric mean gives
$$
                   Z_t^2 A_{\rm ex}=B(f,f)\le Z_T,                 \tag{2}
$$
where Cauchy pairs the two orientations of the circle. The same inequality for $g$ gives $B(g,g)\le Z_{T+4a}$. Common channels increase affinity by Cauchy.

For the cell upper on $A$ fix all four records. In the product of the four unnormalized pair integrals each band occurs twice. Exchange the exit variables at a band to change which incoming connector is paired through to which outgoing one. Choose these exchanges so that incoming from $i-1$ goes to $i+1$, and incoming from $i+1$ goes to $i-1$. These are separate permutations of the two endpoint integrations at each band. The resulting integrals are the two oriented four-band circles with the prescribed records. Each change costs at most $\exp(\Delta_{i\bmod2})$ by the cross ratio of the two factors of that band. At width zero both occurrences have the same prescribed row. Take the square root, sum over records and use Cauchy. Restoring the ordinary law gives $Z_T$ for each oriented integral. This proves $A\le\exp(\Delta_0+\Delta_1-D_t)$ including the original divisor $Z_t^2$.

## 2. Two reflections and one change of lag

We claim
$$
                      B(f,g)^2\le B(f,f)B(g,g).                    \tag{3}
$$
On even sites set $x_i=u_i,y_i=v_i$, reversing these choices on odd sites. One layer has pattern $g,f,g,f$ around the cycle and the other $f,g,f,g$. The weight between layers represents the positive semidefinite operator $\bigotimes_i R^{b_{i\bmod 2}}$, with $R^0=I$. Cauchy in its form bounds $B(f,g)$ by the geometric mean of the integrals in which the layers have identical patterns.

For an identical pattern group $z=(x,y)$ and put $F(z,z')=f(x,x')f(y,y')$, viewed as an operator from $L^2(\mu_{b_1})$ to $L^2(\mu_{b_0})$. Define $H$ similarly from $g$. The integral is $\operatorname{Tr}(FH^*FH^*)$ or the expression exchanging $F,H$. The kernels are symmetric as functions of their row arguments even when the operators are rectangular. Hilbert–Schmidt Cauchy gives
$$
 |\operatorname{Tr}(FH^*FH^*)|\le\|FH^*\|_{\rm HS}^2
  =\operatorname{Tr}(F^*F H^*H)
  \le\big(\operatorname{Tr}[(F^*F)^2]\operatorname{Tr}[(H^*H)^2]\big)^{1/2}.
$$
The two traces of squares are $B(f,f)$ and $B(g,g)$, proving (3). The kernels are bounded on finite measures, including the diagonal case.

The density $\prod_i p_d(v_i,u_{i+1})/Z_T$ relative to the four band measures is precisely the ordered $T$-circle. Its lag from $u_i$ to $v_{i+1}$ is $d+a$. Divide the integrand of $B(f,g)$ by this density and apply Jensen under this law. The four half powers give
$$
 B(f,g)\ge Z_T\exp[-2(J_d-J_{d+a})].
$$
Combining with (2), (3) and the upper on $B(g,g)$ proves the middle bound in (1).

## 3. Bounding the lag change

For $1\le n\le T-2$,
$$
 J_n+J_{n+2}-2J_{n+1}
 = I_T(X_0;X_n\mid X_{-1},X_{n+1})\ge0 .
$$
With fixed exterior rows $w,z$ the bridge likelihood ratio to its conditional product is $p_n(x,y)p_{n+2}(w,z)/(p_{n+1}(x,z)p_{n+1}(w,y))$. Taking logs and integrating gives the identity. At $n=T-2$ the two exterior rows coincide. Condition on that one row and use $p_T(w,w)$ for the denominator of the bridge law, giving the same formula. Thus $J_d+J_{T-d}\ge2J_t$ by convexity. Relative entropy of the two-row density $p_d p_{T-d}/Z_T$ against $p_{T-d}^2/Z_{2(T-d)}$ gives $J_d-J_{T-d}\ge G_T-G_{2(T-d)}\ge0$. Hence $J_d\ge J_t$.

Relative entropy of $p_j p_{T-j}/Z_T$ against $p_j^2/Z_{2j}$ gives $J_j-J_{T-j}\le G_{2j}-G_T$. Convexity up to the diagonal endpoint gives $J_{T-j}\le (j/d)J_{T-d}+(1-j/d)J_T$. In fact $J_t\ge J_T$. Write $h(x)=\sqrt{p_T(x,x)/Z_T}$ for the unit square root of the row marginal. The affinity of the opposite-row law $p_t^2/Z_T$ with its product of marginals is $\langle h,R^t h\rangle/\sqrt{Z_T}\le 1/\sqrt{Z_T}$. Jensen on the log likelihood ratio, as in [GP309 §2](gaussian309.md), now gives $2J_t-2J_T+G_T\ge G_T$. Consequently $J_{T-j}\le J_d$, since both $J_{T-d}$ and $J_T$ are at most $J_d$. Therefore
$$
 J_d-J_{d+a}\le \frac{a}{d-j}(J_j-J_d)
             \le\frac{a}{d-j}\left(G_{2j}-G_T\right),
$$
using convex slopes for the first inequality. The case $a=0$ is immediate. This proves (1).

## 4. Scope and controls

For independent replicas the log bounds multiply by their count. At $s=2t$, $t/m$ tending to a positive constant, cell errors $o(1)$ and an upper $-\log A<\log(50/41)$ with fixed slack would suffice by [OR263 (1)](orbit263.md) for contraction on the entire cutoff complement after any wait. That upper on the observed cost is still needed.

A reversible two-state control of eigenratio $\rho$ has $Z_t=1+\rho^t$ even when one stationary mass tends to zero. For $\rho=e^{-1/m^2}$ at $t/m\to A_0>0$, (1) with $a=o(t)$ forces $-\log A_{\rm ex}\to\log2$. Erasing all records gives zero cost and violates the small cross ratio premise. For $\rho=e^{-c/m}$ and $c>0$ the exact cost tends to $\log((1+e^{-c A_0})^2/(1+e^{-2c A_0}))$, below threshold for sufficiently large $A_0$. The even massless oscillator control of OR263 §5 fails the purity condition by its heat excess above $1/9$. No Wilson cell comparison is assumed on that control. No interacting identification, unselected vacuum simplicity or physical gap follows here.

The finite runner caught an erroneous shortcut in the first derivation. One cannot use $p_j(x,y)\le\sqrt{p_{2j}(x,x)p_{2j}(y,y)}$. On the diagonal a nonzero mode of ratio strictly between zero and one gives the opposite strict inequality wherever it is visible. The rare two-state example also violates $J_j\le J_T+G_{2j}-G_T$ in the intermediate argument. Convexity through the returning row avoids this comparison completely.

The reflection comparison is related to David Conlon and Joonkyung Lee, [Finite reflection groups and graph norms, §3, (8) and its fixed-edge calculation](https://arxiv.org/pdf/1611.05784#page=6). Their cut duplicates one coloring across a vertex separator. Our layers are coupled by positive operator kernels, so we verified (3) directly. Main code and open PR searches combining Wilson, Hellinger, reflection and band or Wilson, Dobrushin and cells returned no matches. No priority is claimed.
