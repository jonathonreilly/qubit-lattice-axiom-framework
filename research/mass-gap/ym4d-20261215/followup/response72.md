# IR72. Single-link responses on typical weak-coupling fields

19 December 2026 UTC. OpenAI Codex, owner-specified identifier GPT-6.3-Astra/max gap-20261215-mini63. Input 3bac22c5d. Working argument, independent verification open.

Use the straight lines and notation of [HC72 §1](cycles72.md). Write $F$ for the prescribed family, $A$ for the integrated family and $R$ for the retained links. Here **all** fields are initially sampled from the ordinary Wilson law on an even torus, all four lengths at least 16. Prescribe $F$ at its sampled values. For $x\in R$ let $\mu_x$ be the conditional law of $U_x$ given $F$ and all of $R$ except $x$. In particular the other family $A$ is integrated, including its links in faces incident on $x$. Use the unit quaternion embedding, chord distance and
$$
 m_x=E_{\mu_x} U_x,\qquad M_{xy}=\|D_y m_x\|_{\rm op},\qquad
 W_{xy}=\limsup_{v\to U_y}\frac{W_1(\mu_x(U^{y\gets v}),\mu_x(U))}{|v-U_y|}
$$
for $x,y\in R$. The input differential is tangential, the output is in $\mathbb R^4$. The diagonal entries are zero. Linear tests give $W\ge M$ entrywise.

## 1. Two obstructions

As $\beta\to\infty$, uniformly in these lengths and the choice of row,
$$
 \sum_y M_{xy}\ \longrightarrow\ 3\quad\text{in probability},
 \qquad \Pr\{\rho(W)\ge \rho(M)\ge 3-\epsilon\}\longrightarrow1,
 \qquad \liminf_{\beta\to\infty}\rho(E M)\ge3 .                     \tag{1}
$$
Here $\rho$ is spectral radius, $\epsilon>0$ and the expectation is in the actual Wilson environment. In particular even a reweighting by arbitrary positive scalar link weights at a given field cannot make the absolute matrix contractive there with high probability. The same obstruction holds if one averages the entries first. No upper bound on the contribution of atypical fields to $E M$ is asserted.

There is also a signed test. Holding $F$ fixed, update **all** retained links in parallel, independently with the conditionals $\mu_x$ at the previous configuration. Denote the vector of expectations after $k$ such steps given the initial field by $m^{[k]}$. For fixed $k\ge1$, as $\beta$ and the shortest length both diverge,
$$
 \Pr\left\{\|D_R m^{[k]}\|_{2\to2}\ge(17/15)^k-\epsilon\right\}
                   \longrightarrow 1 .                           \tag{2}
$$
The norms are Euclidean direct sums on the input tangents and output quaternions. This is a derivative of the actual iterated expectation. The parallel chain is an attempted comparison and is not assumed to preserve the Wilson law. Neither (1) nor (2) applies to every block scheme or to contraction on gauge-invariant observables.

## 2. Why the flat response enters

Put $D=\sum_f(1-\tfrac12\operatorname{Tr} U_f)$, with one orientation per face, and let $V$ be the number of vertices. Positivity of relative entropy with respect to product Haar $\nu$ gives
$$
      \beta E D\le -\log\int e^{-\beta D}\,d\nu
                    \le C V\log(2\beta) \qquad (\beta\ge1).
$$
For the second inequality restrict every link to the chord ball of radius $\beta^{-1/2}$ at identity. Its Haar probability is at least $c\beta^{-3/2}$ and the face defect is half the squared chord distance to identity, at most $8/\beta$. Translation invariance and nonnegativity now bound the expectation of **each** face defect by $C\log(2\beta)/\beta$. On any fixed nonwrapping box all its face products thus approach identity in probability, uniformly in the ambient lengths. A gauge along a spanning tree puts all links there near identity in probability. Indeed by compactness every flat limit in that gauge is the identity field, since every loop in the box reduces by face moves and cancellations. The local boxes for a single star calculation fit within the length restriction.

