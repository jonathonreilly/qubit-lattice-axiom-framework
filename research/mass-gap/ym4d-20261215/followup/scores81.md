# SC81. Local conditional densities with the wrong exterior

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument. Inputs are [SP81](splice81.md), plane reflection [(708)][two] and the finite Wilson rule. The flow adapts [FL64 §§2–3](flow64.md). Here one face of the step is drawn using an independent exterior. No independent review.

## 1. Result

Take the two choices for the interior step $h$ in SP81, write $\rho(x)$ for its initial density and draw $b$ independently from the exterior marginal $\mu$ of $\eta$. Write $p_b=f_b^2$ for the conditional density of $x$ in $\eta$ given $b$. Set
$$
 k=\begin{cases}
 \beta/L & \text{interior from the stationary infinite law }\xi,\\
 \beta/L+(G_j-G_{2j})/(jV)& \text{interior from the periodic circle of length }2j.
 \end{cases}
$$
Take the set $I$ of positive spatial links at time zero based at least two lattice steps from the boundary of the cube. Write $\nabla$ for the product of round unit three-sphere gradients on $I$, with squared norms summed over links. With an absolute constant,
$$
 \boxed{\quad \frac1V E_{\rho\otimes\mu}
          |\nabla\log(\rho(x)/p_b(x))|^2\le C\beta(\sqrt{k}+k).\quad}       \tag{1}
$$
In the first case $\rho$ in the numerator may even be replaced by the density conditional on the **actual** exterior $b'$ of the sample in $\xi$, averaging over that sample and the independent $b$. In the second it may be replaced by the density conditional on the opposite row of the circle, averaging over the two rows and $b$. These stronger statements compare two projected half forces in mean square. The coupling must be the same for the two samples. There is no factor exponential in the number of links in (1).

Thus (1) goes to zero for fixed $\beta$ with $L\to\infty$ in the first case and with $L,j\to\infty$ **in any relative order** in the second. Indeed $0\le G_j-G_{2j}\le G_2\le C\beta V$ by the one-step bounds and positivity. In the second case $\rho=\nu$ of [SQ81](square81.md). This estimates the gradient of the outstanding marginal log in SQ81 (5) under precisely the independent exterior and thermal inputs.

## 2. A comparison that admits a row flow

Start from $H,F$ of SP81. Form a reference by taking $(y,c)$ with its law under $H$, then the rest of the step with its conditional law under $F$. Given the entire starting row $(x,b)$, append to **both** the trial $H$ and this reference an additional backward step sampled using $\eta$ independently of the forward step. Denote the two extended probabilities by $H^+,Q$. The link densities and plane equivalence in SP81 make this well-defined. By (708) the reference is the full two-sided Wilson strip reweighted just on $(y,c)$. By SP81,
$$
                    D(H^+\Vert Q)\le C V k .                         \tag{2}
$$
Call the forward and appended neighboring records $A,B$, including temporal links, orienting $B$ by reflection. Write $\ell_A,\ell_B$ for their half log weights at $x$, each including half the spatial log weight and the temporal faces on that side. Constants independent of $x_I$ can be omitted. The gradients $u_A,u_B$ on $I$ depend only on $x$ and the indicated steps, using no seam faces. Under $Q$ the conditional density on $I$ given the remaining variables is proportional to $e^{\ell_A+\ell_B}$. No such assertion is made under $H^+$.

Let $z$ be the full time-zero record in $\xi$, or the pair of starting and opposite rows in the ordinary circle. Use the original model for this extra variable in expectations involving the forward sample. Write
$$
 m(z)=E(u_A\mid z),\qquad m_0(x)=E(u_A\mid x),\qquad
 n(x,b)=E_{H^+}(u_B\mid x,b).
$$
By conditional reflection for the two original halves given $z$, and for $\eta$ given $(x,b)$,
$$
 2m=\nabla\log p_{\rm true}(x\mid z_*),\qquad
 2m_0=\nabla\log\rho(x),\qquad 2n=\nabla\log p_b(x),               \tag{3}
$$
where $z_*$ is just $b'$ or the opposite row. In the circle the two arcs are conditionally iid by direct factorization. In each case differentiation of the finite conditional density and then projection gives the sum of the two equal half scores. The one-sided density of $B$ given $(x,b)$ has score $u_B-n$ in $x_I$. Indeed differentiation with $B$ retained gives the full score $u_B+n$ after integrating the unused side, and conditioning subtracts $2n$. All differentiations can be taken in a finite block with its complement fixed and then averaged. Derivatives through order two are bounded at fixed size by the local interactions. In particular no density for an infinite step against product Haar is required.

