from pathlib import Path
import xml.etree.ElementTree as ET

BASE_URL = "https" + "://" + "mikirasvetami777-ux.github.io/evolution-civilizations/"
NAMESPACE = "http" + "://" + "www.sitemaps.org/schemas/sitemap/0.9"

ET.register_namespace("", NAMESPACE)

root = ET.Element(f"{{{NAMESPACE}}}urlset")

for page in sorted(Path(".").glob("*.html")):
    if page.name.startswith(("google", "yandex")):
        continue
    if page.name == "index.html":
        address = BASE_URL
    else:
        address = BASE_URL + page.name

    url = ET.SubElement(root, f"{{{NAMESPACE}}}url")
    ET.SubElement(url, f"{{{NAMESPACE}}}loc").text = address

ET.indent(root, space="  ")
ET.ElementTree(root).write(
    "sitemap.xml",
    encoding="utf-8",
    xml_declaration=True
)

print(f"Sitemap создан: {len(root)} страниц")
