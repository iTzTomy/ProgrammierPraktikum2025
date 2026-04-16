### *F1: Nennen Sie durchnummeriert 6 bis 8 Detailregeln, die Sie bislang nicht (oder nicht konsequent) befolgen, aber wertvoll finden und sich künftig angewöhnen wollen.*

1. Wenn zusätzliche Leerzeichen verwendet werden, um Zuweisungen optisch auszurichten, soll um den "=" Operator stattdessen genau ein Leerzeichen stehen.
```python
# Correct:
x = 1
y = 2
long_variable = 3

# Wrong:
x             = 1
y             = 2
long_variable = 3
```
2. Bei * soll in der Regel kein Leerzeichen auf beiden Seiten stehen.
```python
# Correct:
i = i + 1
submitted += 1
x = x*2 - 1
hypot2 = x*x + y*y
c = (a+b) * (a-b)

# Wrong:
i=i+1
submitted +=1
x = x * 2 - 1
hypot2 = x * x + y * y
c = (a + b) * (a - b)
```
3. Zusammengesetzte Anweisungen (mehrere Befehle in einer Zeile) werden im Allgemeinen nicht empfohlen.
```python
# Correct:
if foo == 'blah':
    do_blah_thing()
do_one()
do_two()
do_three()
Rather not:

# Wrong:
if foo == 'blah': do_blah_thing()
do_one(); do_two(); do_three()
```
4. Inline-Kommentare sind unnötig und sogar störend, wenn sie Offensichtliches erklären. Das sollte man vermeiden.
```python
x = x + 1                 # Erhöhe x
```
Manchmal sind sie jedoch sinnvoll:
```python
x = x + 1                 # Korrektur für Randfall
```
5. Konstanten werden üblicherweise auf Modulebene definiert und in Großbuchstaben geschrieben, wobei Wörter durch Unterstriche getrennt werden.
```python
# Correct:
MAX_OVERFLOW

# Wrong:
MaxOverflow
```
6. Seit Jahrzehnten wurde empfohlen, nach binären Operatoren umzubrechen. Das kann jedoch die Lesbarkeit verschlechtern, da Operatoren optisch von ihren Operanden getrennt werden und schwerer zuzuordnen sind. Um dieses Problem zu lösen, folgt man in der Regel der mathematischen Konvention: Man bricht vor binären Operatoren um, sodass Operatoren und Operanden leichter zusammen erkennbar bleiben.
```python
# Correct:
# easy to match operators with operands
income = (gross_wages
          + taxable_interest
          + (dividends - qualified_dividends)
          - ira_deduction
          - student_loan_interest)

# Wrong:
# operators sit far away from their operands
income = (gross_wages +
          taxable_interest +
          (dividends - qualified_dividends) -
          ira_deduction -
          student_loan_interest)
```
7. Kontext-Manager sollten über separate Funktionen oder Methoden verwendet werden, wenn sie mehr tun als nur Ressourcen zu erwerben und freizugeben. Statt with conn: sollte eine klar benannte Methode wie with conn.begin_transaction(): verwendet werden, um den Zweck des Kontextes eindeutig zu machen.
```python
# Correct:
with conn.begin_transaction():
    do_stuff_in_transaction(conn)

# Wrong:
with conn:
    do_stuff_in_transaction(conn)
```
### *F2: Nennen Sie durchnummeriert 2 bis 4 Detailregeln, die Sie nicht (oder nicht in der gegebenen Form) sinnvoll finden. Begründen Sie. Soweit im Standard diese Regeln eine Begründung haben, muss ihre Begründung darauf Bezug nehmen.*

1. Ich halte die Regel, bei * keine Leerzeichen zu verwenden (z. B. x*x), nicht für sinnvoll, da PEP 8 grundsätzlich Leerzeichen um binäre Operatoren zur besseren Lesbarkeit empfiehlt, ich aber eine einheitliche Schreibweise mit Leerzeichen (z. B. x * x) als klarer und besser lesbar empfinde.
```python
# Correct:
i = i + 1
submitted += 1
x = x*2 - 1
hypot2 = x*x + y*y
c = (a+b) * (a-b)

# Wrong:
i=i+1
submitted +=1
x = x * 2 - 1
hypot2 = x * x + y * y
c = (a + b) * (a - b)
```
2. Ich finde die Regel, bei Default-Parametern und Keyword-Argumenten keine Leerzeichen um "=" zu verwenden (z. B. imag=0.0 statt imag = 0.0), nicht intuitiv, da ich einheitliche Abstände bei Operatoren bevorzugen würde, PEP 8 begründet dies jedoch mit der besseren Unterscheidbarkeit zwischen Zuweisung und Funktionsaufruf-Syntax.
```python
# Correct:
def complex(real, imag=0.0):
    return magic(r=real, i=imag)

# Wrong:
def complex(real, imag = 0.0):
    return magic(r = real, i = imag)
```
3. None immer mit is oder is not vergleichen. None ist ein spezielles Singleton-Objekt in Python. Deshalb sollte man nicht prüfen, ob zwei Werte „gleich“ sind, sondern ob es sich um exakt dasselbe Objekt handelt. Verwende daher immer is bzw. is not für None-Vergleiche.
```python
# Correct:
if foo is not None:

# Wrong:
if not foo is None:
```