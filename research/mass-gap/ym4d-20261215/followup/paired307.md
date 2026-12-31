# PA307. A sharp scale for the conditional midpoint on two Wilson rails

31 December 2026 UTC. Working proof on [JP176i (1)](paths176i.md), [LP292 §3](paths292.md), [TA305 §3](arms305.md) and [MR307 §2](midpoint307.md), with their inputs. [Finite tests](paired307.py). No empirical premise, independent check or formal standing.

## 1. The uncertainty with all intermediate rungs hidden

Use pure isotropic four-dimensional Wilson SU(2), probability Haar, action $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face, $\beta\ge2$. Use stationary time first at a fixed periodic spatial side $s\ge2g+4$, with both spatial half weights, temporal links integrated in the row operator $P$ and retained on paths, and the actual Perron normalization. Take an open ladder of $g\ge1$ faces on row zero. Use the downward rungs $R_j$, rightward upper and lower links $T_j,B_j$ and smooth equivariant square-root extension $W$ of MR307. Write
$$
 D_j=R_j B_j R_{j+1}^{-1},\qquad
 M_j=W(D_jT_j^{-1})T_j,\qquad M=\prod_{j=0}^{g-1}M_j
$$
in increasing order. Let $\mathcal E$ contain **all** spacetime links except the ladder's $3g+1$ edges, so even its rungs are omitted. With the Euclidean quaternion norm put $V=E[|M-E(M\mid\mathcal E)|^2\mid\mathcal E]$. For absolute constants (fixing $W$),
$$
 \boxed{\qquad
     V\ge1-e^{-g/(5\beta)}\quad\text{a.s.},\qquad
     EV\le C\min(1,g/\beta).
 \qquad}                                                           \tag{1}
$$
In particular $EV\asymp\min(1,g/\beta)$. The same scale holds for the adjoint matrix in the Frobenius norm divided by $\sqrt3$. Moreover the conditional law of $M$ given $\mathcal E$ has density $1+O(e^{-g/(10\beta)})$ against probability Haar uniformly for $g\ge50\beta$.

For arbitrary nonnegative stationary row units $a,b$ and integer $t\ge4$, the upper also holds for $E[a(X_{-t})b(X_t)V]$, without normalizing the two-arm mass. For **every** real row unit $v$, including after arbitrary normalized waiting, put $D_u(v)=\langle v,(I-P^u)v\rangle$. Then
$$
    E[|v(X_{-t})|^2 V]\le C\min(1,g/\beta)+4D_{2t}(v).                \tag{2}
$$
At inverse spacing $m$, $\beta\asymp\log m$, $t/m\to A>0$, $s\ge2t$, this rejects a fixed angular loss for $g=o(\beta)$ even under the square of any putative survivor with $D_{2t}(v)\to0$. This is a local exterior comparison. It is **not** a bound on what the distant source alone predicts.

## 2. Pair the two links before applying the conditional kernel

Condition further on the rungs and on $A_j=T_j^{-1}D_j$ for every position. At fixed rungs the change from $(T_j,B_j)$ to $(T_j,A_j)$ preserves product Haar. The common face of this pair has fixed trace since $D_j T_j^{-1}=T_j A_j T_j^{-1}$. No face contains rail edges at different longitudinal positions. Each of the other five faces per rail edge uses just one of these two variables $T_j,B_j$ before substitution. Since $B_j=R_j^{-1}T_j A_j R_{j+1}$, these ten real traces give a linear function of $T_j$. Thus the remaining variables are independent with densities proportional to $\exp(h_j\cdot T_j)$, $|h_j|\le10\beta$. This uses the full local specification and no factorization of unconditioned plaquettes.

Equivariance gives $M_j=T_j W(A_j)$. At field length $z>0$ the norm of the degree-$l$ Fourier mean is $I_{l+1}(z)/I_1(z)$ as in LP292. Each successive ratio for orders starting at one is at most $\exp(-\operatorname{arsinh}(3/(2z)))\le e^{-1/(10\beta)}$ by LP292's one-variable integration by parts. Zero field gives Haar. Thus the degree-$l$ matrix mean for the product has norm at most $e^{-lg/(10\beta)}$ by multiplication, also after mixing back over the rungs and the $A_j$. In degree one this is the norm of the mean quaternion. Subtract its square from one to get (1)'s lower. Degree two gives the adjoint version, since the normalized Frobenius norm is at most the operator norm. For $g\ge50\beta$ the sum $\sum_{l\ge1}(l+1)^2 e^{-lg/(10\beta)}\le8e^{-g/(10\beta)}$ proves the density assertion by Fourier inversion. These bounds survive even the further pair-shape conditioning, which fixes $A_j$ but keeps the common SU(2) displacement random.

## 3. An actual predictor with no rung data

Use only $g\le\beta$ since $0\le V\le1$. On each of rows zero and one form the product
$$
                   F=\prod_j (T_j+D_j)/2 .
