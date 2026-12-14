#!/usr/bin/env python3
"""story.json -> voice.json + script.json (für omni_synth.py / piper_flow.py). Aufruf: make_voice.py <arbeitsordner>"""
import json,sys,os
d=sys.argv[1]; st=json.load(open(os.path.join(d,'story.json'),encoding='utf-8'))
sc=[]
for s in st['scenes']:
    e={"id":s['id'],"groups":[[s['text'],s['text']]]}
    if 'tail' in s: e['tail']=s['tail']
    sc.append(e)
v={"engine":"piper","model":"omni-mann","length_scale":0.9,"speed":1.1,"sentence_silence":0.15,"tail":0.35,"lead":0.1,"scenes":sc}
json.dump(v,open(os.path.join(d,'voice.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
if not os.path.exists(os.path.join(d,'script.json')): open(os.path.join(d,'script.json'),'w').write('{}')
print('voice.json:',len(sc),'Szenen,',sum(len(s['text'].split()) for s in st['scenes']),'Wörter (Ziel 175-205 für 65-80 s)')
