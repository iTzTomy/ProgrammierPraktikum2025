import sys

# A1 & A2
if not sys.flags.quiet:
    print("sys.argv[2]:", sys.argv[2])


# A3
print("Meldung nach stderr", file=sys.stderr)


# A4
print("sys.version_info:", f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")


# A5
print("sys.modules.keys():", list(sys.modules.keys()))


# A6
print("sys.path:", sys.path)