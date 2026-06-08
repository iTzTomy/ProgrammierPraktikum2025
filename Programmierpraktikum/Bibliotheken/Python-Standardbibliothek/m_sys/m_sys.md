### *F1: Nach wie vielen Verschachtelungen bricht Python ab (`sys.getrecursionlimit`)? Wann ist das ein Problem?*

Standardmäßig erlaubt Python etwa **1000 rekursive Aufrufe**. Wird diese Grenze überschritten, löst Python einen `RecursionError` aus. Probleme können dabei entstehen, wenn rekursive Funktionen sehr tief verschachtelte Datenstrukturen oder große Suchbäume verarbeiten müssen.

---

### *F2: Ein unbekanntes Modul aus `sys.modules` erklären*

Modul: **`zipimport`**

Das Modul `zipimport` ermöglicht es Python, Module und Pakete direkt aus ZIP-Dateien zu importieren. Dadurch können Programme oder Bibliotheken auch ohne vorheriges Entpacken verwendet werden.

---

### *F3: Welcher der `sys.path`-Einträge ist der Ort der Module, die Sie mit `pip` zusätzlich installiert haben?*

Die zusätzlich mit `pip` installierten Module befinden sich typischerweise im Verzeichnis:

```text
/usr/local/lib/python3.13/dist-packages
```

In diesem Verzeichnis werden zusätzliche Pakete gespeichert, die nicht zur Standardbibliothek von Python gehören.