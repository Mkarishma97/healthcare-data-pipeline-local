import json
import logging

def read_events(file_path):
    logging.info(f"Reading input file: {file_path}")
    with open(file_path, "r") as f:
        events = json.load(f)
    return events
