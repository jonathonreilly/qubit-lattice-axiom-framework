# CO133. A bounded report for the exact nonnegative integrand

21 December 2026 UTC. Working addendum to [the score comparison](score133.md) and [CA133 (1)](cap133.md). Use the same pure Wilson SU(2) laws, full prefixes, Perron normalizations and Haar convention. No positivity of a single sampled score is assumed.

## 1. What is sampled

Fix the comparison and its true $Q$ prefix. For the two positive forecasts $f,h$ of the next link, draw $U$ from $M=(f+h)/2$. At that link put $x=\log(f(U)/h(U))$. At fixed prefix and $U$, assume independent calls to the bounded four-completion report $Y$ of [the score comparison](score133.md), with
$$
                E Y=x,\qquad |Y|\le B=24\beta .
$$
Use the same transformed pins in every call and fresh interpolation and completion randomness. Do not average over a new $U$ between calls. Write $L(z)=1/(1+e^{-z})$.

There is an exact report of modulus at most $B^2$ with mean $D(f\Vert h)$ and expected cost at most $2+9e\lceil1+B\rceil^2$ score calls, conditional on the prefix. Indeed
$$
 w(x)=\int_0^1 2a\,\frac{e^{ax}}{1+e^x}\,da
 =\frac{2(e^x x-e^x+1)}{(1+e^x)x^2},\qquad w(0)=1/2,
 \qquad E_M[w(x)x^2]=D(f\Vert h).
 \tag{1}
$$
For the last equality multiply by $M$, obtaining $fx-f+h$ pointwise. Draw a bit $I$ of probability $w(x)$ by the construction below, then take two further independent calls $Y_1,Y_2$ and report $IY_1Y_2$. Its conditional mean given the prefix and link is the nonnegative integrand in (1). The report itself can have either sign. Under a uniform choice among the $3N=9V$ comparisons of CA133 its mean lies between $g/(9V)$ and $g/(3V)$. No growing comparison factor or angular truncation enters these bounds.

## 2. A logistic bit using only the bounded report

Set $n_*=\lceil1+B\rceil$. For any $|c|\le1$ first produce a bit of probability $L(cx/n_*)$. Propose a fair sign $\sigma$ and an independent Poisson count of mean one. In each trial up to that count draw a fresh $Y$ and pass independently with conditional probability $(1+\sigma cY/n_*)/2$. Accept the sign if all trials pass, including an empty set. Otherwise restart. The acceptance probability given $\sigma$ is
$$
                    \exp[(-1+\sigma cx/n_*)/2]
$$
by the Poisson generating function. It is at least $e^{-1}$, and the accepted sign is positive with the required probability. Even if every trial is performed, the expected number of calls is at most $e$ by the restart equation.

Start a nearest-neighbor walk at zero and stop on reaching $\pm n_*$. Use this bit independently at each step, stepping up on success. The probability of the upper endpoint is $L(cx)$, and the expected step count is at most $n_*^2$. For detail put $p=L(cx/n_*)$. The mean duration is finite since any $2n_*$ successive up steps force absorption. For $p\ne1/2$, the function $((1-p)/p)^j$ of the current position $j$ is harmonic. Its two boundary values give the stated probability. Summing the mean drift up to absorption gives the mean duration
$$
                  n_*\tanh(cx/2)/\tanh(cx/(2n_*))\le n_*^2
$$
by concavity of $\tanh$ on the positive axis and oddness. At zero drift use symmetry and the squared position minus elapsed time. Fresh randomness at each reached step gives a cost at most $e n_*^2$ calls per logistic bit.

## 3. A random threshold

Draw $a$ with density $2a$ on $[0,1]$. First produce a bit with probability
$$
 P(a)=\frac{e^{ax}-1}{e^x-1},\qquad P(a)=a\ \text{at }x=0 .
$$
The endpoint values are zero and one. For $0<a\le1/2$ continue at $2a$ with probability $L(-ax)$ and otherwise return zero. For $1/2<a<1$ continue at $2a-1$ with probability $L((1-a)x)$ and otherwise return one. Substitution gives both recursions for $P$. At fixed $x$ each continuation probability is strictly below one uniformly in $a$, so the procedure terminates and the bounded solution is unique.

For the cost, one half of the interval has continuation probability at most $1/2$ and the other at most one. Each branch of the doubling map sends uniform probability on its half to uniform probability on $[0,1]$. Hence a density bounded by $C$ becomes an unnormalized surviving density bounded by $3C/4$. The probability of reaching step $k+1$ is at most $2(3/4)^k$. This gives at most eight logistic bits in expectation.

Use one further independent bit of probability $L(x)$ if the result was one, $L(-x)$ otherwise. Its success probability at fixed $a$ is
$$
              P(a)L(x)+(1-P(a))L(-x)=e^{ax}/(1+e^x).
$$
Averaging gives the required $w(x)$ and proves the call bound. All coins use ideal independent randomness. The count excludes the initial history and mixture draw. Each score call still needs normalized conditional draws, potentially with exponential proposal cost. The bounded report does not supply a positive physical decay rate, a feasible sampler or a bound on the spatial limit.

[Finite checks](coin133.py) test both recursions, the final mixture, walk absorption and duration, and the integrated entropy identity. No statistical premise or independent certification.
