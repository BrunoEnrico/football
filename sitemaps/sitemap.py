import requests
from pathlib import Path


def extract_robots() -> list:
    with open("robots.txt") as f:
        robots = f.read().splitlines()
        return robots

def extract_sitemaps(robots: list) -> list:
    sitemaps = []
    for line in robots:
        if 'Sitemap' in line:
            sitemap = line.strip('Sitemap: ')
            sitemaps.append(sitemap)

    return sitemaps

def get_xml_url(url: str) -> str:
    path = Path("sitemaps")
    response = requests.get(url, timeout=30)
    