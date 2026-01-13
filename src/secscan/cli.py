
import logging


from secscan.cli_parser_helper import arg_parser, list_args
from secscan.logging_setup import LoggingSetup
from secscan.scanners.reporting.report_context import ReportContext
from secscan.scanners.scanner import Scanner



def main():
    args = arg_parser()

    # Define the Logger
    logger = LoggingSetup(
        interactive=args.interactive,
        debug=args.debug,
        app_log_path=getattr(args, "app_log_path", None),
    ).configure_logger()

    # List args if in debug
    list_args(args)

    level: str
    if args.quick:
        level = 'quick'
    elif args.interactive:
        level = 'interactive'
    elif args.full:
        level = 'full'
    else:
        raise Exception

    # Build the report context
    report = ReportContext(is_full=args.full)
    log_root = report.generate_log_root()

    scanner = Scanner(level=level, log_root=log_root)
    scanner_code = scanner.run_scan()

    return 0
