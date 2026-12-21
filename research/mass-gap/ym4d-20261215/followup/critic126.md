# CR126. A test across one neutral gap and a sharp shift for complete slabs

21 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same family, separate context, working argument only. The first test is on the normalized Wilson circle. The sharpness example tests an extrapolation of [RK125 §2](rank125.md) under transfer assumptions alone. No empirical or framework input.

## 1. A test on the actual normalized neutral comparison

Take [ET126 §2a](tensor126.md)'s pure isotropic four-dimensional Wilson SU(2) circle, including its two averaged seams, mesh, shifts and padding. The transfer includes probability Haar, all temporal transports and both spatial half-weights at cost $\beta(1-\operatorname{ReTr}U_p/2)$ per face, divided by the actual Perron value. Write $p=L=2(r+H)$ with $r,H\ge1$, $Z_p=\operatorname{Tr}P_0R^p$ and $g_p=\log Z_p$. The records are on two bands about $[0,H]$ and $[p/2,p/2+H]$, with a seam in each complementary gap. In stationary coordinates let $\pi$ be the ordinary Perron probability and $K_j$ the probability kernel of $P_0R^j$, also denoting its density against $\pi$ by $K_j$. Write $P_{\rm slab}$ for the joint density of the two complete $H$-step slabs relative to two independent stationary slabs. In time order denote the endpoints by $(X,X'),(Y',Y)$. By multiplication of the two gap kernels,
$$
              Z_p P_{\rm slab}=K_r(X,Y)K_r(X',Y').
$$
The same identity holds for the endpoint records alone. The square-root operator norms agree because taking conditional expectations of test functions given their own endpoints contracts second norms, and all endpoint tests lift.

Take any measurable event $E$ of an ordered row pair. Put $E_x=\{y:(x,y)\in E\}$ and $E^y=\{x:(x,y)\in E\}$. Set
$$
 a=\sup_x K_r(x,E_x^c),\qquad b_*=\sup_{y,y'} K_{r+H}(y',E^y),
 \qquad \rho=\min(1,\sqrt a+\sqrt{b_*}).
$$
Then
$$
             \sqrt{Z_p}\,\|\sqrt{P_{\rm slab}}\|_{\rm op}\le\rho.       \tag{1}
$$
Indeed use arbitrary nonnegative second-norm unit tests $f,g$ on the two independent slabs. Pair $f\sqrt{K_r(X,Y)}$ with $g\sqrt{K_r(X',Y')}$. Each squared integral is one by stationarity of the individual endpoints and the Markov property of the kernels. Restricted to $E(X,Y)^c$ the first is at most $a$. Restricted to $E(X,Y)$ the second is at most $b_*$, since integrating the first slab gives the kernel $R^H P_0R^r=P_0R^{r+H}$ from $Y'$ to $X$ by reversibility. Cauchy on each part proves (1). For a test based on a single pair of pins or the average law of one endpoint this uniform bound need not follow.

Consequently for ET126's adjoint law $P$ and each tilt $T\ll P$,
$$
 g_p+2\log(1/\rho)
 \le I_T(C_0;C_1)+(1+\epsilon)D(T\Vert P)+m^{-A}.
$$
To specify the interface, in the four replacements of ET126 start each time with the current pair density relative to its true law. Extend by this density alone, including the private coupling, and project to the next pair. Each relative entropy is bounded by the original $D(T\Vert P)$. The increase in information when replacing $Z$ by $X_{\rm new}$ opposite $Y_{\rm old}$ is at most $I(X_{\rm new};Y_{\rm old}\mid Z)$ by the chain rule. ET126 §2a bounds the sum by $\epsilon D(T\Vert P)+m^{-A}$. Jensen against the final endpoint tilt bounds $-2\log\|\sqrt{P_{\rm slab}}\|_{\rm op}$ by its information plus its divergence to the true endpoint law, using the product of its two marginals in the affinity. Thus (1) gives the displayed price. In particular the signed rank saving $q-\|\nu-F\|_1>0$ in ET126 (2) requires
$$
 g_p+2\log(1/\rho)
 \le \log k+(1+\epsilon)\log\big(1/(q-\|\nu-F\|_1)\big)+m^{-A}.
$$
The event itself need not be readable on the walls. No nontrivial value of $\rho$ for the moving Wilson calibration has been proved.

## 2. A sharp shift under transfer assumptions alone

This comparison has no Wilson geometry, no calibrated phase or spatial locality.

Use $s=m^{12}$, $S=s/m$, even $L\sim Cm\log S$ for fixed $C>0$, and any $1\le h=o(L)$ in lattice steps. There are symmetric strictly positive stochastic matrices $R$ with strictly positive spectrum, actual Perron eigenvalue one and $\log\dim R=s^3\log 2$ satisfying $Z_L=\operatorname{Tr}R^L\le1+4^{-L}$. Keep this matrix unchanged. At even period $p\in[L,L+2h-2]$ read two antipodal complete $h$-step slabs, including their endpoints. Call the normalized joint law $P_p$. A pair of antipodal rows is then known exactly. For every submeasure $\nu\le P_p$ of mass $q$ and every signed rank-$k$ density $F$ in the same product reference,
$$
 q-\|\nu-F\|_1\ \le\ k\,2^{-s^3/(4L)}.
$$
In contrast, at $p=L+2h$ even rank one approximates the entire law with first error $O(2^{-L})$. Thus the extra $2h$ separating the two gap lengths in a full-slab converse can be necessary under these transfer assumptions, including for the target $\log k=o(s)$ and a saving only $e^{-o(m)}$. This does not disprove the converse with a period shift.

**Construction.** Let $n=s^3$, $G=\mathbb F_2^n$ with uniform law, $D$ the least odd integer at least $16n\,2^{n/L}$. Average translations by $D$ elements of $G$, allowing repetitions, to form $A$. Choose them so the average of each nonconstant character has absolute value at most $\sqrt{4n/D}$. Indeed for independent uniform elements the $D$ signs for each such character are independent and fair. Their moment generating function is bounded by $\cosh(t)^D\le e^{Dt^2/2}$, so by exponential Markov and a union bound the chance of failure is at most $2^{n+1}e^{-2n}<1$ for large $n$. With $\Pi$ uniform reset and $\epsilon=2^{-n}$ set $R=(1-\epsilon)A^2+\epsilon\Pi$. Every entry is at least $2^{-2n}$. The characters give an orthogonal eigenbasis, and odd $D$ ensures every excited eigenvalue lies in $[(1-\epsilon)D^{-2},4n/D]$. Thus $1$ is the simple top and $Z_L-1\le 2^n(4n/D)^L\le4^{-L}$, with no replacement of the Perron value.

For $j\ge1$ let $K_j(z)=2^n R^j(0,z)$, a density against uniform measure. Then $\int K_j^2= Z_{2j}$. Write $p=2(r+h)$ so $2r\le L-2$. The set $E$ reachable from zero under $A^{2r}$ has uniform mass
$$
 d\le 2^{-n} D^{2r}\le 2^{-2n/L}(18n)^L\le 2^{-n/L}.
$$
Here $L^2\log_2(18n)\le n$ for large $m$. Also $\int_{E^c}K_r\le r\epsilon$ by the probability of any reset.

**Product affinity.** Apply (1) with trivial projection and with the event that $X+Y$ belongs to the reachable set $E$. Then $a\le r\epsilon$ and $b_*\le \sqrt{d Z_p}$ by Cauchy, since each shifted $K_{r+h}$ has squared norm $Z_p$. Thus
$$
 \|\sqrt{P_p}\|_{\rm op}
 \le \sqrt L\,2^{-n/2}+2^{1/4-n/(4L)}\le 2^{-n/(8L)}
$$
for $n/L\ge16$ and $L\ge4$, as holds eventually. The [RK125 §1](rank125.md) basis argument applied directly to this density gives $1-\|P_p-F\|_1\le k\|\sqrt{P_p}\|_{\rm op}^2$. For clarity, $|F|$ is dominated by $kM$ times a product density for $M=\|F\|_1$ by the determinant-maximizing basis, so $(1+M-\|P_p-F\|_1)/2\le\sqrt{kM}\,\|\sqrt{P_p}\|_{\rm op}$. Complete the square and use $\|P_p-\nu\|_1=1-q$.

At $p=L+2h$ one has $2r=L$, hence $\|K_r-1\|_2^2=Z_L-1\le4^{-L}$. Expand the product of the two kernels about one, apply Cauchy to the cross term and use $1\le Z_p\le Z_L$. This bounds the first error of density one by $2\cdot2^{-L}+2\cdot4^{-L}$. No independence between the two gaps under the reference is required.
