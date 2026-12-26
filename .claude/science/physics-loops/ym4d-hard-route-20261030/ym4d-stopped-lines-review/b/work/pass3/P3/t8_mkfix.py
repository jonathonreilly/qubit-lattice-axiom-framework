# writes t8_mc2.c = t8_mc.c with the interior frames attached to the top wall before each measurement (gauge transformation, exact)
s=open("work/pass3/P3/t8_mc.c",encoding="utf-8").read()
a="   if(bl<0)continue; double S0"
assert s.count(a)==1
s=s.replace(a,"""   for(int t=SS-1;t>=1;t--){ static Q G[SS*SS*SS]; for(int x=0;x<V;x++)G[x]=inv(U[t][x][0]);
     for(int x=0;x<V;x++){ U[t][x][0]=mul(G[x],U[t][x][0]); U[t-1][x][0]=mul(U[t-1][x][0],inv(G[x])); for(int m=1;m<4;m++)U[t][x][m]=mul(mul(G[x],U[t][x][m]),inv(G[up[x][m]])); } }
   if(bl<0)continue; double S0""")
open("work/pass3/P3/t8_mc2.c","w",encoding="utf-8").write(s)
