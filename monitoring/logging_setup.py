import logging

LOG_FILE = "specbuddy.log"


def get_logger(name: str) -> logging.Logger:
    """Gives back a logger that writes notes to the terminal and to specbuddy.log"""
    logger = logging.getLogger(name)

    if not logger.handlers:
        logger.setLevel(logging.INFO)
        layout = logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s")

        to_screen = logging.StreamHandler()
        to_screen.setFormatter(layout)
        logger.addHandler(to_screen)

        to_file = logging.FileHandler(LOG_FILE, encoding="utf-8")
        to_file.setFormatter(layout)
        logger.addHandler(to_file)

    return logger