### *F1: Was ist der wichtigste Unterschied zwischen Copyleft-Lizenzen und freizügigen ("permissive") Lizenzen?*

Copyleft-Lizenzen verlangen, dass abgeleitete Werke unter denselben oder kompatiblen Lizenzbedingungen weitergegeben werden. Sie wirken damit „viral“.

Freizügige (permissive) Lizenzen erlauben dagegen die Weiterverwendung und Veränderung des Codes, ohne dass das abgeleitete Werk unter derselben Lizenz veröffentlicht werden muss. Meist müssen lediglich Urheberhinweise erhalten bleiben.

---

### *F2: Warum sind manche Creative Commons-Lizenzen keine Open-Source-Lizenzen?*

Manche Creative-Commons-Lizenzen enthalten die Module NC (No Commercial Use) oder ND (No Derivatives). Dadurch wird entweder die kommerzielle Nutzung oder die Erstellung abgeleiteter Werke verboten. Dies widerspricht der Open-Source-Definition, weshalb solche Creative-Commons-Lizenzen keine Open-Source-Lizenzen sind.

---

### *F3: Was ist der wichtigste Unterschied zwischen der MIT-Lizenz und Public Domain?*

Bei der MIT-Lizenz bleiben Urheberrecht und Lizenz erhalten und es gibt einen Haftungs- und Gewährleistungsausschluss. Bei Public Domain werden die Urheberrechte aufgegeben. Laut dem Text besteht dabei der Nachteil, dass kein Haftungsausschluss enthalten sein muss.

---

### *F4: Wie findet man (üblicherweise) heraus, welche Lizenz eine Open-Source-Bibliothek hat?*

Üblicherweise findet man die Lizenz in einer Datei wie LICENSE oder LICENSE.txt im Projektverzeichnis. Häufig wird sie zusätzlich in der README-Datei genannt. GitHub zeigt die erkannte Lizenz oft direkt im Repository an.

---

### *F5: Welche Open-Source-Lizenz wählen Sie? Warum?*

Ich würde die MIT-Lizenz wählen. Sie erlaubt anderen die freie Nutzung, Veränderung und Weiterverbreitung der Bibliothek, verlangt aber weiterhin die Beibehaltung der Urheberhinweise. Außerdem enthält sie einen Haftungsausschluss und ist mit vielen anderen Projekten kompatibel.

---

### *F6: Beschreiben Sie, was Sie bei der Benutzung von XY beachten müssen. Besprechen Sie dabei insbesondere, wann Sie für die Verwendung von XY ihre Lizenz für B ändern müssten. Können Sie sie dann auch tatsächlich ändern? Wollen Sie?*

#### *XY referenziert keine Lizenz.*

Ohne Lizenz gilt das normale Urheberrecht. Der Code darf zwar angesehen werden, darf aber grundsätzlich nicht verwendet, verändert oder weiterverbreitet werden. XY sollte daher nicht in B verwendet werden.

#### *XY unterliegt der MIT-Lizenz.*

Die MIT-Lizenz ist sehr freizügig. XY kann in B verwendet werden, solange die Lizenzhinweise erhalten bleiben. Die Lizenz von B muss normalerweise nicht geändert werden.

#### *XY unterliegt der GNU GPLv3-Lizenz.*

Die GPLv3 ist eine Copyleft-Lizenz. Wenn B auf XY aufbaut und verteilt wird, muss B unter einer kompatiblen GPL-Lizenz veröffentlicht werden. In diesem Fall müsste die ursprünglich gewählte MIT-Lizenz aufgegeben werden.

Ob man die Lizenz tatsächlich ändern kann, hängt davon ab, ob man alleiniger Urheber des Projekts ist. Bei Beiträgen anderer Personen wäre deren Zustimmung erforderlich.

#### *XY unterliegt der Apache Lizenz 2.0.*

Die Apache-Lizenz 2.0 ist eine permissive Lizenz. XY kann in der Regel verwendet werden, ohne dass die Lizenz von B geändert werden muss. Allerdings müssen die Lizenz- und Copyright-Hinweise beachtet werden.