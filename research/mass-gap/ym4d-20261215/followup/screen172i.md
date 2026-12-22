# SC172i. Conditional information from a whole distant half-space

22 December 2026 UTC. OpenAI Codex. Working proof, independent verification open. Use [PL172i](plane172i.md), including [SH170i](heat170i.md) only for the gain $p$ over zero. All statements concern the original infinite Wilson Gibbs probabilities there, at fixed finite positive $\beta$. This supplies a time estimate when only a **finite** starting patch is available. For qualitative plane comparisons see [CU52](continuum52.md) and the contacts with (708) recorded in [PL75](plane75.md).

## 1. Result

Fix an integer $h\ge1$. Let $H$ contain the internal spatial links in a cube of radius $h$ on each of rows $1,\ldots,h$ and the vertical links on these columns from zero to $h$. Denote by $X[r]$ the starting spatial links in the concentric cube of radius $r$. With $\mathcal D_t$ the entire past including row zero and the entire future from $t$ in PL, for any $0<q<1$, $R\ge C_q h^2$, $t\ge C_q h$,
$$
 \boxed{\quad I_\mu(H;\mathcal D_t\mid X[3R])
            \le e^{C_{\beta,q}h^{12}}
                          (R^{-1}+t^{-1-p})^{q/2} .\quad}            \tag{1}
$$
In particular the same upper with $R^{-1}$ omitted holds given the **whole** starting row $X$, since for each patch the extra information after revealing the whole row is no greater, by the chain rule. Smaller history records are allowed. The same estimate holds for squared prediction errors of bounded tests of modulus at most one, with an extra factor two by conditional Pinsker. The bound goes to zero even with $h=o((\log t)^{1/12})$, taking $R\ge t^{1+p}$.

This is a conditional information, with no spatial divisor and with all links of both distant records admitted jointly. Letting $t\to\infty$ in the whole-row version proves independence of future and past given $X$, by increasing the local history. Also the forward time tail is determined by $X$ modulo null sets. Indeed for an event in every future from $t$ the estimate gives independence of that event from each fixed history given $X$. Pass to their union, which contains the event, to get zero conditional variance. This does not rule out phase information in $X$.

## 2. Prediction by a tile

Fix the grid of PL and call it admissible when the entire neighborhood needed in [CL172i §4](collar172i.md) stays inside one tile, with two extra layers. This has probability at least one half for a large enough constant in $R\ge C_q h^2$ since all the enlargements have radius $O_q(h^2)$. Denote by $w$ and $w^0$ the conditional densities of $H$ given $\mathcal D_t$ in the true law and given the starting tile in the stationary cut transition, respectively. The trial law $w^0$ reads only $X[3R]$. We claim
$$
        \mathbb E_{\rm grid\mid adm} E_\mu\|w-w^0\|_2^2
            \le e^{C_{\beta,q}h^{12}}
                         (R^{-1}+t^{-1-p})^{q/2}.        \tag{2}
$$
The second norm uses probability Haar on the history. The two densities are between $e^{-C_\beta h^4}$ and $e^{C_\beta h^4}$ by the incident faces, since in either law one can first condition on the other links of a longer slab. The continuation in the cut law uses the Perron vector only at the far end. Thus comparing to each $w^0$ by chi-squared and averaging proves (1) from (2), since the conditional law given $X[3R]$ minimizes the average divergence to a trial law using that patch.

Here are details validating the two-law version of CL. Choose the finite observation layers there through depth $M=O_q(h)$, strictly before $t-1$, with all fixed spatial enlargements inside the tile. In the true law one may work directly given $\mathcal D_t$. The conditional Gibbs identity holds for changes of any finite set of unobserved links by conditioning first on its whole exterior and then projecting. For changes of a spatial block $S$ at zero instead fix the remaining displayed links. The conditional density of $X_S$ is between $e^{-12\beta|S|}$ and $e^{12\beta|S|}$ by the same argument **before** it enters the display.

Within the intervening open region use temporal gauge for the retained columns and at least one additional collar. At each internal vertex the change setting the incoming rail to the identity preserves Haar, with the old rail retained as a coordinate. Successive changes start at the first row with the starting row fixed. Gauge invariance of the conditional law at these internal vertices follows directly by the finite Gibbs identity. Equivalently condition outside a finite set containing every incident link of the rotated vertices and change variables inside it. Hence the removed rails are independent Haar, also independent of the retained transported links. The outgoing rails after the last rotated layer absorb the final change. All spatial and temporal terms needed by CL are in this neighborhood. This operation is local and needs no infinite product of prescribed gauge transformations. It works also for the cut law, with its terminal Perron factor beyond the rotated layers. Rail restoration preserves the norm in (2) at fixed starting data.

In transported coordinates the density factors in LY (5) and CL §2 are identical on the two sides up to the two exterior factors. For $l\ge2$ one can see this by disintegrating over the other variables. Every face meeting the varied links including the opposite exterior edges has been retained. The normalization at each fixed display is absorbed into its exterior factor. For $l=1$ vary $X_S$ while holding the rest of the display fixed. The backward step is entirely displayed. Its terms involving $X_S$ and the purely spatial weight cancel in normalizing the true forward prediction. The remaining dependence is exactly the temporal factor $K$ on $S$ in LY. In the trial law the initial Perron denominator and the starting spatial weight likewise cancel in the normalized conditional. Thus deleting $K$ and renormalizing gives two laws independent of $X_S$. The starting log-gradient difference of the restored normalizers is
$$
                         E_\mu[a_S\mid\mathcal D_t]-b_S(X)
$$
because the common half spatial terms cancel. This argument uses the whole past when defining the **true** prediction, even though the trial prediction sees only a starting patch.

Consequently (3)–(5) of CL hold on each admissible grid, with the starting price the sum of these squared force errors on the enlarged starting list, in expectation. Average the recurrence over the admissible grids by Hölder at each step. By PL (1) the averaged starting price is bounded by
$$
            C_\beta |S| (R^{-1}+t^{-1-p})^{1/2};
$$
conditioning on admissibility costs at most two. For $\beta<1$ the inverse argument in CL still works at fixed coupling. In the ratio of factorial multipliers the powers of $\beta/2$ cancel and all incidence costs can use $C(1+\beta)$. Apply the finite hitting calculation of CL with lower hitting probability $q$. Explicitly choose $M/h$ large enough that $1-h/M>q$, take $u=C_q M^2$ by the mean exit time, then $\epsilon=c_q/M$ small enough for the increment comparison there. The logarithmic price is at most $C_{\beta,q}h^{12}$, including the polynomial list sizes in the starting price. This proves (2).

## 3. Which decay is proved

For fixed $h$ the power in time can approach $(1+p)/2$ with all starting links or with $R\ge t^{1+p}$. This controls how well a finite initial observation can predict a remote one **beyond the prediction from the starting row**. It does not bound the fluctuation of that latter prediction in the distribution of the row. In particular one may not remove the starting row from the conditioning, insert this bound as an unconditional clustering estimate or pass the constants unchanged through the continuum limit.
