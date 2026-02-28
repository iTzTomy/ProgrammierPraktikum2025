package main

import (
    "bufio"
    "fmt"
    "os"
    "strconv"
)

func main() {
    // "Hello, World"-Teil hier
    fmt.Println("Hello, World!")

    scanner := bufio.NewScanner(os.Stdin)

    fmt.Printf("Upper limit for fizzbuzz (Enter to proceed): ")

    scanner.Scan()
    limitStr := scanner.Text()

    // los geht's!

    // limitStr zu int64 umwandeln

    integerValue, err := strconv.ParseInt(limitStr, 10, 64)
    if err != nil {
        print("Error:", err)
    }

    // in einer for-Schleife nochmal umwandeln: i <= int(limit)

    for i := int64(0); i <= integerValue; i++ {
        if i % 3 == 0 && i % 5 == 0 {
            println("FizzBuzz")

        } else if i % 3 == 0 {
            println("Fizz")

        } else if i % 5 == 0 {
            println("Buzz")
        
        } else {
            println(i)
        }

    }
}