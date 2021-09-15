import argparse
import logging

from .queue import LocalQueue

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
    queue = LocalQueue()

    if args.command == "draft":
        bundle = queue.capture(args.note or "")
        queue.mark_ready(bundle)
        logger.info("Captured new draft %s", bundle.draft.id)
    elif args.command == "queue":
        ready = queue.ready_bundles()
        logger.info("Ready bundle count: %s", len(ready))
    else:
        count = queue.sync_all()
        logger.info("Synced %s bundles", count)


if __name__ == "__main__":
    run()
