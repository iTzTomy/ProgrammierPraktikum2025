// A1

const produkte = [
    "Laptop",
    "Smartphone",
    "Tablet",
    "Monitor",
    "Tastatur"
];

console.log("for-Schleife:");

for (let i = 0; i < produkte.length; i++) {
    console.log(produkte[i]);
}

console.log("for...of-Schleife:");

for (const produkt of produkte) {
    console.log(produkt);
}

console.log("forEach():");

produkte.forEach(function (produkt) {
    console.log(produkt);
});


// A2

const produktliste = [
    { name: "Laptop", preis: 999 },
    { name: "Smartphone", preis: 699 },
    { name: "Tablet", preis: 399 },
    { name: "Monitor", preis: 249 },
    { name: "Tastatur", preis: 79 },
    { name: "Mauspad", preis: 1.5 },
    { name: "USB-Kabel", preis: 1.8 }
];

function durchschnittspreis(produkte) {
    let summe = 0;

    for (const produkt of produkte) {
        summe += produkt.preis;
    }

    let durchschnitt = summe / produkte.length;

    console.log("Durchschnittspreis: " + durchschnitt);
}

durchschnittspreis(produktliste);


// A3

function renderListe(liste) {
    const ul = document.getElementById("produktListe");

    ul.innerHTML = "";

    liste.forEach(p => {
        const li = document.createElement("li");
        li.textContent = p.name + " - " + p.preis + " €";
        ul.appendChild(li);
    });
}

document.getElementById("hinzufuegenBtn")
    .addEventListener("click", function () {

        const name = document.getElementById("nameInput").value;
        const preis = Number(document.getElementById("preisInput").value);

        if (name === "" || isNaN(preis)) {
            return;
        }

        produktliste.push({
            name: name,
            preis: preis
        });

        renderListe(produktliste);

        document.getElementById("nameInput").value = "";
        document.getElementById("preisInput").value = "";
    });


// A4

function renderGefilterteListe() {
    const gefiltert = produktliste.filter(p => p.preis < 2);

    renderListe(gefiltert);
}

document.getElementById("guenstigBtn")
    .addEventListener("click", renderGefilterteListe);


// A5

function renderDollarListe() {
    const dollarListe = produktliste.map(p => {
        return {
            name: p.name,
            preis: (p.preis * 1.1).toFixed(2)
        };
    });

    const ul = document.getElementById("produktListe");

    ul.innerHTML = "";

    dollarListe.forEach(p => {
        const li = document.createElement("li");
        li.textContent = p.name + " - " + p.preis + " $";
        ul.appendChild(li);
    });
}

document.getElementById("dollarBtn")
    .addEventListener("click", renderDollarListe);

renderListe(produktliste);
