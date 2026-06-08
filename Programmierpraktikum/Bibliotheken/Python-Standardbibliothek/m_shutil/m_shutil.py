import os
import os.path
import stat
import subprocess
import shutil

base = os.path.dirname(os.path.abspath(__file__))
sourcedir = os.path.join(base, "sourcedir")
destination = os.path.join(base, "destination")

# A1
file1_src = os.path.join(sourcedir, "file1")
a_src = os.path.join(sourcedir, "dir", "a")

os.chmod(file1_src, os.stat(file1_src).st_mode | stat.S_IEXEC)
os.chmod(a_src, os.stat(a_src).st_mode | stat.S_IEXEC)


# A2
if os.path.exists(destination):
    shutil.rmtree(destination)
os.mkdir(destination)


# A3
file1_dst = os.path.join(destination, "file1")
shutil.copy2(file1_src, file1_dst)
subprocess.run([file1_dst])


# A4
file2_src = os.path.join(sourcedir, "file2")
file2_dst = os.path.join(destination, "file2")
shutil.copyfile(file2_src, file2_dst)


# A5
shutil.copymode(file1_dst, file2_dst)
subprocess.run([file2_dst])


# A6
def ignore_files_with_digit(verzeichnis, namen):
    return [name for name in namen
            if os.path.isfile(os.path.join(verzeichnis, name))
            and any(zeichen.isdigit() for zeichen in name)]
 
dir_src = os.path.join(sourcedir, "dir")
dir_dst = os.path.join(destination, "dir")
shutil.copytree(dir_src, dir_dst, copy_function=shutil.copy2,
                ignore=ignore_files_with_digit)



# A7
for name in os.listdir(destination):
    pfad = os.path.join(destination, name)
    if os.path.isfile(pfad):
        shutil.move(pfad, os.path.join(dir_dst, name))
 
subprocess.run([os.path.join(dir_dst, "a")])



# A8
archive_base = os.path.join(destination, "archive")
shutil.make_archive(archive_base, "xztar", root_dir=dir_dst)


# A9
unpacked = os.path.join(destination, "unpacked")
shutil.unpack_archive(archive_base + ".tar.xz", unpacked)
subprocess.run([os.path.join(unpacked, "a")])