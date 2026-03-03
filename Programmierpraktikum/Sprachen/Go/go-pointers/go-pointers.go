package main

import "fmt"

func inc(p *int) {

	*p = *p + 1
}

func main() {
	p := 20
	inc(&p)
	fmt.Println(p)
	inc(nil)
}
