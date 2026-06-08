import argparse

parser = argparse.ArgumentParser(description='Process files with a given config and depth.')

parser.add_argument('--config', '-c',
                    default='argparse.config', metavar='configfile',
                    help='configure file to use (default: argparse.config)')


parser.add_argument('--maxdepth', '--depth', '-m', '-d',
                    type=int, default=1, dest='maxdepth', metavar='N',
                    help='maximum depth (defualt: 1)')

parser.add_argument('--batch', '-b',
                    nargs='+', metavar='file',
                    help='one or more files to process')

args = parser.parse_args()
print(args)