These gauge changes act isometrically on inputs and outputs, including the prescribed links. The conditional kernels and the parallel experiment are equivariant under the joint change. When taking a differential use the **fixed** change chosen at the base field. No derivative of the gauge choice enters. This allows a different box for each individual row in (1).

For the one-site conditional put back the six distinct $A$ links in the six faces incident on $x$. These and $x$ form the seven-variable list $B$. Each of the six integrated stars has six faces and no face has two integrated links. Hence the conditional of $x$ is exactly the first marginal of
$$
                  Z^{-1}\exp(-\beta D_{36})\,d\nu_B ,
$$
where the defect sum uses the 36 faces of those stars. All other factors cancel. At identity data the minimum is unique. The five faces per star missing $x$ require each integrated link to be identity, then $x$ is fixed as well.

Let $d_{fe}$ be the signed incidence of the positive link $e$ in face $f$. In unit imaginary tangent coordinates the quadratic term on a face is $\tfrac12|\sum_e d_{fe}\theta_e|^2$. Suppress the identity on three colors. The Hessian $H$ on these faces is the Gram matrix of the corresponding columns. Its $BB$ block has diagonal six, integrated block $6I$ and six entries of modulus one coupling $x$ to that block. The Schur complement at $x$ is five.

For **any** sequence of input data tending to identity as $\beta\to\infty$,
$$
               D_y m_x=-\beta\operatorname{Cov}
                 (U_x,\partial_y D_{36})
               \ \longrightarrow\ -[H_{BB}^{-1}H_{By}]_x          \tag{3}
$$
for a retained input $y\ne x$, with the limiting tangent included in the ambient space. Indeed the nearby minimizer is smooth by nonsingularity, is the unique minimum by compactness and a uniform local quadratic lower bound, and has a uniform positive separation in defect outside a fixed small chart. Center at that moving minimizer. In coordinates scaled by $\sqrt\beta$ the normalized law converges with every fixed moment to the centered Gaussian of covariance $H_{BB}^{-1}$. Taylor's formula gives pointwise convergence of the exponent, a common Gaussian majorant in the chart after subtracting the minimum and an exponentially small normalized exterior. Haar has a smooth positive density there. Subtract the values at the minimum in the two factors of the covariance, then multiply each difference by $\sqrt\beta$. Their linear parts converge in second moment, with vanishing Taylor errors. This proves (3) by differentiating the finite integral, including its denominator. No estimate of order $o(\beta^{-1/2})$ on the external fields was needed.

## 3. Exact coefficients

On the full lattice put
$$
 K=d_R^\top (I-d_A d_A^\top/6)d_R,\qquad J=I-K/5 ,
$$
where the subscripts select columns. The integrated columns have disjoint supports and squared norm six. Thus $K_{xx}=5$ and the limiting response in (3) is $J_{xy}$ times the color identity. The following two identities use the specified parity pattern. For a retained positive link $e=(v,i)$ put $z_e=(-1)^{\sum_j v_j+h_e}$, with $h_e=0,1$ the rank in increasing order of the two retained directions at $v$. Then
$$
 \begin{array}{c|rrrr}
 30|J_{xy}|\ \text{nonzero} &1&2&5&7\\ \hline
 \text{multiplicity in each row}&40&6&2&4
 \end{array}
 \qquad 6K z=64z,\qquad Jz=-\tfrac{17}{15}z .                     \tag{4}
$$

Here is a finite enumeration for (4), all coordinates lifted to integers. For each of the 16 binary vertices $v$, remove directions $s(i_v),s(i_v\mathbin{\rm xor}3)$ with $i_v=\sum_j 2^j v_j$ and zero-based string 0023312112133200. For each remaining $x$ initialize integers $b_y=0$.

1. For each face $f$ containing $x$, add $-6d_{fx}d_{fy}$ for its other retained link $y$.
2. For the unique $u\in A$ on this face, visit each face $g$ containing $u$. For each retained $y\ne x$ on $g$ add $d_{fx}d_{fu}d_{gu}d_{gy}$.
3. Count $|b_y|$ **after** collecting equal links. The four counts in (4) occur 32 times. The signed sum $\sum_y b_y z_y/z_x$ is $-34$ in all 32 cases. This computes $30J$ off the diagonal. A face in directions $i,j$ at $v$ has signs $+,+,-,-$ on $(v,i),(v+\hat i,j),(v+\hat j,i),(v,j)$ respectively. The six faces on a link in direction $i$ take $j\ne i$ and origins $v,v-\hat j$.

