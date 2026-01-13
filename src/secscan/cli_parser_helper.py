
import argparse
import logging
from pathlib import Path


def arg_parser():
    parser = argparse.ArgumentParser(
        prog='secscan',
        description='Multi-level security scanner'
    )

    parser.add_argument(
        '--quick',
        action='store_true',
        help='Run quick boot scan'
    )

    parser.add_argument(
        '--full',
        action='store_true',
        help='Run full system scan'
    )

    parser.add_argument(
        '--interactive',
        action='store_true',
        help='Run in interactive mode (print more output)'
    )

    parser.add_argument(
        '--debug',
        action='store_true',
        help='Run the program in debug mode with debu messages'
    )

    parser.add_argument(
        '--app-log-path',
        type=Path,
        help='Write diagnostric logger output to this file'
    )

    args = parser.parse_args()

    # Set interactive as the default value
    if not(args.quick or args.full):
        args.interactive = True

    return args

def list_args(args):
    logger = logging.getLogger('secscan')
    logger.debug(f"Quick Scan: {args.quick}")
    logger.debug(f"Interactive Scan: {args.interactive}")
    logger.debug(f"Full Scan: {args.full}")

