import json, sys
from .core import VERSION, analyze, demo, grafico
from .server import serve
def main(argv=None):
    a=list(sys.argv[1:] if argv is None else argv)
    lang="en"
    if "--lang" in a:
        i=a.index("--lang"); lang=a[i+1] if i+1<len(a) else "en"; del a[i:i+2]
        if lang not in ("en","pt","es"): print("invalid --lang",file=sys.stderr); return 2
    if not a or a[0] in ("-h","--help"):
        print("usage: ara2018 demo|plan <items.json>|grafico [path]|serve|--version [--lang en|pt|es]"); return 0
    cmd=a[0]
    try:
        if cmd=="--version": print("ara2018 "+VERSION)
        elif cmd=="demo": print(json.dumps(demo(),ensure_ascii=False,indent=1))
        elif cmd=="plan":
            if len(a)<2: print("missing file",file=sys.stderr); return 2
            with open(a[1],encoding="utf-8") as fh: payload=json.load(fh)
            print(json.dumps(analyze(payload.get("items")),ensure_ascii=False,indent=1))
        elif cmd=="grafico":
            svg=grafico()
            if len(a)>1:
                with open(a[1],"w",encoding="utf-8") as fh: fh.write(svg)
            else: sys.stdout.write(svg)
        elif cmd=="serve": serve()
        else: print("unknown command: "+cmd,file=sys.stderr); return 2
    except Exception as e:
        print("error: "+str(e),file=sys.stderr); return 1
    return 0
