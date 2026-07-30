### *F1: Welche Prinzipien sind für Ihr persönliches Debuggingleben am vielversprechendsten? Warum?*

Besonders vielversprechend finde ich das Prinzip **„It’s not lost, you are“**. Es erinnert mich daran, bei der Fehlersuche systematisch vorzugehen und festzuhalten, was ich bereits geprüft habe. Ich neige sonst manchmal dazu, verschiedene Stellen ohne klare Reihenfolge auszuprobieren.

Hilfreich finde ich außerdem **„Think back“**. Wenn ein Programm vorher funktioniert hat, kann ich mit Git oder der Änderungshistorie prüfen, was ich zuletzt verändert habe. Dadurch lässt sich die Suche häufig stark eingrenzen.

Auch **„You’re looking right at it“** passt gut zu mir. Manchmal lese ich den Code so, wie ich glaube, dass er funktionieren sollte, und übersehe dabei, was tatsächlich dort steht. Dann hilft es, den Code Zeile für Zeile durchzugehen, Variablenwerte aufzuschreiben oder ihn einer anderen Person zu erklären.

---

### *F2: Welche Prinzipien sind für Ihr persönliches Debuggingleben am wenigsten vielversprechend? Warum?*

Weniger hilfreich finde ich **„Remember the three c’s“**, also Comfort, Calmness und Confidence. Ruhe ist beim Debuggen zwar sinnvoll, das Prinzip zeigt mir aber nicht direkt, an welcher Stelle ich nach dem Defekt suchen sollte.

Auch der **„Camouflage effect“** ist für meine bisherigen Programme weniger wichtig. Ich arbeite häufig mit kleineren Python-Programmen, in denen Präprozessor-Makros oder komplizierte Speicherzugriffe kaum vorkommen. Bei größeren Projekten oder anderen Programmiersprachen könnte das Prinzip aber wichtiger werden.

Am wenigsten würde ich mich zunächst auf **„It wasn’t you“** verlassen. Bei meinen eigenen Übungsprogrammen ist es meistens wahrscheinlicher, dass der Defekt in meinem Code liegt und nicht in Python, einer Bibliothek oder dem Betriebssystem. Diese Möglichkeit würde ich deshalb erst prüfen, nachdem ich meinen eigenen Code gründlich untersucht habe.

---

### *F3: Bei welcher Gelegenheit spielen zwei der Prinzipien gut zusammen?*

Die Prinzipien **„Think back“** und **„Look for domestic drift“** spielen gut zusammen, wenn ein Programm nach einer Änderung plötzlich nicht mehr funktioniert.

Zuerst kann ich mit Git oder der Änderungshistorie prüfen, welche Dateien und Zeilen zuletzt verändert wurden. Danach untersuche ich diese Stellen und verfolge einen falschen Wert von der sichtbaren Fehlerstelle rückwärts bis zu der Stelle, an der er erzeugt oder verändert wurde. Dadurch kombiniere ich die Suche nach der letzten Änderung mit einer systematischen Rückverfolgung des Defekts.