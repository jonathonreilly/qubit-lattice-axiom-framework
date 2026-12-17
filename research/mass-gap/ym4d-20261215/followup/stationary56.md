# ST56. Two genuine stationary wall records detect the slow spectrum

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-spectralcrit56 with lead56 (same-grid bound, arbitrary separation and heat application). Working argument in the same model family. No independent check, formal verification, framework axiom or empirical premise. [Prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round56.md) · [SW56](wall56.md) · [XS56 §4](swap56.md) · [OP56](operator56.md).

## 1. One stationary interval

Use [OP56 §§1–3](operator56.md)'s actual isotropic Wilson SU(2) transfer, finite spatial torus, $H=L+2$, $K$ boxes, $u,\xi,\omega$ and all hypotheses for the chosen pair. We need the simultaneous bad-box estimate OP56 (4). Write
$$
 D_0=K\omega,\qquad r=\tanh(D_0/4),\qquad
 \epsilon=K\xi,\qquad \delta=e^{D_0}-1+\epsilon.
$$
Use the genuine positive unit ground state $\psi$ of $T$. In this note $R$ denotes $T/\|T\|$ in stationary coordinates, i.e. $Rf=T(\psi f)/(\|T\|\psi)$ on probability $\mu(dx)=\psi(x)^2dx$. The transfer is compact, self-adjoint and positive semidefinite. Use an ordinary stationary path of length $H$, with spatial endpoints $X,Y$. Its density is the raw Wilson product with two spatial half weights at the outer ends, times $\psi(X)\psi(Y)/\|T\|^H$. Temporal links can be retained throughout.

Let $W$ be the oriented wall record on the middle $L$ steps, including its two wall rows and the retained temporal links. Let $U=\{W,JW\}$ forget time orientation, with the temporal inversions in OP56. Write
$$
 Vf=E[f(X)\mid W],\qquad Af=E[f(X)\mid U]=\tfrac12(I+J)Vf .
$$
Reversal sends the conditional mean at $X$ to that at $Y$. Identify functions of $U$ with even functions of $W$, always with their actual marginal measures. The two outside steps give strictly positive continuous joint densities of $(X,W,Y)$ against product Haar on compact spaces. Thus the conditional expectation operators are Hilbert–Schmidt, also after centering. All observations below are under the true law. In particular there is no replacement of $\psi$ by a wall ground state.

For every $f\in L^2(\mu)$ put
$$
 d(f)=\langle f,(I-R^H)f\rangle=\tfrac12 E|f(X)-f(Y)|^2,\qquad
 h(f)=\|f\|^2-\|Af\|^2=E\operatorname{Var}(f(X)\mid U).
$$
Then
$$
 \boxed{\qquad (1-r)h(f)-\epsilon\|f\|^2\le d(f)\le 2h(f).\qquad}       \tag{1}
$$
In particular every unit vector in the band $R\ge e^{-aE_*}$ loses at most $(1-e^{-aHE_*}+\epsilon)/(1-r)$ in squared norm under this one orthogonal prediction. This includes normalized survivors of arbitrary waits in that band, without an amplitude or overlap assumption.

### Proof

Call $W$ good on $G=\{\max_l o_{l,W}\le\omega\}$ in OP56. This event is reversal invariant. At a good $w$ the joint density of $X,Y$ has absolute log cross ratios bounded by $D_0$. Indeed the box kernels multiply, contributing their sum of log bounds. The two outside transfer steps preserve both cross-product inequalities by integrating the two left arguments and two right arguments with their separate positive weights. The endpoint ground state factors cancel.

Here are two consequences for the conditional density. Its ratio to the product of its own marginals lies between $e^{-D_0}$ and $e^{D_0}$ by integration against an independent pair. Its maximal correlation is at most $r$. For the latter, any two conditional laws of $Y$ at different $X$ have likelihood ratio in $[m,M]$ with $M/m\le e^{D_0}$ and mean one. Unless equal, total variation is at most
$$
 (1-m)(M-1)/(M-m)\le \tanh(D_0/4).
$$
Use the chord bound on the positive part of the ratio minus one, then maximize at $m=e^{-D_0/2}, M=e^{D_0/2}$. The reverse conditionals obey the same bound. Each conditional averaging operator contracts oscillation of real bounded functions by $r$. Their composition contracts by $r^2$. It is compact and positive semidefinite, and its nonzero eigenfunctions are bounded by the bounded density ratio. On centered functions this proves the claimed maximal correlation, also for complex tests by complexification.

