# AW75. Size of the full alternating integral in the magnetic window

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on the supplied Wilson action. No framework axiom, empirical input, independent check or standing claim.

Use exactly [AP75 (1)](alternate75.md) and the Wilson current estimates [RT70 §§1–2](rate70.md), [RE71 §1](rate71.md) in their indicated regimes. The alternating integral has an extra factor of order $B$ in a lower bound compared with just testing the nearest step. Put
$$
 J=\log(2\sqrt\beta),\qquad L=\beta^{17/36}/J^A,\qquad
 r=\min(s,B,L),\qquad \mathcal A_{s,B}=\Lambda_B/N
               =2\int_0^\infty j_{\rm alt}(t)\,dt
$$
with a sufficiently large fixed $A$. At all sufficiently large $\beta$ with $r\ge\beta^{17/50}$,
$$
       \mathcal A_{s,B}\ge c B r^{-4}e^{-CB/r}.                   \tag{1}
$$
For each fixed $\epsilon>0$, at sufficiently large $\beta$ depending on it and $s,B\ge C_\epsilon L$,
$$
         \mathcal A_{s,B}\ge c_\epsilon B L^{-4}e^{-\epsilon B/L}.
                                                                    \tag{2}
$$
In particular in the range $\beta^{17/50}\le B\le\beta^{3/8}$ and $s\ge B$,
$$
       \boxed{c B^{-3}\le\mathcal A_{s,B}\le C J^P B^{-3}}          \tag{3}
$$
for a fixed power $P$, using [OS40 (2)](oneside40.md) for the upper bound. The lower cutoff here is chosen to fit the two specified current tests. It is not an assertion of a transition there.

## 1. Sum a whole interval of one-step informations

On the ordinary period-$2B$ path denote the rows by $X_j$, write $X=X_0,Y=X_d,Z=X_B$, and let
$$
     I_l=I(X;X_l),\qquad q_l=I(X_1;X_l\mid X),\qquad
          \mathcal I_l=I(A;X_l\mid X,Z),\quad 2\le l<B ,
$$
where $A$ includes the temporal links of the first step. For these indices $\mathcal I_l=q_l-q_B$. Indeed conditioning on $X$ opens the chain, $X_l$ then separates the step from $Z$, and the temporal links add no information given the two incident rows. The $q_l$ decrease up to $2B-1$. On expanding the three-row information in the two orders,
$$
   I_{l-1}-I_l=q_l-q_{2B-l+1}\ge q_l-q_B,\qquad 2\le l\le B.
$$
Use reflection at row one for the subtracted term as in [FL64 §1](flow64.md).

Let $m$ temporarily denote the joint law of $X,Y$ on the long circle and let $r_x=f_x^2$ be the short conditional from AP75. By symmetry between endpoints and the conditional divergence chain rule,
$$
  \Lambda_B/2=I(Y;Z\mid X)+D_{\rm KL}(m\Vert\mu_{2B} r_x)
                 \ge I_d-I_B .
$$
Indeed $I(Y;Z\mid X)=I_d-I_B+I(X;Z\mid Y)$. Consequently, for $l_*=\lfloor 3d/2\rfloor$,
$$
          \Lambda_B\ge 2\sum_{l=d+1}^{l_*}\mathcal I_l
                      \ge 2(l_*-d)\mathcal I_{l_*}.               \tag{4}
$$
Using the earlier endpoint at $d$ on the right instead would go in the wrong direction. We need a signal still present at $l_*$ on this **same** circle.

## 2. Move the nearer pin, keep the opposite one

Now $m$ denotes a dyadic magnetic length, $\lambda=\sqrt\beta$. We use the following prior inputs explicitly. At the scale of [PL70 (1)](plane70.md) use RT70 §2. For $\lambda^{79/100}\le m\le L$ use RE71 §1. For fixed $a$ a positive multiple of four, $a\ge4$, and sufficiently large margins in $s/m,B/m$, the real odd currents $O_{t,i}$ of RT70 §1 on disjoint spatial cells obey
$$
 E O_{0,i}^2\le C,\qquad
 Q(t)=-E O_{0,i} O_{t,i}\ge (c a^{-18}/m)e^{-c_a t/m}
       \quad(2am\le t\le B),\qquad c_a=(C+18\log a)/(2a-4).
