# TB105. A uniform obstruction for the pointwise column comparison

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working proof for the ordinary Wilson SU(2) column of [TC105 §1](tensor105.md) and the longer pointwise test of PX105. Independent verification open. No empirical or framework input.

For **every fixed integer length** $l\ge1$ the supremum of the conditional column log cross ratio, divided by $\beta$, has lower limit at least $1/2000$ as $\beta\to\infty$. Length is chosen before taking the limit. Thus optimizing the leading exponent over fixed lengths cannot remove the exponential cost of this particular worst-case cross-ratio method. This is neither a lower bound on maximal correlation under the actual environment law nor evidence for a slow Wilson sector.

Use one spatial edge at every time, side $n\ge8$ and the entire remaining path pinned as in TC105. Keep the temporal rails at the identity. In an orthonormal basis $e_0,e_1,e_2,e_3$ of quaternion space let $m_i$ cycle through
$$
 \tfrac12(e_1,-e_1,e_2,-e_2,e_3,-e_3)
$$
as a six-term list. Prescribe the unscaled linear field $A_i=2m_i-m_{i-1}-m_{i+1}$ at times $1\le i<l$. Its norm is at most $2$. This is realizable by the four spatial staples of that link. Set the transverse edges to identity. The four opposite parallel edges are distinct, each giving one freely chosen unit quaternion as a coefficient. Two may cancel, and two may sum to $A_i$ by taking $A_i/2$ plus or minus a perpendicular vector of length $\sqrt{1-|A_i|^2/4}$. Only finitely many exterior links are specified. The kernel is continuous in these pins, and their open neighborhoods have positive stationary probability by strict positivity of the finite-cutoff density. Thus the same supremum bound holds for the essential supremum. No lower bound uniform in $\beta$ on the neighborhood probability is used.

Define $K_l$ by integrating the exponential of $\beta$ times
$$
 S(x)=\sum_{i=0}^{l-1}x_i\cdot x_{i+1}+\sum_{i=1}^{l-1} A_i\cdot x_i
$$
against probability Haar on the interior spins. Any extra endpoint factors cancel. Set $z_i=x_i-m_i$. Up to a constant and separate endpoint terms,
$$
 S(x)=-\tfrac12\sum_{i=0}^{l-1}|z_{i+1}-z_i|^2=-E(z).
$$
Indeed expanding the discrete gradient gives an interior linear coefficient $2m_i-m_{i-1}-m_{i+1}$ and the unit norms fix all pure squared terms. Use endpoints $x_i^\pm=m_i\pm(\sqrt3/2)e_0$ at $i=0,l$. Equal signs admit constant $z_i$ and zero cost. Opposite signs force
$$
                            E(z)\ge1/4000 .                         \tag{1}
$$

For $l<5$ use Cauchy on the whole path, giving $E\ge3/(2l)$. Otherwise suppose $E<1/4000$. Around each index $i$ choose six consecutive indices in the path including $i$. Each such $j$ satisfies $|z_i-z_j|\le\sqrt{10E}<1/20$. Since $|z_j+m_j|=1$ and $|z_i|\le3/2$,
$$
 \left||z_i|^2+2z_i\cdot m_j-3/4\right|
 \le (|z_i|+|z_j|+2|m_j|)|z_i-z_j|<1/5 .
$$
Both signs of every transverse axis occur among those $m_j$. Adding and subtracting the paired expressions gives $|z_i|^2>3/4-1/5$ and $|z_i\cdot e_a|<1/5$ for $a=1,2,3$. Hence $|z_i\cdot e_0|^2>43/100$. Adjacent values cannot change sign, contradicting the endpoints.

At fixed length the normalized log integral tends to the maximum score by compactness, continuity and positive Haar mass on every open neighborhood. Apply this to both equal-sign and both crossed kernels. The endpoint terms cancel and (1) gives
$$
 \lim_{\beta\to\infty}\beta^{-1}\log
 \frac{K_l(x_0^+,x_l^+)K_l(x_0^-,x_l^-)}
      {K_l(x_0^+,x_l^-)K_l(x_0^-,x_l^+)}
 \ \ge\ 1/2000 .
$$
The [exact replay](tensor105barrier.py) checks the summation by parts, the six phases and the rational margins. A growing length, integrated exterior cost, typical-field comparison or a different operator argument needs separate analysis. No physical edge, matched continuum construction or vacuum statement follows.

**Growing-length check.** At these same pins restrict each of the $2(l-1)$ interior spins in the two direct integrals to the angular cap of radius $(1+\beta)^{-1}$ about its maximizing value. By [PX105 §3](period105extra.md) each costs at most $\log16+3\log(1+\beta)$ in negative log mass. Changing one such spin loses at most four in the exponent by the field bound two and its two neighbors. Bound the crossed integrals by their maxima. The log ratio is at least
$$
       \beta/2000-2(l-1)[4+\log16+3\log(1+\beta)].
$$
Thus the lower limit also holds along $l=o(\beta/\log\beta)$. No estimate on longer conditional paths is used.
