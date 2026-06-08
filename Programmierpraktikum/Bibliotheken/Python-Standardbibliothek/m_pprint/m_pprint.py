import json
import pprint


# A1
with open("m_pprint.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# F1
print(data)


# A2
print("\npretty print:")
pprint.pprint(data)

# A3
pp = pprint.PrettyPrinter(indent=4, depth=1, sort_dicts=False)


# A4
print("\nwith PrettyPrinter object:")
pp.pprint(data[1])
pp.pprint(data[3])