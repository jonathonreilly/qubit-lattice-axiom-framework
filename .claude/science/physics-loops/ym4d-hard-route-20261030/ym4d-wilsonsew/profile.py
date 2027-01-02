# Per-level Gaussian profiles in the transported frame (guide): for the slab of height D, side n:
#   cjj(t) = beta*E|a_j(x,t)|^2 / 3      (one colour component, transverse link, level t)
#   css(t) = same for the s-link
#   sg(t)  = 8*sum_{j!=s} C[(a_s(x)+a_j(x+s)-a_s(x+j)), a_j(x)]_t   (seagull density: T2 = D*sum_t c(t)^2 sg(t))
import sys, itertools, numpy as np
def prof(d, n, Ds=3):
    s = 0; m = Ds*(d-1)+1; itau = m-1
    idx = lambda mu, t: (t-1)*Ds+mu
    ks = 2*np.pi*np.arange(n)/n; B = n
    cjj = np.zeros(d); css = np.zeros(d); sg = np.zeros(d); ctt = 0.0
    for pre in itertools.product(range(n), repeat=Ds-1):
        p = [np.full(B, ks[i]) for i in pre] + [ks]
        e = [np.exp(1j*pp) for pp in p]; rows = []
        for t in range(d):
            for mu in range(Ds):
                L = np.zeros((B, m), complex)
                if t >= 1: L[:, idx(mu, t)] += 1
                if t+1 <= d-1: L[:, idx(mu, t+1)] -= 1
                else: L[:, itau] -= (1-e[mu])
                rows.append(L)
        for t in range(1, d):
            for mu in range(Ds):
                for nu in range(mu+1, Ds):
                    L = np.zeros((B, m), complex); L[:, idx(mu, t)] += (1-e[nu]); L[:, idx(nu, t)] -= (1-e[mu]); rows.append(L)
        Lm = np.stack(rows, axis=1); K = np.conj(np.swapaxes(Lm, 1, 2)) @ Lm
        zero = np.ones(B, bool)
        for pp in p: zero &= (np.abs(np.sin(pp/2)) < 1e-12)
        K[zero, itau, itau] = 1.0
        C = np.linalg.inv(K)
        for t in range(1, d):
            j = 1
            cjj[t] += C[:, idx(j, t), idx(j, t)].real.sum(); css[t] += C[:, idx(s, t), idx(s, t)].real.sum()
            for j in range(Ds):
                if j == s: continue
                sg[t] += 8*(((1-e[j])*C[:, idx(s, t), idx(j, t)] + e[s]*C[:, idx(j, t), idx(j, t)]).real).sum()
        # level-D pure gauge link a_j(x,D) = tau_x - tau_{x+j}
        ctt += (np.abs(1-e[1])**2*C[:, itau, itau].real)[~zero].sum()
    v = n**Ds
    return cjj/v, css/v, sg/v, ctt/v
if __name__ == '__main__':
    d = int(sys.argv[1]); n = int(sys.argv[2])
    cjj, css, sg, ctt = prof(d, n)
    print('D=%d n=%d   level-D pure-gauge link: %.4f' % (d, n, ctt))
    for t in range(1, d): print(' t=%2d  cjj=%.4f  css=%.4f  seagull density sg=%.4f  sg/t=%.4f' % (t, cjj[t], css[t], sg[t], sg[t]/t))
