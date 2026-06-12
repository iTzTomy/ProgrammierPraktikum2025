### *F1: Ist jeder Defekt auf eine falsche Programmierung zurückzuführen?*

Nein, ein Defekt muss nicht immer durch falsche Programmierung entstehen. Er kann auch durch eine fehlerhafte Spezifikation, falsch verstandene Anforderungen oder eine falsche Konfiguration entstehen. Der Code kann also technisch korrekt geschrieben sein, aber trotzdem etwas Falsches umsetzen.

---

### *F2: Wie realistisch ist es, ein komplexes Programm zu haben, das keine Defekte hat?*

Das ist praktisch unrealistisch. Je komplexer ein Programm ist, desto mehr Zustände, Eingaben und Kombinationen gibt es. Diese lassen sich kaum vollständig testen. Deshalb enthalten komplexe Programme fast immer noch unentdeckte Defekte.

---

### *F3: Warum folgt aus einem Fehler nicht zwangsläufig ein Defekt? Beschreiben Sie ein Beispiel.*

Ein Fehler ist zunächst ein menschlicher Irrtum. Daraus entsteht nur dann ein Defekt, wenn dieser Irrtum tatsächlich in das Produkt gelangt.

Ein Beispiel wäre, dass eine Entwicklerin beim Schreiben des Codes einen Tippfehler macht, ihn aber sofort bemerkt und korrigiert. Dann ist zwar ein Fehler passiert, aber es bleibt kein Defekt im Code zurück.

---

### *F4: Was ist ein typischer Grund für ein reproduzierbares Versagen, das nur auf Windows oder nur auf Linux auftritt?*

Ein typischer Grund sind Unterschiede zwischen den Betriebssystemen. Dazu gehören zum Beispiel unterschiedliche Pfadtrennzeichen, unterschiedliche Zeilenenden oder ein unterschiedlicher Umgang mit Groß- und Kleinschreibung bei Dateinamen.

Ein Programm kann zum Beispiel fest mit `\` als Pfadtrennzeichen arbeiten. Das passt zu Windows, kann unter Linux aber zu Problemen führen. Der Defekt steckt dann im Programm, zeigt sich aber nur auf einer bestimmten Plattform.

---

### *F5: Sind alle Akzeptanzkriterien im interaktiven manuellen Test praktikabel überprüfbar?*

Nicht alle Akzeptanzkriterien sind direkt praktikabel überprüfbar. Besonders das Kriterium, dass ein Konto nach drei fehlgeschlagenen Anmeldeversuchen für 24 Stunden gesperrt wird, ist im manuellen Test unpraktisch, weil man dafür nicht wirklich 24 Stunden warten möchte.

Praktikabler wäre: Das System sperrt das Konto nach drei aufeinanderfolgenden fehlgeschlagenen Anmeldeversuchen. Beim nächsten Anmeldeversuch innerhalb der Sperrzeit wird eine Sperr-Meldung mit der verbleibenden Sperrdauer angezeigt.

---

### *F6: Welche Szenarios beschreiben in Bezug auf die Akzeptanzkriterien ein Versagen?*

S1 beschreibt kein eindeutiges Versagen. Der Benutzer wird nach der Anmeldung auf die Profilseite weitergeleitet. Allerdings wird im Szenario von einem Benutzernamen gesprochen, während die Akzeptanzkriterien eine E-Mail-Adresse verlangen.

S2 beschreibt kein Versagen. Bei einem ungültigen Passwort wird eine Fehlermeldung angezeigt und der Benutzer wird nicht weitergeleitet.

S3 beschreibt kein Versagen. Eine gültige E-Mail-Adresse und ein gültiges Passwort führen korrekt zur Nutzer-Profilseite.

S4 beschreibt ein Versagen. Der Benutzer wird nach erfolgreicher Anmeldung auf die Seite des Portal-Administrators weitergeleitet, obwohl laut Akzeptanzkriterium die Nutzer-Profilseite angezeigt werden soll.

S5 beschreibt ebenfalls ein Versagen. Die Weiterleitung erfolgt zwar zur richtigen Seite, aber erst nach einer Stunde. Das ist für einen Login nicht akzeptabel und verletzt die erwartete Reaktion nach erfolgreicher Anmeldung.

---

### *F7: Ergänzen Sie mindestens ein weiteres Akzeptanzkriterium, damit es für das letzte Szenario keine Meinungsverschiedenheiten mehr geben kann.*

Ein zusätzliches Akzeptanzkriterium könnte lauten: Nach erfolgreicher Anmeldung wird der Nutzer innerhalb von höchstens 3 Sekunden auf die Nutzer-Profilseite weitergeleitet.

Damit ist klar festgelegt, wie schnell die Weiterleitung erfolgen muss. Das letzte Szenario wäre dadurch eindeutig ein Versagen.

---

### *F8: Erstellen Sie zu einem der oben entdeckten Versagen einen konkreten und genauen Problembericht.*

**Titel:** Falsche Weiterleitung nach erfolgreicher Anmeldung

**Beschreibung:** Ein registrierter Benutzer wird nach erfolgreicher Anmeldung nicht auf seine Nutzer-Profilseite weitergeleitet, sondern auf die Seite des Portal-Administrators.

**Vorbedingung:** Ein registrierter und aktiver Benutzer befindet sich auf der Login-Seite.

**Schritte zum Reproduzieren:**
1. Gültige E-Mail-Adresse eingeben.
2. Zugehöriges gültiges Passwort eingeben.
3. Auf „Anmelden“ klicken.

**Erwartetes Ergebnis:** Der Benutzer wird auf seine Nutzer-Profilseite weitergeleitet.

**Tatsächliches Ergebnis:** Der Benutzer wird auf die Seite des Portal-Administrators weitergeleitet.

**Schweregrad:** Hoch, weil ein normaler Benutzer dadurch möglicherweise Zugriff auf einen falschen oder sicherheitskritischen Bereich erhält.

**Reproduzierbarkeit:** Das Problem tritt bei jedem Anmeldeversuch mit diesen Daten auf.

---

### *F9: Was würden Sie tun, wenn Sie zwei Problemberichte bekommen, die wahrscheinlich vom selben Defekt handeln, aber unterschiedlich gut beschrieben sind?*

Ich würde prüfen, ob beide Berichte wirklich dasselbe Problem beschreiben. Wenn ja, würde ich sie als Duplikate behandeln und den besser beschriebenen Bericht als Hauptbericht verwenden.

Wichtige Zusatzinformationen aus dem schlechter beschriebenen Bericht würde ich in den Hauptbericht übernehmen. So gibt es nur einen zentralen Bericht, aber trotzdem möglichst viele hilfreiche Informationen für die Fehlersuche.