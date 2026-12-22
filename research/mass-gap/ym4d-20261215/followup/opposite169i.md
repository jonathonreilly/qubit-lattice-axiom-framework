# OP169i. A uniform loss for the two opposite pairs of a Wilson square

22 December 2026 UTC. OpenAI Codex. Working proof on [DC167i §1](corner167i.md), [HL169i](hidden169i.md) and [DR169i](recover169i.md). This concerns the **other** purity in [LF168i (4)–(5)](faces168i.md). The three one-list bounds there do not imply it. For instance a product on the two groups may still have small one-list purities within each group.

## 1. Statement

Take the isotropic Wilson SU(2) integral with probability Haar and plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$, $0<\beta<\infty$. Fix both spectator periods at least four, with product $B$. Use either square of DC of side $m\ge4$ in its frame units with any four spectator pin arrays $\omega$. With the full open square amplitude $K_\omega$ viewed as a kernel $O_\omega$ between the two pairs of opposite lists,
$$
 \boxed{\quad \|O_\omega\|_{\rm op}\le e^{-c_\beta B}\|K_\omega\|_2,
 \qquad c_\beta=\exp[-C(1+\beta+|\log\beta|)] .\quad}                 \tag{1}
$$
Here $C$ is absolute. The same proof works for any division of the four lists into two nonempty groups, by using a corner with sides in different groups. No factorization is required within a group. Only the opposite pairing gives the following torus conclusion. Write $F_0=B m^2 f_h$ for the bulk log, $Z_m=Z_h(2m,2m)$, $N_m=\int\|K_\omega\|_2^4\,d\omega$ and $\bar P_m=(\log N_m-4F_0)/(2B)$. Then
$$
 J_m=B^{-1}\log(N_m/Z_m)\ge2c_\beta,\qquad
 2\bar P_m\ge J_m,\qquad
                  \Delta_m=2\bar P_m-J_m=B^{-1}(\log Z_m-4F_0).        \tag{2}
$$
Indeed the fourth power sum of singular values is at most the squared operator norm times the squared Hilbert–Schmidt norm. Integrate this bound in LF (4). The bulk lower is positive transfer as in [PS167i §1](projection167i.md).

Choose an induced matching of at least $B/20$ edges of the spectator torus. There are $2B$ undirected edges and deleting edges touching an endpoint or a neighbor costs at most 40 per selection. Work at one corner. Condition on all side data except the slots specified below, leaving **all interior variables integrated**. A bound (1) on every such section suffices. Apply it to the sections of two unit tests and use Cauchy on the two remaining argument groups. Their product norm is one and the integrated squared section norm is $\|K_\omega\|_2^2$. All reference measures factor and orientations can be reversed by measure-preserving simultaneous changes of coordinates.

## 2. Diagonal frame

Take the corner $S=(0,0)$ and first side endpoints $R=(1,1)$, $D=(-1,1)$, with $M=(0,1)$ in the interior. Keep the two first side marks at each selected spectator site. A path from $S$ via $M$ uses a common first link followed by a link to $R$ or $D$. Make a gauge change at $M$ to set the common link to the identity separately at each selected site. This is an ordinary Haar change conditional on the first links. No fixed data at $M$ are present and no boundary path is changed. The two displayed paths are now $X_i$ from $M$ to $R$ and $Y_i$ from $M$ to $D$.

For a selected pair $1,2$ let $g$ run along the spectator edge at $M$, and $A,D_0$ along the same edge at $R,D$. These last two transports are fixed side data. Two full mixed faces give
$$
                 \beta g\cdot(X_1 A X_2^{-1}+Y_1 D_0 Y_2^{-1}).         \tag{3}
$$
The other mixed faces on the four path links give linear fields when the remaining links are fixed. Each path link has just one further active face besides its mark, the plaquette above it. The upper plaquettes are distinct even when they share the link above $M$. The remaining faces on $g$ use none of these four path links. They give another linear field. Thus all field norms are at most $6\beta$. The only marks using the four paths are the displayed ones. This enumeration also applies at the shortest allowed lengths.

Normalize the **square** of the section to a probability law on its marks. At any stage condition on previously revealed matching pairs and integrate all later ones. In the two copies of the interior the same $A,D_0$ occur, with separate hidden links $g,g'$. The likelihood on the four current marks is exactly that of DR §1 after rotations absorbing $A,D_0$. In fact, before the integrals over the two sets of paths and $g,g'$, all other factors are either the indicated fields, the marks or a positive weight independent of these variables. Integrating later marks in both copies just changes that last weight. This is why the mixture in DR allows arbitrary correlations. Constants from the features and from the Wilson costs cancel in normalization.

Any product of two test densities on the two groups still has conditionally independent current groups given earlier marks from both. At histories of zero test density the overlap is zero. Integrate the square root of the product of the true and test densities from the last pair backwards. By DR (1) it loses a factor at most $1-e^{-C(1+\beta+|\log\beta|)}$ at each step. Apply this to squared unit tests, bounding them in absolute value first. The resulting affinity is the pairing against the positive section divided by its second norm. This proves (1) in the diagonal frame.

## 3. Axial frame, a different conditioning

Here use $S=(0,0)$, $R=(1,0)$, $D=(0,1)$, $M=(1,1)$. Keep the two first boundary **links** $U_i:S\to R,V_i:S\to D$ at the selected sites. Orient $X_i:M\to R$, $Y_i:M\to D$. The corner face gives the factor
$$
           \exp\{\beta (U_i^{-1}V_i)\cdot(X_i^{-1}Y_i)\}