For bad walls let $N$ be the raw $H$-step operator marked by $\mathbf1_{G^c}$, divided by $\|T\|^H$ and put in stationary coordinates. For each even positive $p$, cyclic integration gives
$$
 \operatorname{Tr} N^p \le \epsilon^p\operatorname{Tr} R^{pH}.
$$
Choose one bad box per block and apply OP56 (4) before summing over $K^p$ choices. Reversal gives self-adjointness. Taking roots and then $p\to\infty$ shows $\|N\|\le\epsilon$. In particular
$$
 \left|E[\overline{f(X)}f(Y)\mathbf1_{G^c}]\right|\le\epsilon\|f\|^2.   \tag{2}
$$
This controls a cross term. We do not assume any small bound on $E[|f(X)|^2\mathbf1_{G^c}]$ uniform in the direction.

Given $w$, let $a,b$ be the two means of $f$ at the two ends, $v$ the average of their conditional variances and $z$ their conditional covariance (conjugating the first argument). By reversal $h$ is the integral of $h_w=v+|a-b|^2/4$, while $d$ integrates $d_w=v-\operatorname{Re}z+|a-b|^2/2$. On $G$ use $|z|\le rv$ to get $d_w\ge(1-r)h_w$. On $G^c$ bound $h_w$ by the average conditional second moment, equal to $d_w+\operatorname{Re}E[\overline{f(X)}f(Y)\mid W=w]$. Integrate and use (2). Finally $|z|\le v$ everywhere gives the upper bound of (1).

## 2. Shifted grids and arbitrary waits

Take any two deterministic spatial shifts of the grid, possibly equal. On one stationary path take the unoriented records $U_-,U_+$ inside $[-H,0]$ and $[j,j+H]$ for any integer $j\ge0$. Each record omits the two outer steps. For this comparison use centered spaces. Write $R_0$ for the restriction of $R$, and $A_-,A_+$ for the two predictions from $X_0,X_j$ to their respective records. The actual conditional expectation from the right record to the left is
$$
 W_j g=E[g(U_+)\mid U_-]=A_- R_0^j A_+^*g .                            \tag{3}
$$
This uses the Markov property given the separating rows, also for $j=0$ when there is one common row. Reversal allows the predictor from either endpoint. There is no unconditional independence assumption.

Let $\rho_k$ be the $k$-th largest centered transfer eigenvalue, counting multiplicities, so $\rho_1=\lambda_2(R)$. Let $s_k$ be the ordered singular values of $W_j$. Put $h_k=(1-\rho_k^H+\epsilon)/(1-r)$. Then
$$
 \boxed{\qquad (1-2h_k)_+\,\rho_k^j\le s_k\le \rho_k^j .\qquad}         \tag{4}
$$
Use $R_0^0=I$ and $\rho_k^0=1$. The upper bound follows by contraction and the rank approximation principle. For the lower assume $h_k<1/2$. On the span $S$ of the first $k$ eigenvectors both $A_i$ have least singular value at least $\sqrt{1-h_k}$ by (1). Compress the two wall spaces to $A_i S$. Each compressed map from $S^\perp$ has norm at most $\sqrt{h_k}$, since $A_i A_i^*\le I$ and the contribution from $S$ on $A_i S$ is at least $(1-h_k)I$. In this square compression the term from $S$ in (3) has least singular value at least $(1-h_k)\rho_k^j$. The other term costs at most $h_k\rho_k^j$. Compression cannot increase $s_k$. This proves (4) for every separation with the same relative accuracy on a slow band.

For $j=0$, $c=\|W_0\|$ and $g=1-\rho_1^H$, in particular
$$
        (1-r)(1-c)/2-\epsilon\le g\le2(1-c).                           \tag{5}
$$
Indeed (1) gives $\|A_i\|^2\le1-g/2$ on the centered space, and (4) gives the other side. For $j>0$ put $t=\rho_1^j$. Then $\|W_j\|\le t$ and
$$
 t-\|W_j\|\le \frac{2t}{1-r}\big(1-t^{H/j}+\epsilon\big).
$$
For $j/H\to\infty$ the right side is at most $2(H/(ej)+\epsilon)/(1-r)$ by $-t\log t\le1/e$. For any $H/j\le C$ use $1-t^{H/j}\le\max(1,C)(1-t)$. Thus a strict margin on the wall norm implies a strict margin on $t$ when $\epsilon\to0$, $r$ stays away from one and $H/j$ stays bounded. A single finite-side margin alone supplies no volume limit.

