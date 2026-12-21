# HS127. A whole perpendicular half-space costs zero information density

21 December 2026 UTC. Working argument on the ordinary torus limits of [MI125i §1](insert125i.md), using the conditional axial reflection joining in [the two-slab draft (708)][two]. Fixed finite positive coupling, pure four-dimensional isotropic Wilson SU(2), probability Haar, plaquette cost $\beta(1-\operatorname{ReTr}U_p/2)$. No framework or empirical premise. Independent verification open.

## A genuine one-sided exchange lower

Take the infinite law first, with even time lengths tending to infinity and negligible against every spatial side. After this limit take $x$ the three positive spatial links per base on $\{1,\ldots,L\}^3$ at time zero, $V=L^3$. Let $H$ be the complete plane of links tangent to the plane $x_1=0$, including its time direction. Let $Y$ be **the entire closed opposite half-space** $x_1\le0$, at all times, or any reading from it by an independent channel. Use $P_L=T_L/\|T_L\|$ for the ordinary periodic spatial cube transfer with integrated temporal transports and spatial half weights. With even $4\le B\le L$ put
$$
 \nu(x)=e^{-G_{B,L}}P_L^B(x,x),\quad
 G_{B,L}=\log\operatorname{Tr}P_L^B,\qquad
 d=8[G_{B,L}-s_*V]+C\beta B L^2 .
$$
Here $s_*=\lim_{j\to\infty}\lim_{L\to\infty}G_{2j,L}/V$. With a sufficiently large absolute constant,
$$
 \boxed{\quad E\,p(x\mid Y)^2\le e^d\nu(x)^2\quad\text{for Haar-a.e. }x .\quad}       \tag{1}
$$
Thus $D_2(\mathcal L(x,Y)\Vert \nu\otimes\mathcal L(Y))\le d$. In particular $I(x;Y)\le d$. If $B\to\infty$, $B=o(L)$, then $d=o(V)$ by [RP125i (1)](project125i.md). This holds regardless of $s_*$. It does not require convergence to an extremal phase.

Let $M_k$ be twice the optimal equal-prior error in distinguishing $k$ independent pairs from a cycle of the second readings, with the entire unobserved part integrated under the actual law. Then
$$
                   M_k\ge \tfrac12 e^{-2kd}\qquad(k\ge2).           \tag{2}
$$
This is subexponential per copy in the three-volume. In contrast, a surrounding cap on the other side of the initial time slice in [the seven-face test](cap126.md) costs $(k-1)s_*V+o(kV)$ in negative log error. The half-space cannot replace the cap unless the residual vanishes.

## The diagonal in a coplanar density

Reflect $x$ in $x_1=0$ to obtain $x'$ in the same coordinate convention, including inversion of reversed links. Write $q(x,z)$ for their joint density. Conditional independence and the equality of the two half laws given $H$ yield
$$
            q(x,z)=E[p(x\mid H)p(z\mid H)] .
$$
This holds also on the diagonal with the continuous versions. Indeed condition on every link off a fixed finite list. The Wilson conditional density is a positive continuous function of the list with bounds and modulus of continuity uniform over the environment at fixed list and coupling, by compactness and bounded incidence. Averaging yields such versions for each conditional law here. An a.e. identity of continuous densities extends everywhere. This argument is necessary since the diagonal has product Haar measure zero.

Apply [MI125i (3)](insert125i.md) to the spatial cube of side $2L$ tiled into eight $L$ cubes, taking one tested cube on either side of the reflection. Reconnecting the eight spatial periodic systems instead of the common one changes $O(BL^2)$ plaquettes in the fixed-row diagonal integral. The log Perron normalization changes by $O(\beta B L^2)$ too, by the same comparison at arbitrary period divided by that period and passage to the limit. The upper for the full density is therefore
$$
 e^{-8s_*V+O(\beta B L^2)}
               \prod_{\ell=1}^8 P_L^B(x_\ell,x_\ell) .
