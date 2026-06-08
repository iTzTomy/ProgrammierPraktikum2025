import bs4


# A1
with open("beautifulsoup.html", "r", encoding="utf-8") as f:
    html = f.read()


# A2
soup = bs4.BeautifulSoup(html, "html.parser")


# A4
toc = soup.find("nav", id="sidebar")


# A3
def is_difficulty_1_or_2(css_class):
    return css_class in ("difficulty1", "difficulty2")
 
difficulty_tags = toc.find_all("span", class_=is_difficulty_1_or_2)


# A5
print("number of <span> tags declaring difficulty 1 or 2:", len(difficulty_tags))


# A6
timevalues_total = 0.0
for tag in difficulty_tags:
    div = tag.parent
    timevalue_tag = div.find("span", class_="timevalue-decoration")
    timevalues_total += float(timevalue_tag.text)
 
print("Their total timevalue: %.1f" % timevalues_total)