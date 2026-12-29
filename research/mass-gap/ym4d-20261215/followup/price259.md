# MP259. Size of the Wilson coupling mesh

29 December 2026 UTC. Working proof for the field overlap in [SW259 (4)](sweep259.md). The opposite-row comparison at the selected points remains open. [Finite controls](sweep259.py) cover the overlap identity and bisection on a two-state ring. No independent or formal check of the volume estimates.

Use an ordinary periodic four-dimensional SU(2) Wilson rectangle of volume $V$ with every period at least four, probability Haar and
$$
 S=\sum_p(1-\operatorname{Tr} U_p/2),\qquad
 f(b)=\log\int e^{-bS},\qquad
 q(a,b)=\exp(2f((a+b)/2)-f(a)-f(b)).
$$
Here $q$ is squared Hellinger affinity of the **full fields** at two couplings. For $\beta>0$, $0<\eta\le1$, let $N_\eta$ be the minimum number of intervals partitioning $[0,\beta]$ with $q(a,b)\ge e^{-\eta}$ on each interval $[a,b]$. With absolute comparison constants,
$$
 \boxed{\qquad N_\eta\asymp 1+\sqrt{V/\eta}\log(1+\beta).\qquad}          \tag{1}
$$
The upper uses only this order of exact comparisons of $q$, including discarded intervals.

## 1. Upper bound from integrated action fluctuations

For an initial interval $I$ of length $L$ let $D_I$ be the increase of $f'$ there. Bisect recursively exactly when $-\log q>\eta$. A split on $[a,b]$ requires $(b-a)(f'(b)-f'(a))>2\eta$ by bounding the two increments from the midpoint using endpoint slopes. Thus at depth $j$ at most $\min(2^j,LD_I/(2^{j+1}\eta))$ intervals split. Summing the two geometric ranges gives
$$
                    O(1+\sqrt{LD_I/\eta})                               \tag{2}
$$
total comparisons including leaves. Here $f'=-E_b S$ and $f''=\operatorname{Var}_b S$ by bounded differentiation.

For $\beta\ge1$ start with $[0,1],[1,2],[2,4],\ldots$, cutting the final interval at $\beta$ and omitting empty pieces. Since $0\le S\le12V$ and every later length is at most its left endpoint,
$$
 \sum_I |I|D_I\le12V+\int_0^\beta b f''(b)\,db
 =12V+\beta f'(\beta)-f(\beta)\le12V-f(\beta).
$$
Restrict all $4V$ links to chord distance at most $r=(1+\beta)^{-1/2}$ from identity. Probability Haar on the unit three-sphere assigns each ball mass at least $c r^3$ by polar integration. Each face has chord at most $4r$, so $\beta S\le48V$. This gives $-f(\beta)\le C V\log(1+\beta)$ in this range. Sum (2) by Cauchy over $O(\log(1+\beta))$ initial intervals.

For $0<\beta\le1$ take only $I=[0,\beta]$. Under product Haar expose the links in any order. Since one link meets six faces, each conditional expectation increment of $S$ has conditional range at most 12. Its conditional log moment generating function at $-b$ is at most $18b^2$ by zero mean and tilted variance at most $12^2/4$. Iterating over $4V$ links gives $0\le g(b)=f(b)-bf'(0)\le72Vb^2$. Convexity implies $D_I=g'(\beta)\le g(2\beta)/\beta\le288V\beta$. Now (2) proves the upper.

## 2. A Wilson variance lower at every coupling

Color links in at most 19 classes with no two of one class in a common face, by greedy coloring since a link has at most 18 neighbors. Given the exterior of a class its links are independent. Write the sum of the six incident half traces at link $e$ as $B_e\cdot X_e$ in quaternion coordinates, with $\rho_e=|B_e|\le6$. This uses multiplication and inversion by the other links as orthogonal transformations. In the direction of $B_e$ (arbitrary when zero), the conditional coordinate $z$ of $X_e$ has density proportional to
$$
                     \sqrt{1-z^2}\,e^{b\rho_e z},\qquad -1\le z\le1.
$$
Put $A=1+b\rho_e$. Then $w=A(1-z)$ has density proportional to
$$
              \sqrt{w(2-w/A)}\,e^{-(1-1/A)w},\qquad 0\le w\le2A.
$$
The displayed integral is bounded above uniformly, by bounded support for $A\le2$ and exponential decay for $A\ge2$. The integrand is bounded below by an absolute positive constant on $[1/8,1/4]$ and $[1/2,3/4]$. Applying the independent-pair formula for variance gives $\operatorname{Var}(z)\ge c/A^2$ conditionally. Each incident face of this class occurs once in the conditional action. Sum the law-of-total-variance lower over classes to get
$$
                19 f''(b)\ge\frac{c}{(1+b)^2}\sum_e E_b\rho_e^2.          \tag{3}
$$

For $0\le b\le1$ require the at most 18 neighboring links of $e$ to be within chord $1/6$ of identity. Even given all other links this costs at most a constant factor in probability relative to Haar, since at most 108 faces vary and the action oscillation is at most 216. The event has uniformly positive probability. On it each incident term evaluated at $X_e=1$ is at least $1-(3/6)^2/2$, hence $\rho_e\ge3$. This proves $f''\ge cV$ up to one.

For $b\ge1$, integrate this first unit and use $f'(0)=-6V$ by Haar. Counting each face four times gives
$$
  \sum_e E_b\rho_e\ge\sum_e E_b(B_e\cdot X_e)
      =4(6V+f'(b))\ge cV .
$$
Cauchy on the $4V$ links and probabilities in (3) now proves
$$
                        f''(b)\ge cV/(1+b)^2\qquad (b\ge0).              \tag{4}
$$
The use of the first unit concerns the same rectangle throughout. No pressure limit is required.

## 3. Number of necessary comparisons

By (4), $f(b)+cV\log(1+b)$ is convex. Its midpoint inequality gives
$$
 -\log q(a,b)\ge2cV\log\cosh\!\left(\tfrac12\log\frac{1+b}{1+a}\right).
$$
If the left side is at most $\eta$, then $\log((1+b)/(1+a))\le C\sqrt{\eta/V}$ by $\cosh x\ge1+x^2/2$ and bounded $\eta/V$. Sum over the partition to prove (1).

In SW259 take $V=2ts^3$, $s=6t$. Every mesh passing (4) there must have $q>\sqrt{8/9}$ on every interval since $p_t\le1$. Thus even the best partition for that certificate requires $\Omega(1+\sqrt V\log(1+\beta))$ intervals. Conversely choose $0<\eta<\log(9/8)/2$ fixed and construct the mesh above. It suffices to bound $p_t>(8/9)e^{2\eta}$ at its endpoints. The field overlaps themselves require no extra premise. The count addresses exact comparisons, leaving marginal kernel evaluation and sampling separate. It imposes no lower bound on the cost of a different gap test.

**Prior scope.** Compare Daniel Štefankovič, Santosh Vempala and Eric Vigoda, [§4, Theorem 4.1](https://arxiv.org/pdf/cs/0612058#page=9), on adaptive schedules for finite-degree partition functions. Here the action is continuous and the midpoint criterion and both estimates were derived directly. The upper uses a coarser pressure estimate than [H17.1](heat17.md) and needs no winding integral. Targeted main and open-PR searches for Wilson variance plaquette pressure and Hellinger annealing schedule gave no matches. No priority claimed.
