# AC66. The leading information on four separated rows

18 December 2026 UTC. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Input c0d108a36. Working argument on [PN65](pin65.md) and [JT65](joint65.md). [Finite controls](arc66.py) and [output](ARC66.txt). Independent check open.

Take the Wilson tori of [MO66](modes66.md), with $\beta,B\to\infty$ and $B^4\epsilon\to0$, $\epsilon=\beta^{-1/4}\sqrt{\log(2\beta)}$. The period is $u=2B$, $B=2d$ and $s\ge C\beta\log^5(2\beta)$ is even. For complete raw spatial rows let
$$
     F(l,R,S)=I(X_l;X_R\mid X_0,X_S),\qquad N=3s^3 .
$$
Assume $(l,R,S)/B\to(h,a,b)$ with $0<h<a<b<2$. Then
$$
   \boxed{\quad \frac{B^3}{N}F(l,R,S)\ \longrightarrow\
   \frac{\pi^2}{720}
        \{(a-h)^{-3}-a^{-3}-(b-h)^{-3}+b^{-3}\}.\quad}             \tag{1}
$$
In particular the information of a **single** outgoing step in [PA66](pair66.md) satisfies
$$
      \boxed{\quad B^4\delta\longrightarrow \frac{\pi^2}{16},\qquad
                   \frac{j(0)}{\beta\delta}\longrightarrow 4.\quad} \tag{2}
$$
The second ratio uses PN65 (1). The window is essential to the proof. An extrapolation of this ratio to arbitrarily large period at fixed coupling would require a different estimate.

## 1. Comparing conditional information

Use the tile variables, probability laws $P,Q$ and side $L$ of PN65 §1 with JT65. To avoid a clash with $h$, call the full collection of root temporal links $H$. Each spatial row in these variables consists of tree links, unused links and exponential coordinates, equivalently the transverse coordinates by the invertible change of TP65 §2. This is a row-by-row invertible description under $P$ up to null sets. Use the Euclidean variables themselves under $Q$.

Adding $H$ to the conditioning in $F$ changes its value by at most
$$
             C s^3 u L^{-3}\log(2\beta L)=o(s^3/B^3).              \tag{3}
$$
Indeed the change is a difference of two conditional informations about $H$, each bounded by its information with all spatial rows. Bound the latter by the mean divergence from product Haar of the law of $H$ given **all** other forest variables. At fixed remaining variables the only dependence on a particular root temporal link is through at most $C L^3$ faces involving its row and tile, including the cut faces. Taking all the root links within distance $(2\beta L^3)^{-1}$ of a joint maximizer costs at most an absolute constant per root link in the log density, and their Haar mass is at least $\exp[-C\log(2\beta L)]$ per link. This bounds the maximum density and proves (3). The sine Jacobians have no dependence on $H$.

Write $\mathcal C=(H,X_0,X_S)$ and use the reference information density
$$
       W=\log\frac{Q(X_l\mid\mathcal C,X_R)}{Q(X_l\mid\mathcal C)} .
$$
Ratios denote conditional densities in the same coordinates. Under $P$, conditional information given $\mathcal C$ differs from $E_P W$ by the difference of two mean conditional divergences, each at most
$$
                D(P\Vert Q)\le C s^3 u\epsilon=o(s^3/B^3)          \tag{4}
$$
by the chain rule. To use (4) again for the quadratic part of $W$ requires a variance estimate at the smaller scale $s^3/B^3$.

## 2. Cancellation before the quadratic estimate

Under $Q$ at fixed $H$, the tree links and unused spatial links cancel. The transverse modes are independent across tiles and spatial indices. Rotate the colours to the frame of row zero on $[0,S]$. On each mode of frequency $\omega$ the conditional variance in one colour of row $l$ given the ends of $[0,R]$ is
$$
         v_R=\frac{\sinh(l\omega)\sinh((R-l)\omega)}
                       {\sinh\omega\,\sinh(R\omega)}.
$$
This is the diagonal inverse of the tridiagonal matrix in PN65 §2 by its left and right minors. The complementary arc, including any twist, drops out. Using just the ends of $[0,S]$ gives $v_S$ instead. With $Z_R,Z_S$ the corresponding residuals of that coordinate divided by their respective conditional standard deviations, its contribution to $W$ is
$$
        \tfrac12 \log(v_S/v_R)+\tfrac12(Z_S^2-Z_R^2).
