from os import environ as e
open(e["MAKEFUN_OUTPUT_DIR"]+"/entry.txt","w").write("print((f:=lambda x:[v for i in x for v in(f(i)if isinstance(i,(list,tuple))else[i])])([1,[2,(3,4)],5]))")
