### *F1: Welche Programmaufrufe sind gültig und welche führen zu einem Fehler?*

Die ersten beiden Aufrufe sind gültig, da alle benötigten Argumente korrekt angegeben werden und den erwarteten Datentypen entsprechen.

**Aufruf 1**

```text
$ python argparsetest.py --config myconfig.cfg --maxdepth 3 --batch a.txt b.txt c.txt

Namespace(config='myconfig.cfg', maxdepth=3, batch=['a.txt', 'b.txt', 'c.txt'])
```

**Aufruf 2**

```text
$ python argparsetest.py -c foo.conf --depth 5 -b file1.txt

Namespace(config='foo.conf', maxdepth=5, batch=['file1.txt'])
```

Die folgenden Aufrufe sind ungültig und erzeugen eine Fehlermeldung.

**Aufruf 3**

Bei `--batch` muss mindestens ein Dateiname angegeben werden. Da kein Argument folgt, kann argparse den Aufruf nicht verarbeiten.

```text
$ python argparsetest.py --config myconfig.cfg --batch

usage: argparsetest.py [-h] [--config configfile] [--maxdepth N] [--batch file [file ...]]
argparsetest.py: error: argument --batch/-b: expected at least one argument
```

**Aufruf 4**

Für `--maxdepth` wird eine Ganzzahl erwartet. Der Wert `abc` ist kein gültiger Integer und führt deshalb zu einem Fehler.

```text
$ python argparsetest.py -b report.txt --maxdepth abc

usage: argparsetest.py [-h] [--config configfile] [--maxdepth N] [--batch file [file ...]]
argparsetest.py: error: argument --maxdepth/--depth/-m/-d: invalid int value: 'abc'
```