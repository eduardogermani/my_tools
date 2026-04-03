f=open("D:/tmp/lixo1/new11.txt","r")

start_time =now()
numchar=0
numlines=0
while ! eof(f)
    s = readline(f)
    numlines += 1
    numchar+=length(s)
end
close(f)

println("Linhas: $numlines, Caracteres: $numchar")
elapsed_time=now() - start_time
println("Tempo decorrido: $elapsed_time")
