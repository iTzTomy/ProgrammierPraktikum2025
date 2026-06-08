// A1

class Produkt {
    constructor(name, preis) {
        this.name = name;
        this.preis = preis;
    }

    beschreibung() {
        return this.name + " kostet " + this.preis + " Euro";
    }
}

const produkt = new Produkt("Laptop", 999);

console.log(produkt.beschreibung());

// A2

function Auto(marke, baujahr) {
    this.marke = marke;
    this.baujahr = baujahr;
}

Auto.prototype.alter = function (aktuellesJahr) {
    return aktuellesJahr - this.baujahr;
};

const auto1 = new Auto("BMW", 2018);
const auto2 = new Auto("Audi", 2021);

const aktuellesJahr = 2026;

console.log(auto1.marke + ": " + auto1.alter(aktuellesJahr) + " Jahre");
console.log(auto2.marke + ": " + auto2.alter(aktuellesJahr) + " Jahre");

// A3

// Abgeleitete Klasse
class DigitalProdukt extends Produkt {
    constructor(name, preis, downloadLink) {
        super(name, preis);
        this.downloadLink = downloadLink;
    }

    info() {
        return this.name + " → Download: " + this.downloadLink;
    }
}

const ebook = new DigitalProdukt(
    "JavaScript Basics",
    15,
    "http://download/ebook"
);

console.log(ebook.beschreibung());
console.log(ebook.info());

// A4

// Basisklasse Tier
class Tier {
    constructor(name) {
        this.name = name;
    }

    sprechen() {
        console.log(this.name + " macht ein Geräusch.");
    }
}

// Hund erbt von Tier
class Hund extends Tier {
    bellen() {
        console.log(this.name + " bellt.");
    }
}

// Instanz der Klasse Hund erzeugen
const hund = new Hund("Dawg");

// Prototyp der Instanz bestimmen
// Erwartet: Hund.prototype
const proto1 = Object.getPrototypeOf(hund);
console.log(proto1 === Hund.prototype);
console.log(proto1);

// Prototyp von Hund.prototype bestimmen
// Erwartet: Tier.prototype
const proto2 = Object.getPrototypeOf(proto1);
console.log(proto2 === Tier.prototype);
console.log(proto2);

// Prototyp von Tier.prototype bestimmen
// Erwartet: Object.prototype
const proto3 = Object.getPrototypeOf(proto2);
console.log(proto3 === Object.prototype);
console.log(proto3);

// Ende der Prototyp-Kette bestimmen
// Erwartet: null
const proto4 = Object.getPrototypeOf(proto3);
console.log(proto4);