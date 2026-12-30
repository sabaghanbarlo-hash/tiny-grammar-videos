import json,os
HOST='Mika'; NARRATOR='en-US-AvaMultilingualNeural'; NATIVE='ja-JP-NanamiNeural'; FRIEND_VOICE='ja-JP-KeitaNeural'
def c(t,s='',col='white',at=0,size=76): return dict(t=t,s=s,c=col,at=at,size=size)
def B(scene,say,rows,**k): return dict(scene=scene,say=say,rows=rows,**k)
def e(x): return ('e',x)
def n(x,cap=None): return ('n',x,cap or x)
def intro(say,rows): return B('intro',say,rows,wave=True)
def outro(text): return B('intro',[e(text),n('またね！')],[[c('またね！','mata ne · see you!','yellow',1,110)]],wave=True,expr='joy')
def quiz(q,hint,ans,romaji):
    return B('class',[e(q),('pause','4'),n(ans.replace(' ',''))],[[c(hint,'Your turn!')],[c(ans,romaji,'green',2,76)]],expr='thinking')
def dialogue(lid):
    d=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'dialogue.json'),encoding='utf-8'))[lid]
    out=[B('street',[e('Now listen to it in a real conversation.')],[[c('かいわ','kaiwa · conversation','yellow',0,100)]],friend='Alex')]
    for i in range(0,len(d),2):
        g=d[i:i+2]
        out.append(B('street',[('n' if x['who']=='Mika' else 'f',x['ja'].replace(' ','')) for x in g],
          [[c(x['ja'],x['romaji']+'\n'+x['en'],'green' if x['who']=='Mika' else 'blue',j,52)] for j,x in enumerate(g)],friend='Alex'))
    return out

COL=dict(g='green',b='blue',o='orange',p='pink',y='yellow',w='white')
def x(scene,say,rows,**k):
    s=[]
    for part in say.split('|'):
        w,t=part.split(' ',1)
        s.append(('pause',t) if w=='p' else (w,t.replace(' ',''),t) if w in 'nf' else (w,t))
    nat=[i for i,p in enumerate(s) if p[0] in ('n','f')] or [0]
    out=[];j=0
    for row in rows.split('/'):
        cs=row.split('|'); size={1:80,2:66}.get(len(cs),56); r=[]
        for chip in cs:
            t,sub,col=chip.split('~'); r.append(c(t,sub.replace(';','\n'),COL[col],nat[min(j,len(nat)-1)],size)); j+=1
        out.append(r)
    return B(scene,s,out,**k)
def cl(say,rows,**k): return x('class',say,rows,pose='point',**k)
def head(say,rows): return x('intro','n こんにちは！|'+say,rows,wave=True)
def end(): return outro('Great work! Say today’s phrases out loud once more.')

def q(question,hint,answer,sub=""): return quiz(question,hint,answer,sub)
