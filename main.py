import re
import sys
import os

def convert(md_text):
    html = md_text
    html = re.sub(r"^# (.+)$",    r"<h1>\1</h1>",  html, flags=re.MULTILINE)
    html = re.sub(r"^## (.+)$",   r"<h2>\1</h2>",  html, flags=re.MULTILINE)
    html = re.sub(r"^### (.+)$",  r"<h3>\1</h3>",  html, flags=re.MULTILINE)
    html = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html)
    html = re.sub(r"\*(.+?)\*",       r"<em>\1</em>",         html)
    html = re.sub(r"^- (.+)$",    r"<li>\1</li>",  html, flags=re.MULTILINE)
    lines = html.split("\n")
    result = []
    for line in lines:
        if line.strip() and not line.startswith("<"):
            result.append(f"<p>{line}</p>")
        else:
            result.append(line)
    return "\n".join(result)

if __name__ == "__main__":
    input_file  = sys.argv[1] if len(sys.argv) > 1 else "input.md"
    output_file = os.path.splitext(input_file)[0] + ".html"
    with open(input_file, "r", encoding="utf-8") as f:
        md = f.read()
    html = convert(md)
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Saved: {output_file}")
