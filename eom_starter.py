"""M4 end-of-module challenge: the Harbourline morning check.

Fill in every TODO. Don't change summarise().
"""
import csv
import json
from datetime import datetime, timedelta
from pathlib import Path

from airflow.sdk.exceptions import AirflowFailException
from airflow.sdk import Param, PokeReturnValue, dag, task

# Your username is the name of your folder: /dags/<username>/eom.py
USERNAME = Path(__file__).resolve().relative_to("/dags").parts[0]
INCOMING = Path("/home/james/de-cohort-1-resources/module_3/incoming")
LANDING = Path("/dags") / USERNAME / "landing"
OUTPUT = Path("/dags") / USERNAME / "output"
MAX_BAD_RATE = 0.10


def summarise(csv_path: Path) -> dict:
    """Count the rows, and the rows whose amount is missing, not a number, or not above zero."""
    rows = 0
    bad_amounts = 0
    with open(csv_path, newline="") as f:
        for row in csv.DictReader(f):
            rows += 1
            try:
                if float(row["amount"]) <= 0:
                    bad_amounts += 1
            except (KeyError, TypeError, ValueError):
                bad_amounts += 1
    return {"rows": rows, "bad_amounts": bad_amounts}


# TODO 1: the @dag decorator, with every setting in the brief
def eom_check():

    # TODO 2: wait_for_delivery, a sensor

    # TODO 3: summarise_file

    # TODO 4: quality_gate

    # TODO 5: publish_summary

    # TODO 6: the order of the four tasks
    pass


eom_check()
