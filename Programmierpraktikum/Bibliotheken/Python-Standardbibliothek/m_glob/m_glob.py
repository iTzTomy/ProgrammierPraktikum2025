import glob
import os.path

# A1
print("all txt files:", glob.glob("*.txt"))


# A2
print("all files with a number:",
      [p for p in glob.glob("*[0-9]*") if os.path.isfile(p)])


# A3
print("all directories:", glob.glob("*/"))


# A4
print("all files in '9NQn' with two numbers:",
      glob.glob("9NQn/*[0-9][0-9]*"))
 

# A5
print("all hidden files:", glob.glob(".*"))


# A6
print("all files with '[':", glob.glob("*[[]*"))


# A7
print("recursive: all json files with 'm':",
      glob.glob("**/*m*.json", recursive=True))


# A8
print("recursive: all txt files in subdirs without uppercase first letter:",
      glob.glob("*/**/[!A-Z]*.txt", recursive=True, include_hidden=True))


# A9
txt_iter = glob.iglob("**/*.txt", recursive=True)
print("recursive: all txt files, first 3 results:",
      [next(txt_iter) for _ in range(3)])