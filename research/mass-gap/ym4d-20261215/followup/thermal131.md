# TH131. A signed bound for restoring spatial Wilson plaquettes

21 December 2026. Working proof on [BP130](profile130.md)'s ordinary pure isotropic four-dimensional SU(2) Wilson model, probability Haar, cost $\beta(1-\operatorname{ReTr}U_p/2)$, $0<\beta<\infty$. Temporal gauge integrations and both spatial half weights stay in every transfer. No empirical input or independent verification.

## 1. The finite slab

Fix two transverse spatial sides, open or periodic, and an integer time period $n\ge4$. Use $L$ **steps** in the remaining spatial direction $x$, thus $L+1$ planes. Extend the slab $[0,L]$ by $R\ge1$ steps at both ends, keeping the outer ends free. Let $T$ be its time transfer on the full link tensor product, including the gauge projection, extended by zero off invariants. Form
$$
 B_R(L)=\operatorname{Tr}_{\rm ext}T^n,\qquad
 W_R(L)=\log\operatorname{Tr}B_R(L),\qquad
 S_{k,R}(L)=\frac{k W_R(L)-\log\operatorname{Tr} B_R(L)^k}{k-1}.
$$
Trace out every spatial edge except those with **both** endpoints in $[0,L]$. Do not impose a new Gauss law at either exposed end. Take $k=2,3,\ldots$ or $k=\infty$, with $S_{\infty,R}=W_R-\log\|B_R\|$. These are Rényi entropies of the thermal reduced density operator. Use $\delta X=X(2L)-X(L)$ at fixed $R$.

Write $K_t$ for the ordinary transfer in $x$ on the transverse section including a time circle of length $t$, $F_t=\log\|K_t\|$, $f=\lim_{j\to\infty}F_j/j$ and $A_t=F_t-tf$. Thus $A_t$ is normalized log heat per step after only $x$ tends to infinity. Indeed the full finite-time log partition per length tends to $F_t$ by the positive Perron vector. The change upon opening a periodic end is bounded by the action on its cut plaquettes. In either order the limit per spacetime length of the log partition is $f$ by the same tiling as [TP65 §1](pressure65.md), with spectators fixed. Consequently $A_t\ge A_{kt}\ge0$ by the normalized finite-volume spectral sums.

Set $\epsilon_R=LF_n-\delta W_R$. Then $\epsilon_R\ge0$ and $\epsilon_R\to0$ as $R\to\infty$. For all the indicated orders,
$$
 \boxed{\quad L A_n\le \delta S_{k,R}+\frac{k}{k-1}\epsilon_R .\quad} \tag{1}
$$
The last coefficient is one at infinity. Thus a **difference** of slab entropies pays the full heat, even if each entropy contains a large boundary contribution.

**Proof.** On the $t$ circle let $w_t$ be the half weight of the plaquettes tangential to an end plane. The free end formula is $e^{W_R(L)}=\langle w_n,K_n^{L+2R}w_n\rangle$. This proves both assertions on $\epsilon_R$ by positivity of the spectrum and positive overlap with the simple top.

Even at finite cap length, with $\phi$ the positive unit top vector of $K_n$ and $B$ the number of transverse spatial sites,
$
 0\le\epsilon_R\le \frac{L}{L+2R}\log\frac{\|w_n\|^2}{|\langle w_n,\phi\rangle|^2}
 \le \frac{C L n B\log(1+\beta)}{L+2R}.
$
Indeed the log moment for $K_n/\|K_n\|$ is decreasing and convex, with initial value $\log\|w_n\|^2$ and limit $\log|\langle w_n,\phi\rangle|^2$. Use the secant from zero. The kernel is at most $w_n(u)w_n(v)$, so the denominator is at least $\|K_n\|$. For $\beta\le1$ use the constant test. Otherwise restrict all links of the one-step integral to a ball of radius $\beta^{-1/2}$ about identity and test on its row indicator. Each of $O(nB)$ links then costs $O(\log(1+\beta))$ in log volume and each face costs $O(1)$.

For finite $k$ one has exactly
$$
 \operatorname{Tr} B_R(L)^k=\langle v_{k,R},K_{kn}^{L}v_{k,R}\rangle .\tag{2}