$$
Given $H$ the two residuals are standard normal of correlation $\sqrt{v_R/v_S}$ by nested orthogonal projection. They use only fluctuations in $[0,S]$ after conditioning on its endpoints. Hence the residual pairs are independent across colours as well. Diagonalization gives the quadratic part the law of $\tfrac12\sqrt{1-v_R/v_S}\,(U^2-V^2)$ with independent standard normals $U,V$. Its log exponential moment at $t$ is $-\tfrac12\log(1-t^2(1-v_R/v_S))$ for $|t|<1$. This cancellation avoids charging the variance of every ultraviolet mode twice.

Uniformly in $H$, for $|t|\le1/2$,
$$
 \log E_Q[\exp\{t(W-w)\}\mid H]\le C t^2 s^3/B^3,\quad
 w=\tfrac32\sum_{\rm tiles}\sum_j n_j\log(v_S/v_R).                 \tag{5}
$$
Here the multiplicities $n_j$ are those of [TP65 §2](pressure65.md) and only nonzero modes are included. Indeed $1-v_R/v_S\le\log(v_S/v_R)$ and
$$
  \log(v_S/v_R)=
  \log\frac{(1-e^{-2(S-l)\omega})(1-e^{-2R\omega})}
             {(1-e^{-2S\omega})(1-e^{-2(R-l)\omega})}.
$$
This stays bounded for $B\omega\le1$ and is at most $C e^{-cB\omega}$ above one. Constants may depend on the limiting fractions. There are at most $C s^3(k+1)^3/B^3$ modes with $B\omega\le k+1$ by the grid count of LP65 §1. This proves (5). The reference mean $w$ has no twist dependence. Entropy duality with both signs gives
$$
     |E_P W-w|\le D(P\Vert Q)/t+C t s^3/B^3,\qquad 0<t\le1/2 .
$$
First take the window and then $t\downarrow0$. Equations (3)–(5) show $F=w+o(s^3/B^3)$.

Since $L/B\to\infty$, the bounded and exponentially decaying summand gives a Riemann integral on scaling momenta by $B$. The grid count just given controls the tails. The interior multiplicity is two, coordinate planes have vanishing relative count on bounded scaled sets, and the covered volume fraction tends to one. The radial integral for $B^3 w/N$ is therefore
$$
 \frac1{2\pi^2}\int_0^\infty x^2
   \log\frac{(1-e^{-2(b-h)x})(1-e^{-2ax})}
             {(1-e^{-2bx})(1-e^{-2(a-h)x})}\,dx .
$$
Integrate the four log series using $\int_0^\infty x^2[-\log(1-e^{-2cx})]dx=\zeta(4)/(4c^3)$ and $\zeta(4)=\pi^4/90$. This proves (1).

## 3. Squeezing one step

Let $q_j=I(X_1;X_j\mid X_0)$ as in [FL64 §1](flow64.md). On the true circle, for $1\le l<R<S<u$,
$$
          F(l,R,S)=\sum_{i=0}^{l-1}(q_{R-i}-q_{S-i}).              \tag{6}
$$
Insert the past of $X_l$ back to row one in the first argument, free by the chain property at fixed endpoints. Expand in increasing order. In the term for row $i+1$ only $X_i,X_S$ need be retained as conditions. At fixed $X_i$, conditioning on $X_R$ separates $X_{i+1}$ from $X_S$ on the opened chain. Expand the two observations in both orders and use stationarity. This proves (6) on the **same period**. Dropping the fixed initial row from a single term without retaining the other endpoint would generally fail.

Since $\delta N=q_d-q_B$ and $q_j$ decreases, take $l=\lfloor h B\rfloor$, $0<h<1/4$, to obtain
$$
      F(l,d+l-1,B)\le l N\delta\le F(l,d,B+l-1).
$$
Use (1) at fixed $h$ on both sides and divide the limits by $h$. As $h\downarrow0$ both bounds tend to $\pi^2(3\cdot 2^4-3)/720=\pi^2/16$. This proves (2) without paying the full entropy budget of the circle for a one-step test.
