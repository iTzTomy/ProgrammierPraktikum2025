### *F1: Schauen Sie sich die Manpages von `find` und `grep` an. Wie finden Sie diese Manpages?*

Die Manpages von `find` und `grep` sind sehr ausführlich und enthalten viele Optionen. Dadurch sind sie zwar hilfreich, wirken am Anfang aber auch etwas lang und überwältigend.

---

### *F2: Schauen Sie sich die Manpage von `wc` an. Wie finden Sie im Vergleich zu den vorherigen diese Manpage?*

Die Manpage von `wc` ist im Vergleich deutlich kürzer und übersichtlicher. Dadurch findet man schneller die wichtigsten Optionen und versteht den Befehl leichter.

---

### *F3: Wie gibt man eine reine Liste der Namen aller `.md`-Dateien im aktuellen Verzeichnis aus, die das Wort „meistens“ enthalten?*

Dafür kann man `grep` benutzen, weil dieses Kommando Dateien nach Text durchsuchen kann. Mit der Option `--files-with-matches` werden nur die Dateinamen ausgegeben, in denen das gesuchte Wort vorkommt.

```bash
grep --files-with-matches "meistens" *.md
```

---

### *F4: Probieren Sie `--help` für das Kommando `cd` aus. Was haben Sie Neues darüber gelernt?*

Ich habe neu gelernt, dass `cd` Optionen wie `-L` und `-P` hat. Mit `-L` folgt `cd` symbolischen Links logisch, während `-P` den echten physischen Pfad auflöst.