## 3. The full centered heat

At any positive even integer $p$ and any integer $j\ge0$ put
$$
 x=\|R_0^{j+H}\|_p=(\operatorname{Tr}R^{p(j+H)}-1)^{1/p},\qquad
 y=\|W_j\|_p,\qquad e_p=\delta(1+x^p)^{1/p}.
$$
With Schatten norms, the two shifts obey
$$
 \boxed{\quad x\le y+(3+2\sqrt2)e_p,\qquad
                 x\le y+e_p\quad\text{for equal grids}.\quad}          \tag{6}
$$
Also $y\le\|R_0^j\|_p$ for $j\ge1$ by contraction. A positive separation bounds the cost of the fast multiplicities by their true heat at separation $j$. In particular a projection onto constants gives $y=0$, unlike the zero-separation example of [OP56 §6](operator56.md).

For the proof first use uncentered spaces, one grid at a time. Set $G_i=V_i^*\mathbf1_G J V_i$ using the oriented prediction on that grid. Then $A_i^*A_i\ge G_i$ in quadratic forms, since $\tfrac12(I+J)-\mathbf1_G J$ is positive semidefinite on both the even and odd spaces. The integral kernel $R^H-G_i$ is the actual joint endpoint kernel minus the mixture on good records of products of the two true conditional marginals. Both kernels here are with respect to $\mu$. By the density-ratio bound of §1 the absolute difference is dominated by the true kernel with path weight
$$
                 e^{D_0}-1+\mathbf1_{G^c}.
$$
Consequently
$$
 \|R^{j/2}(R^H-G_i)R^{j/2}\|_p\le e_p .                               \tag{7}
$$
Indeed expand the even trace cyclically as the trace of $[(R^H-G_i)R^j]^p$. For odd $j$ use the positive spectral power in the self-adjoint sandwich. Only the integer $R^j$ appears as a path kernel after cycling. For $j=0$ concatenate the marked blocks directly. All products in the traces are trace class by Hilbert–Schmidt bounds. In absolute value the result is bounded by the true circle of period $p(H+j)$ with the weight above in each of $p$ blocks of length $H$, separated by $j$ unmarked steps. OP56 (4) applies unchanged on this circle. Its proof uses distinct middle segments, a common conditioning and a volume lower bound preserved by increasing the period. Expand in the marked blocks and choose one failing box per marked block. The bound is $\delta^p\operatorname{Tr}R^{p(H+j)}$, proving (7).

Return to centered spaces. Write $X_*=R_0^{j+H}$, $D_i=A_iR_0^{j/2}$, and let $E_i$ be the centered compression of the sandwich in (7). Thus
$$
 X_*\le D_i^*D_i+E_i,\qquad \|E_i\|_p\le e_p,\qquad W_j=D_-D_+^* .
$$
For the same grid, monotonicity of ordered positive eigenvalues and the triangle inequality give $x\le\|D_iD_i^*\|_p+e_p$. For different grids use the stacked map $v\mapsto(D_i v, |E_i|^{1/2}v)$. Its norm dominates $\|X_*^{1/2}v\|$. Sending its value to $X_*^{1/2}v$ defines a contraction on its range. Extend by continuity and zero on the orthogonal complement. Write its two columns as $B_i,C_i$. Then
$$
 B_iD_i=X_*^{1/2}-Z_i,\qquad Z_i=C_i|E_i|^{1/2},\qquad
 \|Z_i\|_{2p}\le\sqrt{e_p}.
$$
In $B_-W_j B_+^*=(X_*^{1/2}-Z_-)(X_*^{1/2}-Z_+)^*$ the two mixed errors have Schatten $p$-norm at most $\sqrt{x e_p}$ each by Hölder. This already gives $x\le y+2\sqrt{x e_p}+e_p$.

To get the linear price in (6), assume $x>0$ and put $q=p/(p-1)$, $M=(X_*/x)^{p-1}$, $t_i=\operatorname{Tr}(M^q C_i C_i^*)$ and $t=(t_-+t_+)/2$. Thus $\operatorname{Tr}(M^q)=1$, $\operatorname{Tr}(M X_*)=x$, and $0\le t_i\le1$. Since $B_iB_i^*+C_i C_i^*\le I$,
$$
 \|M^{1/2}B_i\|_{2q}^{2q}=\operatorname{Tr}[(B_i^* M B_i)^q]
     \le\operatorname{Tr}(B_i^* M^q B_i)\le1-t_i .
