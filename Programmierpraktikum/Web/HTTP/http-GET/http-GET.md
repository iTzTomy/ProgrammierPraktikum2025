### *F1: Was hat Sie von diesem Inhalt am meisten überrascht?*

Am meisten hat mich überrascht, dass HTTP ein zustandsloses Protokoll ist. Der Server speichert zwischen zwei Anfragen von sich aus keine Sitzungsdaten. Obwohl man beim Surfen oft den Eindruck einer dauerhaften Verbindung hat, wird jede Anfrage grundsätzlich unabhängig behandelt. Außerdem fand ich interessant, dass HTTP-Nachrichten aus für Menschen lesbarem Text mit Headern und Body bestehen.

---

### *F2: Verstehen Sie die Eigenschaften "safe" und "idempotent" von GET. Sind diese unabhängig voneinander oder impliziert eine die andere (und in welche Richtung)?*

Eine HTTP-Methode ist **safe**, wenn sie keine Änderungen am Zustand des Servers verursachen soll. GET dient nur zum Abrufen von Daten und ist daher safe.

Eine HTTP-Methode ist **idempotent**, wenn mehrfaches Ausführen derselben Anfrage denselben Effekt hat wie einmaliges Ausführen. Mehrere identische GET-Anfragen verändern den Zustand des Servers nicht zusätzlich.

Safe und idempotent sind nicht dasselbe. Allerdings impliziert **safe** die Eigenschaft **idempotent**, da eine Anfrage ohne Seiteneffekte auch bei mehrfacher Ausführung keinen zusätzlichen Effekt haben kann. Die Umkehrung gilt nicht. Beispielsweise ist DELETE idempotent, aber nicht safe, weil dabei Daten gelöscht werden und sich der Zustand des Servers ändert.

---

### *F3: Betrachten Sie RFC 2616, den Standard, der HTTP 1.1 beschreibt. Finden Sie die Stelle, wo die Verbindlichkeit von Host: erklärt ist.*

Die Verbindlichkeit des Host-Headers wird in **Abschnitt 14.23 (Host)** beschrieben.

Dort steht:

"A client MUST include a Host header field in all HTTP/1.1 request messages."

---

### *F4: Welche MIME-Types bekommt man korrekterweise, wenn man folgende Sorten von Ressource abruft: Eine PDF-Datei; ein JPG-Bild; eine MS-Word-Datei?*

- PDF-Datei: `application/pdf`
- JPG-Bild: `image/jpeg`
- MS-Word-Datei: `application/msword`

Der MIME-Type beschreibt den Typ und das Format einer Ressource, damit Browser oder andere Programme wissen, wie die empfangenen Daten verarbeitet werden sollen.

---

### *F5: Lesen Sie direkt im HTTP-Standard RFC 2616 nach, um folgende Frage zu beantworten: Warum gibt es die Angabe charset im Content-Type-Header (Content-Type: text/html; charset=utf-8), wenn es doch einen separaten Header Content-Encoding gibt?*

RFC 2616 unterscheidet zwischen `Content-Type` und `Content-Encoding`.

In Abschnitt 14.17 steht:

"The Content-Type entity-header field indicates the media type of the entity-body sent to the recipient."

`Content-Type` beschreibt also, um welche Art von Inhalt es sich handelt, beispielsweise `text/html`. Als Parameter kann zusätzlich ein `charset` angegeben werden, um die verwendete Zeichenkodierung des Textes festzulegen.

In Abschnitt 14.11 steht:

"The Content-Encoding entity-header field is used as a modifier to the media-type."

`Content-Encoding` beschreibt dagegen nicht die Art des Inhalts, sondern zusätzliche Kodierungen oder Komprimierungen, die auf den Inhalt angewendet wurden, beispielsweise `gzip`.

Deshalb gibt es beide Angaben: `Content-Type` beschreibt den Inhalt selbst (einschließlich seiner Zeichenkodierung über `charset`), während `Content-Encoding` beschreibt, ob und wie dieser Inhalt zusätzlich kodiert oder komprimiert wurde.