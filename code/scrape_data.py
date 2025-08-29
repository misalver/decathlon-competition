import requests
from datetime import datetime
import pandas as pd
import numpy as np
import re
from bs4 import BeautifulSoup


# Read all athletes
site_decathletes = "https://www.decathlon2000.com/decathletes/"
# discipline names
DISCIPLINES = [
    "100m", "longjump", "shotput", "highjump", "400m", # day 1
    "110mhurdles", "discusthrow", "polevault", "javelinthrow", "1500m" # day 2
]

# read data from website
response = requests.get(site_decathletes) # get html code from event
soup = BeautifulSoup(response.text, 'html.parser')

nameblock_decathletes = soup.find_all("div", {"class": "nameblock"})

links_decathletes = {nb.findChild("a").get_text(strip=True): nb.findChild("a").get("href") for nb in nameblock_decathletes}

pd.DataFrame(list(links_decathletes.items()), columns=["name", "url"])

        
