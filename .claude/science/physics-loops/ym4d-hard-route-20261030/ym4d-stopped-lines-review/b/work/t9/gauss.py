import importlib.util,sys
sys.dont_write_bytecode=True
p=sys.argv[1]
spec=importlib.util.spec_from_file_location("gauge_trace",p); g=importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
for s in (2,3,4,5,6,8,10,12,16): 
    r=g.evaluate(s,s); print(s,"%.8f %.8f"%(r["F"],r["U1"]))
