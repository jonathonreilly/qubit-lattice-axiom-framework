# OB271. A fixed disk for the conditional mean without the mean expansion

29 December 2026 UTC. Same-family working argument with the notation and elementary estimates of [FZ271 §§1–3](match271.md) and the periodic comparison of [FS270 §4](probe270.md). [Finite checks](outer271.py). No independent verification.

Keep the ordinary periodic SU(2) Wilson law, $A$, $V=s^4$, $k=\lfloor\beta^{1/200}\rfloor$, $u=n^{-2}$ and **the original $k$-grid** variable $B=E[A\mid\mathcal B]$ of FZ271. Write $N_B(t)$ for the number of zeros of $E e^{zB}$ in $|z|\le t$, with multiplicity. Without UT34H (10),
$$
 N_B(t)\le CV\left(t^2/k+\log(2\beta)/k^2\right)
                      \qquad(0<t\le1/8).                         \tag{1}
$$
For any $1/16\le r\le 1/8$ avoiding zero moduli,
$$
 C_n(1)-9/2=\frac1{Vu^2}\sum_{|\zeta|<r}\log|1-u^2/\zeta^2|
                                  +O(1/k),                       \tag{2}
$$
where the zeros are those of the conditional mean transform. The sum of **positive** terms from $k^{-1/2}\le|\zeta|<r$ after the same normalization is $O(\log(2\beta)/k)$. The smaller scales remain open. This yields a weaker localization than [FZ271 (4)–(8)](match271.md), with fewer inputs.

## 1. A raw partition estimate

Let $Z(\lambda)=\int e^{-\lambda A}\,dU$ with probability Haar on all links and $3/4\le\lambda\le5/4$. Temporarily partition as in FZ271 §2 with side $L=k^2$, $m_L=\lfloor(s-1)/L\rfloor^4$ cells, $d_L=3(3L+1)(L-1)^3$ and $b_L=m_L d_L/(2V)$. For this auxiliary partition write $T$ for the retained links, $H_f(T)$ for the fixed faces' total action and $I_j(T,\lambda)$ for the Haar integral of $e^{-\lambda H_j}$ over the active links in cell $j$. Then
$$
 Z(\lambda)=\int e^{-\lambda H_f(T)}\prod_{j=1}^{m_L} I_j(T,\lambda)\,dT .
$$
There are $O(V/L)$ retained links by the count in FZ271 §2 and $L^2\ll s$. There are at most six times as many fixed faces since each touches a retained link. The same counts work with $k$ in place of $L$.

For either side $h=L,k$ call a boundary good with threshold $h^6$. Under the ordinary law at $\lambda\beta$ the number $N_h$ of bad cells satisfies
$$
 E_\lambda N_h\le Ve^{-b h^6},\qquad
 \log E_\lambda e^{vN_h}\le V(e^v-1)e^{-b h^6}\qquad(v\ge0).        \tag{3}
$$
Indeed the all-marked event of FZ271 §2 has $A\ge Vh^6/4$, and its probability is at most $\exp(-3Vh^6/16+CV\log(2\beta))$. Both $h^6$ dominate $\log(2\beta)$. The same two-plane reflection argument and product expansion apply with no change to the marked cubes.

On a good $L$-boundary use the frame and vertical gauge of FZ271 §2. In the resulting coordinates $Q=\|Da+f\|^2/2$ with $D$ the fixed full-column-rank signed curl on $d_L$ real coordinates and $f$ the contribution of the fixed links. Write $q_j=\min Q$. The unnormalized estimate is
$$
 I_j(T,\lambda)=W_L\,\lambda^{-d_L/2}
                    \exp(-\lambda q_j+O(k^{-26})),\qquad
 W_L=\frac{(2\pi)^{d_L/2}}{\sqrt{\det(D^tD)}}
        \left(\frac{\beta^{-3/2}}{2\pi^2}\right)^{d_L/3}.             \tag{4}
$$
Here the density constant follows from the area $2\pi^2$ of the unit three-sphere. The tree integrates out with mass one. Orthogonal projection and the Gaussian integral give the displayed factor, independent of the boundary. Since $D$ is integral and every column has at most six unit entries in absolute value, $1\le\det(D^tD)\le6^{d_L}$ by full rank and Hadamard's inequality. Thus $|\log W_L|\le C L^4\log(2\beta)$.

