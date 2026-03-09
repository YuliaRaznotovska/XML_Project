import json

from bs4 import BeautifulSoup

xml_doc = open("sample.xml", "r")
soup = BeautifulSoup(xml_doc.read(), "lxml-xml")

soup_dict = []

for entry in soup.find_all("entry"):
    entry_title = entry.title.text
    entry_link = entry.link.get("href")
    entry_text = None
    if entry.find("text"):
        entry_text = entry.find("text").text
    soup_dict.append({"title": entry_title, "link": entry_link, "text": entry_text})

with open("feed.json", "w") as f:
    f.write(json.dumps(soup_dict, indent=4))





