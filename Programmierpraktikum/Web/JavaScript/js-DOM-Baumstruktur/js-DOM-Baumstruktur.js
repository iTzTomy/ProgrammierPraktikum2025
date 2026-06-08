document.getElementById("button").addEventListener("click", function () {
    let name = document.getElementById("nameInput").value;

    document.getElementById("willkommen").innerHTML =
        "Willkommen bei der Softwareschmiede ProPy, " + name + "!";
});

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