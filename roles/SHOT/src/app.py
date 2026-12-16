import json
import os
from pathlib import Path

from fastapi import FastAPI

app = FastAPI()

VERSION_FILE = Path(__file__).resolve().parent.parent / "version.json"
DEFAULT_MESSAGE = "No custom message set"


def add_message(response: dict, msg: str) -> dict:
    return {
        **response,
        "message": msg
    }


@app.get("/")
def root():
    return add_message({}, "Hi from Bitwarden!")


@app.get("/custom")
def custom():
    return add_message({}, os.environ.get("BW_MESSAGE", DEFAULT_MESSAGE))


@app.get("/version")
def version():
    with open(VERSION_FILE, "r") as version_file:
        version_data = json.load(version_file)
        return {
            "version": version_data.get("version", "0.0.0")
        }
