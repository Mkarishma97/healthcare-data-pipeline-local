import logging
from reader import read_events
from processor import process_events
from writer import write_events

# Configure logging to file
logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

INPUT_FILE = "data/input_events.json"
OUTPUT_FILE = "data/processed_events.json"


def run_pipeline():
    logging.info("Pipeline started")

    events = read_events(INPUT_FILE)
    processed_events = process_events(events)
    write_events(processed_events, OUTPUT_FILE)

    logging.info("Pipeline finished")


if __name__ == "__main__":
    run_pipeline()
