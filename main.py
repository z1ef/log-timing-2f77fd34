import glob,re
p,=glob.glob('/input/*');open(f'/output/{p[7:-3]}.out','w').write(f'{sum(map(int,re.findall(r'took=(\d+)ms',open(p).read())))}\n')
