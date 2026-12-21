import os,re
g=os.getenv;d=g('MAKEFUN_INPUT_DIR','/input');o=g('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(d)[0]
open(o+'/'+f[:-3]+'.out','w').write(str(sum(map(int,re.findall(rb'took=(\d{1,30})ms',open(d+'/'+f,'rb').read())))))
