import argparse_subcommand as ap_sub

meaning = "(git add + commit)"


def add_arguments(parser: ap_sub.ArgumentParser):
    parser.add_argument('-m', '--message', metavar='commit msg',
                        help="commit message")
    parser.add_argument('file', nargs='+',
                        help="one or more files to add and commit")


def execute(args: ap_sub.Namespace):
    print(args)