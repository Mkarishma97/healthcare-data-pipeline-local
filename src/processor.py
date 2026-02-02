import logging

def is_valid_event(event):
    """
    Business rule:
    - process only abnormal events
    - handle missing or bad data safely
    """
    try:
        return event["abnormal"] is True
    except Exception as e:
        logging.error(f"Invalid event data: {event} | error: {e}")
        return False


def process_events(events):
    """
    Loop through events and apply business rules
    """
    processed_events = []

    for event in events:
        if is_valid_event(event):
            logging.info(f"Processing event {event.get('event_id')}")
            processed_events.append(event)
        else:
            logging.info(f"Skipping event {event.get('event_id')}")

    return processed_events
