# HD155i. Simultaneous deletion without a flag or a translation average

22 December 2026 UTC. OpenAI Codex. Working proof from [HP155i (1)–(2)](power155i.md) and the conditional comparison in [AD109 §§2,5](array109.md). Compare [AD109a (1)–(3)](exterior109.md). Here the second-completion cost is small even for unbounded, spatially localized low inputs.

## 1. Estimate

Use the stationary cylinder and the placement of HP (2). Keep $h$ fixed. Remove all edges in any $K\ge1$ of the allowed cubes, retaining just the other links $S$ of the spatial row $X_0$. No other observations are made. Put $D=100\lceil\beta^{1/3}\rceil$, $d(f)=\langle f,(1-P)f\rangle$ for the true Wilson transition. Fix $0<\epsilon<1$. Uniformly for all square-integrable row functions, every $x\ge0$ and sufficiently large $\beta$,
$$
 \boxed{\displaystyle
 E\operatorname{Var}(f\mid S)
 \le C\exp\!\big(C K(\beta^\epsilon+x)\big)d(f)
      +C K e^{-c x}\|f\|_2^2.}                                    \tag{1}
$$
Here $c,C$ depend only on $\epsilon,h$ and the geometric inputs. The occurrence of $D$ in the proof is absorbed in the first coefficient. In particular let $j\to\infty$ with $\liminf(\log j)/\beta>0$, and let $0<\delta<1$ be fixed. On the entire band $P\ge e^{-H/j}$ for any fixed finite $H$,
$$
   \sup_{\substack{\|f\|_2=1,\ f\ {\rm in\ band}\\
                    1\le K\le\beta^{1-\delta}}}
     E\operatorname{Var}(f\mid S)
                         \le C_\delta e^{-c_\delta\beta^{\delta/2}} . \tag{2}
$$
Take $\epsilon=\delta/2$, $x=\beta^{\delta/2}$ and $d(f)\le H/j$. The starting threshold can depend on the running and $H$. The assertion includes unit normalizations after any prior wait within the band. A mask deleting fewer edges inside the same holes can only decrease the error.

## 2. Comparing the two completions

We detail the argument for invariant $f$. Let $Z$ consist of $S$, both neighboring time rows and the connecting temporal links. Let $G$ be the event that every four-cube of radius $2h+2$ at the deleted lower corners has unscaled action at most
$$
                       T=C_0(\beta^\epsilon+x)/\beta.
$$
Write $q(S)=\Pr(G^c\mid S)$. Use the notation of [RC155i](replica155i.md). The ordinary tail HP (1) with $p=4(1-\epsilon)$ and union bound control $1_{G^c}$ given $A_D$ on path $A$. HP (2) with the same $p$ controls the corresponding event on $B$ given **the same** $A_D$, so also controls $E[q(S)\mid A_D]$. Increase $C_0$ in $T$ to cover both estimates. For either $W=1_{G^c}$ on $A$ or $W=q(S)$,
$$
 E[W|f(A_0)|^2]\le 2E|f(A_0)-f(A_D)|^2
                        +2 E[W|f(A_D)|^2]
       \le 4D d(f)+C K e^{-cx}\|f\|_2^2 .                          \tag{3}
$$
This uses stationarity, $0\le P\le1$ and $1-t^D\le D(1-t)$ on $[0,1]$. A tail on one actual filling controls only the first choice of $W$.

For any $S$ admitting a spatial filling with each hole and collar of action at most $T$, choose one with each such cost at most $2T$, measurably by dense search. Use an arbitrary trial elsewhere. Let $c_S$ be the mean of $f$ at the chosen filling perturbed by independent Haar caps of radius $\beta^{-1/2}$ on all deleted links. The following inequality uses the genuine time neighbors without revealing them in $S$:
$$
            E[1_G |f-c_S|^2]\le C e^{C_h K(\beta T+1)} d(f).          \tag{4}
$$
Indeed for any successful path align the trial to the actual row by matching the interior forest in each hole as in HC §3. The total squared mismatch of deleted links is at most $C_h K T$. Interior gauges preserve $S$, the trial mean for invariant readings, and the cap law after transporting its centers. Leave the neighboring rows and time links fixed. Every incident face then has summed cost over the list at most $C_h K T$ at the rotated trial, by comparison to the successful path.

Conditionally on $Z$, keep only one positive temporal face for each deleted link in an upper bound on the normalizer of the changing weights. For $b$ deleted links the bound is $(C\beta^{-3/2})^b$ by the independent Haar translates of the links in these faces. The rotated cap volume is at least $(c\beta^{-3/2})^b$ and the incident action throughout it is at most $C_h K(T+1/\beta)$. Thus the trial is dominated by $M=\exp(C_h K(\beta T+1))$ times the actual conditional law. If $u_Z=E[f\mid Z]$, Jensen gives $|u_Z-c_S|^2\le M\operatorname{Var}(f\mid Z)$ whenever the given path is successful. This is pointwise even though the choice of gauge may use the path. Integrate the squared triangle inequality and use prediction by $f(X_1)$ to bound $E\operatorname{Var}(f\mid Z)\le 2d(f)$. This proves (4). One can take invariant versions by gauge averaging and first use bounded functions, then pass in second norm in (1).

## 3. Removing the exceptional information

When $q\le1/2$ predict $c_S$, otherwise zero. On the former set
$$
 |c_S|^2\le4 E[1_G(|f|^2+|f-c_S|^2)\mid S].
$$
The integrated error on failure there costs at most $2 E[1_{G^c}|f|^2]+8 E[q(S)|f|^2]+8E[1_G|f-c_S|^2]$. On $q>1/2$ the zero predictor costs at most $2 E[q(S)|f|^2]$. Combining (3) and (4) proves (1) for invariant $f$. The gauge-orthogonal part has squared norm bounded by $d(f)$ since the transfer kills it. The residual projection off $S$ is contractive, proving (1) in general. This is a statement about the optimal conditional mean, regardless of how hard it is to compute the auxiliary predictor.

The allowed holes can be concentrated inside a region or spread arbitrarily far apart on the grid. At growing physical volume on the stated exponential schedule they occupy a vanishing fraction. In particular the proof pays $K$ inside the exponential in (1). The signed covariance issue for positive density in [BP109 (5)–(6)](bochner109.md) remains. Nor would deleting a positive fraction alone prove a gap, as its scalar control shows.