## 3. The difference of two local tests

For $D=A,B$ set $T_D=\operatorname{div}u_D+|u_D|^2$. Under the original interior law, conditional independence and integration by parts at the central row give
$$
                   E_{H^+}T_A=-E|m|^2 .
$$
Indeed the cross term against the original opposite half has expectation $E|m|^2$. For the appended step, the conditional derivative following (3) gives
$$
 E_{H^+}(T_B\mid x,b)=\operatorname{div} n+|n|^2.
$$
Integrating the divergence against $\rho(x)\,dx\,\mu(db)$ gives $-2E\,m_0\cdot n$. Independence of $b$ from the actual interior experiment, including $z$, now gives
$$
             E_{H^+}(T_B-T_A)=E|m-n|^2=:D_0 .                    \tag{4}
$$
The term $E|m|^2$ includes the variance of the original half prediction given $x$. Dropping it before subtracting would lose the stronger assertion.

To charge this test to (2), flow $x_I$ by $v=u_B-u_A$ with all other variables fixed. Write $\phi_r$ for the flow, $J_r$ for its Jacobian in Haar. For $g=\ell_A+\ell_B$ put
$$
          H_r=g(\phi_r x)-g(x)+\log J_r .
$$
The smooth flow exists for all $r$ on the compact product. Change of variables gives $E_Q e^{H_r}=1$, so $E_{H^+} H_r\le C V k$. The derivative of $H_r$ is $(T_B-T_A)(\phi_r x)$ since both mixed inner products cancel.

For detail, let $N=|I|$. Each half has $|u_D|\le C\beta\sqrt N$, Hessian operator norm at most $C\beta$ and $|\nabla\operatorname{div}u_D|\le C\beta\sqrt N$. Each plaquette involves at most four links, meets each once and has single-link Laplacian equal to $-3$ times its half trace before the weight coefficient. Bounded second derivatives and bounded incidence give the Hessian bound by summing the local quadratic forms. Also $|\operatorname{div}u_D|\le C\beta N$. Consequently
$$
 E_{H^+} (|u_A|^2+|u_B|^2)\le D_0+C\beta N
$$
by (4) and the sign of $E T_A$. Along the flow the sum of the lengths of the two gradients grows by at most a factor $e^{C\beta r}$ by the Hessian bounds. Differentiate the test once along $v$. For $0\le r\le1/\beta$ its absolute derivative is at most
$$
 C\beta\big[|u_A|^2+|u_B|^2+\sqrt N (|u_A|+|u_B|)\big]
$$
using the lengths at time zero. Use the deterministic bound on the last two lengths. Taylor's inequality gives
$$
              r D_0\le C V k+C r^2\beta(D_0+\beta N).
$$
Take $r=c\min(1,\sqrt k)/\beta$ for small absolute $c$, absorb the $D_0$ term and use $N\le3V$. This proves the asserted bounds by (3) and conditional Jensen. The empty set $I$ is immediate.

## 4. Local conditioning

For any list $J$ of $l$ distinct links in $I$, consider the remaining cube entries fixed and compare the two conditional laws on $J$. One uses the actual law on the cube and the other uses $p_b$ at the same remaining entries. Average their relative entropy, actual first, under $\rho\otimes\mu$. Sum over a family $\mathcal J$ of such lists with any link appearing at most $M$ times. Then
$$
 \boxed{\quad \frac1V\sum_{J\in\mathcal J}
 E D(\rho(\cdot\mid x_{J^c})\Vert p_b(\cdot\mid x_{J^c}))
       \le C M e^{C\beta l}\,\beta(\sqrt k+k).\quad}                \tag{5}
$$
The stronger versions of (1) work with their own conditionings too. Each conditional density is between $e^{-12\beta l}$ and $e^{12\beta l}$ by the finite Gibbs rule. For densities $a,d$ on that product, bound the divergence by $\int d(a/d-1)^2$. This is a variance under $d$, bounded by $e^{12\beta l}$ times the Haar variance using the Haar mean as trial constant. The Haar variance is at most one third the Haar gradient integral by the sphere eigenvalues $m(m+2)$ and tensorization. Apply the density bounds to the gradient of $a/d$ and change the resulting integration to $a$. Only the log gradient of the ratio remains, since the conditional normalizers do not depend on the entries of $J$. This proves (5).

For fixed coupling and stationary interior, even translates of a prescribed list with $l=o(\log L)$ and multiplicity at most $l$ have vanishing summed cost per volume. This conclusion allows conditioning on the remaining entries of the cube. It gives no entropy factorization for the full cube, nor a bound on the absolute level of the marginal log in SQ81 (5).

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
