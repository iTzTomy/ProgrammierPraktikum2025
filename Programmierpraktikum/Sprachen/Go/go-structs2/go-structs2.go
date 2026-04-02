package main

import (
	"fmt"
)

// A2
func main() {
	testEmptyStruct()
}

// A1

type emptyStruct struct{}

func testEmptyStruct() {
    es1 := emptyStruct{}
    es2 := emptyStruct{}
    es3 := emptyStruct{}

    fmt.Println("Adresse von es1:", &es1)
    fmt.Println("Adresse von es2:", &es2)
    fmt.Println("Adresse von es3:", &es3)
}

