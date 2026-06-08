package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
)

func main() {
	fmt.Println("Hello, World!")

	scanner := bufio.NewScanner(os.Stdin)

	fmt.Printf("Upper limit for fizzbuzz (Enter to proceed): ")

	scanner.Scan()
	limitStr := scanner.Text()

	n, _ := strconv.ParseInt(limitStr, 10, 64)

	limit := int(n)

	for i := 1; i <= limit; i++ {
		if (i%3 == 0) && (i%5 == 0) {
			fmt.Println("fizzbuzz")
		} else if i%3 == 0 {
			fmt.Println("fizz")
		} else if i%5 == 0 {
			fmt.Println("buzz")
		} else {
			fmt.Println(i)
		}
	}
}
