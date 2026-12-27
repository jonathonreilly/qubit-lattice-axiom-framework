# OP223. Lowering only the last display can lose an arbitrarily large fraction

27 December 2026 UTC. Same-family working proof on the actual finite-side stationary Wilson SU(2) transfer. Use the transported pair and order of [the pilot comparison](pilot223.md), and [AX223 §2](axis223.md) for the single-link Fourier integral and density of the physical range. The terminal observations here are weak observations of the true late row. The full hard-pin estimate is a separate question.

## 1. Statement

Fix the spatial side $R\ge8$, $V=R^3$, $d=3V$, $\beta\ge2$, integer $u\ge2$ and $0<s\le1$. Let $X=X_0$, take $Y=X_1$ and transport row 2 into its frame to obtain $W$, and let $Z=X_{1+u}$ be the ordinary late row. In any deterministic order put $A_i=Y_i+W_i$, $G_i=\sqrt\beta A_i+N_i$ with independent standard four-dimensional Gaussian noises, $H_i=(X,G_{<i})$, and $g_{s,i}=\sqrt s A_i+N'_i$ in fresh noise. For an observation $L$ of $Z$ use
$$
 J(L)=d^{-1} I(G;L\mid X),\qquad
 R_s(L)=d^{-1}\sum_i E\left|E[A_i\mid H_i,g_{s,i},L]
                         -E[A_i\mid H_i,g_{s,i}]\right|^2 .
$$
Take any $0<\varepsilon\le1/2$ and binary observations with
$$
             \Pr(L=\pm1\mid Z)=\tfrac12(1\pm\varepsilon F(Z)),
$$
using continuous real gauge-invariant $|F|\le1$ and no other physical inputs. We show
$$
                   \inf_{F:\ J(L)>0}\frac{R_s(L)}{J(L)}=0.              \tag{1}
$$
Even replacing just the **last** display by one of any fixed lower positive strength can give a vanishing information fraction. The starts, prefixes and all indices are averaged in (1), including the tree and handles. There is no omission of a low-dimensional subalgebra in this example.

## 2. A single weakened record controls the entire pilot

Fix $s<r<\beta$, and denote by $G^r$ the display with strength $r$ at the last edge and $\beta$ everywhere else. Then
$$
                 dR_s(L)\le C_{\beta,r,s} I(G^r;L\mid X).              \tag{2}
$$
Indeed at the current link let $t=\beta$ before the last one and $t=r$ there. Following $g_{s,i}$, observe $\sqrt{t-s} A_i+N''_i$ with independent standard noise. Together these are equivalent to a strength $t$ display and an independent standard normal by an orthogonal rotation. Conditional on the history through $g_{s,i}$, a unit linear projection of the second observation is subgaussian about its mean with variance proxy $1+4(t-s)$. The bounded part has range length at most $4\sqrt{t-s}$, so its tilted variance is at most $4(t-s)$. Integrating this variance twice proves the proxy. Relative entropy against the conditional law without $L$, tested in the direction of the conditional mean change, therefore bounds the squared norm of that change divided by $2(1+4(t-s))$ from below. That squared norm is $t-s$ times the squared difference in $R_s$. Average, include the nonnegative information of the first observation, then sum by the chain rule for $G^r$. The prefixes match exactly.

For any one display $D_0$ independent of the binary randomization given the field, the conditional binary entropy formula gives
$$
 I(D_0;L\mid X)\asymp\varepsilon^2
       E\big|E[F(Z)\mid X,D_0]-E[F(Z)\mid X]\big|^2 .                  \tag{3}
$$
The constants are absolute because the second derivative of minus binary entropy in the conditional mean of a sign is $1/(1-v^2)$ for $|v|\le1/2$ here. On the stationary cylinder the conditional expectation in these predictions may replace $F(Z)$ by $P^{u-1}F(W)$, with $P$ the physical Perron Markov operator. The additional gauge transport of $W$ leaves this invariant function unchanged. All noises are independent of the path.

