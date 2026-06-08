import sys

import argparse_subcommand as ap_sub

explanation = "My Little Helpers: a collection of small utility programs"


def main(argv: list[str]):
    parser = ap_sub.ArgumentParser(prog="mlh", epilog=explanation)
    parser.scan("subcmds.*", strict=True)
    args = parser.parse_args(argv[1:])
    parser.execute_subcommand(args)


if __name__ == '__main__':
    main(sys.argv)