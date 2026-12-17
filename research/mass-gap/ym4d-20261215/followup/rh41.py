"""RH41. Ideal aligned staples only. mpmath 1.3.0, 60 decimal digits."""
import mpmath as mp

mp.mp.dps = 60
for degree in (1,2,5,12):
    exact = mp.exp(-mp.mpf(degree*(degree+2))/12)
    error = []
    for m in (256,1024,4096):
        x = 6*m
        ratio = mp.besseli(degree+1,x)/mp.besseli(1,x)
        bound = mp.fprod(mp.mpf(2*x)/(2*x+2*j+1) for j in range(1,degree+1))
        assert 0 < ratio < bound < 1
        error.append(abs(ratio**m - exact))
    assert min(error) > 0 and all(b < a/2 for a,b in zip(error,error[1:]))
    print("degree",degree,"errors",*[mp.nstr(e,9) for e in error])
    if degree==2:
        wrong = mp.exp(-mp.mpf(degree*(degree+2))/6)
        assert abs(ratio**m-wrong) > 100*error[-1]
        print("wrong heat time error",mp.nstr(abs(ratio**m-wrong),9))
