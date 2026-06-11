### *F1: Was ist der Unterschied zwischen einem Parameter und einem Argument in Python?*

Ein Parameter ist eine Variable in der Definition einer Funktion, die als Platzhalter für einen Wert dient. Ein Argument ist der konkrete Wert, der beim Aufruf der Funktion übergeben wird.

### *F2: "Ein Argument kann entweder die Rolle eines Positions- oder eines Schlüsselwortarguments einnehmen." Stimmt diese Aussage? Erklären Sie, indem Sie beide Arten von Argumenten kurz definieren und dies durch geeignete Beispiele in Python veranschaulichen.*

Ja, die Aussage stimmt. Ein Positionsargument wird anhand seiner Reihenfolge an die Parameter einer Funktion übergeben. Ein Schlüsselwortargument wird dagegen explizit einem Parameter über seinen Namen zugewiesen.

Beispiel: 
```Python
def vorstellung(name, alter):
    print(name, alter)

vorstellung("Leo", 10)              # Positionsargumente
vorstellung(alter=10, name="Leo")   # Schlüsselwortargumente
```

### *F3: Was sind Parameter mit Standardwerten? Gelten Argumente, die beim Funktionsaufruf an solche Parameter gebunden werden, eher als Positions- oder Schlüsselwortargumente? Überlegen Sie.*

Standardwerte gehören zu Parametern und legen einen Ersatzwert fest, falls kein Argument übergeben wird. Die beim Aufruf übergebenen Werte können dabei sowohl als Positionsargumente als auch als Schlüsselwortargumente gebunden werden.

Beispiel: 
```Python
def vorstellung(name, alter=18):
    print(name, alter)

vorstellung("Leo")                 # Positionsargument, alter = Standardwert 18
vorstellung("Leo", 10)             # Positionsargumente
vorstellung(alter=10, name="Leo")  # Schlüsselwortargumente
```

### *F4: Finden Sie die Defekte in den folgenden Funktionsaufrufen. Geben Sie jeweils einen reparierten Aufruf an:*

1. 

Falsch:
```Python
def foo(a, b, c):
    return a+b+c
print(foo(1, b=2, 3))
```

Der Versuch, Positionsargumente nach einem Schlüsselwortargument zu übergeben funktioniert nicht.

Korrigiert:
```Python
def foo(a, b, c):
    return a+b+c
print(foo(1, b=2, c=3))
```

2.

Falsch:
```Python
def foo(a, b, c):
    return a+b+c
print(foo(1, 2, b=3))
```

Die Übergabe eines Schlüsselwortarguments mit dem Namen eines Parameters, der bereits einen Wert erhalten hat, funktioniert nicht.

Korrigiert:
```Python
def foo(a, b, c):
    return a+b+c
print(foo(a=1, c=2, b=3))
```

3.

Falsch:
```Python
def foo(a, b, c=0):
    return a+b+c
print(foo(a=1, b=2, 3))
```
Der Versuch, Positionsargumente nach einem Standardwert / Schlüsselwortargument zu übergeben funktioniert nicht.

Korrigiert:
```Python
def foo(a, b, c=0):
    return a+b+c
print(foo(a=1, b=2))
```

oder

Korrigiert:
```Python
def foo(a, b, c):
    return a+b+c
print(foo(a=1, b=2, c=3))
```

### *F5: Überlegen Sie: Warum sollen überhaupt Positionsargumente vor Schüsselwortargumenten kommen?*

Positionsargumente müssen vor Schlüsselwortargumenten stehen, damit die Zuordnung der Werte eindeutig und ohne Mehrdeutigkeit erfolgen kann. Würden Positionsargumente nach Schlüsselwortargumenten erlaubt sein, wäre nicht klar, ob sie sich noch auf die verbleibenden Parameter beziehen oder die bereits per Name gesetzte Zuordnung verletzen.

### *F6: Geben Sie für jede der folgenden Spezifikationen die jeweilige Signatur der Funktion taschenrechner() für einen einfachen Taschenrechner in Python an. Die Funktion soll einen mathematischen Operator (+, -, *, /) als String sowie zwei Eingabezahlen entgegennehmen.* 

Variante 1: Die Funktion verwendet nur Positionsargumente.

```Python
taschenrechner(zahl1, operator, zahl2, /)
```

Variante 2: Die Funktion verwendet nur Schlüsselwortargumente.

```Python
taschenrechner(*, zahl1, operator, zahl2)
```

Durch das Einfügen eines "*" in den Funktionsparametern wird festgelegt, dass alle nachfolgenden Argumente beim Funktionsaufruf als Schlüsselwortargumente angegeben werden müssen.

Variante 3: Der mathematische Operator ist zwangsweise ein Schlüsselwortargument, während die beiden Eingabezahlen zwangsweise Positionsargumente sind.

```Python
taschenrechner(zahl1, zahl2, /, *, operator)
```

Variante 3 ist am sinnvollsten, weil die Zahlen als Positionsargumente übergeben werden und der Operator klar als Schlüsselwortargument erkennbar ist. Das macht die Funktion leichter verständlich und weniger fehleranfällig.

### *F7: Würden Sie für folgenden Funktionen irgendwelche Beschränkungen der Argumentübergabe einführen? Begründen Sie. Bedenken Sie, wie gut oder schlecht man einem Argument seine Rolle ansehen kann.*

```Python
aktualisiere_student_adresse(matrikelnummer, *, neues_land, neue_stadt, neue_plz, neue_strasse, neue_hausnummer)
```
Die Adresselemente werden als Schlüsselwortargumente erzwungen, damit ihre Bedeutung klar ist und keine Vertauschungen passieren.

```Python
formattiere_text(text, *, uppercase=False, reverse=False, strip=False, replace=None)
```
Die Optionen werden als Schlüsselwortargumente festgelegt, damit die verschiedenen Formatierungen leicht verständlich und unabhängig von der Reihenfolge sind.

```Python
ist_rechtwinkliges_dreieck(seitenlaenge1, seitenlaenge2, seitenlaenge3)
```
Die Seitenlängen werden als Positionsargumente übergeben, da ihre Reihenfolge eindeutig ist und sie gleichartige Werte darstellen.