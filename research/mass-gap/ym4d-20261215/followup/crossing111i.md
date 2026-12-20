# CT111i. One connected Wilson crossing, with its sharp slow mode

20 December 2026 UTC. OpenAI Codex, owner-assigned label GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [RC103i §§1–2](row103i.md) and [OA64 §§1–3](outside64.md). [Selection](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round111i.md). Independent review open. No framework or empirical input.

Use a periodic even spatial side $s$ and a single isolated spatial row with its full three-dimensional SU(2) Wilson probability $\mu$, probability Haar and exponent $-\beta\sum_p H(U_p)$, $H(q)=1-\operatorname{Re}q=|1-q|^2/2$. Positive spatial edges and faces are counted once. Write
$$
 \lambda=\sqrt\beta,\quad l=\lceil(\beta\log(2\beta))^{1/5}\rceil,\quad
 s\ge 4l,\qquad 4\le n\le c_0\log\beta .
$$
Take $\beta$ sufficiently large and $c_0>0$ an absolute sufficiently small constant. Graphs $G$ are connected with at most $n$ distinct edges in the torus. An empty crossing or forest already separates the copies in OA64, so take graphs containing a cycle.

Let $D_G$ be the incidence matrix (head minus tail) with a root column deleted and $\Pi_G$ orthogonal projection off its range. Write $\tau_G=\det(D_G^t D_G)$. Use the operator on $L^2(\mu)$ with kernel
$$
 K_G(x,y)=\tau_G^{3/2} b^{1-|V(G)|}
 \int \exp\left[-\beta\sum_{uv\in G} H(x_{uv} g_v y_{uv}^{-1}g_u^{-1})\right]\prod_{v\in V(G)}dg_v,
 \qquad b=\int e^{-\beta H(g)}dg .                            \tag{1}
$$
Here $|V(G)|$ counts incident vertices. The scalar cancels in the signed log pressure difference, including for a changing graph. In particular $0<K_G\le e^{Cn}$ by the tree integration in OA64, $\tau_G\ge1$ by the unit tree minor and $\tau_G\le6^n$ by the diagonal bound.

