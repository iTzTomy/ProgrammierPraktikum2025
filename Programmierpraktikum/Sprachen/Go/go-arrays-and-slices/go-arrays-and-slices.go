package main

import "fmt"

func main() {
	testSlices()
}

func AddElement(slice []int, element, at int) []int {
	// am Anfang
	if at < 0 {
		return append([]int{element}, slice...)
	}

	// am Ende
	if at >= len(slice) {
		return append(slice, element)
	}

	// in der Mitte
	slice = append(slice, 0)
	copy(slice[at+1:], slice[at:])
	slice[at] = element
	return slice
}

func RemoveElement(slice []int, at int) []int {
	if at < 0 {
		return slice[1:]
	}

	if at >= len(slice) {
		return slice[:len(slice)-1]
	}

	return append(slice[:at], slice[at+1:]...)
}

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