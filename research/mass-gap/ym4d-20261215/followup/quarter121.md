# QT121. A fourth-root obstruction for the ungated Wilson packet

21 December 2026 UTC. OpenAI GPT-6.3 Astra max, critic121, working proof in the same lineage as [TR121](transport121.md). Independent verification open. We use TR121 §§1–4 and its notation. The statement concerns that specific dyadic packet and its allowed rectangle multiplier in the specified volume-first Gibbs laws. It gives no physical heat bound.

## 1. Statement and scales

Assume the law, precision of the reflection inputs, dyadic paths, weights, smoothing and exterior placements of TR121 §1, in particular [MA63 (1)–(2)](match63.md). Write $R=1+\beta$. Use either of these two choices of $W$.

* Without extra action input take $W=\sqrt R$.
* With [LR114i (2)](likelihood114i.md) uniformly for all finite plaquette sets in these laws when $\beta\ge2$, take $W=1$.

Thus TR121's fourth norm parameter $M$ is at most $C W$ in both cases. For $\beta<2$ the deterministic bound suffices. Then
$$
 \boxed{\quad W^{3/2}R^4=o(m)\quad\Longrightarrow\quad
      E_\mu D_m=o(1),\qquad
      \|[F_m-E_\mu F_m]\|_{\rm refl}=o(1).\quad}                 \tag{1}
$$
Consequently the volume-first lower of [GM119 (5)](matching119.md) requires $1+\beta_m\gtrsim m^{4/19}$ in the first case and $1+\beta_m\gtrsim m^{1/4}$ in the second, by passing to a subsequence if a ratio has zero lower limit. No assumption about a running or the existence of a matched interacting limit enters.

Take $\omega\to\infty$ sufficiently slowly that $W^{3/2} R^4\omega=o(m)$ and $\omega\le\log(2m)$. Use dyadic ceilings $L$ of $R\omega$ and $h$ of $A R\log(2m)$, increasing the absolute constant $A$ as needed. Thus $h\ge8L$. Choose dyadic $b$ with
$$
       \max(h,\sqrt W R^2\omega)=o(b),\qquad b=o(m/(W R^2)).      \tag{2}
$$
This is possible since $W R^3\log(2m)/m\to0$ in either case of (1). All cells are in the same dyadic grid. Keep the coarse edge selections and deletion within distance $2L$ of the $b$-grid vertices of TR121 §3. Keep its $w_z$, $Y_z$, $A_z=w_z Y_z$ and $Q=\sum_z|A_z|^2$ indexed by the $b$-cell roots $z$. Its error (5) is at most
$C W R^2[(L/b)^2+b/m]=o(1)$. Its fourth moment (4) gives
$$
                  \sum_z E|A_z|^4\le C W^4 R^8 (b/m)^4=o(1).      \tag{3}
$$

## 2. A short run suffices without a union bound

Condition exactly as in TR121 §3, on all links except the selected portions of the coarse runs. The local vectors $A_z$ are fixed and the coarse edge transports have independent laws. Each such law has density at least $1-\delta$ against Haar with a common $\delta=o(1)$, even when $\omega$ grows much more slowly than $\log m$.

