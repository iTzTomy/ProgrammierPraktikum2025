import argparse_subcommand as ap_sub

meaning = "List files that are new"


def add_arguments(parser: ap_sub.ArgumentParser):
    parser.add_argument('--age', metavar='maxage', default="48h",
                        help="maximum age (default: 48h)")
    parser.add_argument('file', nargs='+',
                        help="one or more files to consider")


def execute(args: ap_sub.Namespace):
    print(args)