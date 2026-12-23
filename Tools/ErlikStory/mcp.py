import json,sys,urllib.request
U='http://127.0.0.1:8000/mcp'; sid=None
def rpc(m,p=None,i=1,t=100):
    global sid
    b={"jsonrpc":"2.0","method":m}
    if i: b["id"]=i
    if p is not None: b["params"]=p
    h={'Content-Type':'application/json','Accept':'application/json, text/event-stream'}
    if sid: h['Mcp-Session-Id']=sid
    r=urllib.request.urlopen(urllib.request.Request(U,json.dumps(b).encode(),h),timeout=t)
    sid=r.headers.get('Mcp-Session-Id') or sid
    s=r.read().decode()
    if not s.strip(): return None
    if s.lstrip().startswith(('event','data')): s=[l[5:] for l in s.splitlines() if l.startswith('data:')][-1]
    return json.loads(s)
rpc('initialize',{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"cli","version":"1"}})
rpc('notifications/initialized',i=None)
def describe(ts): return rpc('tools/call',{"name":"describe_toolset","arguments":{"toolset_name":ts}})
def call(ts,tool,a=None): return rpc('tools/call',{"name":"call_tool","arguments":{"toolset_name":ts,"tool_name":tool,"arguments":a or {}}},2)
def text(r):
    return "\n".join(c.get('text','<'+c['type']+'>') for c in r.get('result',{}).get('content',[])) or json.dumps(r)[:1500]


def value(result):
    """Toolset cevabindaki returnValue'yu dondurur."""
    raw = text(result)
    try:
        return json.loads(raw).get('returnValue')
    except ValueError:
        raise RuntimeError(raw[:300]) from None