$$
For the link convention take first-coordinate base intervals $1,\ldots,L$ and $1-L,\ldots,0$. Inside the second tile use the periodic reflection from the first. On the full lattice the reflected tangential links begin at $-i$ and the reflected normal links at $-i-1$ for $i=1,\ldots,L$. The periodic images use these same bases modulo $L$ within the second interval. Only $O(L^2)$ slots differ. Drop those slots from the comparison and restore the desired ones by the uniform conditional upper, using also the conditional lower to put back the dropped values in the comparison. Each log cost is $O(\beta)$ per slot by the one-link Gibbs bound. Reflection on the periodic cube preserves $\nu$. Integrating the other six tiles gives
$$
                        q(x,z)\le e^d\nu(x)\nu(z).
$$
Take $z=x$. Passing from $H$ to the whole opposite half-space leaves the conditional law of $x$ unchanged by (708). Forgetting or randomizing afterwards decreases the second moment by Jensen. This proves (1). The proof uses the upper with the subtraction of the **whole** residual in MI125i. The simple positive-vector bound without that subtraction would leave a volume cost here.

For (2), use the joint density $p(x\mid y)$ relative to Haar times the $Y$ law. Its square root defines a Hilbert–Schmidt operator $A$. Testing on $\sqrt{\nu}$ and the constant unit vector gives $\|A\|\ge e^{-d/2}$ by Jensen on the true log likelihood and (1). The direct and cycled products have affinity $\operatorname{Tr}[(A^*A)^k]\ge e^{-kd}$. The square of the affinity is at most twice the integrated minimum by Cauchy on the minimum and maximum. This proves (2) simultaneously for all integers $k\ge2$. For a tilt $W\ge0$ of $Y$, $EW=1$, (1) gives the additional pointwise upper
$$
                E[W p(x\mid Y)]\le e^{d/2}\sqrt{EW^2}\,\nu(x).
$$
A tilt supported on an exponentially small set need not be inexpensive.

## A missing term disappears

The same zero density holds for any fixed-aspect rectangle on that side of the plane. Enclose it in a cube of comparable side and project. Rims of bounded width cost $O_\beta(L^2)$ in mutual information with disjoint lists, by bounded incidence. If the supporting plane passes through the rectangle, remove the shared rim and split into two halves. Conditional independence given $H$ bounds their joint information with $H$ by the sum. Never take information of a continuous entry with itself.

Consequently on these torus limits $\alpha(a,b)=0$ in [NP73 (2)](nested73.md) and $\rho=0$ in [OV103i (1)](overlap103i.md). In fact before the small-aspect limit one **single** left face has zero limiting information per volume even with the whole right history. Apply (1) to the left face with the roles reversed, then take the size limit at each fixed aspect. The corner term in OV103i (4) is zero as well, so its diagonal inequality becomes $2F_w(w)\le sw$. Hence $g_w(w)\ge sw/2$ and concavity gives $c_w\ge s/2$ in that notation. Therefore
$$
 \lim_{a\downarrow0}\lim_{L\to\infty}
   \frac{I(A[I];B[J])}{d_{\rm time} L^2}=\kappa |I\cap J|,
 \qquad s_*/2\le\kappa\le s_*                                  \tag{3}
$$
for the intersecting intervals and common subsequences of OV103i, with $d_{\rm time}/L\to a$. This replaces $2s_*/5$ and removes the extension coefficient. All information in (3) is joint. Single-time transmissions cannot pay the common interval term.

**Decision.** Retire one-sided single-time tests for isolating the residual in this class. Keep the opposing **pairs** or the surrounding cap. Seek an upper $o(d_{\rm time}L^2)$ on the actual conditional term $I(A_d;B_d\mid A_0,B_0)$ of OV103i (5) in its successive limits. By (3) this would force $s_*=0$. No such bound follows by summing the single-time estimates. The rank control [FC73 §§4–5](faces73.md) has zero single-time transmission and positive overlap. It lacks the actual Wilson laws. Even $s_*=0$ would leave the rate in [FR62 (7)](force62.md), matching and vacuum simplicity open.

[Finite checks](side127.py) test the diagonal argument and a failure without conditional reflection. The source of the one-sided gain is the combination of (708) and the normalized diagonal estimate, with no new number-theory input.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f97606fc5b05353f7d9754e3dea373e01734ae4e/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
