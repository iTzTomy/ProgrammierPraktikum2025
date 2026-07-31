### *F1: Was wären mögliche Gründe, wenn Ihnen das System meldet, dass sich der `host_key` des entfernten Rechners geändert hat? Nennen Sie zwei Beispiele.*

Ein möglicher legitimer Grund ist, dass der entfernte Rechner neu installiert wurde und dabei neue Host-Keys erzeugt wurden.

Ein weiterer möglicher Grund ist ein Man-in-the-Middle-Angriff, bei dem die Verbindung auf einen falschen Server umgeleitet wird. Deshalb sollte man den neuen Fingerprint zuerst über eine vertrauenswürdige Quelle überprüfen.

---

### *F2: Beschreiben Sie kurz, was sich geändert hat.*

Bei der Anmeldung wird jetzt nicht mehr das Passwort des Benutzerkontos auf dem Zielserver verlangt, sondern das Passwort des privaten SSH-Schlüssels. Der private Schlüssel bleibt auf dem lokalen Rechner, während auf dem Server nur der öffentliche Schlüssel in `~/.ssh/authorized_keys` gespeichert ist.

---

### *F3: Was hat sich geändert?*

Das Passwort des privaten Schlüssels muss nicht mehr bei jeder SSH-Verbindung eingegeben werden. Es wird nur einmal beim Hinzufügen des Schlüssels zum SSH-Agenten abgefragt.

Der SSH-Agent speichert den entsperrten Schlüssel vorübergehend und verwendet ihn anschließend automatisch für weitere SSH-Anmeldungen.