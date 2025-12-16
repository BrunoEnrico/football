from sitemaps import sitemap

robots = sitemap.extract_robots()
sitemaps = sitemap.extract_sitemaps(robots)
print(sitemaps)
