import json
import logging

def write_events(events, file_path):
    logging.info(f"Writing {len(events)} processed events to {file_path}")
    with open(file_path, "w") as f:
        json.dump(events, f, indent=2)
