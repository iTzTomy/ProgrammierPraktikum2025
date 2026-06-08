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

    fmt.Printf("Adresse von es1: %p\n", &es1)
	fmt.Printf("Adresse von es2: %p\n", &es2)
	fmt.Printf("Adresse von es3: %p\n", &es3)
    
}

