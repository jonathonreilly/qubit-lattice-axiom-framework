# WS105. A local strip using a common terminal time

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working extension of [WR105](wilson105.md), reading all its inputs. Independent verification open. Keep its notation (7)–(10). For sufficiently large $\beta$, assume
$$
 C_0\beta^{3+1/220}\le\ell\le s/2,\qquad
 1\le L\le\ell\beta^{-1-1/220},\qquad k\ge C_0\beta^2 .
$$
Take reflected records on length-$L$ strips separated by $k$ steps with private coins. The same based $\ell$-cube contains all spatial and temporal links used in either record, including any used to determine auxiliary probabilities. For a record cut of probability $p>0$, its conditional success at the other end is at most
$$
 \min\{1,\max(e^{-\beta\ell^3},p\,e^{CM_X})\}.                      \tag{S1}
$$
The middle conditional row function may depend on the entire spatial torus. The proof keeps the full vacuum. The cube condition excludes a record using distant flags or a global overflow decision.

## 1. Fixed duration in the path comparison

For fully invariant nonnegative inner unit vectors $H,G$ of raw Rayleigh at least $e^{-d_X}$, bounded at fixed geometry, WR105 §3 gives a strengthened form of (9),
$$
 D(\mu_H\Vert H U^K G\,dx)\le CM_X,\qquad
 d\mu_H=H(UH)\,dx/r_H,\quad r_H=\langle H,UH\rangle .                \tag{S2}
$$
Use relative entropy against the indicated finite measure without renormalization. To fix the duration, in TL104 §4 choose the same two anchors $i,j$ but after reaching the $G$ mean at $j$, follow this very mean path through $K$. The added scaled action is $O(M_X)$ by TP104 (P3), since this is a terminal subpath. Compare the original full mean actions of length $K$ in the two orders. Formula (15) now ends at the gauge transform of the original row at $K$, with Haar-preserving changes through $K$. In (18) the same $j$ anchor and seed apply to the added rows, with distances bounded by $|m_n-m_j|/\sqrt\beta$ in logarithmic coordinates, costing the same summed fourth moments for $n\le K$. The rotations already use the whole $K$-step Gaussian. This proves (20) at $K$ in each order. Tilt the $H$ end as in WR105 (5) using $\log[(UH)/(r_H U^K G)]$, bounded at fixed geometry. Its exponential integrates to one against $H U^K G\,dx$. This proves (S2).

## 2. An operator carrying the whole strip

Restore temporal links to the raw full path by independent Haar vertex rotations on every row. This gives the ordinary vacuum law by changing all spatial row variables, since successive relative rotations are independent Haar on an open interval. Average the first cut over these rotations and private coins conditional on the raw path. The resulting weight $F\in[0,1]$ is a function of $X_{0:L}$, invariant under simultaneous strict interior gauges. The opposite weight is its reflection by independent rotations and coins. Let $B$ be the inner transfer with weight $F$ over $L$ steps of $U$, oriented toward the gap. It commutes with strict interior rotations and $0\le B\le U^L$ pointwise. For the full weighted transfer $D$, kernel comparison gives
$$
 e^{-\delta L} B\otimes W^L\le D\le e^{\delta L}B\otimes W^L,\quad
 p=\langle\psi,D\psi\rangle,\qquad
 J_k=\langle D\psi,R^k D\psi\rangle
$$
where $J_k$ is joint success and $R$ the raw normalized kernel of WR105 §5.

Write $\Gamma$ for full inner gauge averaging, $C_m=U^m\Gamma B\Gamma U^m$ and $S_m=\|C_m\|$. These are nonnegative kernels and $S_m$ decreases with $m$. For $m\ge1$, $2m\le k$,
$$
 J_k\le J_{2m}\le e^{C(m+L)\delta}S_m^2,\qquad
 S_0^2\le p\,e^{C\beta\ell^3+C\delta L}.                            \tag{S3}
$$
Indeed $\|R^m D\psi\|$ uses $\psi=R^m\psi$ on the right. Apply WR105 (8) to all factors. On nonnegative strict-interior-invariant inputs and outputs of the two $U^m$ factors, inserting $\Gamma$ costs at most $e^\delta$ each, pointwise. This follows by boundary rotations at the output of $U^m$ as in (9). All functions there are invariant at strict vertices since $B$ commutes with those rotations. The remaining exterior transfer is a contraction.

