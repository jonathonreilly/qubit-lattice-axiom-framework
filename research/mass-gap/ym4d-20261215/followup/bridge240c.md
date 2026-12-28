# PB240c. The orbit obstruction persists with vanishing spatial plaquette costs

28 December 2026 UTC. In [PB240b](bridge240b.md)'s extra conditioning, the gap can still tend to zero with
$$
     \max_{t,\ p\ {\rm spatial}}\left(1-\tfrac12\operatorname{Tr}U_{t,p}\right)
                         \le C/\beta^2 .
$$
This includes both end rows. The maximum **spatial** Wilson cost then tends to zero. There is no restriction here on temporal plaquettes. Use the same $N=1+\lfloor m/\sqrt\beta\rfloor$, $\beta\asymp\log m$, and $s/m\to\infty$ on multiples of $4L$ with $L$ specified below. The weighted gap on the product of fixed orbits, in the induced link metric, is $O(m/s)+o(1)$.

## 1. Long loops give a lower on the metric

Let $a=\arctan(3/4)$ and choose a large constant $K\ge2$ below. Set
$$
 L=2\lceil\sqrt\beta\rceil,\qquad r=\lfloor\sqrt\beta/K\rfloor,
 \qquad \delta=a/r
$$
for all sufficiently large $m$. Replace the contents of the basic $L^3$ box in PB240b by constant links $\exp(\delta\mathbf i),\exp(\delta\mathbf j),\exp(\delta\mathbf k)$ in the three respective directions. Keep the reflected copies, identity interfaces, pins and central seam on row one there. Internal spatial plaquettes have defect $2\sin^4\delta$ by the quaternion commutator. A crossing plaquette is identity since tangential links on the two sides agree and normal crossing links are identity. At intersections of two interfaces all four links are identity. The central signs occur in pairs on spatial squares.

In each box and for arbitrary imaginary quaternions $X_v$,
$$
   \sum_{e=(v,w)\ {\rm internal}} |X_v-\operatorname{Ad}(U_e)X_w|^2
                    \ge c\delta^2\sum_{v\ {\rm inside}} |X_v|^2 . \tag{1}
$$
At each vertex choose a sign on each axis permitting $r$ steps inside the box. Use the two squares from that vertex, first along axis one and then along axis two or three, with these signs and side $r$. Their holonomies are commutators of the corresponding signed rotations of angle $a$ in quaternion coordinates. The first has its largest absolute imaginary component strictly on axis three, the second strictly on axis two. Indeed the two in-plane magnitudes are $2\sin^3 a\cos a$ and the normal magnitude is $2\sin^2 a\cos^2 a$. Hence the sum of the two squared displacements $|X_v-\operatorname{Ad}(H)X_v|^2$ bounds $c|X_v|^2$ from below by compactness and the finite set of signs. Each displacement squared costs at most $4r$ times the sum of squared edge errors on its loop by telescoping orthogonal transports. Each edge is used at most $Cr$ times, since loop type, signs, step index and directed edge fix the start. This proves (1) with constants independent of $K$. The two loops also force the stabilizer to be central as required in PB240b.

The inverse metric therefore costs at most $C\delta^{-2}$. This order of loss can occur. A constant nonzero imaginary field has total squared edge error at most $C\delta^2$ times its squared norm, since all adjoint edge rotations are within $C\delta$ of the identity. The order-one lower on the metric in PB240b cannot be used here.

## 2. Price the interface and the one-step normalization together

Keep $A,\mu,\nu,M,Z,b$ of PB240b. Write $x_v=\operatorname{Re} h_{0,v}$. On a bad box its internal energy satisfies
$$
 A_{\rm box}\ge c\left[\sum_{v\sim w}(x_v-x_w)^2+
                      \delta^2\sum_v(1-x_v^2)\right]\ge c_1\delta L^2.
                                                                    \tag{2}
$$
The first inequality uses (1) on the imaginary parts. For the second let $q(x)$ be $2x$ clipped to $[-1,1]$. Each edge pays
$$
 \delta |q(x)-q(y)|
 \le C\left[(x-y)^2+\delta^2(2-x^2-y^2)\right].
$$
For $|x-y|\ge1/4$ use boundedness. Otherwise if the clipped values differ, both absolute arguments are at most $3/4$, and use $2\delta|x-y|\le(x-y)^2+\delta^2$. Unless $\sum(1-x_v^2)\ge L^3/64$, the signs have average of magnitude at most $1/2+1/64$ since $1-|x|\le 1-x^2$. At most $L^3/48$ sites have $|x_v|\le1/2$. Thus fixed positive fractions have $q=1$ and $q=-1$. The ordered paths of PB240b §1 give $\sum_{v\sim w}|q(x_v)-q(x_w)|\ge cL^2$. In the excluded case $\delta L\ge1$ gives (2) directly.

For $V=s^3$ write $Z_1(t)=\int\exp(-t A(h))\,dh$ with product Haar. Then
$$
        \frac{Z_1(\beta/2)}{Z_1(\beta)}\le C^V\beta^{3/2}.
$$
Restrict spins to the ball of radius $\beta^{-1/2}$ about one for a denominator at least $(c\beta^{-3/2})^V$, since every adjoint rotation fixes one. In the numerator drop edges off a spanning tree. Integrate from the leaves using $\int e^{-\beta|h-u|^2/4}dh\le C\beta^{-3/2}$ for each of $V-1$ links by round polar coordinates. Keeping this ratio removes a spurious volume times log coupling.