$$
For the middle inequality apply scalar Jensen in each eigenvector of $B_i^* M B_i$ using the image of that vector under $B_i$ and placing any missing mass at zero, then sum. Hence by Hölder
$$
 |\operatorname{Tr}(M B_- W_j B_+^*)|
 \le y[(1-t_-)(1-t_+)]^{1/(2q)}
 \le y\sqrt{1-t}
$$
since $q\le2$. Each mixed error in the same trace is bounded by
$$
 |\operatorname{Tr}(M Z_i X_*^{1/2})|
 \le\sqrt{x}\,\|M^{q/2} C_i\|_2
                    \,\||E_i|^{1/2}M^{1/2}\|_2
 \le\sqrt{x t_i e_p}.
$$
Indeed $M X_*^{1/2}=\sqrt{x}\,M^{(q+1)/2}$, and $\operatorname{Tr}(M |E_i|)\le e_p$. Use conjugation for the adjoint term. The term with two errors costs at most $e_p$. Thus
$$
 x\le y\sqrt{1-t}+2\sqrt{x e_p t}+e_p
       \le\sqrt{y^2+4x e_p}+e_p .
$$
If $x>e_p$, squaring gives $x\le3e_p+\sqrt{y^2+8e_p^2}$. This proves (6) in all cases. With $c_*=3+2\sqrt2$, for $c_*\delta<1$ we get $x\le(y+c_*\delta)/(1-c_*\delta)$ using $(1+x^p)^{1/p}\le1+x$. Thus if $y$ stays bounded and $\delta\to0$, $\limsup x\le\limsup y$ even with varying even $p$.

At $p=2$ the wall quantity is
$$
 y^2=\chi^2\!\left(\mathcal L(U_-,U_+)\ \middle\|
                        \mathcal L(U_-)\otimes\mathcal L(U_+)\right).
$$
Indeed centering subtracts one from the joint density relative to the product, and its squared integral is the Hilbert–Schmidt norm squared. This compares the two actual wall records to independent samples of their own marginals.

For example take [HD54](hard54.md)'s $M=2mJ_0$, $n=2M$ and $aJ_0\le D$ with $m\to\infty$. Use $j=mJ_0-H>0$ and $p=2$. Then $x^2=\operatorname{Tr}R^M-1$. A bound $y^2\le e^{-2\alpha m+o(m)}$ with $\delta\le e^{-\alpha m+o(m)}$ gives the same heat rate. Alternatively use $p=2m$, $j=J_0-H>0$, $\delta\to0$ and $\limsup y\le e^{-\alpha}$. In either application the wall estimate remains open. Under the enlargement, matching, totality and continuity hypotheses in [OP56 §5](operator56.md) these rates for $\alpha>0$ would give a simple vacuum and rate $\alpha/D$ after volume first and then cutoff removal. No trajectory, construction or uniform sampling cost is established.

## 4. A rare coherent direction on disjoint records

Outside Wilson, take a stationary bit of law $\pi=(1-q,q)$, $0<q<1$, with step $P=\lambda I+(1-\lambda)\Pi_\pi$, $0<\lambda<1$. A normalized centered bit $f$ has eigenvalue $\lambda$. For $H\ge5$ let the first record observe the states at offsets $1,H-1$ and the second at $2,H-2$. Each oriented record separates the two ends exactly, so conditional cross ratios are one and all exceptional costs vanish. The labels are disjoint even if both are read in the same interval. Independent unused coordinates may be added freely.

For offset $s=1,2$ the unoriented prediction is $\lambda^s(f(X_s)+f(X_{H-s}))/2$. Its squared norm is $b_s=(\lambda^{2s}+\lambda^H)/2$. By (3) the centered norm between the two separated records equals
$$
             \lambda^j\sqrt{b_1 b_2}.
$$
This tends to one for any sequence with $(j+H)(1-\lambda)\to0$, even for arbitrarily rare bits $q\to0$. At fixed $\lambda<1$ it decays exponentially in $j$. Dropping the interior eigenvalue, or multiplying independent record marginals in place of the joint law, misses this distinction. Exact conditional separation and disjoint observations alone cannot force a uniform loss.

[Finite checks](stationary56.py) · [output](STATIONARY56.txt). Run with Python 3 and NumPy. The script enumerates small reversible paths and tests centered singular values, marked cyclic moments, odd separations, the shifted heat bound with noncommuting errors and the coherent counterexample. A nonuniform law detects a stationary weight put on the wrong side of the separation. These diagnostics use no Wilson trajectory data and do not verify the Wilson inputs.
