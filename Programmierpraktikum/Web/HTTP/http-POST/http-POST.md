### *F1: Welche weiteren HTTP-Methoden gibt es neben GET und POST, und wofür werden sie typischerweise verwendet?*

- **HEAD**: Wie GET, aber ohne Response-Body; dient zum Abrufen von Metadaten.
- **PUT**: Ersetzt eine Ressource vollständig durch die übermittelten Daten.
- **DELETE**: Löscht die angegebene Ressource.
- **CONNECT**: Baut einen Tunnel zu einem Server auf, z. B. über einen Proxy.
- **OPTIONS**: Fragt die verfügbaren Kommunikationsoptionen einer Ressource ab.
- **TRACE**: Führt einen Loopback-Test der Anfrage zur Diagnose durch.
- **PATCH**: Nimmt partielle Änderungen an einer Ressource vor.

---

### *F2: Erklären Sie den semantischen Unterschied zwischen GET und POST anhand eines konkreten Szenarios aus dem Alltag, das sowohl GET als auch POST enthält. Beschreiben Sie, warum die HTTP-Methode für den jeweiligen Zweck semantisch korrekt ist und was passieren würde, wenn man die falsche Methode verwendete.*

Ein Beispiel ist ein Online-Shop. Wenn ein Benutzer eine Produktseite aufruft, wird eine GET-Anfrage verwendet. Dabei werden lediglich Informationen über das Produkt vom Server abgerufen. GET ist hier semantisch korrekt, weil keine Daten auf dem Server verändert werden.

Wenn der Benutzer das Produkt anschließend bestellt, wird eine POST-Anfrage verwendet. Dabei werden die Bestelldaten an den Server gesendet und eine neue Bestellung angelegt. POST ist hier semantisch korrekt, weil die Anfrage den Zustand des Servers verändert.

Würde man für die Bestellung GET verwenden, könnte das erneute Laden der Seite oder das Öffnen eines gespeicherten Links versehentlich weitere Bestellungen auslösen. Würde man umgekehrt POST für das Anzeigen der Produktseite verwenden, wäre die Anfrage nicht mehr wirkungsfrei und die Vorteile von GET wie Caching und gefahrlose Wiederholung gingen verloren.

---

### *F3: Recherchieren Sie, wann man die verschiedenen Content-Type-Varianten verwendet. Welche Vor- und Nachteile hat jede Variante? Wann würden Sie application/json statt application/x-www-form-urlencoded verwenden?*

**application/x-www-form-urlencoded**

Verwendung:
- Standardformat für einfache HTML-Formulare
- Überträgt Daten als Schlüssel-Wert-Paare

Vorteile:
- Einfach und kompakt
- Von Browsern direkt unterstützt

Nachteile:
- Für komplexe Datenstrukturen ungeeignet
- Sonderzeichen müssen kodiert werden


**application/json**

Verwendung:
- APIs und Webanwendungen
- Überträgt Daten als JSON-Objekte

Vorteile:
- Unterstützt komplexe Datenstrukturen wie Objekte und Arrays
- Gut lesbar und flexibel

Nachteile:
- Muss als JSON verarbeitet werden
- Für einfache Formulare etwas aufwendiger


Ich würde **application/json** verwenden, wenn komplexe oder verschachtelte Daten übertragen werden sollen, beispielsweise Benutzerprofile, Warenkörbe oder API-Anfragen. Für einfache Formulare mit wenigen Eingabefeldern ist **application/x-www-form-urlencoded** meist ausreichend.


