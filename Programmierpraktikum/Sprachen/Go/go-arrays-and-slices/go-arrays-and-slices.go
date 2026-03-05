package main

import "fmt"

func main() {

// A1

a := []string{"Alice", "Bob", "Eva"}
fmt.Println(a)

// A2

evenNumbers := [6]int{0, 2, 4, 6, 8, 10}

evenNumbersSlice := evenNumbers[0:4]
fmt.Println(evenNumbersSlice)

// A3 

evenNumbersSliceShort := evenNumbers[:4]
fmt.Println(evenNumbersSliceShort)

// A4 

x := make([]int, 5)

for i := range x {
	x[i] = i
}
fmt.Println(x)

// A5

primes := []int{2, 3, 5, 7, 11}
fmt.Println(primes)

primesCopy := make([]int, 10)
copy(primesCopy, primes)
fmt.Println(primesCopy)

// Die Werte werden ab Index 0 am Anfang des Ziel-Slices eingefügt. 
// Wenn der Ziel-Slice mehr Platz hat als nötig, bleiben die restlichen Elemente auf ihrem Standardwert (bei int = 0).

testSlices()
}

// A6

func AddElement(slice []int, element, at int) []int {
	if at < 0 {
		var dst = []int{element} 
		var newSlice1 = append(dst, slice...)
		return newSlice1
	} else if at >= (len(slice) - 1) {
		var dst = []int{element} 
		var newSlice2 = append(slice, dst...)
		return newSlice2
	} else {
		var s1 = slice[:at]
		var s2 = slice[at:]
		var dst = []int{element}
		var newSlice3 = append(s1, dst...)
		var newSlice4 = append(newSlice3, s2...)
		return newSlice4
	}
}

// A7

func RemoveElement(slice []int, at int) []int {
	if at < 0 {
		var s1 = slice[1:]
		return s1	
	} else if at >= (len(slice) - 1) {
		var s2 = slice[:len(slice) - 1]
		return s2
	} else {
		var s3 = slice[:at]
		var s4 = slice[at+1:]
		var s5 = append(s3, s4...)
		return s5
	}
}

// A8

func testSlices() {
    fmt.Println("testing AddElement...")
    s := []int{1, 2, 3}
    for i := 0; i < len(s)+1; i++ {
        sc := make([]int, len(s))
        copy(sc, s)
        fmt.Println(AddElement(sc, 4, i))
    }

    fmt.Println("testing RemoveElement...")
    for i := 0; i < len(s)+1; i++ {
        sc := make([]int, len(s))
        copy(sc, s)
        fmt.Println(RemoveElement(sc, i))
    }
}