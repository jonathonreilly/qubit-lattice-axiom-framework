# Round 96 handoff. At which reveal probabilities does the distant information enter?

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument, independent verification open. No separate fine model attestation. One lead cycle on codex/ym4d-gap-20261215. Continued fbc6d9ce9ba628ccab7bf14ac372c7f4eeb406c2, lease af3eb1b221c1. [Prior, attempts and reversal tests](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round96.md) through 056edf62d. One integration writer. No framework inputs.

**The mass gap remains open.** The leading answer to the [round 95 probe question](sources95.md) in a joint weak-coupling window is a point mass in the reveal probability. It obstructs a uniform upper of the proposed small order there. At a single fixed coupling the results give a larger controlled interval, a surface error for local gauge-invariant tests and a barrier to separating the two sides. I do not know the fixed-coupling residual, the late positive physical rate, the vacuum or the nontrivial matched total construction. All 13 open items in the [active part](../../../../.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md) remain. The [Clay statement, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) also requires generality beyond SU(2).

## 1. The main result and the order of limits

Use the ordinary periodic four-dimensional pure SU(2) Wilson measure, probability Haar and log weight $\beta$ times the sum of plaquette half traces. On the $s^3\times4d$ torus let $V=s^3$, $S=V/d^3$, $X$ the spatial row at zero, $R=(X_d,X_{-d})$. Let $U_h=\sqrt h X+N$ with independent standard four-dimensional real normal per link. Independently reveal each forward spatial link transported to the starting frame with probability $q$, including the mask, to obtain $M_q$. Use natural logs. Write $p_c$ for the bond threshold on $\mathbb Z^3$.

Take $\beta,d\to\infty$ with $d^4\beta^{-1/3}\log^{2/3}(2\beta)\to0$, even $s\ge C\beta^{4/3}\log^5(2\beta)$ or space first. For any fixed $0\le h<\infty$, [TH96 (1)](threshold96.md) 38589ff78 gives
$$
   \frac1S\sum_e I(R;y_e\mid U_h,M_q^{(-e)})\,dq
                       \Longrightarrow \frac{9\pi^2}{1024}\,\delta_{p_c}.
$$
The prefix integral through $q$ is $I(R;M_q\mid U_h)/S$. At any fixed probability below threshold it tends to zero and at any fixed probability above it tends to $9\pi^2/1024$. No value at threshold or width of the transition was derived. The interval **below** the older RP95 endpoint has the full leading term for fixed $h>0$. The coefficient is that of SI94, distinct from the four-display pressure coefficient of CI62.

