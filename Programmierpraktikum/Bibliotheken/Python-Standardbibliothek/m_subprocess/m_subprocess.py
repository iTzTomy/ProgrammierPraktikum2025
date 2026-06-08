# A1
import subprocess


# A2 & A3
proccess = subprocess.Popen(args="ps aux", stdout=subprocess.PIPE, shell=True)
out, err = proccess.communicate()


# A4
count = 0
for line in out.split(b"\n"):
    if line.endswith(b"bash"):
        count += 1


# A5
print("interactive bash shells running:", count)