package main

import (
	"fmt"
	"math"
)
// A1
type Circle struct {
	radius float64
}

// A2
func (c Circle) Circumference() float64 {
	circumference := 2 * math.Pi * c.radius
	return circumference
}

// A2
func (c Circle) Area() float64 {
	area := math.Pi * math.Pow(c.radius, 2) 
	return area
}

// A3
func testMethods() {
    c := Circle{10}
    fmt.Println("area: ", c.Area())
    fmt.Println("circumference: ", c.Circumference())
}

type Person struct {
    FirstName string
    LastName  string
    Age       int
}

// A4
type Employee struct {
	Person
	Position string
}

// A5
func (p Person) Print() {
    fmt.Println(p.FirstName, p.LastName, p.Age)
}

// A6
func testEmbedding() {
    e := Employee{
        Person: Person{
            FirstName: "Mark",
            LastName: "Mustermann",
            Age: 25,
        },
        Position: "Accountant",
    }

    e.Print()
    e.Person.Print()
}

func main() {
	testMethods()
	testEmbedding()
}
