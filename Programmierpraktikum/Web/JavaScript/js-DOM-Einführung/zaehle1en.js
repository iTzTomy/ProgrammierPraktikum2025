// Funktion zählt alle 1en in einer Binärzahl
function zaehle1en(binaerzahl) {
    let anzahl = 0;

    for (let zeichen of binaerzahl) {
        if (zeichen === "1") {
            anzahl++;
        }
    }

    return anzahl;
}

// Tests
console.log(zaehle1en("101010"));
console.log(zaehle1en("111111"));
console.log(zaehle1en("10000001"));