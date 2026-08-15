import requests
from bs4 import BeautifulSoup
import pandas as pd

base_url = 'http://mosaico.cirsfid.unibo.it/book/view/63'
website_base_url = 'http://mosaico.cirsfid.unibo.it'

def get_html_content(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.text

def get_links_from_html(html_content):
    soup = BeautifulSoup(html_content, 'html.parser')
    links = soup.find_all('a')
    page_links = {}

    for link in links:
        if link.text.startswith('p. '):
            page_number = link.text.strip()
            full_link = website_base_url + link.get('href') if not link.get('href').startswith('http') else link.get('href')
            page_links[page_number] = full_link

    return page_links

def generate_mmdio_link_and_type(page_number):
    base_number = page_number.split('.')[1].strip()
    number = ''.join(filter(str.isdigit, base_number))
    side = base_number[-1].lower()
    side_letter = 'r' if side == 'a' else 'v'
    mmdio_link = f'http://www.mmdio.org/ontology/mmdio/akn/it/documentCollection/montecassino/le-correzioni/trascrizioni#page{number}{side_letter}.jpg'

    type_url = 'https://w3id.org/irnerio/ontology/memo/Recto' if side == 'a' else 'https://w3id.org/irnerio/ontology/memo/Verso'

    return mmdio_link, type_url

html_content = get_html_content(base_url)

page_links = get_links_from_html(html_content)

page_links_df = pd.DataFrame(list(page_links.items()), columns=['Page Number', 'Link'])

page_links_df['MMdio Link'], page_links_df['Type'] = zip(*page_links_df['Page Number'].apply(generate_mmdio_link_and_type))

excel_file_path = 'Trascrizioni.xlsx'
page_links_df.to_excel(excel_file_path, index=False)

print(f'The links have been saved to {excel_file_path}')