from pysqlite2 import dbapi2 as sqlite
import getopt, tempfile, os, sys

# tentar usar o SHLEX
# print shlex.split("as 12 'ewe '      dsa=1")

def readnode(param):
    nodefields = "i= xi= yi= ui1= ui2= ui3= lab=".split()
    try:
        opts, args = getopt.getopt(param, nodefields)
    except getopt.GetoptError:
        # print help information and exit:
        #usage()
        print "ERROR!"
        sys.exit(2)
    print opts
    print args

#get a temp file name
tmp_fd, tmp_name = tempfile.mkstemp(suffix='.db')

#create a db file and connect to it
#con = sqlite.connect(":memory:") 
con = sqlite.connect(tmp_name) 
cur = con.cursor()

cur.execute("create table nodes (centroid boolean,node integer,xi float,yi float,ui1 float,ui2 float,ui3 float,label varchar(4));")

fi = open(raw_input("Input file name "), 'r+')

for line in fi:
    readnode(line[2:])


"""
mkstemp(suffix='', prefix=tmp, dir=None, text=False)
mkstemp([suffix, [prefix, [dir, [text]]]])
User-callable function to create and return a unique temporary
file. The return value is a pair (fd, name) where fd is the
file descriptor returned by os.open, and name is the filename.


tmp_fd, tmp_name = tempfile.mkstemp(suffix='.db')
f = os.fdopen(tmp_name, 'w+b')
f.write(content)
"""



#getopt(args, options[, long_options])





"""
    output = None
    verbose = False
    for o, a in opts:
        if o == "-v":
            verbose = True
        if o in ("-h", "--help"):
            usage()
            sys.exit()
        if o in ("-o", "--output"):
            output = a
    # ...

if __name__ == "__main__":
    main()


cur.execute("insert into people(name_last, age) values (?,?)", ('EE', 12))

Command="create table pepe(name_last varchar(20), age integer );"
cur.execute(Command)
cur.execute("insert into pepe(name_last, age) values (?,?)", ('PEPE', 21))

con.commit()

cur.execute("Select * from people, pepe")
print cur.fetchall()
"""
