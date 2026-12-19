# LR97a. A signed one-link read without estimating logarithms

19 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-period97. Same-family author argument on the supplied Wilson measure. No independent check or physical rate.

Use [PE97a (3)–(4)](period97a.md), $N=3s^3$, $A=12\beta s^3$. Draw the ordinary outer opposite pair $(X,Z)$ on the $2b$ circle. In each of the two experiments $(l,x,z)=(2b,X,X),(b,X,Z)$ keep a common link order. Write $W_j$ for the unnormalized shifted Wilson integrand of length $l$ with the first $j$ links of row zero replaced by the corresponding entries of $x$ in the outgoing step and $z$ in the incoming step, with temporal links retained. The original variables still have probability Haar integration. Then $\int W_N/\int W_0=k_l(x,z)$ by directly integrating the opened arc.

Put $V_j=\log W_j-\log W_{j-1}$. Compute this **directly as a signed plaquette sum**. One new link meets four spatial half plaquettes and one temporal plaquette per step, giving $|V_j|\le12\beta$ in total. For $t\in[0,1]$ let $P_{j,t}$ have density proportional to $W_{j-1}^{1-t}W_j^t$. Differentiating the log integral, permitted by boundedness, gives
$$
 \log k_l(x,z)=\sum_{j=1}^N\int_0^1 E_{P_{j,t}} V_j\,dt.
$$
Draw one independent uniform link index and one independent uniform $t$, shared between the experiments. Conditional on those and the outer pair, draw one independent history per experiment from its own $P_{j,t}$. Return $N(V_j^{\rm long}-V_j^{\rm short})$. Its expectation is $J_b$ and its absolute value is at most $24\beta N$. This preserves the outer unmodified marginal throughout. The inner laws change. In fact
$$
 \log\frac{\int W_j}{\int W_{j-1}}-E_{P_{j,0}}V_j
   =\int_0^1 (1-t)\operatorname{Var}_{P_{j,t}} V_j\,dt .
$$
Thus the direct signed read with frozen inner laws misses a term of definite sign on each arm. Equal cancellation across arms needs proof. This rules out the frozen replacement as a general identity.

**Cost.** The inner interpolated integrand is still between $e^{-l A}$ and one. Under PE97a's exact primitives the trial costs three exact draws, at most $2 e^{2b A}+e^{b A}$ full Haar proposals in mean and $O(bs^3)$ work per proposal. Alternatively, given exact draws from the preceding partial law $P_{j,0}$, accept with probability $\exp[t(V_j-12\beta)]$ at mean draw cost at most $e^{24\beta}$. This latter estimate does not supply the preceding law.

Choosing a uniform entry of the two finite lists first and multiplying by $2K$ gives the PE97a sum $L_K$. The signed mean per link before that multiplier is $L_K/(2KN)$. With $K$ as in (3), a GA30 allowance $L^{\delta+o(1)}$ therefore asks for a mean of order at most $L^{\delta+o(1)}/(KN)$. The deterministic range gives a sufficient independent trial count $(48\beta KN)^2/(\eta\epsilon^2)$ for absolute error $\epsilon$ on $L_K$ at failure probability $\eta$. For the least prescribed $K=O(1+\beta N)$ and $\epsilon=L^\delta$, the sufficient count is $O((1+\beta N)^4 L^{-2\delta}/\eta)$ rounded up, even before charging each draw. This is an upper bound on sampling cost under the stated primitives. It gives no lower complexity bound. An error per link bounded only by a fixed positive constant cannot supply the desired estimate by summing absolute errors.

[Control](localratio97a.py) and [output](LOCALRATIO97A.txt) enumerate 256 two-link loops with a spatial interaction in rational arithmetic and compare a signed two-state interpolation to its exact log partition difference by midpoint quadrature. Both frozen replacements fail. The quadrature tolerance is diagnostic.