$$
up to a scalar by cyclicity and quaternion conjugation. All other faces on $U,V$ are half mixed faces with both spectator transports fixed. The resulting section is
$$
          b_1(U)b_2(V)\,G((U_i^{-1}V_i)_i).                           \tag{4}
$$
Each normalized $b_j^2$ law is a product over matching pairs, with each pair density bounded above and below by $e^{\pm C\beta}$ by bounded incidence. For $G$, the two mixed faces at $M$ have exactly (3). Besides the corner face, the two other active faces on $X_i,Y_i$ are distinct and full. No remaining face contains two of $X_1,X_2,Y_1,Y_2,g$ on the same pair. Hence the same linear field description applies. Fixing or integrating the arguments of $G$ on any other pairs only changes the positive mixture.

We first show that in each remaining pair variable $v=(U_i^{-1}V_i)_{i=1,2}$, even after any such fixing or integration, the positive function $G$ satisfies
$$
                   \|G\|_1\le(1-e^{-CL})\|G\|_2                       \tag{5}
$$
under pair Haar, with $L=1+\beta+|\log\beta|$. In this statement ignore a common positive scalar. Write $W_i=X_i^{-1}Y_i$. Before the corner factors the density $H(W)$ is the integral of the $k=1$ weight in HL over $X_i$ with $Y_i=X_i W_i$, including the fixed transports in (3). For arbitrary $S_i,T_i$ with $S_i^{-1}T_i=W_i$ put $X_i=Q_i S_i,Y_i=Q_i T_i$ and $g=Q_1 g_0 Q_2^{-1}$. Integrating Haar $Q_i$ therefore expresses $H((S_i^{-1}T_i)_i)$ in the form HL (1) on $S,T$, with the fields rotated in a mixture independent of $S,T$. The two fixed transports can be absorbed as in HL. By HL (2) and the uniform real upper, the oscillation of $H$ is at least $e^{-CL}$. Its Lipschitz constant is at most $e^{C b}$ for $b=\max(1,\beta)$ by the integral with $S_i=e$. Small balls in the two spheres thus give $\|H-\int H\|_2\ge e^{-CL}$.

The corner factors convolve $H$ on both slots with the kernel $e^{\beta v\cdot W}$ relative to probability Haar. Here are details ensuring that this smoothing preserves a quantitative separation. In the original integral for $H$ with $Y_i=X_iW_i$ the exponent before integration is a polynomial of degree at most two in the real $W$ coordinates with sup norm at most $C\beta$. Taylor truncation through $\lceil D b\rceil$ as in DR §3 gives an approximation with error below half the preceding lower for $D$ a fixed large constant. The orthogonal projection to degrees at most $n=2\lceil D b\rceil$ in each slot thus keeps a centered second norm at least $e^{-CL}$ after increasing $C$. The one-slot convolution on spherical harmonics of degree $j$ acts by
$$
 \int e^{\beta e\cdot W}U_j(e\cdot W)\,dW/(j+1)
                   \ \ge\ \frac{(\beta/2)^j}{(j+1)j!}.
$$
Indeed latitude averaging a degree $j$ harmonic about $v$ gives its value at $v$ times $U_j/(j+1)$ by orthogonality to lower degrees and evaluation at the pole. The lower follows by the nonnegative coefficients in powers of the coordinate from $2sU_j=U_{j+1}+U_{j-1}$. Restrictions of polynomials through degree $n$ are sums of harmonics through that degree by subtracting multiples of the squared radius. Thus on this finite space the eigenvalues in both slots are at least $e^{-CL}$. The centered norm of $G$ is at least $e^{-CL}$ and its full norm at most $e^{C b}$ in the chosen scaling. Pythagoras gives (5).

## 4. Accumulating the axial bound

If both sides of each of $k$ remaining pairs have Haar law, the operator norm of the convolution kernel in (4) without the $b_j$ is at most $\int G$ by averaging translations. Its Hilbert–Schmidt norm is $\|G\|_2$. Integrating pairs one by one gives $\int G\le(1-e^{-CL})^k\|G\|_2$. Indeed (5) applied at fixed earlier arguments reduces the squared norm by that squared factor on taking a marginal, and (5) continues to hold for the next marginal.

Absorb $b_1,b_2$ by isometries to their normalized squared laws, dropping the common scale. Split each pair law independently into a Haar component of weight $\alpha=e^{-C_0\beta}$ and a residual probability, using the lower bound after (4). Condition on the component choices, and fix the two sides of every pair not having two Haar choices. On the remaining $k$ pairs apply the convolution estimate. Cauchy over the choices and the fixed variables bounds the original unit pairing by
$$
 \left(E[(1-e^{-CL})^{2k}G^2]\right)^{1/2}.                            \tag{6}
$$
Here the expectation includes the remaining Haar variables. The second factor of Cauchy is one because the marginal squared norms of the two tests integrate independently under the original two laws. Given all the actual link values the component choices are still independent, with posterior Haar probabilities at least $e^{-C'\beta}$ by the upper bound on the pair densities. Thus (6) is at most $e^{-c_\beta B}(E G^2)^{1/2}$ with an adjusted constant. This proves (1).

This is an upper on the largest weight, hence a **lower** on $J_m$. It does not show that $J_m$ cancels $2\bar P_m$ with an error small at long periods. The sign, the untouched pin measure and the conditioning order are essential.
