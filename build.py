import html, re, pathlib

SRC = pathlib.Path("/home/sandbox/bsocial/backend/app/legal")

def md_to_html(text: str) -> str:
    out, in_list, para = [], False, []

    def flush_para():
        if para:
            out.append("<p>" + " ".join(para) + "</p>")
            para.clear()

    for raw in text.splitlines():
        line = raw.rstrip()
        if not line.strip():
            flush_para()
            if in_list:
                out.append("</ul>")
                in_list = False
            continue
        if line.startswith("# "):
            flush_para(); out.append(f"<h1>{inline(line[2:])}</h1>")
        elif line.startswith("## "):
            flush_para(); out.append(f"<h2>{inline(line[3:])}</h2>")
        elif line.startswith("- "):
            flush_para()
            if not in_list:
                out.append("<ul>"); in_list = True
            out.append(f"<li>{inline(line[2:])}</li>")
        else:
            if in_list:
                # a wrapped list item continues on the next line
                out[-1] = out[-1][:-5] + " " + inline(line) + "</li>"
            else:
                para.append(inline(line))
    flush_para()
    if in_list:
        out.append("</ul>")
    return "\n".join(out)

def inline(s: str) -> str:
    s = html.escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    return s

en = md_to_html((SRC / "en/privacy.md").read_text())
ar = md_to_html((SRC / "ar/privacy.md").read_text())

page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bsocial — Privacy Policy / سياسة الخصوصية</title>
<meta name="description" content="Bsocial privacy policy in English and Arabic.">
<style>
  :root {{
    --bg: #0d0b12; --surface: #16121f; --text: #ece9f3; --muted: #a49db5;
    --primary: #8b5cf6; --accent: #ff7a2f; --border: #2a2438;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; background: var(--bg); color: var(--text);
    font: 16px/1.7 -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
  }}
  .wrap {{ max-width: 760px; margin: 0 auto; padding: 32px 20px 80px; }}
  header {{ display: flex; flex-wrap: wrap; gap: 12px; align-items: center; justify-content: space-between;
            border-bottom: 1px solid var(--border); padding-bottom: 16px; margin-bottom: 8px; }}
  .brand {{ display: flex; align-items: center; gap: 10px; font-weight: 700; letter-spacing: .2px; }}
  .mark {{ width: 34px; height: 34px; border-radius: 10px; display: grid; place-items: center;
           background: linear-gradient(135deg, var(--primary), var(--accent)); color: #fff; font-weight: 800; }}
  nav {{ display: flex; gap: 8px; }}
  nav button {{
    background: var(--surface); color: var(--muted); border: 1px solid var(--border);
    border-radius: 10px; padding: 7px 14px; font-size: 14px; cursor: pointer;
  }}
  nav button[aria-pressed="true"] {{ color: #fff; border-color: var(--primary); }}
  article[hidden] {{ display: none; }}
  h1 {{ font-size: 28px; margin: 24px 0 4px; }}
  h2 {{ font-size: 19px; margin: 30px 0 8px; color: #fff; }}
  p, li {{ color: var(--text); }}
  ul {{ padding-inline-start: 22px; }}
  li {{ margin: 6px 0; }}
  code {{ background: var(--surface); padding: 1px 5px; border-radius: 6px; font-size: 14px; }}
  strong {{ color: #fff; }}
  .ar {{ direction: rtl; text-align: right; }}
  footer {{ margin-top: 48px; padding-top: 16px; border-top: 1px solid var(--border); color: var(--muted); font-size: 13px; }}
  a {{ color: var(--primary); }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div class="brand"><span class="mark">B</span> Bsocial</div>
    <nav>
      <button type="button" id="btn-en" aria-pressed="true" onclick="pick('en')">English</button>
      <button type="button" id="btn-ar" aria-pressed="false" onclick="pick('ar')">العربية</button>
    </nav>
  </header>

  <article id="en" lang="en">
{en}
  </article>

  <article id="ar" class="ar" lang="ar" dir="rtl" hidden>
{ar}
  </article>

  <footer>
    Bsocial · <a href="https://github.com/burnmywallet/bsocial">burnmywallet/bsocial</a>
  </footer>
</div>
<script>
  function pick(lang) {{
    for (const code of ['en', 'ar']) {{
      document.getElementById(code).hidden = code !== lang;
      document.getElementById('btn-' + code).setAttribute('aria-pressed', String(code === lang));
    }}
    document.documentElement.lang = lang;
    document.documentElement.dir = lang === 'ar' ? 'rtl' : 'ltr';
  }}
  // A link ending in #ar opens the Arabic text directly.
  if (location.hash === '#ar') pick('ar');
</script>
</body>
</html>
"""
pathlib.Path("index.html").write_text(page, encoding="utf-8")
print("index.html", len(page), "bytes")
