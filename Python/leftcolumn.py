fi = open(raw_input("Input file name "), 'r+')
fo = open(raw_input("Output file name "), 'w')

for line in fi:
    fo.write(" "+line+"\n")
fi.close()
fo.close()
