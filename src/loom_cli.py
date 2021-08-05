import argparse
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("daily_loom")


def build_parser():
    parser = argparse.ArgumentParser(description="Daily Loom sync console")
    parser.add_argument("command", choices=["draft", "queue", "sync"], help="operation to perform")
    parser.add_argument("--note", help="note text to capture", default="")
    return parser


def run():
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "draft":
        logger.info("draft command is still a TODO")
    elif args.command == "queue":
        logger.info("queue command is still a TODO")
    else:
        logger.info("sync command is still a TODO")


if __name__ == "__main__":
    run()
