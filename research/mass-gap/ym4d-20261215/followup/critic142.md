# CR142. One signed heat in both charge regimes

21 December 2026 UTC. Working argument on [the two orientations](orientation141.md), [CR141](critic141.md) and [FX138 §1](flux138.md). Independent verification remains open.

Use isotropic pure four-dimensional SU(2) Wilson theory with probability Haar, face cost $\beta(1-\operatorname{ReTr}U_p/2)$, $0<\beta<\infty$, both spatial half weights, temporal link integration and gauge projection. For integer $M\ge64$ use the short time $M$ and spatial side $n=2M$. Keep the common **ordinary** Perron divisor $\lambda$ in all magnetic backgrounds. Let $Z_b(q)=\operatorname{Tr}P_q(T_b/\lambda)^M$, $D=\sum_b Z_b(b)$, $O=\sum_q Z_0(q)$ and $r=BC/A-1$ as in the two-orientation proof. Then
$$
 0\le r\le 1/100\quad\Longrightarrow\quad
 D-1\le 4r+24r^2,\qquad \min(O,D)-1\le\tfrac73r+12r^2 .             \tag{1}
$$
The first bound controls the same positive direct sum in both cases, including magnetic charge $111$. In the case without a large ordinary singleton in §2 it holds for $O-1$ as well. Neither linear coefficient can decrease using only the crossed moment and positivity data below.

## 1. Fourier transformation of the whole twist table

Write $z=(e,b)$ for the electric and complementary magnetic bits, $s(z)=(-1)^{e\cdot b}$ and $W(z)$ for the raw partition divided by $\lambda^M$. In any orientation, for each fixed magnetic label all electric Fourier coefficients are nonnegative by CR141 (2). The common scalar divisor need not change. Define a second table
$$
 W'(z)=\tfrac18\sum_{z'}s(z+z')W(z').
$$
Its electric Fourier coefficients in **each** orientation are
$$
               Z'_b(q)=Z_{b+q}(q).                                  \tag{2}
$$
Indeed, expanding $s(e+e',b+b')$ inside the transform $2^{-3}\sum_e(-1)^{q\cdot e}$ forces $b+b'=q$ and leaves the character $(-1)^{q\cdot e'}$. Permutations preserve $s$. Thus $W'$ retains all directional Fourier positivity, while some of its entries can be negative. Both tables have the same $Y_b=Z_b(0)$. The new ordinary sum $W'(0)$ equals $D$.

Here are two consequences, valid for either table. Write $F_b(q)$ for its coefficients and use the short orientation.

* If $q_i=1$ then $F_0(q)\le F_0(e_i)$, where $e_i$ is the singleton. Pair electric inputs differing at $i$. Each difference with the bit absent minus present is nonnegative by reading direction $i$ as time and deleting its only incident sign. These differences all enter positively for the singleton.
* For $b_i=q_i=0$,
$$
                    |F_b(q)-F_0(q)|\le Y_0-Y_b .                   \tag{3}
$$
  Fix the two electric bits other than $i$ and average the $0i$ bit. In direction $i$ this keeps precisely the even $0$-parity coefficients. Both magnetic signs that can be present meet $i$, so deleting them increases that average weakly. The four nonnegative differences have Fourier coefficients $F_0(q)-F_b(q)$ for $q_i=0$. Their mean is $Y_0-Y_b$. This proves (3) without any sign assumption on $W'$.

Fix $i$, put $I=\{q:q_i=0\}$, $H_q=Z_q(q)=Z'_0(q)$ and
$$
 m_D=\sum_{q\in I\setminus\{0\}}H_q,\qquad
 m_O=\sum_{q\in I\setminus\{0\}} Z_0(q),\qquad h=Y_0-1 .
$$
For either list $F=O,D$ write $U,V,H$ for its individual charge sums at weights one, two and three. Spatial symmetry makes them unambiguous. Then $V,H\le U$ by (2) and the first consequence, so
$$
           F-1=h+3U+3V+H\le h+7m_F/3.                              \tag{4}
$$

