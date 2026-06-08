import requests
import sys
import json

# A1
def do_get(url: str, searchstring: str):
    # Einen GET-Request an url senden und die Antwort auffangen
    response = requests.get(url)
 
    # Den HTTP-Status ausgeben
    print("Status:", response.status_code)
 
    # Laenge des Rumpfes in Zeichen und den tatsaechlich
    # erhaltenen URL ausgeben.
    print("received", len(response.text), "characters for", response.url)
    print("Encoding:", response.encoding)
 
    # Header einzeln ausgeben, Spezialheader (x-/X-) weglassen.
    print("Headers:")
    for name, value in response.headers.items():
        if name.lower().startswith("x-"):
            continue
        print("\t%s:\t%s" % (name, value))
 
    # Im Rumpf nach searchstring suchen und ab dort 250 Zeichen ausgeben.
    print("search for '%s':" % searchstring)
    position = response.text.find(searchstring)
    if position == -1:
        print("((not found))")
    else:
        print(response.text[position:position + 250])


# A3
def do_post(url: str, jsontext: str):
    # jsontext mit json laden und als JSON-Parameter mitsenden
    payload = json.loads(jsontext)
    response = requests.post(url, json=payload)
 
    # HTTP-Status ausgeben
    print("Status:", response.status_code)
 
    # dekodieren JSON/huebsch formatieren, serialisieren und ausgeben.
    data = response.json()
    print(json.dumps(data, indent=2))


# A2 & A4
if __name__ == "__main__":
    command = sys.argv[1]
    if command == "do_get":
        do_get(sys.argv[2], sys.argv[3])
    elif command == "do_post":
        do_post(sys.argv[2], sys.argv[3])
