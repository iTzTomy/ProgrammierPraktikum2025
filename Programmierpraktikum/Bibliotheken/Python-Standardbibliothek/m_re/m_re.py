import re
import collections
import datetime

log = """2025-10-22T00:48:50.008Z server01 DatabaseConnector [Warn]: Operation failed for user 421
2025-10-22T07:30:24.452Z server01 UserService [Info]: Operation pending for user 592
2025-10-22T08:07:45.961Z server01 PaymentGateway [Error]: Operation completed for user 664
2025-10-22T09:13:36.468Z server01 PaymentGateway [Info]: Operation completed for user 737
2025-10-22T10:39:19.163Z server01 PaymentGateway [Debug]: Operation failed for user 68
2025-10-23T03:40:56.106Z server01 DatabaseConnector [Info]: Operation started for user 389
2025-10-25T20:00:28.501Z server01 PaymentGateway [Info]: Operation completed for user 141
2025-10-25T23:04:31.945Z server07 UserService [Warn]: Operation failed for user 999
2025-10-26T03:38:07.881Z server01 UserService [Warn]: Operation started for user 704
2025-10-26T20:17:23.887Z server10 UserService [Warn]: Operation failed for user 919
2025-10-27T01:04:47.393Z server10 PaymentGateway [Warn]: Operation failed for user 999
2025-10-27T07:43:45.078Z server01 AuthController [Debug]: Operation pending for user 447
2025-10-27T21:05:57.722Z server01 UserService [Info]: Operation completed for user 671
2025-10-28T01:46:13.661Z server01 UserService [Info]: Operation started for user 185
2025-10-28T08:08:37.915Z server01 AuthController [Error]: Operation started for user 212
"""


# A1
match = re.search(r"\w+ \[Error\]", log)


# A2
if match:
    print("error found:", match.group(), "at position:", match.start(), match.end())
else:
    print("no error found")


# A3
match = re.search(r"(?P<service>\w+) \[(?P<type>Error|Warn)\]: (?P<message>.*)", log)
print("\nlog type:", match.group("type"),
      "\nservice:", match.group("service"),
      "\nmessage:", match.group("message"))


# A4
schema = re.compile(
    r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{3}Z "  # Zeitstempel
    r"\w+ "                                          # Server
    r"\w+ "                                          # Service
    r"\[\w+\]: "                                     # Log-Typ
    r".* user \d+")                                  # Nachricht User-ID

first_line = log.splitlines()[0]

if schema.fullmatch(first_line):
    print("\nfirst line matches the schema")
else:
    print("\nfirst line doesn't match the schema")


# A5
services = re.findall(r"(\w+) \[(?:Error|Warn)\]", log)
counter = collections.Counter(services)
print("\nmost errors or warnings occurred in service:", counter.most_common(1)[0][0])


# A6
print("\nmessages for user 999:")
for zeile in re.findall(r"^.* user 999$", log, re.MULTILINE):
    print(zeile)


# A7
error_after = re.search(r"^2025-10-(?:2[3-9]|3\d)T.*\[Error\].*$", log, re.MULTILINE)
if error_after:
    print("\nfound error after Oct. 22:", error_after.group(),
          "\nat position:", error_after.start(), error_after.end())
else:
    print("\nno error found after Oct. 22")


# A8
lines = log.splitlines()
last_parts = re.split(r" \[|\]: | ", lines[-1], maxsplit=4)
print("\nlast line:", last_parts)


# A9
def shift_time(match, hours):
    zeitstring = match.group()
    dt = datetime.datetime.strptime(zeitstring, "%Y-%m-%dT%H:%M:%S.%fZ")
    dt = dt + datetime.timedelta(hours=hours)
    return dt.strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
 
time_pattern = r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{3}Z"
adjusted = re.sub(time_pattern, lambda m: shift_time(m, 1), log)
print("\nadjusted time zone:")
print(adjusted)