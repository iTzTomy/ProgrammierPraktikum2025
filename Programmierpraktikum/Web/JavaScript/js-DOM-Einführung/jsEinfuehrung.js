document.getElementById("button").addEventListener("click", function () {
    let name = document.getElementById("nameInput").value;

    document.getElementById("willkommen").innerHTML =
        "Willkommen bei der Softwareschmiede ProPy, " + name + "!";
});