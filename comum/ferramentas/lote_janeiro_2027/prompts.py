import e1,e2,e3,e4,re
A={**e1.E,**e2.E,**e3.E,**e4.E}
if __name__=='__main__':
  for n,E in A.items():
    for w in 'BM':
        print(f'== {n} {w}'); print('\n\n'.join(t+' '+l.replace('*','') for q,t,l,*_ in E['falas'] if q==w))