For clarity, no moment estimate at side $L$ is needed. The strip comparisons in FZ271 §2 bound the coordinates by $CL^{10}$ if $H_j$ or $Q$ is at most $L^{16}$. The fixed scaled coordinates have size at most $CL^5$. On $\max|a|\le L^{11}$ the log density errors are $O(L^{37}/\sqrt\beta+L^{26}/\beta)=O(k^{-26})$ since $\sqrt\beta\ge k^{100}$. This region fits inside the angle chart. Outside it the actual integral is at most $e^{-3L^{16}/4}$ by Haar probability. Evaluation at zero gives $q_j\le CL^{14}$, so this tail is negligible relative to the leading factor in (4). The Gaussian relative tail is $O(e^{-c_1L^{16}})$ by the law $Q=q_j+\chi^2_{d_L}/(2\lambda)$. This proves (4) uniformly. All uses of a boundary frame here are pointwise bounds on the integral, with no selection inside a subsequent integral.

For the upper bound on $Z(\lambda)$, the set $N_L\le V/L^6$ carries at least half its mass for sufficiently large $k$ by (3). On this set use $q_j\ge0$, $I_j\le1$ for bad cells and $H_f\ge0$. Replacing each missing leading factor by one costs at most $CL^4\log(2\beta)$ in log, so
$$
 \log Z(\lambda)\le m_L\log W_L-b_L V\log\lambda
     +\log 2+C m_L k^{-26}+CV\log(2\beta)/L^2 .
$$

For the lower bound restrict **all retained links** to angle at most $\beta^{-1/2}$. Their Haar cost in negative log is $O(V\log(2\beta)/L)$. Fill every active link by identity. Every face then has angle at most $4/\sqrt\beta$ and hence action at most $8$ by $1-\cos t\le t^2/2$. In particular $8<L^6$ eventually, and $H_f\le CV/L$. Use the original boundary frame directly in (4), since its scaled coordinates have size at most one. At zero free coordinates only faces touching fixed boundary links can contribute to $Q$. There are $O(L^3)$ such faces per cell, each with $Q$ contribution at most $8$. Thus $q_j\le CL^3$ in this frame. Integrating the resulting uniform lower bound gives, together with the upper,
$$
 V^{-1}\log Z(\lambda)= (m_L/V)\log W_L-b_L\log\lambda
                      +O(\log(2\beta)/k^2).                        \tag{5}
$$
The factor $m_L L^3/V$ is at most $1/L$. No assumption that all cells are simultaneously good under the Wilson law enters this comparison.

## 2. Remove the conditional fluctuation on the original grid

Return to the $k$-grid. For $|x|\le1/4$ let $g(x)=-\log(1-x)-x$, $b_k=m_kd_k/(2V)$ with the same counting convention, and $D_x=\log E[e^{xA}\mid\mathcal B]-xB$. The proof of [FZ271 (6)](match271.md) is unchanged on $3/4\le\lambda\le5/4$ at side $k$, since its density errors use only the upper endpoint and the tails only the positive lower endpoint. Integrating the variance twice gives $d_k g(x)/2+O(x^2 k^{-30})$ per good cell. Bad cells contribute nonnegatively by Jensen. Since $0\le g(x)\le Cx^2$,
$$
 D_x\ge V b_k g(x)-CV x^2 k^{-34}-C x^2 k^4 N_k .
$$
Under the actual tilt $\lambda=1-x$, $E e^{xB}/E e^{xA}=E_\lambda e^{-D_x}$. In (3) use $v=Cx^2k^4$, which can grow. The inequality $e^v-1\le ve^v$ bounds the log cost by $CVx^2 k^4 e^{Ck^4-bk^6}\le CVx^2 k^{-34}$. Therefore
$$
 V^{-1}\log E e^{x(B-b_LV)}
 \le (b_L-b_k)g(x)+O(x^2 k^{-34}+\log(2\beta)/k^2)
 \le C(x^2/k+\log(2\beta)/k^2),                                    \tag{6}
