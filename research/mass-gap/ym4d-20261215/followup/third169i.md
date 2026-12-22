# TC169i. The third angular moment propagates at its own order

22 December 2026 UTC. OpenAI Codex. Working argument in both Wilson frames of [DC167i](corner167i.md) and [PS167i](projection167i.md), at every $\beta>0$. This uses [AT169i §2](transport169i.md), including the corrected [TM168i (2)–(3)](triangle168i.md), and the two end tests of [ES168i §1](split168i.md). There is a moment which avoids returning to the first angular trace between turns.

## 1. Two inequalities

At side $m\ge4$ in frame $h=1,\sqrt2$, let $i+1$ denote the next square, in the other frame at side $jm$, $j=1,2$ respectively. Its Euclidean length is $\sqrt2$ times the present one. Use spectator product $B$, $b=\log(1+\beta)$ and
$$
 H_i=m A_h(2m),\quad P_i=P_h(m,m),\quad
 L_i=\frac1B\log\sup_{s,l,t}\|C_{slt}\|_3 .
$$
Here $C$ is the positive angular kernel of [AT168i §1](angular168i.md) **divided** by $e^{Bm^2 f_h}$. The norm is Schatten, so $3L_i$ uses the log of the third trace, with three bulks removed. Then
$$
 \boxed{ L_{i+1}\le L_i+P_i/6+Cb,\qquad
                         10H_i\le6L_i+P_i+Cb .}                       \tag{1}
$$
The same $L_i$ appears at both ends of the first inequality. Also $L_i\le Q_i$ by the trace bound. In particular there is no factor growing with the number of angular turns on the initial $L$ in (1).

For the first assertion condition on the center pin as in AT169i. Write $C$ for the southern input, $G=\Phi(I)$ and $X=\Phi(C)$ at that pin. The full next kernel is the probability average of $X$. For any unit vector $w$ the functional $Y\mapsto\langle w,\Phi(Y)w\rangle$ is positive and normal by the triangle formula. Hölder on the spectral measure of $C$ gives
$$
 \langle w,Xw\rangle^3
     \le \langle w,Gw\rangle\,\langle w,\Phi(C^{3/2})w\rangle^2 .
$$
Sum on an eigenbasis of $X$ and use Cauchy and scalar Jensen on the diagonal entries of the positive operators. This gives
$$
 \operatorname{Tr} X^3
 \le \|G\|_2\,\|\Phi(C^{3/2})\|_4^2
 \le e^{B(P_i/2+Cb)}\|C\|_3^3 .                                     \tag{2}
$$
In the last step use AT169i (2)–(3) and $\|C^{3/2}\|_2^2=\operatorname{Tr} C^3$. All terms are finite since $C$ is positive trace class and $G$ is the scaled hypotenuse Gram operator. The diagonal bound works on finite subsets before summing. Take cube roots before integrating the center pin and then take the supremum. This proves the first assertion without a complex interpolation constant.

## 2. The cylinder test

Use $d$ independent copies, allowing joint real end vectors as in ES. Keep the two pins per end per copy conditioned. With the ES normalization, an end matrix $W$ on the two length-$m$ arcs has second norm $w$. Split its singular values above and at or below $w e^{-dBs/2}$, for any real $s$. On a zero section use two zero matrices. Use the original $w$ to majorize either section norm. The split is measurable by spectral calculus.

In the pairing with the upper parts at both ends, the rank at each end is at most $e^{dBs}$. For a nonzero normalized section each column factor $U$ of the singular square-root splitting of PS §3 has $\|U\|_4=1$. At the duplicated pins used for its triangle, the squared row factor in PS §2, after division by the bulk of $d$ squares, costs at most
$$
 \operatorname{Tr}(C^{(d)} UU^*)\le
     \|C^{(d)}\|_3\|UU^*\|_{3/2}\le e^{dB(L_i+s/6)}.                  \tag{3}
$$
Indeed $C^{(d)}$ is a tensor product, with possibly different pins, and $UU^*$ has second norm one. This also holds on the other triangle with its own duplicated pins. Thus the PS matrix, divided by its bulk, has first norm at most the right side of (3), and fourth norm at most $e^{CdBb}$ by PS (4). Its squared second norm is at most $e^{dB(2L_i/3+s/9+Cb)}$. Cauchy between the two squares gives this same bound per product of original section norms after both bulks are removed.

For the two lower parts the operator norms on the two short legs multiply, giving $e^{dB(P_i-s)}$ by the open-square second norm. Integrating the original section norms costs at most one per end for a full unit vector. The positive full transfer quadratic form on the sum of upper and lower vectors is bounded by twice the sum of its two diagonal terms. Apply this **before** conditioning. Taking its supremum gives
$$
 H_i\le \max(P_i-s,2L_i/3+s/9)+Cb+\log(4)/(dB).
$$
Choose $s=(9P_i-6L_i)/10$ and let $d\to\infty$. If the threshold leaves the upper part empty its bound remains true. This proves (1).

The powers in (2) are fixed by the trace of a cube, Cauchy with $G$ in second norm and a fourth norm on the remaining image. A second trace at that step would no longer use the same moment of $C$. See [the two-frame limit](paired169i.md) for the consequence for the full heat.
