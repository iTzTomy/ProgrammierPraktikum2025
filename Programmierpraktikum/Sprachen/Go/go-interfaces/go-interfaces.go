package main

import "fmt"

// A1
	type Speaker interface {
    Speak() string
	}

// A7
func main() {
    testCatsAndDogs()
    testReadWrite()
    testStringer()
    testError()
    testSpeaker()
}

func testCatsAndDogs() {
    speakers := []Speaker{Cat{}, Dog{}}

    for _, speaker := range speakers {
        fmt.Println(speaker.Speak())
    }
}

func testReadWrite() {
    s := NewString()
    fmt.Printf("created empty string: %v\n", s.value == "")
    fmt.Println("writing 'hi there'...")
    _, _ = s.Write([]byte("hi "))
    _, _ = s.Write([]byte("there"))
    fmt.Printf("'hi there' has been written: %v\n", s.value == "hi there")
}

func testStringer() {
    testString := "hello there"
    s := NewString()
    _, _ = s.Write([]byte(testString))
    fmt.Printf("string produced via .String() is correct: %v\n", fmt.Sprintf(s.String()) == testString)
}

func testError() {
    errors := []error{
        FileError{},
        HTTPError{},
        fmt.Errorf("I am a custom error"),
    }

    messages := make(map[string]bool)

    for _, err := range errors {
        messages[err.Error()] = true
    }

    fmt.Printf("every error got a unique message: %v\n", len(messages) == len(errors))
}

type Cow struct{}

func (c Cow) Speak() string {
    return "Moo!"
}

func testSpeaker() {
    speakers := []Speaker{Cat{}, Dog{}, Cow{}}

    for _, err := range speakers {
        HandleSpeaker(err)
    }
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
func NewString() *MyString {
	return &MyString{
		value:        "",
		lastByteRead: 0,
	}
}

// Stringer Interface
func (s *MyString) String() string {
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


// A5

type HTTPError struct {
	statusCode int
}

func (h HTTPError) Error() string {
	return fmt.Sprintf("HTTP error with status code %d", h.statusCode)
}

type FileError struct {
	reason string
}

func (f FileError) Error() string {
	return fmt.Sprintf("File error: %s", f.reason)
}

// A6

func HandleSpeaker(s Speaker) {
	switch v := s.(type) {
	case Cat:
		fmt.Println("it's a Cat:", v.Speak())
	case Dog:
		fmt.Println("it's a Dog:", v.Speak())
	default:
		fmt.Println("neither a Cat or a Dog:", v.Speak())
	}
}