## 3. A high character on the last plaquette

Let $M$ be the spatial half weight, $\Omega$ the positive Perron vector and $D=M\Omega$. The joint conditional density of $Y,W$ given $X=x$ against product Haar is
$$
           c(x)B_0(x,Y) M(Y)^2 e^{\beta Y\cdot W}D(W).          \tag{4}
$$
Here $B_0(x,Y)=\int e^{\beta x\cdot(gY)}dg$ averages over vertex rotations with probability Haar. This is the successive temporal change of variables of [TR177i §2](transport177i.md) with the final stationary weight and the initial temporal rotations averaged back in. Equivalently change variables in the two unprojected kernels with their time links and telescope the Perron factors. All endpoint factors and reciprocals in (4) are bounded at the fixed side and coupling.

Choose a spatial plaquette $p$ containing the last edge. For its four-link holonomy $W_p$ put
$$
                       U_n(W)=\chi_n(W_p)/D(W),\qquad n\ge1 .
$$
Here $\chi_n$ is the character of the $n$th symmetric power of the defining representation. Its dimension is $n+1$ and it has Haar norm one. First compare predictions of $U_n$ without any bound on the size of the eventual mark.

Use strengths $t_e=\beta$ on all edges for the full display and $t_d=r$ on just the last for the weaker one. Write $g$ for the display argument, $b_e=|g_e|$, $\gamma$ for product standard Gaussian measure and
$$
 \mathcal L_t=\exp\sum_e\left(\sqrt{t_e}g_e\cdot(Y_e+W_e)
                           -t_e|Y_e+W_e|^2/2\right),\quad
 p_t=E[\mathcal L_t\mid X=x],\quad h_t=E[U_n\mathcal L_t\mid X=x] .
$$
Thus the squared prediction norm given $x$ is $\int h_t^2/p_t\,d\gamma$. Both $p_t$ and $1/p_t$ are at most $\exp(C(1+\sum_e b_e))$. All constants in this section can depend on the fixed geometry and strengths, uniformly in $n,x$.

The factor $D(W)$ cancels in $h_t$. For the $W_e$ integration the tilt is
$$
             a_e=\sqrt{t_e}g_e+(\beta-t_e)Y_e .
$$
Write $\lambda_n(a)$ for the degree $n$ eigenvalue at scalar tilt $a\ge0$ in AX223. On each plaquette edge, integrating the representation matrix of $W_e$ or its inverse against $\exp(a_e\cdot W_e)$ gives $\lambda_n(|a_e|)$ times the same matrix at the unit direction of $a_e$ or its inverse. This follows by the class integral at the identity and translation, with value zero at zero tilt. Take the trace of the ordered product. Off the plaquette the integrals are bounded by $\exp(|a_e|)$. All remaining factors have the same exponential envelope in the $b_e$. Since the $\lambda_n$ have nonnegative power series,
$$
       |h_t|\le (n+1)e^{C(1+\sum b_e)}
                    \prod_{e\in p}\lambda_n(\sqrt{t_e}b_e+\beta-t_e).     \tag{5}
$$
For the full display the four matrix directions are exactly $\widehat g_e$, independent of $Y$. There is now an equality
$$
         h_\beta=c_*(x,g)\chi_n((\widehat g)_p)
                         \prod_{e\in p}\lambda_n(\sqrt\beta b_e),
             \qquad c_*(x,g)\ge e^{-C(1+\sum b_e)} .                      \tag{6}
$$
The positive lower bound follows by bounding the remaining integrand from below before integrating in $Y$ and the other links. Directions at radius zero can be defined arbitrarily. Under $\gamma$ the four directions are independent Haar, and the integral of the squared character over them is one.

### Radial bounds

