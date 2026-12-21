import os,re
e=os.getenv;d=e('MAKEFUN_INPUT_DIR','/input');o=e('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(d)[0]
open(o+'/'+f[:-2]+'out','w').write(str(sum(map(int,re.findall(rb'took=(\d{1,30})ms',open(d+'/'+f,'rb').read())))))
