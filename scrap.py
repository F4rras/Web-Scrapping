import matplotlib
import requests
import pandas as pd
from bs4 import BeautifulSoup
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Anggota kelompok:
# 1. Farras Al Gifhari Siswantoro
# 2. Muhammad Fajar Siddiq
# 3. Ridho Rahman
# 4. Aryatra Rambith Perkasa

# scrapping data dari website loker.id
url = "https://www.loker.id/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.text, 'html.parser')

jobs = soup.find_all("article")

rows = []

for p in jobs:

    # company
    company = p.find(
        "span",
        class_="text-sm text-secondary-500"
    )

    # title
    title = p.find("h3")

    # location
    location = p.find("span", attrs={"translate": "no"})

    if title:
        print("Title:", title.text.strip())

    if company:
        print("Company:", company.text.strip())

    if location:
        print("Location:", location.text.strip())

    rows.append(
        {"Title": title.text.strip() if title else None, "Company": company.text.strip() if company else None, "Location": location.text.strip() if location else None})

loker = pd.DataFrame(rows)
print(loker)

# visualisi data
plt.figure(figsize=(10, 6))
sns.countplot(data=loker, x='Location',
              order=loker['Location'].value_counts().index)
plt.title('Jumlah Lowongan Kerja per Lokasi')
plt.show()
