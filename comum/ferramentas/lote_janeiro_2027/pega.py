import json,glob,re,urllib.request,os,sys
ids='''51_H RtmfUvLO0hGAPq3vIJhJ nDN25yL9aBlbyuIRqKRb
62_B 5kJLVJqnDqzWDsaHxy0D e82NGBztVBSjIfd5wELj
62_M wKhDxgl1oAdJpZRAo1tG ieSb6ORo8GX4n41F8QJi
63_B aW8qm4p6FiiOpGuI44Of PDaL44yzjbxdU5AkkG3b
63_M 8mgQ8ARGCfc759z7RCkb EOZmkCOzHrbvC3fbFlYL
64_B nMR8mxLF2ZjqpQXvyasH 54198VlbcjGOKWrCcRrC
64_M 4UTWcHHJcTLg4ywX46IK Tc0BgZtpBwe1tQ4I3wWW
65_B rs0CLqrdWV1Nlk961vF7 qhl11v5NtUoj1FEBIna6
65_M H6eiwdZy0aCzjVmGJvYH Imt9NMQrOcan9nxDPMud
66_B cleKXaMdDMwqs9VHAboY nRvV699c4E3dK3cSKIdA
66_M nqVqyAQrrmHhcZD9KUtb FWwciwuWR9NQUgaBVnjp
67_B mGcCYZ7Vd6GOnV39jgsB 20GZWOE6rzuJm1irTewO
67_M 4hI48Imix6oICc5KsSqJ rtGGW8F5ix70t5E6DvaS
68_B KC2Rq600LVlBd3J3xa1P Pyrek4IGJi4Kt09DhmSu
68_M 6pGWC4aKTT0ewHmPfr1Z 1scZGGTCS2lfdfUhr7kC
69_B cgtYt5jJa0Wjs7mE6RW5 EPqOTYz7CP6a0rvfkBmC
69_M OvDAbTWpcBJ2vZb2aadW FeroWc8MVD5Kw0cC48r1
70_B hfhZEvhsVEnSteZFZcOW QY1TZdVyWsnVVZ74ldI4
70_M iaHk45IvOiPn9dNSgQfH IlxZFUGT1y0GVicQkFOh
C07_S Ny6DWX0lUYaaEBFErmjl btwBj3jUH1HoQN5Argww
C08_S ELXTA2LrJ6l8lSBdy1Vd dY4IR2SWq663lUAOyWr4
C09_S 3g91c5JfIj2I00tMnvTE W24xmL3yyucnMrhlBk4i
T06_S EStjCXO4GhknDszSgh5x 8cSivysgjKa6S6KrrITb
T07_S 77qZLhgD4rANOv6LAbgK 1FkjCygS54hZqpP8eSUT'''
N={}
for l in ids.split('\n'):
    k,a,b=l.split(); N[a]=k+'_1'; N[b]=k+'_2'
W=json.load(open('/home/user/jan/voz/W3.json')) if os.path.exists('/home/user/jan/voz/W3.json') else {}
for f in sys.argv[1:]:
    d=json.load(open(f)); print(d['status_counts'],d['failures'])
    for m in d.get('media',[]):
        s=re.search(r'content_generation/([^/]+)/',m['url'])[1]; k=N[s]
        W[k]=[(w['text'],w['start'],w['end']) for w in m['words'] if not w['text'].startswith('[')]
        o=f'/home/user/jan/voz/{k}.mp3'
        if not os.path.exists(o): open(o,'wb').write(urllib.request.urlopen(m['url']).read())
json.dump(W,open('/home/user/jan/voz/W3.json','w'),ensure_ascii=False)
print(len(W),sorted(set(N.values())-set(W)))
