#!/usr/bin/env python3
# ja_lang.py — marca el texto japonés con lang="ja".
# generate_lessons.py lo usa; para páginas escritas a mano: python3 ja_lang.py página.html ...
import re, sys

JA=r'\u3041-\u30ff\u4e00-\u9fff々'
RUN=re.compile(rf'[{JA}\u3000-\u303f\uff01-\uff60～〜]*[{JA}][{JA}\u3000-\u303f\uff01-\uff60～〜]*')
TOK=re.compile(r'(<!--.*?-->|<script\b.*?</script>|<style\b.*?</style>|<title\b.*?</title>|<[^<>]*(?:"[^"]*"[^<>]*)*>)',re.S|re.I)
VOID={'br','img','meta','link','input','hr','wbr','source','col','area'}
def marcar_ja(s):
    """Pone lang="ja" a todo el texto japonés visible de una página (no duplica)."""
    t=TOK.split(s); stack=[]   # [name, token index, has lang=ja]
    out=list(t)
    for i,x in enumerate(t):
        if i%2:
            m=re.match(r'<(/?)([a-zA-Z][\w-]*)',x)
            if not m or m.group(2).lower() in VOID|{'script','style','title'} or x.endswith('/>'): continue
            n=m.group(2).lower()
            if m.group(1):
                for k in range(len(stack)-1,-1,-1):
                    if stack[k][0]==n: del stack[k:]; break
            else: stack.append([n,i,bool(re.search(r'\slang=["\']ja["\']',x))])
            continue
        if not stack or not RUN.search(x) or any(e[2] for e in stack) or not any(e[0]=='body' for e in stack): continue
        n,j,_=stack[-1]
        sole = j==i-1 and i+1<len(t) and re.match(rf'</{n}\s*>',t[i+1],re.I)
        latin=re.search(r'[A-Za-zÁÉÍÓÚÑáéíóúñ]',re.sub(r'&\w+;','',x))
        if n=='option': continue
        if sole and not latin and ' lang=' not in out[j]:
            out[j]=out[j][:-1]+' lang="ja">'
        else:
            out[i]=RUN.sub(lambda m:f'<span lang="ja">{m.group(0)}</span>',x)
    return ''.join(out)


if __name__ == "__main__":
    for f in sys.argv[1:]:
        with open(f, encoding="utf-8", newline="") as h:
            s = h.read()
        with open(f, "w", encoding="utf-8", newline="") as h:
            h.write(marcar_ja(s))
