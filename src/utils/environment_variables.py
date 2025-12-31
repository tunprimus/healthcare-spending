#!/usr/bin/env python3
import os

from dotenv import find_dotenv, load_dotenv

# Find .env automagically by walking up directories until it's found
dotenv_path = find_dotenv()

# Load up the entries as environment variables
load_dotenv(dotenv_path)

API_KEY = os.getenv("API_KEY")
PASSWORD = os.getenv("PASSWORD")
