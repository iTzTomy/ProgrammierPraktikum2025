### *F1: Angenommen, Sie würden sich im Sinne von 11.3 entschließen, einige der Ideen von 11.4 aufzugreifen und Defektepisoden damit zu protokollieren. Welche Teile von 11.4 würden Sie dann benutzen?*

Bei den allgemeinen Informationen würde ich festhalten, mit welcher Methode der Defekt entdeckt wurde, welchen Umfang er hatte und wie lange die Diagnose und Korrektur gedauert haben. Wer den Defekt gemeldet hat, wäre für meine allein bearbeiteten Aufgaben dagegen weniger wichtig.

Bei der Beschreibung des Symptoms würde ich hauptsächlich Laufzeitprobleme dokumentieren, zum Beispiel falsche Ausgaben, abgelehnte gültige Eingaben oder nicht terminierende Programme. Probleme beim Linken oder mit dem Compiler würde ich weglassen, da sie bei Python kaum relevant sind.

Bei den Ursachen würde ich Probleme mit den Anforderungen, Datenstrukturen, Algorithmen und Schnittstellen berücksichtigen. Von den Coding Errors würde ich vor allem Reference Errors, Control-flow Problems, Missing Operations, Invalid Expressions, Typographical Errors und External Software Problems verwenden. Sehr spezielle Kategorien zu Zeigern oder manueller Speicherverwaltung würde ich nicht übernehmen.

---

### *F2: Welche scheinen Ihnen davon am vermutlich nützlichsten? Warum glauben Sie das?*

Am nützlichsten erscheinen mir die Beschreibung des Symptoms, die Ursache des Defekts und die benötigte Zeit. Dadurch könnte ich später erkennen, welche Arten von Defekten bei mir häufiger auftreten und wie aufwendig ihre Behebung normalerweise ist.

Auch die Methode, mit der ein Defekt entdeckt wurde, wäre hilfreich. Wenn viele Defekte erst beim manuellen Ausprobieren auffallen, könnte das zum Beispiel darauf hinweisen, dass mehr automatisierte Tests sinnvoll wären.

---

### *F3: Sichten Sie die Aufgaben der Gruppe Python-mlh oder der Gruppe Python-linkcheck. Haben Sie die Neigung, die oben benannten Teile von 11.4 tatsächlich einzusetzen, wenn (und falls) Sie diese Aufgaben bearbeiten? Wenn nein: Was hält Sie ab? Wenn ja: Denken Sie, dass es tatsächlich dazu kommen wird?*

Ja, grundsätzlich hätte ich bei diesen Aufgaben die Neigung, die ausgewählten Informationen zu protokollieren. Besonders sinnvoll wären für mich das beobachtete Symptom, die Ursache, die verwendete Untersuchungsmethode und die benötigte Zeit.

Ich denke aber, dass es nur teilweise tatsächlich dazu kommen würde. Das zusätzliche Protokollieren kostet Zeit und kann während der Fehlersuche schnell vergessen werden. Wahrscheinlicher wäre die Nutzung, wenn bereits eine kurze Vorlage vorhanden ist, die nach jeder Defektepisode in wenigen Minuten ausgefüllt werden kann.

---

### *F4: Wenn eben die Antwort „ja“ gelautet hat, besuchen Sie bitte die Webseite Ihres Git-Repos und sichten Sie dort die Funktionalität des Issue Trackers. Bei einem Repo, an dem man wie hier allein arbeitet, könnte man den ja für die Datensammlung einsetzen. Welche Stärken hätte das? Welche Schwächen? Welche Lösung käme alternativ in Frage? Vorteile? Nachteile?*

Eine Stärke des Issue Trackers ist, dass jede Defektepisode getrennt und strukturiert dokumentiert werden kann. Issues können mit Labels kategorisiert, mit Commits verbunden und später durchsucht oder gefiltert werden. Außerdem bleibt die gesamte Entwicklungsgeschichte direkt beim Projekt.

Eine Schwäche ist der zusätzliche Aufwand. Bei einem kleinen Projekt und nur einer bearbeitenden Person kann das Erstellen und Pflegen vieler Issues übertrieben wirken. Statistische Auswertungen der erfassten Daten sind außerdem nur eingeschränkt möglich.

Eine Alternative wäre eine Markdown- oder CSV-Datei im Repository. Diese wäre schnell auszufüllen, würde zusammen mit dem Code versioniert und könnte frei an die benötigten Kategorien angepasst werden. Dafür wären die Einträge weniger übersichtlich getrennt und könnten nicht so bequem mit Labels, Kommentaren oder einzelnen Commits verknüpft werden.

---

### *F5: Unter welchen Umständen hielten Sie die Anwendung der Ideen aus 11.5 oder 11.6 für sinnvoll? Erwarten Sie, dass Sie je solche Umstände haben werden?*

Die Cause-and-event Charting-Methode aus 11.5 würde ich verwenden, wenn ein komplexer Defekt durch eine längere zeitliche Abfolge mehrerer Ereignisse entstanden ist. Damit könnte nachvollzogen werden, welche Ereignisse und Bedingungen nacheinander zum Versagen geführt haben.

Die Fault-tree Analysis aus 11.6 wäre sinnvoll, wenn mehrere unabhängige Ursachen, Komponenten oder Prozesse für ein Versagen verantwortlich sein könnten. Durch die logischen UND- und ODER-Verbindungen könnte man darstellen, welche Kombinationen den Defekt verursachen können.

Bei meinen derzeitigen kleineren Python-Aufgaben erwarte ich solche Situationen eher selten, da diese Methoden dafür wahrscheinlich zu aufwendig wären. Bei größeren Projekten mit mehreren Komponenten, Prozessen oder beteiligten Personen könnten sie später aber sinnvoll werden.