import csv,json,sys,urllib.request
with open(sys.argv[1],newline="",encoding="utf-8") as f: rows=list(csv.DictReader(f))[:8]
prompt="Draft a data dictionary: likely meaning, observed type, nullability evidence, confidence. Mark guesses.\n\n"+json.dumps(rows)
data=json.dumps({"model":"llama3.2","prompt":prompt,"stream":False}).encode()
r=urllib.request.Request("http://localhost:11434/api/generate",data=data,headers={"Content-Type":"application/json"})
with urllib.request.urlopen(r,timeout=120) as x:print(json.loads(x.read())["response"])