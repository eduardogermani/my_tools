a={"a1":1, "a2":2}

for x in a:
    print(x)  #chave
    print(a[x])   #valor


b={}
b["alo"]="hi"
b["Qtd"]=2
b["Qtd"]+=3
print(b)

if "a2" in a:
    print("sim")