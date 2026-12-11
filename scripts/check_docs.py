from pathlib import Path
import re
from urllib.parse import urlsplit,unquote
from xml.etree import ElementTree
ROOT=Path(__file__).resolve().parents[1]
URL="https://brajesh31-dev.github.io/InsightNexus/"
def main():
    count=0
    for doc in [*ROOT.glob("*.md"),*(ROOT/"docs").glob("*.md")]:
        for link in re.findall(r"!?\[[^\]\n]*\]\(([^\s)]+)\)",doc.read_text(encoding="utf-8")):
            p=urlsplit(link)
            if p.scheme or p.netloc or not p.path:continue
            target=(doc.parent/unquote(p.path)).resolve()
            assert target.is_relative_to(ROOT) and target.exists(),(doc,link)
            count+=1
    html=(ROOT/"site/index.html").read_text()
    assert f'rel="canonical" href="{URL}"' in html
    assert 'name="description"' in html and 'name="author" content="Brajesh Kumar"' in html
    assert 'href="style.css"' in html and 'src="app.js"' in html
    root=ElementTree.parse(ROOT/"site/sitemap.xml").getroot()
    assert [p.text for p in root.findall("{*}url/{*}loc")]==[URL]
    assert "Sitemap: "+URL+"sitemap.xml" in (ROOT/"site/robots.txt").read_text()
    print(f"PASS {count} local Markdown links and canonical SEO metadata")
if __name__=="__main__":main()
