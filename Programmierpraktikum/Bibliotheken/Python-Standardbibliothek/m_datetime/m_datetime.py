# A1

import datetime as dt

# A2

current_time = dt.datetime.now()

print("aktuelle Zeit:", current_time)

# A3

testTime = dt.datetime(2024, 12, 1, 13, 9)

# A4

formatedTime = testTime.strftime("%A, der %d. %B %Y, %H:%M Uhr")
print("formatierte Zeit:", formatedTime)

# A5

stringTime = "2024-12-15##13:09:44"

parsedTime = dt.datetime.strptime(stringTime, "%Y-%m-%d##%H:%M:%S")
print("geparste Zeit:", parsedTime)

# print(parsedTime.tzinfo)

# A6

from zoneinfo import ZoneInfo

berlin_time = parsedTime.replace(tzinfo=ZoneInfo("Europe/Berlin"))

print("Berliner Zeit:", berlin_time)
# print("Zeitzone:", berlin_time.tzname())

# A7

caracas_time = parsedTime.replace(tzinfo=ZoneInfo("America/Caracas"))

print("Carcas Zeit:", caracas_time)
# print("Zeitzone:", caracas_time.tzname())

# A8

print("Berlin UTC-Abstand:", berlin_time.utcoffset())
print("Caracas UTC-Abstand:", caracas_time.utcoffset())

# A9

caracas_utc_time = caracas_time - caracas_time.utcoffset()
caracas_utc_time = caracas_utc_time.replace(tzinfo=ZoneInfo("UTC"))

print("Caracas-nach-UTC:", caracas_utc_time)

# A10

addedTime = caracas_utc_time + dt.timedelta(days=1024, minutes=512)
print("+1024d+512m:", addedTime)

# A11

logs = [
  ('2024-01-01##10:11:14', 1, 'start'),
  ('2024-01-02##03:01:01', 2, 'start'),
  ('2024-01-03##00:11:15', 1, 'end'),
  ('2024-01-03##03:02:02', 2, 'end')
]

def time_average(logs: list[tuple[str,int,str]]) -> dt.timedelta:
    start = {}
    diffs = []

    # convert strings and calculate difference
    for timestamp, eventnumber, flag in logs:
        parsedTime = dt.datetime.strptime(timestamp, "%Y-%m-%d##%H:%M:%S")

        if flag == 'start':
            start[eventnumber] = parsedTime # store start in dictionary
        elif flag == 'end':
            diffs.append(parsedTime - start[eventnumber]) # subtract end time with start time

    # calculate average

    total = sum(diffs, dt.timedelta(0))

    return total / len(diffs)

# A12

print("durchschnittliche Ausführungszeit:", time_average(logs))