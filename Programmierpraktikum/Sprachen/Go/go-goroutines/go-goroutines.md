### *F1: Rufen Sie testGo() in Ihrer main-Funktion auf. Was passiert — und warum ist das überraschend?*

Nur "Hello world!" wird ausgegeben, dies ist überraschend da "delayedGreeting("Hello world delayed!")" komplett fehlt. 

### *F2: Nennen Sie ein Beispiel aus dem Alltag (außerhalb der IT), bei dem Aufgaben sequentiell abgearbeitet werden müssen, und eines, bei dem Nebenläufigkeit sinnvoller ist.*

Zähneputzen (sequentiell):
Beim Zähneputzen müssen die Schritte wie Zahnpasta auftragen, Putzen und Ausspülen in einer festen Reihenfolge erfolgen.

Kochen (nebenläufig):
Beim Kochen können mehrere Dinge gleichzeitig passieren, z. B. während Wasser kocht, wird Gemüse geschnitten und die Soße vorbereitet.

### *F3: Stellen Sie sich vor, Sie sind der Scheduler. Sie verwalten 3 Threads, die alle gleichzeitig laufen wollen — aber Sie haben nur eine CPU. Was ist der Unterschied, wenn die Threads selbst entscheiden, wann sie pausieren — versus, wenn Sie entscheiden?*

Wenn Threads selbst entscheiden, wann sie pausieren, kann es passieren, dass sie nicht kooperieren und andere Threads verhungern ("Starvation"). Entscheidet hingegen der Scheduler, kann er die CPU-Zeit kontrolliert und fair auf alle Threads verteilen.

### *F4: Wie würden Sie entscheiden, welcher Thread als nächster läuft?*

Ich würde ein Round-Robin-Verfahren verwenden. Dabei erhält jeder Thread ein festes Zeitintervall. Nach Ablauf dieser Zeit wird der nächste Thread in der Warteschlange ausgeführt. So wird sichergestellt, dass alle Threads regelmäßig CPU-Zeit bekommen und keiner verhungert.

### *F5: Szenario 1: Stellen Sie sich vor, Sie schreiben einen Chat-Server, der eine Million Nutzer gleichzeitig bedienen muss. Für jeden Nutzer brauchen Sie einen eigenen "Arbeiter" (Thread). Warum würde Ihr Server wahrscheinlich abstürzen, wenn Sie dafür eine Million OS-Threads starten, während er mit einer Million Goroutinen stabil läuft?*

Da OS-Threads mehr Speicher verbrauchen (zwischen 512 KB und 8 MB) als Goroutinen (2 KB) und zwischen den Benutzer- und Kernelraum umschalten müssen, würden Sie das System mehr überlasten als Goroutinen.

### *F6: Szenario 2: In Ihrem Code oben haben Sie eine Goroutine gestartet, die nur wartet. Angenommen, Sie schreiben stattdessen eine Goroutine, die ununterbrochen rechnet (for { i++ }). Warum friert das Hauptprogramm dabei trotzdem nicht komplett ein?*

Weil der Go-Scheduler präemptiv arbeitet: selbst wenn eine Goroutine in einer Endlosschleife rechnet, unterbricht der Scheduler sie regelmäßig und gibt anderen Goroutinen und dem Hauptprogramm CPU-Zeit, sodass das Programm weiterhin reagiert.