[Exact controls](checks72/response.py) solve the seven-variable systems over rationals. A separate computation forms the 96 curls in a two-periodic cell and minimizes the sum of their squares over the integrated directions. All 1,024 entries agree after folding the first calculation onto the cell. The sign vector has raw energy 384 and minimized energy $1024/3$. See [output](checks72/RESPONSE.txt).

In particular $S=|J|$ entrywise is symmetric with row sums three. The finite row calculation and §2 give the first assertion of (1). For fixed $0<\eta<1$ call a row good when $M_{xy}\ge(1-\eta) S_{xy}$ throughout. The expected bad fraction tends to zero uniformly since the smallest nonzero coefficient is $1/30$. Hence the bad fraction $b$ tends to zero in probability. With $P$ the projection on good rows, $M\ge(1-\eta) P S P$ entrywise. The all-ones Rayleigh test on $P S P$ gives at least $3-6b$ by deleting bad rows and columns. Monotonicity of the spectral radius on nonnegative matrices proves the probability assertion as $\eta$ is arbitrary. The minimum row sum of $E M$ is at least $3-o(1)$ by the same good-row estimate, proving the last assertion.

## 4. Repeated simultaneous draws

Fix a finite set of outputs and a fixed number of steps. Only a finite set of predecessors is needed. For input data on this set and its required prescribed links tending to identity, the expectation of any smooth terminal test tends to its value at identity, and its differential in the retained inputs tends to that of the test composed with the corresponding steps of the minimizing map at identity. In particular the derivative for the coordinate tests is the appropriate row restriction of $J^k$, with the same color on each component.

To see this by induction, integrate the first step last. Use independent seven-variable lists, one per required updated link, even when the original stars overlap. This gives the required product of marginal conditionals. At each step the remaining expectation $f_\beta$ is bounded in absolute value by the supremum of the test. By induction its differentials converge to a fixed linear map along **every** sequence of intermediate retained data tending to identity, with the prescribed parameters also tending to identity. In a chart this implies a common bound on a sufficiently small neighborhood for all large $\beta$, and an error tending to zero on shrinking neighborhoods. Otherwise choose a violating sequence. The analogous value assertion follows in the same way.

Differentiate the product integral in an initial retained variable. The result is the covariance in (3) with $f_\beta$ in the first slot and the sum of local scores in the second. There is no remaining direct dependence on that initial variable. Center the updated list at its moving minimum. On bounded sets of scaled fluctuations the fundamental theorem of calculus replaces $\sqrt\beta$ times the change of $f_\beta$ by the limiting differential applied to the scaled change, with error tending to zero. The common derivative bound and Gaussian domination handle the rest of the chart in second moment. Boundedness handles the exponentially small exterior. Thus the limit multiplies the remaining differential by the first-step derivative (3). Concentration gives the value assertion. Smooth terminal tests start the induction. This argument keeps the normalization of every transition.

Finally take a fixed large box and a unit color times $z$ on its retained links, zero elsewhere. For the flat linear map, outputs farther than $k$ dependency radii from the boundary have the value $(-17/15)^k$ times that input. Take the box large enough at fixed $k,\epsilon$ that the square root of the ratio of interior to full link counts loses less than $\epsilon/2$ in the resulting norm bound. For sufficiently large tori this is a single nonwrapping experiment. Apply §2 on a box containing its required data, transport the perturbation in tangent charts and use the finite-set convergence just proved. With probability tending to one the remaining error is below $\epsilon/2$. This proves (2).

The obstruction survives averaging the nonnegative local influences and retaining signs in the particular parallel update. A sequential sampler, a comparison with transport between blocks or a test after projection onto the physical observables requires its own estimate. No conclusion about the mass of the Wilson theory follows from expansion of this auxiliary map.
