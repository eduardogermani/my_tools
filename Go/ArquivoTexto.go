package main

import (
    "fmt"
    "os"
    "log"
    "bufio"
)

func main() {
    // abre arquivo de entrada
    fi, err := os.Open("fileEntrada.txt")
    if err != nil {
        log.Fatal(err)
        // ou panic(err)
    }
    defer fi.Close()

    // abre arquivo de saida
    fo, err := os.Create("fileSaida.txt")
    if err != nil {
        log.Fatal(err)
        // ou panic(err)
    }
    defer fo.Close()


    // le linha do arquivo de entrada
    scanner := bufio.NewScanner(fi)
    //OU r := bufio.NewReader(fi)
    // w := bufio.NerWriter(fo)

    for scanner.Scan() {             // internally, it advances token based on sperator
        fmt.Println(scanner.Text())  // token in unicode-char
        fmt.Println(scanner.Bytes()) // token in bytes
        // faz alguma coisa com a linha



        //grava linha no arquivo de saída
        if _, err := fo.Write(scanner.Text()); err != nil{
            panic(err)
        }

    }
    if err := scanner.Err(); err != nil {
        log.Fatal(err)
    }

}