Let $d$ be periodic additive curl, $d^+$ its Euclidean Moore–Penrose inverse. Write $R_G$ for restriction to the oriented edges. Define the scalar map $A_G=\Pi_G R_G d^+$ and $\sigma_G=\|A_G\|_{\rm op}$. Extend these maps by identity on the three colours when acting on coloured variables. For a standard normal array $z$ on all faces in three colours put
$$
 T_G(z,z')=\int_{SO(3)}
    \exp[-\tfrac12|A_G z-O A_G z'|^2]\,dO                       \tag{2}
$$
with normalized Haar. Every operator comparison below uses a **single** row coupling, independently repeated across isolated rows. A kernel on one marginal acts on the joint probability space by ignoring the other coordinates. This is isometric extension on the marginal subspace and zero on its orthogonal complement.

## 1. Estimates and consequence

With absolute constants, writing $\|\cdot\|_{\rm HS}$ for Hilbert–Schmidt norm,
$$
 c\le\sigma_G\le C n^{1/3},\qquad \operatorname{tr} A_G^t A_G\le Cn,\qquad
 \|K_G-T_G\|_{\rm HS}\le e^{Cn}\beta^{-1/16}.                  \tag{3}
$$
These are individual bounds on the same space, without a union bound over spatial placements. Also, for $W_G(x)=\beta\inf_f\sum_{uv\in G}|f_u-x_{uv} f_v|^2$ over unit quaternions, the coupling has
$$
 \Pr\{\sqrt{W_G(x)}>|A_G z|+1\}\le e^{Cn}\beta^{-1/16}.         \tag{4}
$$

In particular denote the largest two eigenvalues of $K_G$, counting multiplicities, by $\Lambda_0,\Lambda_1$. Then
$$
 -\log(\Lambda_1/\Lambda_0)=
 2\operatorname{arcosh}(1+1/(2\sigma_G^2))+O(e^{Cn}\beta^{-1/16}).    \tag{5}
$$
For a solid cube of $L$ vertices per side, take $n=3L^2(L-1)$. The rate is between $c/L$ and $C/L$. This is the full spectral ratio for that restricted crossing with the spatial interactions kept everywhere. In the four-dimensional problem it concerns a mask in the signed sum. The full transfer kernel has a temporal face on **every** spatial edge.

## 2. The size of the additive map

At nonzero frequency $k$ in $[-\pi,\pi)^3$, curl is exterior multiplication by the forward difference vector $(e^{ik_j}-1)_j$. Its two nonzero singular values are the length of that vector, comparable to $|k|$. The inverse is zero on missing modes. Thus every row of $d^+$ has squared norm bounded by $C s^{-3}\sum_{k\ne0}|k|^{-2}\le C$. Group integer indices in shells of maximum coordinate $j$, with at most $Cj^2$ entries. Restricting to $0<|k|\le r$ costs at most $Cr$ per row by the same count. The high part has operator norm at most $C/r$. Taking $r=n^{-1/3}$ and using the low Hilbert–Schmidt bound gives both upper bounds in (3).

For any additive edge field $v$, $v-d^+dv$ is curl-free. It is a gradient on a lifted box containing $G$ since $n\ll s$, by commuting unit steps. Thus $A_G dv=\Pi_G R_G v$. Take a unit circulation on a simple cycle, extended by zero. Its curl has norm at most $\|d\|\le\sqrt{12}$, proving the lower bound. For a cube take a two-form $w$ supported on its internal faces in directions $1,2$ with values
$$
  w_{12}(i,j,k)=f(i/L) f(j/L) f(k/L)
$$
in local coordinates, for a fixed smooth nonconstant bump supported in $(1/4,3/4)$. For large $L$, $v=d^t w$ lies on the internal edges and has zero divergence. On an interior subcube at least one first difference has magnitude $\ge c/L$ by choosing the corresponding derivative bounded away from zero. Every second difference is $O(L^{-2})$. Thus $\|v\|\ge c L^{1/2}$ and $\|dv\|\le C L^{-1/2}$. This proves $\sigma_G\ge c L$, also for bounded $L\ge2$ by the circulation test. For any subgraph of the cube, the projected restriction factors through the projected cube field, so its norm cannot exceed the cube's.

## 3. Which vectors are actually coupled

Retain the vector transport in the proof of RC103i, before passing to radii. Use the randomly translated open tiles there, their ordered tree frames and the actual internal readings $X_e=\lambda\log x_e$. In these frames
$$
 \Pr(G\text{ crosses a tile boundary})\le Cn/l,\quad
 \|1_{\rm int(e)} X_e\|_{L^4}\le Cl,\quad
 E\,1_{\rm int(p)} |(dX)_p-(dd^+ z)_p|^2\le C\delta,
 \quad\delta=\beta^{-1/5}\log^{4/5}(2\beta).                      \tag{6}
$$
Here $\rm int$ means internal, and a connected graph without boundary edges lies in one tile. To see the last claim of (6), RC103i (2) and its quantile coupling cost $C s^3\delta$ in total squared distance from the internal linear curls to $P_b z$, the projection of an ambient standard Gaussian onto tile curls. The completion by independent noise and RC103i (3) cost $C s^3/l$ more to pass to $dd^+z$. Common random translation gives the displayed inequality even when the three orientations are bounded separately. The fourth moment is the ordered tree estimate in RC103i §1. The gauges may be undone by conditional sampling. Both $W_G$ and (1) are invariant under separate vertex gauges on the two rows, by changing $g_v$. No relation between the frames of two different graphs is imposed on a row.

Write $I_G$ for internal containment. On this event each tree cycle of $G$ fills by at most $C n^2$ squares in the tile. Subtract paths from the minimum corner to the two ends of every edge in the bounding box, paying at most $2n$ squares per edge. These paths use a fixed lift local to the graph, also for a graph straddling the torus seam. For $X-R_G d^+ z$ subtract the gradient matching its tree values. Each remaining entry is a signed circulation controlled by (6), and orthogonal projection can only decrease the norm. Hence
$$
 \|1_{I_G}(\Pi_G X-A_G z)\|_{L^2}\le C n^{5/2}\sqrt\delta.        \tag{7}
$$
Incidence signs here and below use $X$ restricted to the graph where necessary.

Choose rooted potentials $h$ with $X+D_G h=\Pi_G X$. Their maximum norm is at most $\sqrt n\,|X|$ by tree paths. Use $f_v=\exp(h_v/\lambda)$ in $W_G$. In the product $f_u^{-1}x_{uv}f_v$ the first variation is $(\Pi_G X)_{uv}/\lambda$. For a word of unit quaternion exponentials, the chord error after linearization is at most half the square of the sum of the argument norms. Differentiate the product twice along common rescaling and use unit norms. Thus in scaled chord norm the error on $I_G$ has second norm at most $C n^4 l^2/\lambda$ by (6). Combining with (7), Chebyshev and the boundary probability proves (4). In particular $l^2/\lambda=O(\sqrt\delta)$.

## 4. Integrating the colour of a crossing

Condition on the root $g_o=h$ and on the two rows. Orient tree edges away from the root, reversing edge variables on either row if necessary. Use as integration variables the tree face products $r_e=x_e g_v y_e^{-1}g_u^{-1}$. Thus $g_v=x_e^{-1}r_e g_u y_e$. Haar is unchanged. After the $b$ factors in (1), the $r_e$ are independent with density $e^{-\beta H}/b$ before the remaining chord weights. The variables $\lambda\log r_e$ have total variation distance $O(\beta^{-1})$ each from standard normals in three dimensions. Indeed, on $|a|\le\pi\lambda$ the unnormalized density is
$$
 (\sin(|a|/\lambda)/(|a|/\lambda))^2 e^{-\beta(1-\cos(|a|/\lambda))}.
$$
The difference from $e^{-|a|^2/2}$ is bounded by $C\beta^{-1}(|a|^2+|a|^4)e^{-c|a|^2}$ by the Taylor bounds and the lower quadratic bound on this interval. The omitted Gaussian tail is smaller. This handles normalization too.

Replace these inputs by independent normals $\xi_e$ at cost $Cn/\beta$ before the $\tau_G$ factor. On two internal rows put $a=X-\operatorname{Ad}_h Y$, where $Y$ is the second row in its own frame. Write $g_v=k_v h$ and expand the recursion for $k_v$ at identity. Its scaled linear term $t_v$ satisfies $t_o=0$, $(a+D_G t)_e=\xi_e$ on tree edges. On chords the scaled face difference from one has linear term $(a+D_G t)_e$. Indeed $k_v=x_e^{-1}r_e k_u(h y_e h^{-1})$, and the chord product is $x_e k_v(h y_e^{-1}h^{-1})k_u^{-1}$. Each word uses at most $C n$ factors. As in §3 the joint $L^2$ error of the scaled chord list is at most $C n^3 l^2/\lambda$. The factor $\exp(-|\cdot|^2/2)$ on the list is globally Lipschitz. Jensen applies when integrating the auxiliary variables.

The tree change $\xi\mapsto t$ has determinant of absolute value one per colour by leaf ordering. The linearized integral including the Gaussian tree density is therefore
$$
 (2\pi)^{-3(|V(G)|-1)/2}\int e^{-|a+D_G t|^2/2}\,dt
     =\tau_G^{-3/2}e^{-|\Pi_G a|^2/2}.                            \tag{8}
$$
The root adjoint sends Haar to Haar on $SO(3)$. Apply (7) to both inputs of the remaining exponential. For boundary failures use the uniform kernel bounds and the square root of the failure probability. The result is (3), since powers of $n$ and $\tau_G^{3/2}$ cost at most $e^{Cn}$, and $\sqrt\delta+\sqrt{1/l}=O(\beta^{-1/16})$ for large $\beta$.

## 5. The first invariant excitation

Both operators are compact and positive semidefinite. For (1) take the product of kernels $e^{-\beta}e^{\beta x_e\cdot y_e}$ on unit quaternions. It is positive semidefinite by the tensor power expansion. Averaging the second row over vertex gauges gives (1) up to a positive scalar. This orthogonal projection commutes with the unaveraged operator by simultaneous invariance and gauge invariance of $\mu$. For (2) the same projection argument uses simultaneous rotations of all colours and the standard Gaussian measure.

Before rotation averaging, diagonalize $A_G^t A_G$. For each positive singular value $\sigma$, in each colour the kernel on a standard Gaussian line is $e^{-\sigma^2(x-y)^2/2}$. Let
$$
 w=\sqrt{1+4\sigma^2},\qquad q=(w-1)/(w+1).
$$
The function $u(x)=e^{-(w-1)x^2/4}$ is an eigenfunction of eigenvalue $2/(1+w)$ by completing the square. Divide the transformed kernel by this eigenvalue, multiplying by $u(y)/u(x)$. It sends $x$ to a normal variable of mean $qx$ and variance $(1-q^2)/w$. In the stationary law proportional to $u^2$ times the reference Gaussian its eigenvalues are $q^j$, $j=0,1,\ldots$. This follows by applying it to the generating function $\exp(t\sqrt w\,x-t^2/2)$ of the Hermite polynomials. These span by Gaussian exponential integrability and uniqueness of the Fourier transform. Directions of zero singular value keep only constants.

The product ground state is invariant and simple. The entire degree-one space has zero invariant projection since it consists of copies of the vector representation. In a top singular direction the polynomial $w|x|^2-3$ in its three colours survives and has degree two. No higher degree can have a larger ratio. Thus the second ratio of $T_G$ is exactly $q_{\max}^2$ and $-\log q_{\max}=\operatorname{arcosh}(1+1/(2\sigma_G^2))$. The top eigenvalue is at least $e^{-Cn}$ by testing the constant and using Jensen and (3). The second ratio is bounded below absolutely by §2. Apply the min-max principle on the joint space to (3), making $c_0$ sufficiently small throughout. This proves (5), with the constants in the errors independent of side. The uniform perturbation error is then smaller than any fixed inverse power of $n$ along the specified range as $\beta$ grows.

If every crossing is this graph, use the actual finite-volume pressure difference of OA64. Write $r_j=\Lambda_j/\Lambda_0$ and $B\ge4$ even. All isolated rows are independent before insertion of (1), so
$$
 D=2\log\sum_j r_j^B-\log\sum_j r_j^{2B}
   \ \ge\ \log(1+r_1^B),\qquad
 \lim_{B\to\infty}-B^{-1}\log D=-\log r_1 .                     \tag{9}
$$
Indeed $\sum_{j\ge1}r_j^B\le r_1^{B-2}\sum_{j\ge1}r_j^2$ and $r_1<1$ by (5). This lower test is on one mask before summing locations. It cannot give a signed lower bound after overlaps or a density lower bound on dividing a single mask by $s^3$.