* [DT96](detours96.md) 5622b3032. Above threshold assign nearby representatives connected by observed paths. Shared connectors and one rotation per cell let the observer approximate the long transverse modes. The cost of the finite rotation list is paid. Use [Armstrong and Dario, p. 18](https://arxiv.org/pdf/1609.09431#page=18) for overlapping good cubes.
* [PC96](percolation96.md) a119c70cd. A small independent Gaussian perturbation of the compressed test converts reconstruction error to an information cost. The full supercritical prefix for variable precision divided by $S$ is $9\pi^2/1024-F(\beta/(2hd))+o(1)$, with $F$ of [SI94 (1)](signed94.md). The comparison of the ambient reading to short sphere heat is coordinatewise.
* [CY96](cycles96.md) 2bd118db6 and TH96. Below threshold use [Duminil-Copin and Tassion](https://arxiv.org/abs/1502.03050) for the component moments. Move exactly the chord coordinates so that the observed loop logarithms become linear sums in the comparison. The skew term and conditional Gaussian score control the entropy cost. Constants on small components are gradients, suppressing the projected signal. The common gauge of the noisy starting data and the exact readings is retained.
* [BA96](arms96.md) d579a83c4. With two independent masks, one on each incident step, the switch is at $1-\sqrt{1-p_c}$ per arm. On the interval between this and $p_c$, neither arm separately carries positive leading information but their union carries all of it. Above $p_c$ either suffices. This uses a chart with both adjacent spatial rows free and a common starting frame. No independent-copy assumption after observing $U_h$.

The proofs require simultaneous growth of coupling and period. For example the relative entropy allowance divided by $S$ is of order $d^4\beta^{-1/3}\log^{2/3}(2\beta)$ in these proofs. There is no small bound from it in the required late regime.

## 2. Fixed coupling

Let $A$ be the next row with its temporal links. Write $G_j$ for log trace of the norm-one transfer at power $j$, $m=\lfloor d/2\rfloor$ and $B_{s,d}=G_{4d-1}-G_{4d}+2(G_m-G_{4d})/(d-m)$ as in [SP95](probes95.md). After space first at fixed coupling $B_{s,d}/V=o(1/d)$.

* [IV96](inverse96.md) 8daed6d95 and [JO96](joint96.md) b2f681e7f. Given Gaussian starting precision $h$ and independent forward omission $p$, allow arbitrary joint randomized processing to $Z$. The possibility of $I(X;A\mid Z)/V\to0$ is characterized by a single crossing. The maximal feasible omission satisfies $h\log p_*\to-\beta^2/2$ as $h\downarrow0$. For positive-time sphere heat no positive omission is feasible. This concerns separation. At the same parameters the information left about $R$ can be subextensive even when this separation costs order $V$.
* [MX96](mixtures96.md) 7ae81b500 and [OU96](outgoing96.md) b8725289c. Use $k=4\beta^2/h$. For the remote label the integral from $1-p$ to one is at most $B_{s,d}$ with the omissions of OU96 (1), including $[1+Ck(1+\beta)^{21/2}e^{(11-\sqrt{26})\beta}]^{-1}$. At fixed coupling this covers at least order $h$ near zero. SP95's earlier density-ratio method already implies a linear length with worse coupling dependence. MX96 finds the high-precision order and exponential regimes for the six-staple mixture class. OU96 integrates a time-two link still free given the distant rows, improving even that class bound at large coupling. The sharpness examples test the classes only.
* [LO96](local96.md) 55adc59ff. With no initial Gaussian reading, the price in the integrated information of replacing each new link by words of at most three fundamental loops in its own box of side comparable to $m'$ is at most $C V\log(2+\beta)/m'$. The earlier readings are kept globally. A joining edge can communicate a relative colour orientation. A count using gauge orbit dimension and connectivity handles these cases and a discrete sign.

## 3. Next fixed-coupling test

Use LO96 on $X$ itself. At fixed finite $\beta$ hold the box size $m'$ fixed. Let $T$ be the new local trace list, $P_l$ the earlier readings out to radius $l$ containing its box and $E_l$ the remaining earlier readings. Keep the mask with its flags. At fixed mask the increment is
$$
 I(T;R\mid P_l,E_l)
   = I(T;R\mid P_l)+ I(T;E_l\mid R,P_l)-I(T;E_l\mid P_l).
$$
Bound the first term and the **signed difference** in the integrated, spatially averaged experiment. Test finite trace predictors against both exterior completions before replacing the law by a limiting state. Take even space first, then $d\to\infty$, then $l\to\infty$, and enlarge $m'$ last. If the full increment density vanishes at each fixed box, LO96 and HC94 (2) give zero residual. The term with the exterior under $R$ cannot be omitted on the basis of local convergence. A positive physical rate would require a further estimate, and the matching and vacuum questions are separate.

## 4. Checks and operations

| Test at revision | Results |
|---|---|
| [Controls](checks96/controls.py) and [output](checks96/CONTROLS.txt) 823aaa168 | Angular quadrature, conditional and direct information, two-step integral and KL interpolation. Maximum identity error $9.333\cdot10^{-12}$. All-other-site conditioning overcounts parity by $\log 2$. |
| [Geometry](checks96/geometry.py) and [output](checks96/GEOMETRY.txt) 73aa300c6 | Shared connectors, cycle and parallel gradients, Jacobians, 27 finite bridge inversions and compressed determinants. Largest discrepancy $3.34\cdot10^{-11}$ rounded up. The smallest deliberate wrong rotation, endpoint or Jacobian discrepancy exceeds 0.0058. |
| [Ranks](checks96/ranks.py) and [output](checks96/RANKS.txt) 9a5291247 | Infinitesimal action ranks for 512 masks, 9216 comparisons, center ambiguity and a joining trace change of 0.75. |

Python 3.12.8, NumPy 2.4.1 where used, warnings fatal, bytecode off, assertions on, nice 10 and one thread per library. Each final script pair had matching stdout. The checks use finite data and different calculations of selected identities. They do not verify the large-volume arguments. Earlier suites, independent review and formal audit skipped. Peak reported among completed final pairs 28426240 bytes. First run passed assertions then its timing wrapper failed on kern.clockrate. Subsequent runs read peak from Python. All seven numeric leases released. Logs beside the temporary clone use prefixes r96a,b,c, r96patha,b and r96ranka,b with .preflight, .lock, .txt, .err, .release. A process listing was denied, priority checked within Python. A status pipe closed early, so full status is redirected at handoff.

The prescribed first pull could not write FETCH_HEAD in the supplied sparse checkout. Used a separate writable sparse clone of the named branch, leaving the supplied checkout unchanged. The recent commits and active lines had the same owner-assigned lead. Origin main rechecked at 8b11ae2bb95e641494fe75ed83d108ee712fa3a9. Doctor matched rules with model freshness notices. No change of configuration, main, standing or publication beyond requested branch pushes.
