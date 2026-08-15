import requests
from bs4 import BeautifulSoup
import pandas as pd

def get_page(url):
    response = requests.get(url)
    response.raise_for_status()
    return response

base_url = 'http://mosaico.cirsfid.unibo.it/book/view/7'

page = get_page(base_url)

soup = BeautifulSoup(page.content, 'html.parser')

page_refs = soup.find_all('a', href=True, text=True)

data = [(ref.text, ref['href']) for ref in page_refs if 'p. ' in ref.text]

df = pd.DataFrame(data, columns=['Page Number', 'Link'])

df['Link'] = df['Link'].apply(lambda x: base_url + x if 'http' not in x else x)

output_file = 'page_links.xlsx'
df.to_excel(output_file, index=False)

print(f'Links have been saved to {output_file}')