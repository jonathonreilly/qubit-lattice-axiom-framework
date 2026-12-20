# A surviving relative gauge on an unobserved column

20 December 2026 UTC. OpenAI Codex. Working argument on the actual ordinary finite Wilson circle. Independent verification open. This tests the logarithm in [the hidden replacement bound](hidden117i.md) b909b79. It concerns raw rows given raw noisy readings. A gauge-invariant mass gap would not forbid this example.

Use (1) there, with $w\ge1$, $d=w+1$, time period $2d$, spatial side even and at least eight, spatial volume $V$. Each link observed on either open arc has its value replaced by fresh Haar independently with probability $0<\epsilon<1$. Keep the flags hidden. Let $Y=(B,B')$ and
$$
          q=\epsilon^{6w+2}(1-\epsilon)^{2d}.
$$
There is an absolute finite $C$ such that for every $\beta>0$,
$$
 \boxed{\displaystyle
 \frac{I(A;D\mid Y)}{V}
 \ \ge\ \frac12\left\{
      q\left[\tfrac32\log(1+\beta/d^2)-C\right]-h_2(q)\right\}.}     \tag{1}
$$
Here $h_2$ is binary entropy in nats. In particular even for any fixed positive probability in the small range of the upper bound, a finite upper independent of $\beta$ is false at every fixed width. The two bounds give order $\log\beta$ there uniformly in spatial size. The exponential constants in width need not agree. With the full flags given, the same lower holds without the binary entropy subtraction, by averaging over flags.

## Proof

Take a perfect matching of spatial edges in one direction, using the positive edges from even first coordinates. For one such $e=(v,v')$ impose the following event on flags.

* All six incident spatial links at $v$ are replaced at each time $1,\ldots,d-1$.
* At $v$ the time links from $-1$ to $0$ and from $d$ to $d+1$ are replaced.
* All time links along the two columns at $v,v'$ from time zero to time $d$ are read correctly.

Its probability is $q$ and it is independent of the underlying Wilson history. Given the event, all the displays, and the earlier **matching** links of $A$ in any fixed order, $A_e$ is Haar. Indeed condition first on the flags. Fix the time links in the column at $v$ from zero through $d$ to identity by transport along this open tree. In these coordinates the original time links of the tree are independent Haar, independent of the gauged remaining links. This follows also by changing variables at fixed tree values and using Haar invariance and invariance of the action. The gauged law has a simultaneous vertex rotation at the entire tree. In original coordinates it fixes its time links, with arbitrary rotation at the first vertex transported to each later one. No other correct display is touched, since all other incident readings there were replaced. The replacement values are independent and the earlier matching links are disjoint. The rotation acts by arbitrary left translation on $A_e$. Integrate it over Haar and then drop the unspecified flags.

On the same event, $D_e$ and $Y$ give an estimator $\widehat A_e$ by transporting the last link back along the two observed time columns. By telescoping one plaquette at a time and using the isometry of quaternion products,
$$
       E[|A_e-\widehat A_e|^2\mid\text{event}]
                   \le 2d\sum_{p\ \text{on the ribbon}} E h_p
                   \le 6(\log 2)d^2/\beta .                       \tag{2}
$$
The ordinary moment in the last step follows by halving the coupling of one time face. The one-link convolution is then at most $2^{3/2}$ times the original in positive order by [KT27.1–2](decoded27.md). Tensoring, gauge projection and trace Hölder as in the previous note give $E e^{\beta h_p/2}\le 2^{3/2}$. Apply Jensen. No estimate conditional on a hostile display has been made.

Use $s=\beta/d^2$ and trial density $e^{-s|a-\widehat A_e|^2/2}/c_s$ against probability Haar, in the prediction from $Y,D$ and the preceding matching links. The integral $c_s\le C_0(1+s)^{-3/2}$ follows by integrating the Haar deficit density $(2/\pi)\sqrt{h(2-h)}$ on $[0,2]$. The log score lower bounds the information on the event by $\tfrac32\log(1+s)-C$ using the Haar starting law and (2), for instance $C=\log C_0+3\log2$ with $C_0\ge1$ large enough. Without disclosing the event the loss per term is at most $h_2(q)$ by the chain rule. With all flags given from the start, average the same bound on the event and use nonnegativity elsewhere. Restrict $A$ to the matching and sum the $V/2$ chain terms. No independence of the events for different edges is needed.

At zero replacement probability the column event has zero probability. Without conditioning on the displays the two endpoint frames cannot be transported by this estimator. In particular (1) is neither an unconditional heat lower nor a construction of a physical zero-energy excitation.
