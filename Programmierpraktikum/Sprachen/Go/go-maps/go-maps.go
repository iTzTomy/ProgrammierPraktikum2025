package main

import "fmt"

// A4
func main() {
    testPopulateMap()
    testMaps()
}

// A1

func populateMap(m map[int]int) {
	for i := 0; i <= 4; i++ {
		m[i] = i
	}
}

// A2
func checkAnagram(w1, w2 string) bool {
	if len(w1) != len(w2) {
		return false
	}

	// Zähle Buchstaben aus w1
	m := make(map[rune]int)
	for _, r := range w1 {
		m[r] +=1
	}

	// checke ob Buchstaben aus w2 ind Map von w1 vorhanden sind
	for _, r := range w2 {
		// wenn false 
		if _, ok := m[r]; !ok {
			return false
		}
		// wenn true, Zähler um 1 verringern
		m[r] -= 1
		if m[r] == 0{
			delete(m, r)
		}
	}
	return len(m) == 0
}

// A3
func testPopulateMap() {
    m := make(map[int]int)
    populateMap(m)
    fmt.Println(m)
}

func testMaps() {
    fmt.Println("testing positive cases...")
    positives := []struct {
        w1, w2 string
        result bool
    }{
        {"listen", "silent", true},
        {"anagram", "nagaram", true},
        {"rat", "tar", true},
        {"evil", "vile", true},
        {"aabbcc", "abcabc", true},
        {"", "", true},
    }

    for _, v := range positives {
        if checkAnagram(v.w1, v.w2) != v.result {
            fmt.Printf("%s %s %v failed\n", v.w1, v.w2, v.result)
            return
        }
    }

    fmt.Println("all positive cases passed!")

    fmt.Println("testing negative cases...")
    negatives := []struct {
        w1, w2 string
        result bool
    }{
        {"hello", "world", false},
        {"abcd", "abc", false},
        {"test", "ttew", false},
        {"abc", "abcc", false},
        {"abc", "def", false},
        {"go", "goo", false},
    }

    for _, v := range negatives {
        if checkAnagram(v.w1, v.w2) != v.result {
            fmt.Printf("%s %s %v failed\n", v.w1, v.w2, v.result)
            return
        }
    }

    fmt.Println("all negative cases passed!")
}