$$
Each factor has norm at most one. There is a uniform pointwise bound
$$
        |M-F|\le C\sum_j |1-D_jT_j^{-1}|^2 .                         \tag{3}
$$
Indeed $W(Q)-(1+Q)/2$ vanishes to second order at one and is bounded globally. Telescope without expanding the difference of products. Each squared chord costs $O(1/\beta)$ in weighted second norm by the fourth-moment single-face bound. Alternatively use JP176i (1) in a spatial axis on these unit squares, with the alternating time gluing of TA305 §3.

Expanding $F$ gives $2^g$ paths with weight $2^{-g}$, common top endpoints, length at most $3g$, and multiplicity at most two on any edge. Total absolute weight is one. The two rails have edge loads $1/2$ each and each interior rung has load one counting occurrences. Endpoint rung loads are $1/2$. Hence the squared load sum is $(3g-1)/2$. For the one-step change, JP176i (1) gives
$$
       \|F_0-\mathcal T F_1\|_{2,w}\le C\sqrt{g/\beta},\qquad
                   w=a(X_{-t})b(X_t).                                \tag{4}
$$
Here $\mathcal T$ carries both endpoints back by their temporal links. For clarity, insert the squared change into the normalized slab from $-t$ to $t$. In the trace of the $k$th power of its adjoint times itself the $2k$ marks are on separate steps of a circle of length $4tk$. Choose the temporal seam away from those steps. JP176i applies to all $2k$ changes at once. Divide by the ordinary normalized unmarked trace, let $k\to\infty$ at fixed cutoff and side and take the $2k$-th root as in TA305. This bounds the insertion norm and hence the weighted second moment. For the fourth moments in (3) use a single spatial face and the same gluing with PR176i (1), whose thickening for side one adds no offsets. The marks are separated, including at $t=4$.

Now $\mathcal T M_1$ is $\mathcal E$-measurable even though no central rung is available. Equations (3)–(4) give
$$
 \|M_0-\mathcal T M_1\|_{2,w}\le C(g/\beta+\sqrt{g/\beta}).
$$
Since $w$ is exterior measurable and conditional expectation minimizes mean squared error, this proves the upper, including at $w=1$. Compose the predictor with the Lipschitz adjoint representation for the matrix version. Finally
$$
 E\big(|v_{-t}|-\sqrt{|v_{-t}v_t|}\big)^2
        \le E|v_{-t}-v_t|^2=2D_{2t}(v).
$$
Use the triangle inequality with $\sqrt V\le1$ then square, absorbing the constant in the first term. This proves (2).

## 4. Discrimination

The [aligned orbit test](axis307.md) uses a more heavily conditioned one-dimensional law. It alone leaves open what happens to the averaged SU(2) uncertainty with the rungs hidden. Equation (1) answers that question even without any orbit pins. A proposed alternative using the Neumann inequality of Alexander Kolesnikov and Emanuel Milman, [Theorem 3.1(1), (3.3)–(3.6)](https://arxiv.org/pdf/1310.2526#page=13), would solve a Neumann Poisson problem, retain the favorable boundary term and use Cauchy with the inverse weighted Ricci curvature. Uniform positive curvature of the full Wilson conditional law is unavailable here. For example at identity exterior and all identity ladder links except one equal to $-1$, variation of that link along a unit great circle has action second derivative $-6\beta$, overwhelming the unit three-sphere's Ricci value two. No truncation or curvature comparison is needed in (3)–(4).

For $r$ independently generated ladders the expected sum of squared errors multiplies by $r$. In (3) the path choices use the **same** row. Averaging $r$ independent uniform path choices conditional on that row has mean $F$ and squared error $(1-|F|^2)/r$ in expectation. Copying one choice $r$ times has the single-choice error. Neither operation generates independent Wilson samples. Exact conditional variance can be read as half a squared difference of two independently redrawn interiors given one exterior. That read lies in $[0,2]$, so by (1) and Chebyshev $O(1/(\epsilon^2\zeta\min(1,g/\beta)))$ independent such experiments suffice for relative tolerance $\epsilon$ at failure probability $\zeta$. This assumes exact draws.

Tensoring with an invisible label of interval retention $e^{-Et/m}$ preserves the local conditional law and (1), since the label adds independent exterior data. At fixed positive $E$ the label loses a fixed fraction. At $E=2\pi m/s$ with $s/m\to\infty$ it loses none in the limit, and $E=0$ supplies an extra invariant. Thus this sharp scale alone cannot give the physical conclusion.

**Decision.** Retire uniform angular erasure below length $o(\beta)$ when the adjacent temporal copy is available. The next test must remove that copy and retain just the actual earlier target disclosures, or estimate prediction by the distant source after conditioning on those disclosures. Test a second adjacent strip sharing the middle rail. Full relative loss, GA30.5, a nontrivial interacting total match and unselected vacuum simplicity remain open. Main and open-PR searches for Wilson paired ladder midpoint transport returned no match.