For $B$ a standard Gaussian radius in four dimensions write $m_n(t)=(t/2)^n/(n+1)!$. For fixed $t>0$ and $a,C\ge0$,
$$
 \begin{split}
 E[e^{-CB}\lambda_n(\sqrt t B)^2]&\ge e^{-C'\sqrt n}m_n(t),\\
 E[e^{CB}\lambda_n(\sqrt t B+a)^2]&\le e^{C'\sqrt n}m_n(t).
 \end{split}                                                           \tag{7}
$$
Indeed for $b\ge0$ the series gives
$$
        \frac{(b/2)^n}{(n+1)!}
         \le\lambda_n(b)\le\frac{(b/2)^n}{(n+1)!}e^b .
$$
For the upper compare the residual series with $\sum_{l\ge0}(b/2)^{2l}/(l!)^2\le e^b$. For the lower use $EB^{2n}=2^n(n+1)!$ and Jensen under density tilted by $B^{2n}$, where $EB^2$ becomes $2n+4$. For the upper set $v=B+a/\sqrt t$ in the radial integral. The factor $B^3$ is at most $v^3$, and the shift of the Gaussian costs at most $e^{C'v}$. The remaining exponential moment at the $v^{2n}$-tilted radius costs at most $e^{C''\sqrt n}$, by $C'v\le v^2/(2\sqrt n)+(C')^2\sqrt n/2$ and $(1-1/\sqrt n)^{-(n+2)}$ for $n\ge4$. The finitely many lower degrees are harmless.

Set $B_n=m_n(\beta)^4$. Equations (5)–(7) now give
$$
 \begin{split}
 \|E[U_n\mid X,G]\|_2^2 &\ge e^{-C\sqrt n}B_n,\\
 \|E[U_n\mid X]\|_2^2 \le
 \|E[U_n\mid X,G^r]\|_2^2 &\le e^{C\sqrt n}(r/\beta)^n B_n .
 \end{split}                                                           \tag{8}
$$
The polynomial dimension cost is absorbed in the exponential. In particular subtracting the start prediction leaves a strictly positive full squared norm asymptotic to that before subtraction in relative error. Every bound is on the actual transported Wilson law.

## 4. Producing the late observations

By the injectivity argument in AX223 §2, choose real continuous invariant $f_n$ so that
$$
             \|P^{u-1} f_n-U_n\|_{L^2(\pi)}\le e^{-n^2}.
$$
The marginal of $W$ is $\pi$, by the unprojected stationary transition with invariant Perron vector. Prediction is contractive in this norm. Since $\log B_n=-4n\log n+O_\beta(n)$, the errors are smaller than both scales used in (8). Now take $F_n=f_n/(1\vee\|f_n\|_\infty)$. Both squared differences in (3) acquire the same divisor. For large $n$ the full information is positive and
$$
       \frac{I(G^r;L_n\mid X)}{I(G;L_n\mid X)}
                              \le e^{C\sqrt n}(r/\beta)^n\longrightarrow0 .
$$
Together with (2) this proves (1). The display information ratio itself works for every fixed $0<r<\beta$, since (5)–(8) require no $s$ restriction. There is no lower bound on the full signal after scaling. In fact it vanishes. One can take any sequence of positive $\varepsilon_n\le1/2$ as well. Any strict finite violation persists on sufficiently long time circles by uniform convergence of the complementary normalized transfer as in AX223 §3. For the Gaussian records, conditional predictors are ratios of positive integrals converging pointwise, with bounded marks and link values and an integrable Gaussian envelope at the fixed side.

This rules out a fixed fraction **uniform over terminal observations**. It does not disprove a fraction for the full hard pin, an asymptotic rate comparison for the actual pin, or a result restricted to fixed observations as $u$ grows. Each new mark can be arbitrarily weak and can depend on the lag. No spatially uniform lower or nonzero continuum overlap follows.

[Finite checks](obstruction223.py) test the two shifted radial integrals, the full-strength cancellation, the role of the final plaquette and the need for a positive residual strength. They give no verification of the continuum assumptions.
