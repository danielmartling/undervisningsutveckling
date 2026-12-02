import os
from dotenv import load_dotenv

import urllib3
import json
import random
import re

from atproto import Client

load_dotenv()
http = urllib3.PoolManager()

dictionaryUrl = "https://gist.githubusercontent.com/danielmartling/bf06ffe8141f34dd25461544852b4042/raw/dictionary.json"
templatesUrl = "https://gist.githubusercontent.com/danielmartling/e8fc83629dfca5a0fa4c2df9f418e232/raw/templates.json"

# dictionaryUrl = "../data/dictionary.json"
# templatesUrl = "../data/templates.json"

# Load data
dataReq = http.request('GET', dictionaryUrl)
data = json.loads(dataReq.data)

# Load templates
templateReq = http.request('GET', templatesUrl)
templates = json.loads(templateReq.data)["templates"]

def generate():
    # Select random template
    template = random.choice(templates)

    # Populate sentence with random words
    sentence = re.sub(
        r"\{(\w+)\}",
        lambda match: random.choice(data[match.group(1)]),
        template
    )

    # Capitalize first letter
    sentence = sentence[0].upper() + sentence[1:]
    return sentence

def sendMessage(message):
    client = Client()
    client.login(
        os.environ["BLUESKY_HANDLE"],
        os.environ["BLUESKY_APP_PASSWORD"]
    )
    client.send_post(message)

def main():
    message = generate()
    print(message)
    sendMessage(message)

if __name__ == "__main__":
    main()