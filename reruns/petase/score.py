import csv,sys
def score(truth,screen):
    T={r['name']:r for r in csv.DictReader(open(truth),delimiter='\t')}
    S={r['rep_id']:r for r in csv.DictReader(open(screen),delimiter='\t')}
    tp=fn=tn=fp=0
    for n,t in T.items():
        f=S.get(n,{}).get('chimera_suspect')=='yes'
        if t['expected']=='positive': tp+=f; fn+=not f
        else: fp+=f; tn+=not f
    return tp,tp+fn,tn,tn+fp
for d in sys.argv[1:]:
    for P in ('easy','hard'):
        tp,np_,tn,nn=score(f'{d}/{P}_truth.tsv',f'{d}/{P}_screen.tsv')
        print(f'{d}\t{P}\tsens {tp}/{np_} = {tp/np_:.0%}\tspec {tn}/{nn} = {tn/nn:.0%}')
