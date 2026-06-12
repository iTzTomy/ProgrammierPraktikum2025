### *F1: Ist diese Methodik für Sie persönlich ein sinnvoller Ansatz zum Finden von Defekten?*

Ja, für mich ist diese Methodik sinnvoll. Besonders hilfreich finde ich die Einteilung der Defekte nach ihrer Entstehungsphase, also Konzeption, Ausdruck und Transkription. Dadurch bekommt die Fehlersuche mehr Struktur und man kann besser überlegen, an welcher Stelle ein Problem entstanden sein könnte.

Sinnvoll finde ich auch, den Entwurf vorher aufzuschreiben und zu prüfen. Ergänzen würde ich für mich automatisierte Tests, weil dadurch Versagen früher sichtbar werden.

---

### *F2: In welchem der Schritte tappen Sie persönlich besonders oft in Fehlerquellen? Warum?*

Bei mir passiert das meistens in der Konzeptionsphase. Dort mache ich manchmal falsche Annahmen über Eingaben, Zustände oder übersehe bestimmte logische Fälle.

Solche Defekte sind besonders schwierig, weil der Code äußerlich korrekt aussehen oder sogar ohne Fehler laufen kann, obwohl mein Verständnis des Problems unvollständig war. Tippfehler oder einfache sprachliche Fehler finde ich dagegen schneller, weil die IDE viele davon direkt erkennt.

---

### *F3: Welche Strategie aus 13.4 bis 13.6 möchten Sie verwenden, um Ihre Fehlerquellen zu minimieren? Warum diese?*

Ich möchte den Entwurf vorher kurz als Pseudocode aufschreiben und anschließend mit Fragen prüfen, welche Annahmen ich mache, ob diese Annahmen gültig sind und ob wichtige Fälle fehlen.

Diese Strategie passt gut zu meinen Fehlerquellen, weil meine Probleme oft schon im Verständnis oder in der Logik entstehen. Wenn ich die Idee vorher schriftlich formuliere, fallen falsche Annahmen eher auf, bevor ich den eigentlichen Code schreibe.

Zusätzlich kann ein kleiner Prototyp helfen. Ein Prototyp macht den Entwurf ausführbar, sodass Denkfehler früher sichtbar werden.

---

### *F4: Kann man diese Fehlerquellen absolut verhindern? Warum?*

Nein, vollständig verhindern kann man diese Fehlerquellen nicht. Die Strategien können das Risiko verringern und helfen, Defekte früher zu entdecken, aber sie machen Menschen nicht unfehlbar.

Außerdem kann ein Compiler oder Interpreter nur prüfen, ob der Code formal gültig ist. Er kann aber nicht sicher wissen, ob der Code wirklich das tut, was der Programmierer beabsichtigt hat.

---

### *F5: Vergleich der Conventions aus 13.5 mit PEP 8. Welche Regeln fehlen in PEP 8? Warum?*

Viele Regeln sind ähnlich, zum Beispiel sprechende Namen, sinnvolle Kommentare, eine begrenzte Zeilenlänge, Leerzeichen um Operatoren und möglichst übersichtlicher Code.

Einige Regeln aus dem Buch stehen aber nicht direkt in PEP 8. Dazu gehört zum Beispiel die Regel, Namen so zu wählen, dass man sie nicht leicht vertippt oder verwechselt. PEP 8 warnt zwar vor einzelnen schlecht lesbaren Buchstaben wie `l`, `O` und `I`, ist dabei aber weniger streng.

Außerdem enthält das Buch Regeln für andere Programmiersprachen wie C++ oder Java, zum Beispiel zu Header-Dateien, `switch`/`break` oder `do-while`. Diese Regeln fehlen in PEP 8, weil sie für Python nicht passen.

Auch die Empfehlung, bei Ausdrücken mit mehreren Operatoren zusätzliche Klammern zu setzen, steht so nicht als allgemeine Regel in PEP 8. Der Grund ist, dass PEP 8 speziell ein Stil-Leitfaden für Python ist, während das Buch allgemeiner Defekte vermeiden möchte und deshalb auch sprachübergreifende Regeln enthält.