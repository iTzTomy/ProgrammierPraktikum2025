package main

import "fmt"

func inc(startValue *int) {
	*startValue = *startValue + 1
}

func main() {
	// A1
	num := 10
	fmt.Println("Number before: ", num)
	inc(&num)
	fmt.Println("Number after: ", num)

	// F1
	inc(nil)

}