$$
Also $Q(t)\ge0$ for $2\le t\le B$ by the positive transfer and skew insertion. There are at least $cN/m^3$ cells. The current is $H_i\cdot(u_A-u_C)/\lambda$ for the outgoing and incoming step gradients at $X$. The spatial fields $H_i$ have disjoint supports, uniformly bounded Euclidean norms, and use only links outside **all** moved supports, by the mask and path choice in RT70 §1. These are the only magnetic inputs. In particular they do not assume a physical calibration.

Set $l=l_*$, retain the entire forward segment $\mathcal F$ from $X_l$ through $Z$, and put $g_i=E(O_{0,i}\mid\mathcal F)$. For large enough margins $l\ge 2am$ and $l+2m\le B$. The average of $O_{l+1,i},O_{l+3,i},\ldots,O_{l+2m-1,i}$ belongs to $\mathcal F$, has second moment at most $C/m$ by the cross signs, and pairs with $O_{0,i}$ in absolute value by at least $(c a^{-18}/m)e^{-c_a B/m}$. Thus
$$
                     E g_i^2\ge (c a^{-36}/m)e^{-2c_a B/m}.       \tag{5}
$$

Here is the information charge to check the placement. With $k_A(X)$ the starting step weight of PA66 including the spatial half weight, shift the active links by the left rotations of vector $t\sum_i g_i H_i/\lambda$, writing the result as $\phi X$. This preserves Haar at fixed $\mathcal F$ by the support property. Conditional on $X,\mathcal F$, test the law of $A$ against its law given $X,Z$ by $\log(k_A(\phi X)/k_A(X))$. The mean divergence is exactly $\mathcal I_l$ by the chain rule on the opened circle. The reference exponential mean is $T^B(\phi X,Z)/T^B(X,Z)$. Given $\mathcal F$, $X$ has density proportional to $T^l(X,X_l)T^B(X,Z)$. Therefore the reference ratio times $T^l(\phi X,X_l)/T^l(X,X_l)$ has mean one by substitution. The latter ratio is the true conditional exponential mean. Log Jensen on the product and on that mean gives
$$
               \mathcal I_l\ge 2 E\log(k_A(\phi X)/k_A(X)).
$$
Differentiating the substitution at zero gives zero for the expected sum of the two step derivatives with these same velocities. The linear term on the right is thus $t\sum_i E g_i^2$. The absolute remainder is at most $C t^2\sum_i E g_i^2$ since each link meets boundedly many plaquettes and $\beta/\lambda^2=1$. This is the RT70 argument with an unequal nearer arc. Fix a sufficiently small positive $t$. Equations (4)–(5) and packing give
$$
                 \mathcal A_{s,B}
                 \ge c a^{-36} B m^{-4} e^{-2c_a B/m}.             \tag{6}
$$

For (1) take $a=4$ and dyadic $m$ comparable to a sufficiently small fixed multiple of $r$. When $m<\lambda^{79/100}$ we have $m^{5/4}J^{a_0}\le\lambda\le m^{151/100}$ eventually for any fixed required log power $a_0$, since $m\gtrsim\lambda^{68/100}$ and $0.68(1.51)>1$. Otherwise RE71 applies. For (2) take $m\in[L/2,L]$ and fix $a$ so large that $4c_a\le\epsilon$ before fixing the margins. For (3) use (1) and $\Lambda_B\le2G_B$ with OS40 (2). If an eventual positive rate $\gamma_\beta$ holds for $\mathcal A_{s,B}$ on any jointly diverging sizes at each fixed large coupling, (2) forces $L\gamma_\beta\to0$. These are necessary scales. Even the two-sided window leaves the eventual upper rate at fixed coupling open.
