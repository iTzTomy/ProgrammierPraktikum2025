// A1
function begruesseNutzer() {
    let name = document.getElementById("nameInput").value;

    document.getElementById("willkommen").textContent =
        "Willkommen bei der Softwareschmiede ProPy, " + name + "!";
}

// A2
function pruefeName() {
    let name = document.getElementById("nameInput").value;

    if (name === "") {
        document.getElementById("fehlerMeldung").innerHTML =
            "<strong>Fehler:</strong> Bitte Name eingeben";
    } else {
        document.getElementById("fehlerMeldung").textContent = "";
    }
}

// A3
function zeigeEingabe(event) {
    const inputFeld = event.target;

    document.getElementById("nameInput-anzeige").textContent =
        inputFeld.value;
}

// A4
function aktualisiereAnzeige(zielId, text) {
    const ziel = document.getElementById(zielId);
    ziel.textContent = text;
}

// Begrüßung
document.getElementById("button")
    .addEventListener("click", begruesseNutzer);

// Blur
document.getElementById("nameInput")
    .addEventListener("blur", pruefeName);

// Input
document.getElementById("nameInput")
    .addEventListener("input", zeigeEingabe);

// Nachrichten
document.getElementById("btn1").addEventListener("click", function () {
    aktualisiereAnzeige(
        "nachricht",
        "Willkommen bei der Softwareschmiede ProPy!"
    );
});

document.getElementById("btn2").addEventListener("click", function () {
    aktualisiereAnzeige(
        "nachricht",
        "Unsere Produkte basieren auf Python."
    );
});

document.getElementById("btn3").addEventListener("click", function () {
    aktualisiereAnzeige(
        "nachricht",
        "Vielen Dank für Ihren Besuch!"
    );
});

// Leistung hinzufügen
document.getElementById("hinzufuegenButton").addEventListener("click", function () {

    let text = document.getElementById("leistungInput").value;

    if (text === "") {
        return;
    }

    let li = document.createElement("li");
    li.textContent = text + " ";

    let entfernenButton = document.createElement("button");
    entfernenButton.textContent = "Entfernen";

    entfernenButton.addEventListener("click", function () {
        li.remove();
    });

    li.appendChild(entfernenButton);

    document.getElementById("leistungenListe").appendChild(li);

    document.getElementById("leistungInput").value = "";
});
