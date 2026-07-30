### *F1: Sind Sie der Meinung, dass das Wissen über das menschliche Verhalten Ihnen nützt, wenn es ums Debugging geht? Begründen Sie Ihre Antwort kurz.*

Ja, dieses Wissen ist beim Debugging nützlich. Es zeigt, dass Defekte nicht nur durch fehlendes technisches Wissen entstehen, sondern auch durch begrenzte Aufmerksamkeit, ein eingeschränktes Arbeitsgedächtnis oder das Festhalten an einer falschen Hypothese.

Wenn ich solche menschlichen Fehlerquellen kenne, kann ich mein Vorgehen anpassen und zum Beispiel Beobachtungen aufschreiben, Hypothesen bewusster prüfen und vorschnelle Schlussfolgerungen vermeiden.

---

### *F2: Welche dieser Fehlerquellen fallen Ihnen bei Ihrer eigenen Arbeit auf?*

Bei mir fällt besonders **Storage limitations** auf. Bei Aufgaben mit mehreren Dateien oder vielen Bedingungen verliere ich manchmal den Überblick darüber, was ich bereits geprüft oder verändert habe.

Außerdem tritt bei mir teilweise **Hypothesis persistence** auf. Wenn ich früh eine mögliche Ursache vermute, halte ich manchmal zu lange an dieser Hypothese fest und beachte widersprechende Hinweise nicht ausreichend.

Auch **Inadequate data** kommt bei mir vor. Manchmal ziehe ich aus einem einzelnen Testfall zu schnell den Schluss, dass ich die Ursache gefunden oder den Defekt vollständig behoben habe.

---

### *F3: Zu welchen davon fallen Ihnen Ansätze ein, um diese Fehler zu minimieren? Beschreiben Sie den Ansatz jeweils kurz.*

Gegen **Storage limitations** möchte ich während des Debuggings kurze Notizen führen. Darin kann ich das beobachtete Versagen, meine Hypothesen, durchgeführte Tests und deren Ergebnisse festhalten.

Um **Hypothesis persistence** zu vermeiden, möchte ich bewusst nach Gegenbeweisen suchen. Zu jeder Hypothese kann ich notieren, welche Beobachtungen dafür und welche dagegen sprechen. Widersprechen die Ergebnisse meiner Hypothese, sollte ich sie anpassen oder verwerfen.

**Inadequate data** kann ich durch mehrere unterschiedliche Testfälle vermeiden. Dabei sollte ich neben normalen Eingaben auch Sonderfälle und Werte an den Grenzen des gültigen Bereichs prüfen. Automatisierte Tests können zusätzlich zeigen, ob die Korrektur auch in anderen Situationen funktioniert.