# A2

with open("encoding/datei1", mode="rt") as f:
    content = f.read()
print(content)

# A3

with open("encoding/datei1", mode="rt", encoding="utf-8") as f:
    content = f.read()
print(content)

# A4 & A5 & A6 & A7 & A8

filenames = [f"encoding/datei{i+1}" for i in range(4)]

encodings = ['utf8', 'cp500', 'iso-8859-1', 'iso-8859-9', 'EBCDIC-CP-BE']

for filename in filenames:
    for encoding in encodings:
        try:
            with open(filename, mode="rt", encoding=encoding, errors="strict") as f:
                content = f.read()
                print(f"\n Decoding {filename} with {encoding}\n")
                print(content)
        except UnicodeDecodeError:
            print(f"\n Decoding {filename} with {encoding}\n")
            print("Decode-Error")

# A9

for filename in filenames:
    for encoding in encodings:
        try:
            with open(filename, mode="rb") as f:    # Datei im Binärmode öffnen
                byteContent = f.read()
                print(f"\n Decoding {filename} with {encoding}\n")
                content = byteContent.decode(encoding)  # explizit dekodieren
                print(content)
        except UnicodeDecodeError:
            print(f"\n Decoding {filename} with {encoding}\n")
            print("Decode-Error")