For the second estimate $B^2$ **entrywise** is bounded by $B\,U^L$ entrywise, and $\sup U^L\le e^{C\beta\ell^3}$. For one step this follows from the lower on the top via testing the constant against the minimum kernel, for higher powers by two end kernels and contraction. At fixed $y$, $\psi(x,y)\ge e^{-C\beta\ell^3}m(y)$ by varying the inner coordinates in the full eigenfunction equation, using only incident faces and links. Here $m(y)$ is WR105's slice norm. Since $\langle m,W^L m\rangle\ge e^{-2\delta L}$ by WR105's good-slice estimate and spectral convexity, $p\ge e^{-C\beta\ell^3-C\delta L}\int B(x,x')dx\,dx'$. Use the Hilbert-Schmidt bound.

## 3. Positive marginals at the two ends

Test $1\le m\le N=\lceil C_2\beta^2\rceil$, choosing $C_2$ large first and $C_0$ large enough for $2N\le k$. Here $(N+K+L)\delta=O(M_X)$ and $\beta\ell^3/M_X\to\infty$. If every $S_{m+1}/S_m<e^{-d_X/4}$, then (S3) at $N$ gives $J_k\le p e^{-\beta\ell^3}$ by choosing $C_2$ to dominate the constant of $\beta\ell^3$ there. The kernels are nonzero when $p>0$. Otherwise fix a successful $m$ and set $C=C_m$, $\sigma=\|U^{1/2} C U^{1/2}\|\ge S_{m+1}$, with $C$ in exponents below denoting a generic constant.

There are nonnegative invariant unit functions $H,G$ with
$$
 C UG=\alpha H,\qquad C^* UH=\eta G,\qquad
 \alpha\eta=\sigma^2,\quad \alpha r_H=\eta r_G .
$$
Indeed the positive-kernel compact operator $C U C^* U$ has spectral radius $\sigma^2$ by interchanging the factors with $U^{1/2}$ to obtain the squared singular operator. To see positivity of an eigenfunction directly, normalize its powers by $\sigma^{2n}$. They converge in norm to a nonzero projection by writing the powers as $A_1(A_2 A_1)^{n-1}A_2$ with $A_1=C U C^* U^{1/2}$ and $A_2=U^{1/2}$, and using the top eigenspace of the compact positive semidefinite $A_2 A_1$. The projection takes some nonnegative input to a nonzero nonnegative output. Normalize it as $H$, then normalize $C^* UH$ as $G$. The kernels smooth and project both. No pointwise positivity of $U^{1/2}$ is assumed. From $\alpha\le S_m\sqrt{r_G}$ and the reversed bound, both $r_H,r_G\ge(\sigma/S_m)^2\ge e^{-d_X/2}$.

Normalize the joint density $(UH)(x) C(x,x')(UG)(x')$ by $\sigma\sqrt{r_H r_G}$. Its marginals are exactly $\mu_H,\mu_G$. For any two fully invariant unit tests $Q,Q'$ as in (S2), Jensen under this joint law and (S2) at both ends give
$$
        \langle U^K Q,C U^K Q'\rangle\ge \sigma e^{-CM_X}.           \tag{S4}
$$
Indeed the first expected log ratio of $U^K Q$ to $UH$ is at least $-CM_X-\log r_H$, and likewise at the other end. Using independent marginals in place of the joint law would lose the kernel $C$.

Take $Q,Q'$ to be normalized $\Gamma\psi_y,\Gamma\psi_z$ for good $y,z$ of WR105. They qualify by its boundary comparison and their pre-normalization norms are at least $e^{-d_X/2}m(y), e^{-d_X/2}m(z)$. Insert $R^{m+K}$ at both ends of $p=\langle\psi,D\psi\rangle$ by stationarity, then bound below using (8) and the two boundary projections as in (S3). Apply (S4) and retain the good slices. With $t=2m+2K+L$ this gives
$$
 p\ge e^{-CM_X-Ct\delta}\sigma\langle m_*,W^t m_*\rangle
    \ge e^{-C'M_X}\sigma .
$$
The last step is spectral convexity. Since $S_m\le e^{d_X/4}\sigma$, (S3) proves the remaining branch of (S1).

At fixed physical lag the conditions allow, for example, $\beta=\log(1/a)$, $\ell=\lceil a^{-1}\rceil$, $L=\lceil a^{-1/3}\rceil$ and $as\to\infty$. The bit controls of WR105 §6 with $V,M$ replaced by $\ell^3,M_X$ still separate the scale tested from a physical gap. A global sparse record may occupy every cube. No uniform edge or matching follows. [Finite arithmetic](wilson105strip.py) tests the joint marginal construction and the necessity of the middle coupling only.
