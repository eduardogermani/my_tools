package main

import "fmt"

func main(){
	// variaveis
    var nome, sobrenome string
    var(
        nome1 string
        idade int
        )
    nomes := "erminio"

    fmt.Println(nomes)

    // if e switch
    idade = 25

    if idade>18 {
    	fmt.Println("maior")
    } else {
    	fmt.Println("menor")
    }

    switch {
    case idade < 25:
    	fmt.Println("Jovem")
    case idade < 60:
    	fmt.Println("Adulto")
    case idade >= 60:
    	fmt.Println("Idoso")
    default:
    	fmt.Println("Default")
    }

    //for (e while que é feito com o for)
    var number int
    number= 1
	for number <10 {
		fmt.Println(number)
		number++
	}

	for cnt:=20; cnt<5; cnt--{
		fmt.Println(cnt)
	}


	// funcao (vide funcao fora do main)
	var res1, res2 int
	res1, res2 = soma(10,25)

	// arrays (tamanho predefinido)
	tabuada := [10]int{}
	tabuada1 := [10]int{1,5,7,9,12,13,14,15,18,19}
	tabuada2 := [10]int{22,33}

	fmt.Println(tabuada1[3])

	// map (padecido com dictionary)
	conta := map[string]string{
		"nome": "Eduardo",
		"conta": "166116",
	}
	fmt.Println(conta["nome"])

	// slice (array de tamanho variavel)
	testeslice := []int{}  // ou testeslice := []int{2,4,6,8,7}
	testeslice = append(testeslice, 90,10,50)
 
	//usar as variaveis pra nao dar erro
	fmt.Println(nome, sobrenome, nome1, res1, res2, tabuada, tabuada2)

}

func soma(n1 int, n2 int) (int,int) {
	result := n1+n2
	return 0, result
}

// para rodar o programa: go run <nome>


//youtube aulas: https://www.youtube.com/watch?v=q-CjeP7T_Wk
