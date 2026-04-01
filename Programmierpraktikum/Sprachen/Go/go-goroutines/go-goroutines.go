package main

import (
	"time"
	"fmt"
)

func main() {
	testGo()
	testGoAnonymous()
	// A3
	for {}
}

// A1

func delayedGreeting(msg string) {
	time.Sleep(2 * time.Second)
	fmt.Println(msg)
}

// A2

func testGo() {
	go delayedGreeting("Hello world delayed!")
	fmt.Println("Hello world!")
}

// A4

func testGoAnonymous() {
	go func() {
		time.Sleep(2 * time.Second)
		fmt.Println("Hello world delayed!")
	}()
	fmt.Println("Hello world!")
}