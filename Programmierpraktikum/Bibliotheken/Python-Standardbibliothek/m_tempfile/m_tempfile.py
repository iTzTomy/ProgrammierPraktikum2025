import os.path
import tempfile

# A2
print("OS standard temp dir:", tempfile.gettempdir())

# A1
with tempfile.TemporaryDirectory(prefix="propra-") as tmpdir:
    print("path of temp dir:", tmpdir)

# A3
    with tempfile.NamedTemporaryFile(dir=tmpdir, delete_on_close=False,
                                     mode="w", encoding="utf-8") as tmpfile:
        print("temp file:", tmpfile.name)

        # A4
        tmpfile.write("Das ist der Inhalt meiner temporaeren Datei.")

        # A5
        tmpfile.close()
        print("temp file exists after closing:", os.path.exists(tmpfile.name))

        # A6
        with open(tmpfile.name, "r", encoding="utf-8") as f:
            print("temp file content:", f.read())

    # A7
    print("temp file exists after with statement:", os.path.exists(tmpfile.name))


    # A8
    with tempfile.TemporaryFile(dir=tmpdir) as unnamed:
        print("unnamed temp file name:", unnamed.name)

    # A9
    with tempfile.SpooledTemporaryFile(max_size=1024, dir=tmpdir, mode="w+", encoding="utf-8") as spooled:
        print("spooled temp file name:", spooled.name)

        # A10
        spooled.write("oO" * 1500)
        print("spooled temp file name after reaching 1KB size:", spooled.name)

# A11
print("temp dir exist after with statement:", os.path.exists(tmpdir))