from aiworkflowcapstonerose.src.logger import log_prediction
import os

def test_logging_creates_file():
    log_prediction("TestCountry", 123.45)
    assert os.path.exists("aiworkflowcapstonerose/logs/predictions.log")
