"""Render an offline, print-friendly preview of the Kaggle writeup."""

import base64
import re
from pathlib import Path

import mistune


ROOT = Path(__file__).resolve().parents[1]
SUBMISSION = ROOT / "submission"
STYLE = """
:root { color: #172b36; background: #eef2f3; font-family: "Segoe UI", sans-serif; }
body { margin: 0; }
main { box-sizing: border-box; max-width: 850px; margin: 24px auto; padding: 38px 56px;
       background: white; font-size: 15px; line-height: 1.52; }
h1 { font-size: 37px; line-height: 1.1; margin: 0 0 .3em; color: #173640; }
h2 { font-size: 20px; color: #126556; border-top: 1px solid #cbded9; padding-top: .5em;
     margin: 1.35em 0 .45em; break-after: avoid; }
p { margin: .45em 0 .75em; orphans: 3; widows: 3; }
table { width: 100%; border-collapse: collapse; font-size: .88em; margin: .85em 0; break-inside: avoid; }
th { background: #e8f1ef; font-weight: 650; }
th, td { text-align: left; padding: .38em .58em; border-bottom: 1px solid #d7e2e1; vertical-align: top; }
figure { margin: .8em auto; max-width: 635px; text-align: center; break-inside: avoid; }
img { display: block; max-height: 190px; max-width: 100%; margin: auto; object-fit: contain; }
figcaption { font-size: .82em; color: #465e69; margin: .4em auto; text-align: left; }
a { color: #126556; }
@page { size: A4; margin: 14mm 17mm; }
@media print {
  :root { background: white; }
  main { max-width: none; margin: 0; padding: 0; font-size: 10.5pt; line-height: 1.36; }
  h1 { font-size: 28pt; }
  h2 { font-size: 15pt; margin-top: 1em; }
  img { max-height: 165px; }
  h2.print-new-page { break-before: page; }
  table { print-color-adjust: exact; -webkit-print-color-adjust: exact; }
}
@media screen and (max-width: 690px) { main { margin: 0; padding: 24px 16px; } }
"""


def main():
    markdown = (SUBMISSION / "writeup.md").read_text(encoding="utf-8")
    render = mistune.create_markdown(plugins=["table"])
    body = render(markdown)
    body = body.replace("<h2>4. Does tracking add to sprint timing?",
                        '<h2 class="print-new-page">4. Does tracking add to sprint timing?')
    body = body.replace("<h2>5. What a receiver coach can see",
                        '<h2 class="print-new-page">5. What a receiver coach can see')
    html = re.sub(
        r'<p><img src="([^"]+)" alt="([^"]*)"\s*/?></p>\s*<p><em>(.*?)</em></p>',
        lambda m: make_figure(*m.groups()),
        body,
        flags=re.DOTALL,
    )
    page = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            '<title>Through the break</title><style>' + STYLE + '</style></head>'
            '<body><main>' + html + '</main></body></html>')
    (SUBMISSION / "writeup_preview.html").write_text(page, encoding="utf-8")


def make_figure(relative_path, alt, caption):
    image = (SUBMISSION / relative_path).read_bytes()
    data = base64.b64encode(image).decode("ascii")
    return (f'<figure><img src="data:image/png;base64,{data}" alt="{alt}">'
            f'<figcaption>{caption}</figcaption></figure>')


if __name__ == "__main__":
    main()
