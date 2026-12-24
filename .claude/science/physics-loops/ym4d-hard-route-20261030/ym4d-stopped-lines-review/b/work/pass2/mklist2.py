# lists R36.. for fresh readers: the notes that only I have read, in the first pass
import io
inv=[l.rstrip("\n").split("\t") for l in io.open("work/pass2/inventory.tsv",encoding="utf-8")]
by={}
for x in inv:
    if len(x)>4 and x[3].isdigit() and int(x[3])>0: by.setdefault(x[0],[]).append(x)
first=[1997,2015,2028,2029,2031,2033,2037,2040,2048,2052,2055,2061,2063,2079,2081,2084,2085,2086,2087,2088,2089,2099,2110,2127,2140,2142,2143,2145,2152,2154,2155,2188,2189,2191,2192,2193,2196,2198,2211,2214,2222,2236,2252,2257,2259,2261,2262,2269,2270,2271,2276,2277,2281,2283,2288,2290,2292,2293,2294,2297,2298,2309,2312,2313,2314,2317,2319,2322,2331,2335,2336,2337,2340,2349,2350,2351,2358,2410,2411,2423,2425,2427,2431,2437]
tot=0
for r in first:
    for x in by.get(str(r),[]):
        print(r,x[2],x[3],x[4]); tot+=int(x[4])
print("total",tot)
