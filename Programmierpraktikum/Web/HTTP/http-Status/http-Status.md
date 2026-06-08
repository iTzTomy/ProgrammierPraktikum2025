### *F1: In welchen Situationen würde ein Server den Statuscode 100 Continue senden? Beschreiben Sie ein typisches Szenario und erklären Sie, warum dieser Code nützlich ist.*

Der Statuscode `100 Continue` wird häufig bei großen POST- oder PUT-Anfragen verwendet. Der Client sendet zunächst nur die Header. Wenn der Server die Anfrage akzeptiert, antwortet er mit `100 Continue` und der Client sendet anschließend den eigentlichen Request-Body.

Dies ist nützlich, weil große Datenmengen nicht unnötig übertragen werden müssen, wenn der Server die Anfrage ohnehin ablehnen würde.

---

### *F2: Welcher Unterschied besteht zwischen den Statuscodes 200 OK und 204 No Content? Wann würde man jeden der beiden verwenden? Geben Sie konkrete Beispiele.*

`200 OK` bedeutet, dass die Anfrage erfolgreich war und eine Antwort mit Inhalt zurückgegeben wird.

`204 No Content` bedeutet, dass die Anfrage erfolgreich war, aber kein Inhalt zurückgegeben wird.

Beispiel für `200 OK`:
- Abrufen einer Produktseite per GET.

Beispiel für `204 No Content`:
- Erfolgreiches Löschen einer Ressource per DELETE ohne weitere Rückgabe.

---

### *F3: Erklären Sie die subtilen Unterschiede zwischen 301 Moved Permanently, 302 Found und 303 See Other. Warum ist diese Unterscheidung in der Praxis wichtig?*

`301 Moved Permanently` bedeutet, dass eine Ressource dauerhaft unter einer neuen URL verfügbar ist.

`302 Found` bedeutet, dass die Umleitung nur vorübergehend ist.

`303 See Other` weist den Client an, die neue Adresse mit einer GET-Anfrage aufzurufen. Dies wird häufig nach einem erfolgreichen POST verwendet.

Die Unterscheidung ist wichtig, weil Browser, Suchmaschinen und APIs unterschiedlich auf dauerhafte, temporäre und POST-zu-GET-Umleitungen reagieren.

---

### *F4: Erklären Sie den Unterschied zwischen 301 Moved Permanently und 308 Permanent Redirect. Warum wurden die neuen 307/308-Codes eingeführt?*

Sowohl `301 Moved Permanently` als auch `308 Permanent Redirect` beschreiben eine dauerhafte Umleitung.

Bei `301` können Browser die HTTP-Methode ändern, beispielsweise von POST zu GET.

`308 Permanent Redirect` garantiert, dass die ursprüngliche HTTP-Methode und der Request-Body erhalten bleiben.

Die Codes `307` und `308` wurden eingeführt, damit HTTP-Methode und Request-Body bei Umleitungen eindeutig erhalten bleiben.

---

### *F5: Sie entwickeln eine Web-API und ein Client sendet einen POST-Request an einen Endpunkt, der nur GET-Requests akzeptiert. Welchen Statuscode sollten Sie zurückgeben?*

Der passende Statuscode ist `405 Method Not Allowed`, da die Ressource existiert, die verwendete HTTP-Methode jedoch nicht erlaubt ist.

---

### *F6: Ein Client überschreitet das Rate Limit (erlaubte Anzahl von Anfragen pro Zeiteinheit, z.B. 20 Requests pro Minute) Ihrer API. Welcher Statuscode ist angemessen?*

Der passende Statuscode ist `429 Too Many Requests`, da der Client mehr Anfragen sendet als erlaubt.

---

### *F7: Ein Webserver ist aufgrund eines Festplattendefekts nicht verfügbar. Welchen Statuscode sollte er zurückgeben?*

Der passende Statuscode ist `503 Service Unavailable`, da der Dienst vorübergehend nicht verfügbar ist.

---

### *F8: Stellen Sie sich vor, Sie betreiben einen Online-Video-Streaming-Dienst. Ordnen Sie die folgenden Situationen den passenden HTTP-Statuscode zu und begründen Sie Ihre Entscheidung.*

a) Ein Benutzer ruft erfolgreich die Startseite der Plattform auf.

`200 OK`, da die Anfrage erfolgreich verarbeitet wurde.

b) Während einer Live-Übertragung antwortet der Upstream-Streaming-Server nicht rechtzeitig, weil er überlastet ist.

`504 Gateway Timeout`, da ein vorgelagerter Server nicht rechtzeitig geantwortet hat.

c) Beim Abspielen einer Episode tritt auf dem Server ein unerwarteter Fehler in der Videotranscodierung auf.

`500 Internal Server Error`, da ein interner Serverfehler aufgetreten ist.

d) Ein Benutzer ruft die Seite einer Serie auf, die vor Monaten aus dem Angebot entfernt wurde.

`404 Not Found`, da die Ressource nicht mehr verfügbar ist.

e) Eine aktuelle Werbeaktion verschiebt den Zugriff auf einen Trailer vorübergehend auf eine andere URL.

`302 Found`, da die Umleitung nur temporär ist.

f) Eine beliebte Serie wurde dauerhaft auf eine neue URL verschoben, und alle zukünftigen Aufrufe sollen auf diese neue Adresse verweisen.

`301 Moved Permanently`, da die Ressource dauerhaft verschoben wurde.