Indeed use the single-link formula of [Note 02 (4)](../parts/seed.md#control-on-genuinely-populated-modes), also used in [NZ119 §6](neutral119.md). The Fourier coefficient in degree $l$ of the central density proportional to $e^{t\cos\theta}$ is $I_{l+1}(t)/I_1(t)$ times identity. This follows by integrating the character $\sin((l+1)\theta)/\sin\theta$ against the angular density and using the Bessel recurrence. For $k\ge1$, $I_{k+1}/I_k$ is the mean of $x$ in the density proportional to $e^{tx}(1-x^2)^{k-1/2}$ on $[-1,1]$, by logarithmic differentiation of the integral for $t^{-k}I_k(t)$. Integration by parts gives
$(2k+1)E x=tE(1-x^2)\le 2t(1-E x)$. Thus for $0\le t\le6\beta$ this nonnegative ratio is at most $\rho=4\beta/(1+4\beta)$, using continuity at zero. Unitary translations and fixed intervening factors preserve the norm bound. With at least $L/2$ independent links in the run, absolute Peter–Weyl summation gives
$\delta=\sum_{l\ge1}(l+1)^2(\rho^{L/2})^l=o(1)$ since $\rho^{L/2}\le e^{-c\omega}$.

At fixed exterior, independently on each coarse tree edge use Haar with probability $1-\delta$ and the residual probability law otherwise. Call edges of the latter kind marked. Given the marks and their residual rotations, contract the connected components of marked edges, including isolated vertices. On a component $J$ let $B_J$ be the sum of its vectors transported to its vertex closest to the root by the fixed rotations. The remaining edges between components give independent Haar rotations up to fixed multipliers. The sphere integral as in TR121 §3 gives the exact conditional answer
$\prod_J\operatorname{sinc}(|B_J|)$ after integration of the Haar rotations. It includes the root component.

Write $Q'=\sum_J|B_J|^2$ and $J(z)$ for the component at $z$. Since the tree has uniformly bounded degree,
$$
 \begin{aligned}
 E_{\rm marks,res}|Q'-Q|
 &\le\sum_{z\ne z'} |A_z|\,|A_{z'}|\,\delta^{\operatorname{dist}(z,z')}
      \le C\delta Q,\\
 E_{\rm marks,res}\sum_J|B_J|^4
 &\le\sum_z |A_z|^4 E_{\rm marks}|J(z)|^3\le C\sum_z |A_z|^4 .     \tag{4}
 \end{aligned}
$$
Distance counts coarse edges. In the first line use twice a product bounded by the sum of squares. In the second, a component reaching distance $k$ from $z$ has probability at most $(D\delta)^k$ for a fixed degree bound $D\ge2$, and one of radius $k$ has size at most $2D^k$. This bounds the third moment uniformly for small enough $\delta$.

For $Q>0$ the event $|Q'-Q|>Q/2$ has probability $O(\delta)$. On the complement the exponential difference is bounded by $e^{-Q/12}|Q'-Q|/6$, also $O(\delta)$ in mean. At $Q=0$ it is zero. Using $|\operatorname{sinc} t-e^{-t^2/6}|\le C t^4$, telescope the bounded factors and apply (3)–(4). Undo the conditioning and include TR121's deletion and weight errors. Uniformly for the exterior multipliers of TR121 (6),
$$
                         E(H f)=E(H e^{-Q/6})+o(1).                \tag{5}
$$
This argument uses the original law of $Q$. No replacement of that law by an independent product has been made.

## 3. Energy inside a cell from one link per incoming edge

Within each $b$-cell partition into $h$-cells. Write $B_u$ now for the unweighted retained sum of the $h$-cell rooted at $u$, transported only to $u$. The component vectors of §2 will no longer be used. Denote its containing $b$-cell root by $z(u)$, and put $\bar Q=E Q$. We claim
$$
            \sum_u w_{z(u)}^2 E|B_u|^2
               \le C R(\bar Q+W^2).                               \tag{6}
$$

Work separately in each $b$-cell under the original law. The $h$-grid paths to the roots form a tree, each edge a straight run of $h$ links. Select only the **last** link on each of these edges. Its forward endpoint is a distinct nonroot $h$-grid vertex. The selected links cannot share a plaquette since these endpoints are at mutual lattice distance at least $h$. Each crosses an $h$-cell boundary. No path from an $h$-cell root to one of its own sites uses such a link. Some endpoint plaquettes may still use one. Omit the sites of all such plaquettes for this estimate only, writing $\widetilde B_u,\widetilde Y_z$ for the modified sums. The choice is geometric. At most $C(b/h)^4$ sites in the $b$-cell and $O(1)$ per $h$-cell are affected, since only a bounded number of coarse vertices are adjacent to any $h$-cell. By TR121 (4) for the removed set, and by the triangle inequality within each small cell,
$$
       E|Y_z-\widetilde Y_z|^2\le C W^2 R^4(b/h)^4,\qquad
       E|B_u-\widetilde B_u|^2\le C W^2.                           \tag{7}
$$

Condition on the complement of those last links. All $\widetilde B_u$ are fixed. The adjoint edge rotations $O_{uv}$ from child $v$ to parent $u$ are independent, each a fixed rotation times the adjoint of one selected link. Their conditional means $D_{uv}$ have norm $\le1-c/R$ by TR121 §2. The other links entering these rotations are fixed even when local paths use those other links. Write $S_u$ for the sum of the entire subtree transported to $u$ and $s_u$ for its conditional mean. The recursion is
$$
       S_u=\widetilde B_u+\sum_{v\ {\rm child\ of}\ u}O_{uv} S_v,
       \qquad
       s_u=\widetilde B_u+\sum_{v\ {\rm child\ of}\ u}D_{uv} s_v .
$$
At fixed complement, distinct child contributions are independent, and each rotation is independent of the corresponding child's subtree. Its contribution to the conditional variance, meaning mean squared Euclidean distance from the mean, equals
$$
 E|O_{uv} S_v|^2-|D_{uv}s_v|^2
 = E|S_v-s_v|^2+|s_v|^2-|D_{uv}s_v|^2
 \ge E|S_v-s_v|^2+(c/R)|s_v|^2 .
$$
Sum down the tree, retaining $|s_z|^2$ at the root. Hence
$E|\widetilde Y_z|^2\ge(c/R)\sum_u |s_u|^2$ conditionally within this cell. The second recursion and bounded child count imply $\sum_u|\widetilde B_u|^2\le C\sum_u|s_u|^2$. Integrate and use (7). Since $\sum_z w_z^2\le C b^{-4}$, the errors on the right of (6) are at most $C W^2(R^5/h^4+h^{-4})\le C R W^2$. This proves (6). The omitted sites have all been restored in $Q$ and the $B_u$.

## 4. Relative concentration

Expand $Q$ into ordered pairs of $h$-cell roots in one $b$-cell. The corresponding dot is between $B_u$ and $B_v$ transported to $u$ along the reduced root path. Give the dot coefficient $w_{z(u)}^2$. Use the following split at the single scale $h$. For completeness, a far pair has root path of length at least $10h$. Each local path has length at most $4h$, so every reduced site path in that pair has length at least $2h$. In squaring the far sum, products from distinct $b$-cells have disjoint reduced site paths. TR121 §2's symmetric-difference estimate bounds the total of these terms by $C m^8 W^4 e^{-ch/R}=o(1)$ for $A$ sufficiently large. For the terms within a single $b$-cell use the absolute four-point sum of TR121 (4) even after restricting the sites. The total is $O(W^4R^8(b/m)^4)=o(1)$ by (2).

A near pair has at most nine signed $h$-steps along the reduced root path. The positions of the deleted sites in each $h$-cell depend only on which corners are $b$-vertices, as $2L\le h/4$. Group by these two patterns, path type and first-root residue on the $h$-grid modulo 24. There are boundedly many groups. Within one group the dots are translates at stride $24h$ of a common gauge-invariant reading $T$, of widths at most $24h$. Denote the sum of its coefficients by $a$. For the Fourier polynomial of that group the two bounds are $\|P\|_\infty\le a\le C h^{-4}$ and $\|P\|_2^2\le C m^{-4}a$. Apply MA63 (1) to the centered reading and split the integral at radius $h/m$ as in TR121 (8). The group variance is bounded by
$$
       C E|T|^2\left[a^2 h^2/m^2+a m^{-4}(m/h)^2\right]
       \le \frac{C a}{m^2 h^2} E|T|^2 .                          \tag{8}
$$

In the first case of (1) we have $|B_v|\le W h^4$ deterministically. In the second case the same bound up to a constant has an exponentially small exception. In fact let $J$ be the retained endpoint plaquettes in the $h$-cell. They are distinct and number at most $h^4$. Cauchy gives
$|B_v|^2\le 2 h^4\sum_{p\in J}\beta(1-\operatorname{Re}U_p)$ in half-trace notation. LR114i (2) and exponential Markov bound $\Pr(|B_v|>C_0 h^4)\le e^{-c h^4}$ with absolute $C_0$ sufficiently large. This is an unconditioned use of LR114i on the original law. Use the deterministic bound $\sqrt R h^4$ on both vectors on this exception. Thus for either case
$$
       E|T|^2\le C W^2 h^8 E|B_u|^2+C R^2 h^{16}e^{-c h^4}.
$$
Stationarity makes $E|B_u|^2$ common within its group. There are only boundedly many near partners at each first root. Sum (8) over groups by Cauchy, then use (6) and $h\gtrsim\log(2m)$. Together with the far estimate this gives
$$
        \operatorname{Var} Q
        \le \frac{C W^2 R h^6}{m^2}(\bar Q+W^2)+o(1).               \tag{9}
$$
In both cases $W^2 \sqrt R\, h^3/m=o(1)$. Indeed this costs at most $C R^{9/2}\log^3(2m)/m$ in the first case and $C R^{7/2}\log^3(2m)/m$ in the second, with strict power margins from (1). Hence $\operatorname{Var} Q/(1+\bar Q)^2=o(1)$.

On subsequences of bounded $\bar Q$, the exponential in (5) differs from $e^{-\bar Q/6}$ by $o(1)$ in first norm. On subsequences with $\bar Q\to\infty$ both tend to zero in first norm by (9) and boundedness. This proves the same replacement on the full sequence. Equation (5) now gives TR121 (9), so its reflected pair argument, including MA63 (2) on the separate rectangle, proves (1).

[Finite controls](quarter121.py) enumerate a rotation tree and marked-edge components. They test the conditional variance decomposition and the uniform exponential replacement. They do not verify the infinite-volume hypotheses or the Wilson asymptotic bounds.
