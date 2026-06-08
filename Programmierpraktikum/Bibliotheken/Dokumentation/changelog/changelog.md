### *A1: Nennen Sie einen Aspekt, der Ihnen daran gut gefällt.*

Mir gefällt, dass die Änderungen nach Versionen gruppiert und in umgekehrt chronologischer Reihenfolge aufgeführt werden. Dadurch sieht man sofort, was sich in der neuesten Version geändert hat.

---

### *A2: Nennen Sie einen zweiten Aspekt, der verbesserungswürdig wäre.*

Verbesserungswürdig ist, dass die Änderungen nicht nach Kategorien wie *Added*, *Changed*, *Fixed* oder *Removed* gruppiert sind. Dadurch wird das Changelog bei längeren Versionseinträgen etwas unübersichtlicher und man erkennt schwieriger, um welche Art von Änderung es sich handelt.

---

### *F3: Warum benutzt Django wohl diese Form?*

Django ist ein sehr großes und langjähriges Projekt mit vielen Veröffentlichungen. Ein einziges Changelog würde schnell unübersichtlich werden. Durch separate Release Notes für jede Version können Änderungen, neue Funktionen, Fehlerbehebungen und mögliche Inkompatibilitäten deutlich ausführlicher beschrieben werden.

---

### *F4: Angenommen, Sie entwickeln eine Webanwendung mit Django, die derzeit mit Django Version 4.1.7 läuft und wollen jetzt ein Upgrade auf die Version 5.0.4 machen. Welche Dateien müssen Sie studieren, um die wichtigsten Dinge zu überschauen, die bei dieser Umstellung schiefgehen könnten und vielleicht Änderungen an Ihrer Webanwendung verlangen? Welche Abschnitte in diesen Dateien müssen Sie beachten?*

Ich würde die Release Notes der Hauptversionen zwischen 4.1.7 und 5.0.4 lesen, insbesondere:

- Django 4.2 release notes
- Django 5.0 release notes

Dabei würde ich vor allem die Abschnitte zu:

- Backwards-incompatible changes
- Deprecated features
- Removed features

beachten, da diese Änderungen Anpassungen an der eigenen Anwendung erforderlich machen können.

---

### *F5: Welche Abschnitte in welchen Dateien brauchen Sie zusätzlich, wenn Sie auch noch tolle neue Funktionalität mitbekommen möchten, die Sie vielleicht in Ihrer Webanwendung benutzen wollen?*

Zusätzlich würde ich in den Release Notes der Hauptversionen 4.2 und 5.0 die Abschnitte lesen, die neue Funktionen und Verbesserungen beschreiben.

Insbesondere interessieren die Bereiche:

- New features
- Features
- Added
- Verbesserungen der bestehenden Funktionalität

Diese Abschnitte zeigen, welche neuen Möglichkeiten Django inzwischen bietet.

---

### *F6: Inwiefern ist dieses Format bei Django gut? Wäre ein normales Changelog besser?*

Für ein großes Projekt wie Django ist dieses Format sehr sinnvoll. Die Release Notes erlauben ausführliche Erklärungen zu neuen Funktionen, Fehlerbehebungen, Sicherheitsproblemen und inkompatiblen Änderungen. Dadurch erhalten Entwickler genau die Informationen, die sie für ein Upgrade benötigen.

Ein klassisches Changelog wäre bei der Größe und Lebensdauer von Django wahrscheinlich zu umfangreich und unübersichtlich. Für kleinere Projekte kann ein normales Changelog ausreichend sein, für Django sind ausführliche Release Notes jedoch besser geeignet.
