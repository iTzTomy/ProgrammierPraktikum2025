package main

import "fmt"

func main() {

	// A1
	type Speaker interface {
    Speak() string
	}

	speakers := []Speaker{Cat{}, Dog{}}

	for _, speaker := range speakers {
		fmt.Println(speaker.Speak())
	}

	s := NewString("Hallo")
	fmt.Println(s.String())

	// A3

	s2 := NewString("Hallo Welt!")

	buf := make([]byte, 4)

	for {
		n, err := s2.Read(buf)

		if err != nil {
			fmt.Println(err)
			break
		}

		fmt.Println(string(buf[:n]))
	}

	// A4

	s3 := NewString("")

	s3.Write([]byte("Hallo "))
	s3.Write([]byte("Welt!"))

	fmt.Println(s3)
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
func (s *MyString) Read(p []byte) (n int, err error) {

	// Wenn alles gelesen wurde
	if s.lastByteRead >= len(s.value) {
		return 0, fmt.Errorf("EOF")
	}

	// so viele Bytes kopieren wie in den Puffer passen
	n = copy(p, s.value[s.lastByteRead:])

	// merken wie weit wir gelesen haben
	s.lastByteRead += n

	return n, nil
}

// A4

// Write Interface 
func (s *MyString) Write(p []byte) (n int, err error) {
	// Bytes an bestehenden String anhängen
	s.value += string(p)
	// Anzahl der geschriebenen Bytes
	return len(p), nil   
}


