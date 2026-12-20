# SM107x. Slow physical rows survive deletion of every large spatial plaquette on a short running

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working argument on [BG107a (9)](bulk107extra.md), [HM107 (3),(6),(7)](flow107.md) and [HW107](wave107.md). Independent verification open. No empirical scale or identification of a continuum limit.

## 1. An operator bound at one step

Take the isotropic four-dimensional pure SU(2) Wilson transfer at probability Haar and face cost $\beta(1-\operatorname{ReTr}U_p/2)$, periodic spatial side $n$, stationary infinite time first. Let $P$ denote the true normalized transition on $L^2(\pi)$, after vacuum conjugation. For any measurable bad row set $B$ suppose $P^l1_B\le p$ for some integer $l\ge1$. Let $G$ multiply by the indicator of its complement. Then
$$
      \|(I-G)P\|\le p^{1/(2l)},\qquad \|P-GPG\|\le 2p^{1/(2l)}.     \tag{1}
$$
Indeed $\|(I-G)P^l\|\le\sqrt p$ by the conditional Cauchy bound in BG107a. Pass to the adjoint. For every unit vector $v$ supported on $B$, $\|Pv\|^{2l}\le\|P^l v\|^2$ by Jensen on its spectral measure. Take the supremum and pass back to the adjoint. Expand the difference for the second estimate. This step does not need a lower bound on the probability of a particular row.

Fix $0<\zeta<\alpha$ in BG107a (9), $0<\nu<\zeta/7$. Put $u=\beta^{-\nu}$, $A$ the first dyadic integer at least $(C_\zeta/u)^{1/\zeta}$ and $l=101A+2$. Take $B$ to be the occurrence of **any** spatial plaquette with $h_p\ge u$ on the row. For $\beta$ large, $n>202A+4$, $\log n=o(\beta u)$, apply (9) to each face with the whole earlier row pinned. The interior DLR law is unchanged. Then $p\le 3n^3e^{-c\beta u}$, and (1) gives
$$
                 \|P-GPG\|\le e^{-c'\beta^{1-\nu-\nu/\zeta}}.       \tag{2}
$$
The constants may depend on the two exponents. The estimate concerns the entire row space. The uncut transfer is the physical one. $K=GPG$ is a separate comparison with a hard restriction on every spatial row, no hard restriction on temporal faces. It is compact positive semidefinite, and on the allowed rows the kernel is strictly positive, giving a simple top $\lambda_G$ there. All eigenvalues including the top change by at most the right side of (2) by minimax. Comparing the normalized eigenvalues of $K/\lambda_G$ with those of $P$ costs at most twice this error. The power $j$ costs at most $j$ times that, for each eigenvalue. No uniform relative error at all $j$ is claimed.

## 2. An adverse case on actual Wilson boxes

Choose large dyadic $m$, inverse spacing $m$, even $n=m^2$, $\beta=m^7$, physical side $S=n/m=m$. Let $r$ be dyadic with $m\log m\le r<2m\log m$. Then $\sqrt\beta\ge C_0 r^3\log(2r)$ and $n\ge C_1 r$ eventually, while $A=o(m)$. By HM107 (6) the centered neutral sector has at least $c(n/r)^3$ modes of lattice energies in $[a_0/r,A_0/r]$ for fixed positive constants. Both spatial gauge invariance and flat center neutrality are preserved by $G$. Thus as $j/m\to D>0$, on the original Wilson transfer **and** the normalized restricted comparison the centered norm at power $j$ tends to one, with that many centered levels tending to unit return. In each theory a leading excited eigenvector keeps its normalized return after any wait. In the original theory even the unit tests obtained by restricting these band vectors to the allowed rows can retain this persistence: choose a band vector satisfying the one extra linear condition $\langle 1,Gv\rangle=0$ and normalize $Gv$. By BG107a (11)'s band bound its norm before normalization tends to one. Its return at $j$ changes by $o(1)$ by contraction, and the return of the normalized output cannot decrease as the wait increases, by log convexity. This last assertion concerns a test initially supported on allowed rows, without intervening deletions.

For even $b$ with $b/m\sim C_*\log S$, $C_*>0$, the full heat of HM107 (7) satisfies
$$
 \log\operatorname{Tr}P^b\ \ge\ c (n/r)^3 e^{-C b/r}
                   \ \ge\ c_{C_*}(S/\log S)^3 .                    \tag{3}
$$
The same order lower survives the hard restriction. The ratio $\operatorname{Tr}K^b/\operatorname{Tr}P^b$ is exactly the probability of no bad row on the ordinary periodic Wilson torus of period $b$, by the cyclic kernel integral and cancellation of the Perron factors. On that torus both $b,n>202A+4$ eventually. Apply (9) on embedded cubes and union bound over all $3bn^3$ spatial faces. The ratio is at least $1-3bn^3e^{-c\beta u}=1-o(1)$. Normalization by $\lambda_G^b\le1$ only increases the restricted trace. This proof avoids summing a uniform operator error over infinitely many levels.

Thus neither [GA30.5](activation30.md#limits-and-discrimination) nor [MC107 (8)](match107x.md) can have its required first heat upper here. A gap proof that used only uniform smallness of spatial plaquettes and transferred unchanged to this running would fail. The running is a chosen control. Widening supports and the cutoff energy band do not identify a nonzero vector of a specific continuum construction. The result does not exclude a different matched running, and does not give a continuum gapless theorem.

[Finite examples](smooth107x.py) and [output](SMOOTH107X.txt) test (1), the cyclic deletion identity and scale separation. They do not check HM107 or a Wilson limit.

[Finite checks](smooth107x.py) and [recorded output](SMOOTH107X.txt). These test identities and controls only.
