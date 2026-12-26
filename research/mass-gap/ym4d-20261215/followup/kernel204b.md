# OK204b. The exact weight of the moving derivative

26 December 2026 UTC. Same-lineage working argument for the test in [RJ204b (1)–(6)](jets204b.md). Keep its ordinary isotropic pure SU(2) law, probability Haar, both spatial halves, integrated temporal links and actual Perron divisor. The estimate below is deterministic. It permits an exponentially larger positive input, and keeping the exact weight also repairs one gapped control.

## 1. Ordered integration

Let $h$ be real $C^N[0,X]$ with $h^{(j)}(0)=0$ for $0\le j<N$. Use $D=eA>0$, $b(x)=N e^{-Dx}$, $b_0=b(X)\ge3$, $k(x)=\lfloor b(x)\rfloor$, $C_j(x)=h^{(j)}(x)/(j!A^j)$. For $k=k(x)$ let $K_k(x)$ be the ordinary $(k-1)$-volume of
$$
 x<s_{k-1}<\cdots<s_1<X,\qquad k(s_j)>j\quad (1\le j<k).
$$
Put $W_k(x)=k!A^k K_k(x)$. Then
$$
 h(X)=\int_0^X W_{k(x)}(x) C_{k(x)}(x)\,dx .                         \tag{1}
$$
Indeed start at order zero at $X$. At each order $j<k(s)$ integrate $h^{(j+1)}$ from zero to $s$ by contact. At the next argument the order threshold can only increase, so the first stop is at equality. There are at most $N$ integrations. Fubini gives (1) with the stated order constraints. For computation, $K_1=1$ and on $[0,a_{j+1}]$,
$$
 K_{j+1}(x)=\int_x^{a_{j+1}} K_j(t)\,dt,\qquad
 a_j=\min\{X,D^{-1}\log(N/j)\}.
$$
Here the same volume definition extends $K_j$ to $x\le a_j$ even if $k(x)>j$.

## 2. Bounds on the weight

Write $u=D(X-x)$, $\tau=\min(1,u)$, $\theta=b(x)-k$. Then
$$
 0\le W_k(x)/(D k)\le
 \begin{cases}
   e^{1-e b_0},&u\ge1,\\
   e^{-k}u^{k-1},&u<1
 \end{cases}
 \quad\le e^{2e-e b_0}.                                             \tag{2}
$$
For $u\ge1$ set $c=X-x-1/D$. On $[0,X-x]$ the density $D\exp[-D\min(t,c)]$ integrates to one. At every allowed tuple the number of $s_j>x+t$ is at most $b(x+t)$ since those indices form an initial segment. Thus
$$
 D\sum_{j<k}\min(s_j-x,c)
 \le D\int_0^c b(x+t)\,dt=b(x)-e b_0 .
$$
The product density over the translated region has integral at most $1/(k-1)!$ by ordering. Using its pointwise lower bound gives $W_k/(Dk)\le\exp(b(x)-k-e b_0)$. For $u<1$ take the whole ordered simplex. Use $k-1\ge (1-2/b_0)b_0 e^u$ and $e^u(1-\log u)\ge e$ for $0<u\le1$ to get the final bound.

For the signed exterior remainder $R_k$ of RJ204b (5), define
$$
 \mathcal P=\int_0^X W_{k(x)}(x)[R_{k(x)}(x)]_+\,dx,\qquad
 \mathcal I=D\int_0^X k(x)[R_{k(x)}(x)]_+\,dx .
$$
For the doubled density ($N=4B$, $V=s^3$) we obtain
$$
 G_B/V\le h(X)\le\mathcal P+6DNX e^{2e-e b_0}/V,\qquad
 \mathcal P\le e^{2e-e b_0}\mathcal I .                              \tag{3}
$$
Thus in the regime of RJ204b §4 it suffices that $\mathcal P\le\exp(-\gamma B/m+o(B/m))$, or even that its unweighted test (6) holds with **$e b(X)$ in place of $b(X)$** in the exponent. The same spatial seam and [FR62 (5)–(6)](force62.md) assumptions then yield the stated centered edge. For the three-period density of [HT203 (1)](heat203.md), replace 6 by 8 and omit the $G_B/V$ lower, using the overlapping sizes of [CR203 (1)](critic203.md). All signs across periods and exterior cumulants are taken before the positive part.

For a lower bound, put $n=k-1$. We have
$$
 K_k(x)\ge\theta\left(\frac{\tau}{D b(x)}\right)^n,\qquad
 \frac{W_k(x)}{D k}\ge c_1\,\frac{\theta}{k}\,e^{-k}\tau^n             \tag{4}
$$
for an absolute $c_1>0$. Indeed in increasing coordinates $y_i=Db(x)(s_{k-i}-x)/\tau$ it suffices that $y_i<i-1+\theta$ by $e^{-v}\ge1-v$ and $n-1+\theta<b(x)$. Ignore the trivial endpoints $\tau\theta=0$. Place the first point in $(0,\theta)$ and the others successively in the next unit intervals. This gives the first inequality.

For the second allow all other points in $(\theta,\theta+n-1)$ subject to the same inequalities and ordering. For $n-1$ independent uniform draws there, the probability that the first $j$ unit intervals contain at least $j$ points for every $j$ is at least $1/(n-1)$. Indeed subtract one from every bin count, start the cyclic list after a minimum of its partial sums and use cyclic symmetry. On this event the ordered points satisfy the required inequalities almost surely. Thus multiply the first lower bound by $(n-1)^{n-1}/((n-1)!(n-1))$, then normalize using $b(x)<n+2$. This proves (4). In particular at fixed $DX>1$ one can take $k=\lfloor e b_0\rfloor$, $\theta=1/2$ for large $N$. Then $u=1+O(1/k)$, so (2) has the sharp uniform exponential rate for this weight.

## 3. Controls

In the polynomial sign example of RJ204b §5, before discarding, write
$$
 h(x)=\sum_{j\ge1} c_j e^{-72jB/m}(x/X)^{jN},\qquad |c_j|\le4 .
$$
The series can be differentiated through order $N$ at fixed parameters. Every monomial has nonnegative derivatives and the required contact, so its contribution in (1) without the scalar coefficient is exactly one. Tonelli gives $\mathcal P\le4/(e^{72B/m}-1)$ with $R=C$. Thus the exact weighted test passes for $\gamma<72$ even where RJ204b (6) fails. On the massless power diagonal of RJ204b §5, under its stated inputs, (3) instead forces $\mathcal P\gtrsim B^{-3}$ since the discarded error is negligible. Neither control gives an interacting upper. No gap or independent verification claimed.

[Finite checks](kernel204b.py) integrate contact polynomials against the recursion, compare both weight bounds and check the loss of the constant term without contact.
