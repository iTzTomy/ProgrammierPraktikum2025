package main

import "fmt"

func main() {

	type Speaker interface {
    Speak() string
	}

	speakers := []Speaker{Cat{}, Dog{}}

	for _, speaker := range speakers {
		fmt.Println(speaker.Speak())
	}

	s := NewString("Hallo")
	fmt.Println(s.String())
}

// A1

type Cat struct {}

type Dog struct {}

func (c Cat) Speak() string {
	return "Meow!"
}

func (d Dog) Speak() string {
	return "Woof!"
}

// A2

type MyString struct {
	value string
	lastByteRead int
}

// Konstruktor
func NewString(value string) *MyString {
	return &MyString{
		value: value,
		lastByteRead: 0,
	}
}

// Stringer Interface
func (s MyString) String() string {
	return s.value
}

// A3

// Reader Interface 
func (s MyString) Read(p []byte) (n int, err error)