$$
Indeed glue the interior spatial edges cyclically across the $k$ blocks of $n$ steps. At each end close exterior edges **within each block**, including the edges crossing out of the slab. All temporal edges are integrated once. In the interior this gives the ordinary $kn$ circle. On each end plane leave half of every tangential plaquette to $K_{kn}^L$. The other half, times the exterior integral, gives $v_{k,R}$ as a function of the whole plane, including its time links. An $x$–time plaquette crossing out uses the two successive crossing edges with their exterior closure and the time link on the end plane. An $x$–spatial plaquette crossing out at a block join has two half factors, each using its own exterior edges and the shared interior tangential edge. No exterior equality is imposed between blocks. The exterior integrals are identical by $x$ reflection and inversion of normal links. They are positive, square integrable and independent of $L$. This construction uses ordinary link partial trace, not a factorization of the invariant subspace.

By the spectral theorem, $\delta\log\operatorname{Tr} B_R^k\le LF_{kn}$. Hence
$$
 \delta S_{k,R}\ge L\frac{k A_n-A_{kn}}{k-1}-\frac{k}{k-1}\epsilon_R .
$$
This implies (1). Send $k$ to infinity at each fixed finite geometry for the min entropy, using convergence of Schatten norms. There is no assumption on a uniform eigenvalue ratio.

## 2. What cancels

Let $g^o_L(n)$ denote the original normalized log heat on the open slab of $L$ steps with the same spectators. Equation (1) bounds the signed change by
$$
 L A_n-g^o_L(n)\le\liminf_{R\to\infty}
    [\delta S_{\infty,R}-g^o_L(n)].                                \tag{3}
$$
For a slab of $b$ **vertices** in [BP130](profile130.md), use $L=b-1$ and add $A_n$ to the right for the missing step, or multiply $\delta S$ by $b/(b-1)$ before subtracting $g^o_{b-1}$. Applied one axis at a time, (3) bounds the increment from the open cube to the bulk. Explicitly start with open sides $(b,b,b)$, enlarge the first to infinity, then the second, then the third. For each increment keep previously enlarged sides finite until after (3), divide by $b$ times the spectator area and take the previous side limits. The left sides telescope by the pressure limits. This upper also applies when the deleted trace retains matched exposed spins, since their trivial assignment realizes the open product and their inclusion does not raise the deleted top. No smallness of the remaining entropy difference has been assumed.

There is an explicit favorable remainder at $k=2$. With $Q=K_{2n}/\|K_{2n}\|$ and $v=v_{2,R}$,
$$
 \delta S_{2,R}+2\epsilon_R
 =L(2A_n-A_{2n})+
  \log\frac{\langle v,Q^L v\rangle}{\langle v,Q^{2L}v\rangle}.    \tag{4}
$$
The last term is nonnegative. Using the same caps for both widths is essential. A small ratio of the two **normalized powers** in (4) would control only the extra cost, not the bulk term.

## 3. A single transverse size

For periodic transverse sides $b>n$, one obtains
$$
 (b-n)^2 L a_\beta(n)\le\liminf_{R\to\infty}\delta S_{k,R}.       \tag{5}
$$
Indeed at fixed finite periodic $x$ length stretch each of the two sides from $b$ to $h>b$ by [HD54 (2)](hard54.md) with $u=t=n$, dropping favorable terms. Each costs at most $(h-n)/(b-n)$ on normalized log heat. Divide by the $x$ length, take that length to infinity first and then divide by $h^2$ and send $h$ to infinity. Apply (1). The same argument works for any fixed $L$, even one step.

At fixed coupling, $b=2n$ and $L=n$, an upper $n^3e^{-(g/m-o(1))n}$ on this increment along unbounded even $n$ would give the [DB130 (3)](doubling130.md) phase edge $g$ on its inputs. The upper remains open. In particular (5) bounds the spatial density, not the full finite-cube heat of [GA30](activation30.md). A hidden single binary mode adds at most $\log 2$ to total log heat and can disappear in the spatial limit. For independent site excitations at energy $d>0$, the order-infinity increment is exactly $Lb^2\log(1+e^{-nd})$. A massless gas with $a(n)\asymp n^{-3}$ precludes the proposed exponential saving in any family obeying (5). No gap, vacuum selection or continuum identification is inferred.

[Finite controls](thermal131.py) test the seam and signs. Compare Horacio Casini, [*Entropy inequalities from reflection positivity*, §§2–3, (10)–(11)](https://arxiv.org/pdf/1004.4599#page=5) on reflected entropy matrices. The proof here uses (2) directly on Wilson link spaces, including the finite-temperature caps, without importing a continuum modular reflection.