$$
using $E e^{xA}=Z(1-x)/Z(1)$, (5) and $b_h=9/2+O(1/h)$. The deterministic centering avoids differentiating the pressure error.

## 3. Zeros and the residual test

The entire function $f(z)=E e^{z(B-b_LV)}$ has $f(0)=1$, the same zeros as $E e^{zB}$ and the log modulus bound (6) times $V$ on $|z|\le1/4$ by the triangle inequality. The circle argument of FZ271 §4 at a radius between $3t/2$ and $2t$ now gives (1). At radius $r$ the harmonic remainder after removing the zeros has boundary mean absolute value $O(V/k)$, since its mean is nonnegative and its upper bound is $O(V/k)$. Its symmetric difference at $\pm u$ is $O(Vu^2/k)$ by the Poisson expansion. The reflected denominators of the zero factors cost $O(u^2 N_B(r))=O(Vu^2/k)$ since $r\ge1/16$. The linear centering cancels. Apply FZ271 (3) at the physical $u$ to obtain (2).

Finally each positive summand is at most $u^2/|\zeta|^2$. On a dyadic shell $t\le|\zeta|<2t$ ending at or truncated by $r$, (1) bounds its normalized contribution by $C(1/k+\log(2\beta)/(k^2t^2))$. Starting at $k^{-1/2}$ and summing gives the asserted tail. Neither this estimate nor the fixed disk bound settles the pressure upper at the prescribed tuning.

## 4. An unconditional window for the actual partition

The same pressure estimate (5) gives a second version for $A$ itself. Take $h=\lfloor k^{3/8}\rfloor$, $\rho=h^{-2}$ and use the side-$h$ cells to bound the characteristic function. For $|x|,|y|\le 2\rho$, the good-cell conditional modulus at coupling multiplier $\lambda=1-x$ satisfies
$$
 \left|E_\lambda e^{iyH_j}\right|
   =(1+y^2/\lambda^2)^{-d_h/4}+O(h^{-63}).
$$
Indeed on the common region of FZ271 §2 both the normalized density change and the phase error in replacing $H_j$ by $Q$ cost $O(h^{-63})$, since $\sqrt\beta\ge h^{100}$. The two omitted masses are exponentially small in $h^{16}$. The Gaussian shift of the minimum changes only the phase. The main modulus is bounded below by an absolute positive constant because $d_h y^2=O(1)$. Thus taking its log costs only $O(h^{-63})$ extra. Use modulus at most one on bad cells. Their extra log cost per cell is bounded by $C h^4 y^2=O(1)$, so (3) with this side (the same reflection proof, as $h^6\gg\log\beta$) absorbs the total loss into $O(V h^{-67})$.

Let $f_A(z)=E e^{zA}\exp[b_L V\log(1-z)]$ with the analytic branch at zero. For $z=x+iy$ in the disk $|z|\le2\rho$ this gives
$$
 \begin{aligned}
 V^{-1}\log |f_A(z)|
 &\le O(\log(2\beta)/k^2+h^{-67})
       +\frac{b_L-b_h}{2}\log(1+y^2/\lambda^2)\\
 &\le C\rho^2/h .
 \end{aligned}
$$
Here (5) cancels the real tilt, $b_L-b_h=O(1/h)$ and $h^5\log(2\beta)=o(k^2)$. Apply the same zero-removal argument on any radius $\rho/2\le r\le\rho$ avoiding zero moduli. The count through $\rho$ is $O(V\rho^2/h)$, so the harmonic residual and the reflected zero denominators each cost $O(Vu^2/h)$ in the symmetric difference. Since $-b_L\log(1-u^2)/u^2=9/2+O(k^{-2}+u^2)$, the ordinary finite pressure comparison gives
$$
 C_n(1)-9/2=\frac1{Vu^2}\sum_{\zeta\in\mathcal Z_A,\ |\zeta|<r}
                    \log|1-u^2/\zeta^2|+O(k^{-3/8}).                \tag{7}
$$
This is a window for the true Fisher zeros, without a mean expansion. Its radius is much larger than the conditional one in FZ271. It does not exclude an accumulation at the smaller scales in FZ271 §6.
