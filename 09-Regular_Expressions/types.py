import re

text = "My numbers are 10, 25 and 50"

re.match(r"\d+", text)       # None
re.search(r"\d+", text)      # 10
re.findall(r"\d+", text)     # ['10', '25', '50']