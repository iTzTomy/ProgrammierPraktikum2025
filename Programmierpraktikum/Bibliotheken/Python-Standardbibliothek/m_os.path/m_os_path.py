import os
import os.path

# A1
home = os.path.abspath(os.path.expandvars("$HOME"))
print("home directory: ", home)


# A2
print("home directory exists: ", os.path.exists(home))


# A3
entries = os.listdir(home)


# A4
abs_entries = [os.path.join(home, entry) for entry in entries]
print("an entry in my home directory:", abs_entries[2])


# A5
num_dirs = len([p for p in abs_entries if os.path.isdir(p)])
num_files = len([p for p in abs_entries if os.path.isfile(p)])
print("# directories:", num_dirs, ", # files:", num_files)


# A6
# A6
files = [p for p in abs_entries if os.path.isfile(p)]
extensions = [os.path.splitext(os.path.basename(f))[1] for f in files]

print("biggest file:", max(files, key=os.path.getsize),
      "\nlast created:", max(files, key=os.path.getctime),
      "\nlast changed:", max(files, key=os.path.getmtime),
      "\nmost common file extension:", max(set(e for e in extensions if e), key=extensions.count, default="(no extension)"))


# A7
cwd = os.getcwd()
rel_home_to_cwd = os.path.relpath(cwd, home)
print("relative path from home to cwd: ", rel_home_to_cwd)


# A8
rel_cwd_to_home = os.path.relpath(home, cwd)
there_and_back = os.path.join(rel_home_to_cwd, rel_cwd_to_home)
print("path home to cwd and back: ", there_and_back)


# A9
print("relative path normalized: ", os.path.normpath(there_and_back))