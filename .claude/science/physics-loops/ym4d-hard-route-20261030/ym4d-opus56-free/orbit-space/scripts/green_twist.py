from math import cos, pi
# G_L = L^-3 sum 1/(2 sum(1-cos k')), k'_1 periodic, k'_2,k'_3 antiperiodic, L odd (field T)
def G(L):
    a=[2-2*cos(2*pi*n/L) for n in range(L)]; b=[2-2*cos(2*pi*(n+0.5)/L) for n in range(L)]
    s=0.0
    for y in b:
        for z in b:
            t=y+z
            for x in a: s+=1/(x+t)
    return s/L**3
for L in (3,5,7,9,11,15,21,31,51,101,151): print(L,round(G(L),6),"6G=",round(6*G(L),5))
print("Watson G_inf = 0.2527310098, 6G_inf=",6*0.2527310098)
