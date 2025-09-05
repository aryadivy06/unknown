import requests
import re

r = requests.get("https://raw.githubusercontent.com/selva86/datasets/master/sample.html")
html = r.text
text =  re.findall(r'>([^<>\n]+)<',html)
text=[te.strip() for te in text if te.strip()]
print(text)