Keep the joint constraint in (3). For $b\in I\setminus\{0\}$ let $q,r'$ be the other two nonzero elements. Then $q+r'=b$. The Fourier coefficients $L(p)=Z_0(p)-Z_b(p)$ of the four nonnegative differences above satisfy
$$
                   L(q)+L(r')-L(b)\le L(0)
$$
by $u+v-uv\le1$ for signs $u,v$. Consequently
$$
 \sum_{p\in I} Z_b(p)\ge 2Y_b+2H_b-Y_0+m_O-2Z_0(b).
$$
Sum over the three $b$, then add the $b=0$ term $Y_0+m_O$. With $1+c=C/\lambda^M$ the left side is $4(1+c)$ by [the crossed identity (4)](orientation141.md). Thus
$$
           m_O+m_D+\sum_{b\in I\setminus\{0\}}Y_b\le3+h+2c.         \tag{5}
$$
This keeps a constraint lost by using (3) separately for each character.

## 2. Four large powers and the cost of the remaining ones

Write $1+a=A/\lambda^{2M}$. The list of all $M$th powers $x$ over $b,q\in I$, with multiplicities, satisfies
$$
 0\le x\le1,\quad\sum x=4(1+c),\quad\sum x^2=4(1+a),\quad
 0\le a\le h^2,\qquad 0\le h+\Delta\le r,\quad
 \Delta=c-a\ge0,\quad c\le r .
$$
Call $x\ge1/2$ large. Rounding to zero or one costs at most $2\sum x(1-x)=8\Delta$. The rounded count differs from four by at most $8\Delta+4c<1$. Write $S$ for the sum of small powers, $d$ for the sum of deficits $1-x$ on the four large ones. Then
$$
 S=4c+d,\quad S+d\le8\Delta,\quad S\le\frac{4\Delta}{1-8r},
 \qquad (2-8r)d\le S^2-4a .                                        \tag{6}
$$
Indeed every small power is at most $8r$, and $\sum_{\rm large}(1-x^2)=\sum_{\rm small}x^2-4a$. The ordinary neutral top is large, with all its remaining powers small since $h\le r$.

Use positivity of the **original** Wilson integrals for $Z_b(q)\le Y_b$ and $2Z_b(q)\le\sum_p Z_b(p)$ when $q\ne0$. Also $Y_b\le Y_0$ on $I$ by (3).

**A large ordinary singleton.** Both visible singletons have a power at least $1-8r$. The ordinary charge of weight two in $I$ has sum at least $2(1-8r)-1-h$ by $uv\ge u+v-1$ under the normalized positive electric weights. This exceeds $S$ and forces a large power. All four large powers thus occur at $b=0$, so $m_O\ge3-d$. In (5) the three $Y_b$ sum to at least $m_D$. Thus $2m_D\le h+2c+d$. Also $h+m_D\le S$, since the contributions to $m_D$ have nonzero background.

**No large ordinary singleton.** The ordinary singleton sum is at most $S$. By the first consequence in §1 all ordinary nonzero charge sums are at most $S$. Hence $\sum_q Z_b(q)\le W(0)\le1+h+7S\le1.57$ by twist deletion. Each nonzero charge sum in any background is at most $1.57/2<1-8r$. All four large powers are neutral, one per $b\in I$ since $Y_b\le1+h$. Thus the three nonzero backgrounds in (5) have $\sum Y_b\ge3-d$, giving $m_O+m_D\le h+2c+d$. Here $h+m_O+m_D\le S$ too.

In both cases $m_D\le\min(4c-h,h+2c)+d$. By (4),
$$
 D-1\le h+\tfrac73\left[d+\min(4c-h,h+2c)\right]
       \le 4(h+c)+\tfrac73d ,
$$
by splitting at $h=c$. The same bound holds for $O-1$ in the second case. Also in both cases
$$
 \min(O,D)-1\le h+\tfrac76(h+2c+d)\le\tfrac73(h+c)+\tfrac76d .
$$
Use $h+c\le r+a$ and (6). In either upper bound the resulting coefficient of $a$ is nonpositive. The coefficient of $r^2$ for the first bound is at most
$$
                \frac{112}{3(2-8r)(1-8r)^2}\le24 ,
$$
and the second costs half as much. This proves (1).

## 3. Scope, controls and the calibration

For $M\ge1024$, $r\le1/182$ implies $D-1\le1/44$. At $r\le1/108$ one of the two lists has excess at most $1/44$. Choose that list at the initial cube. Then [CR141 §§2–3](critic141.md) propagates **this same** list to each integral cubic side $l\ge2M$, giving centered neutral energy at least $.012/M$. At the first finite crossing of [CQ111 (5)](calibrate111.md), assume [AP138](application138.md)'s motion and coupling bounds and $M/m\to T_*\in(0,\infty)$. If this test holds eventually, space first and the common strictly buffered completion give contraction at most $e^{-.012t/T_*}$ for physical time $t>0$ after any previous wait, a moving state and a simple vacuum there. The needed heat upper, interacting identification and totality remain open.

The antipodal assignment in the two-orientation test takes **even** $M$ and its length-three score bound applies for $0\le d_{\rm test}\le1/316$. It continues to hold through $1/108$ since $2(1+1/108)+1/2<3$. Its (1)–(4) are finite inequalities. Its (5) additionally uses the calibrated motion on a subsequence. For the local replacement [precision141 (1)](precision141.md), zero spatial periods give the raw oriented average with divisor eight. Use common earlier frozen zeros in the two restrictions, and the corresponding $v e^{-\beta J/20}\le1$ condition separately at each geometry. To infer the non-strict true test from such approximations take a fixed margin or pay the explicit error.

For sharpness within the two-length data take $0<t<1/1000$. At powers $k=1,2$ use $W_k(z)=1+t^k s(z)$. All entries are positive. In any orientation the only powers at $b=0$ are $1,t$ in $q=0$. For $b\ne0$ there is a power one at $q=0$ and $t$ at $q=b$. Thus $B=C=1+t$, $A=1+t^2$, $r=2t/(1+t^2)$ and $D-1=8t$. Even the exact bound $4r$ fails.

For the second coefficient take $t=1/k$ for integers $k>1000$, $u=t^2$, $\rho=\sqrt{(1-u)/(1+u)}$ and
$$
 W_1(e,b)=\rho^{|b|}\big[1+t(8\,1_{e=0}-1)\big],\qquad
 W_2(e,b)=\rho^{2|b|}\prod_{i=1}^3 (1+u(-1)^{e_i}).
$$
Here $|b|$ is Hamming weight. Both are positive with nonnegative electric Fourier coefficients for every time direction. Indeed $\rho^{|b|}$ is a product of positive one-bit factors with nonnegative Fourier expansions. The bracket is a positive constant plus a nonnegative multiple of a product of zero-bit indicators, so fixing any subset of bits preserves this property. The doubled table is $(1+u)^3\rho^{2(|e|+|b|)}$, invariant under all axis permutations. In the short reading take one power $\rho^{|b|}$ at charge zero in each background and $N_q=k^{2(|q|-1)}$ equal powers $t\rho^{|b|}/N_q$ at $q\ne0$. Their sums and square sums are the indicated Fourier coefficients because $t^2/N_q=u^{|q|}$. Thus
$$
 B=A=1,\quad r=(1+3t)(1+\rho)^2/4-1=3t-t^2+O(t^3),\qquad
 \min(O,D)-1=t[(1+\rho)^3-1]=7t+O(t^3).
$$
In particular dropping the quadratic allowance also fails here.

The examples are finite spectral tables, with no assertion of Wilson realization or simultaneous spatial enlargement. The [rational checks](critic142.py) include both branches, a negative transformed entry, the full permutation identity and the doubled lists. As in the orientation test, a true additional neutral level with $ME\to0$ defeats the hypothesis irrespective of overlap.

The motivating sector projection appears in Ofer Aharony, Nathan Seiberg and Yuji Tachikawa, [§6.2, final paragraph](https://arxiv.org/pdf/1305.0318#page=44). Equation (2) here is a direct finite Fourier calculation. A search of main and open PRs for Wilson electric, magnetic and crossed comparisons and of the literature on finite twist inequalities gave no additional physical estimate used here. Tatsuhiro Misumi's [abstract and §II C, Theorems 1–2](https://arxiv.org/pdf/2612.00849#page=9) treat a fixed compact size with a magnetic flux in two compact directions. No bound on the increasing ordinary cubes is imported.