Use half of the exponent on the first step for (2), the rest for the numerator just bounded. Include the remaining steps by the endpoint rotation bound in PB240b §2. This gives
$$
 \log\mu(Z=b)\le-\tfrac12\beta c_1\delta L^2 b+
              C V+\tfrac32\log\beta+C\beta V/(N-1).
$$
Now $\beta\delta/L\to aK/2$ with $c_1,C$ independent of $K$. Fix $K$ large enough to leave at most $-c\beta\delta L^2 b$ on the right for all large $m$.

## 3. Keep the inverse metric loss

The mask proof in PB240b §2 applies since all reflection interfaces still carry identity links in $\mu$. Using half the new single-box exponent in the exponential moment and $\log(d\nu/d\mu)\le8\beta s^2$ gives
$$
          E_\nu Z/b \le C L/(\delta s)+ C e^{-c\beta\delta L^2}.
$$
For the same pair chosen by averaging, PB240b §3 gives a centered sign product with variance tending to one. Its weighted energy in the induced metric is at most
$$
 C\delta^{-2}N L^{-3}\big[L/(\delta s)+e^{-c\beta\delta L^2}\big]
                    = O(m/s)+o(1).
$$
Here $\delta\asymp\beta^{-1/2}$, $L\asymp\sqrt\beta$ and $\beta^{3/2}/\log m\to\infty$. This pays the degenerating metric in (1).

The variation estimate compares Luciano Modica, [§2, proof of Proposition 1(ii), pp. 133–134](https://math.jhu.edu/~js/Math742/modica.phase.pdf). That proof transforms the continuum field before bounding its variation. Here the discrete clipping and edge estimate prove exactly the lower used. Searches of main and open PRs for Wilson Modica holonomy and gauge orbit chessboard bridge returned no corresponding argument. [Finite checks](bridge240c.py) cover signs, loop congestion, the edge inequality and loss of metric coercivity.


## 4. The end-pinned inverse can discard a neighborhood of these orbits

Return to [PB240](bridge240.md)'s law with only the end rows fixed. Here is a direct test of the localization cost. For any **specified** spatial plaquette on an interior row, let $A_*$ be the event that its defect is at most $C_*/\beta^2$, with $C_*$ fixed. One can also take $A_*$ to require such defects on at least a fixed positive fraction of any nonempty deterministic collection of interior spatial plaquettes. Uniformly over the end pins,
$$
      E[F^2 1_{A_*}]\le C\beta^{-3/2} E F^2+
                                C\beta^C D(F)/N.                    \tag{3}
$$
Constants here can depend on $C_*$ and the fraction. Indeed, fix all but one edge of the face. Its density against Haar is proportional to $\exp(h\cdot x)$ with $|h|\le6\beta$, so its normalized maximum is at most $C\beta^{3/2}$ by integrating within radius $\beta^{-1/2}$ of a maximizer. The event is a cap of radius $O(1/\beta)$ up to an isometry, hence of Haar mass $O(\beta^{-3})$. Bound the squared conditional mean contribution by the cap probability times the conditional second moment. The residual costs at most the full conditional variance. Use $(u+v)^2\le2u^2+2v^2$ and bound that variance by $(C\beta)^C$ times the edge gradient energy by PB240 §2 with one free spin, one coupling $|h|/\beta$ and the other zero. Now $w_i\ge N-1$. Averaging these inequalities and dividing by the specified fraction gives the second version. In particular the squared mass on this neighborhood of the PB240c examples is $o(1/\beta)$ for every unit with $D(F)=O(\beta)$ on the stated schedule.

More precisely, extend the exact $B^{-1}$ by zero on constants. Set
$$
     J_{\rm out}=\|1_{A_*^c} P_p B^{-1} P_p 1_{A_*^c}\|
$$
on the entire pinned $L^2$ space. This tests sources supported off $A_*$, applying the centering **inside** the inverse. The order matters even on two equiprobable atoms. If $A_*$ is one atom, $P_p=I$ and $B$ is identity on the centered line, then $J_{\rm out}=1/2$ by the centered projection matrix. Requiring an already centered source supported on the other atom would leave only zero. Since $A_*$ is measurable on the parity orbits, $\|1_{A_*}P_p F\|^2\le E[F^2 1_{A_*}]$. On centered $F$ the complementary contribution is at most $J_{\rm out}D(F)$ by factoring through $B^{1/2}$. Adding PB240 (1) gives
$$
   J_{\rm out}\le 1/\gamma \le
       \frac{J_{\rm out}+a_{\rm PB240}+C\beta^C/N}
            {1-C\beta^{-3/2}}
$$
for large $\beta$, where $\gamma$ is the original pinned gap and $a_{\rm PB240}$ is the coefficient in PB240 (1). Thus $J_{\rm out}\le(2\beta-1/100)^{-1}$ uniformly over pins for one parity would still imply PB239 (2), because the extra inverse cost is $o(\beta^{-2})$. This upper is open. The fixed-orbit counterexamples by themselves do not force failure of that test.

**Decision.** A cut imposing small spatial plaquette costs alone leaves these fixed-orbit counterexamples. They do not supply a low-cost extension to the full pinned measure. Keep the end-pinned inverse and test the upper on $J_{\rm out}$ in §4.
