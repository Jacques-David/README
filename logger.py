# Logging Module

import datetime

def log(message, level="INFO"):
    """Log message with timestamp and level"""
    timestamp = datetime.datetime.now().isoformat()
    print(f"[{timestamp}] {level}: {message}")

def debug(message):
    log(message, "DEBUG")

def error(message):
    log(message, "ERROR")