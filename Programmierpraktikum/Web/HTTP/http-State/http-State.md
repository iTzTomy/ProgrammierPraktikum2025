### *F1: Recherchieren Sie und erklären Sie für folgende Anwendungsfälle, wie die Zustandslosigkeit von HTTP entscheidend für die Skalierbarkeit ist: Content Delivery Networks (CDNs); Lastverteilung (load balancing) bei eCommerce-Anbietern.*

Bei CDNs hilft die Zustandslosigkeit, weil einzelne Dateien wie Bilder, CSS oder JavaScript unabhängig von früheren Anfragen ausgeliefert und leicht auf viele Server verteilt werden können. Ein CDN-Server muss also keinen Benutzerzustand kennen, um eine Ressource auszuliefern.

Bei Lastverteilung in eCommerce-Systemen hilft Zustandslosigkeit, weil verschiedene Anfragen eines Benutzers an unterschiedliche Server verteilt werden können. Der Login- oder Warenkorbzustand wird nicht direkt durch HTTP gespeichert, sondern z. B. über eine Session-ID im Cookie und serverseitige Session-Daten oder eine Datenbank wiedergefunden.

---

### *F2: Erklären Sie den Unterschied zwischen Cookies und Sessions. Warum werden beide Mechanismen oft zusammen verwendet?*

Cookies werden im Browser gespeichert und bei passenden Anfragen automatisch an den Server mitgeschickt. Sessions sind serverseitige Daten, die zu einem Benutzer oder einer Anmeldung gehören.

Beide Mechanismen werden oft zusammen verwendet, weil das Cookie nur eine Session-ID enthält. Mit dieser ID kann der Server die passenden Session-Daten finden, zum Beispiel den Login-Status oder den Warenkorb.

---

### *F3: Ein Online-Shop möchte folgende Funktionen implementieren: Benutzer soll angemeldet bleiben; Warenkorbinhalte sollen gespeichert werden; Bevorzugte Sprache soll gesetzt werden; Besuchsstatistiken sollen erfasst werden. Erklären Sie, welche dieser Funktionen am besten durch Cookies, Sessions-mittels-Cookies oder alternative Speichermechanismen umgesetzt werden sollten und begründen Sie Ihre Entscheidung.*

Der Login sollte am besten über eine Session mittels Cookie umgesetzt werden. Das Cookie enthält dabei nur eine Session-ID, während die eigentlichen Login-Daten auf dem Server bleiben.

Der Warenkorb sollte ebenfalls über eine Session mittels Cookie oder serverseitig in einer Datenbank gespeichert werden. So bleiben die Warenkorbdaten kontrolliert auf dem Server und können dem Benutzer über die Session-ID zugeordnet werden.

Die bevorzugte Sprache kann gut direkt in einem Cookie gespeichert werden, weil es nur eine einfache Einstellung ist und der Server sie bei jeder Anfrage direkt auslesen kann.

Besuchsstatistiken können über Tracking-Cookies oder ähnliche Kennungen umgesetzt werden. Damit kann ein Benutzer bei späteren Besuchen wiedererkannt werden, ohne dass er eingeloggt sein muss.

---

### *F4: Eine Website möchte sowohl Login-Informationen für 30 Tage speichern als auch temporäre Daten zur Sortier-Ordnung einer Tabelle table1 nur für die aktuelle Browsersitzung. Wie würden die entsprechenden Set-Cookie Header aussehen, wenn das Cookie vor Ausspionieren geschützt sein soll?*

Für den Login über 30 Tage:

Set-Cookie: session_id=abc123; Max-Age=2592000 (30 × 24 × 60 × 60 = 2592000); HttpOnly; Secure; SameSite=Strict

Für die Sortier-Ordnung nur während der aktuellen Browsersitzung:

Set-Cookie: table1_sort=ascending; HttpOnly; Secure; SameSite=Strict
