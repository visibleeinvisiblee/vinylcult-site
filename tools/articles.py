#!/usr/bin/env python3
"""Збирає сторінки статей у public/articles/. Запуск: python3 tools/articles.py
Стилі, шапку й підвал бере з public/index.html, щоб вигляд збігався."""
import re, html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"
SITE = "https://store.vinylcultshop.workers.dev"
PRODUCTS = {"cult1": ("CULT", "2500"), "vinylcult": ("VINYLCULT", "1800"), "magnetic": ("MAGNETIC MEMORY", "600")}

# Нові статті додавати на початок списку.
ARTICLES = [{
 "slug": "druhe-zhyttia-plativky",
 "date": "2 січня 2027",
 "title": "Друге життя платівки: що робити зі старим вінілом",
 "lead": "Коробка платівок на антресолі ще не сміття. Розповідаємо, що з ними зробити і чого робити не варто.",
 "cover": "vinylcult-low2.jpg",
 "products": ["vinylcult", "cult1", "magnetic"],
 "body": """
<p>Майже в кожному домі знайдеться стопка платівок: від батьків, від дідуся або з блошиного ринку. Слухати їх нема на чому, а викинути шкода. І правильно, що шкода.</p>
<h3>Чому не в смітник</h3>
<p>Платівки роблять із полівінілхлориду (ПВХ). Це міцний матеріал, який переробляти складно, і звичайні пункти прийому пластику беруть його рідко. Викинутий диск лежатиме на звалищі дуже довго.</p>
<h3>Спершу перевірте, що у вас є</h3>
<p>Деякі видання цікавлять колекціонерів. Подивіться назву, рік і номер за каталогом на наліпці та пошукайте їх на Discogs. Ціна залежить від рідкості й стану диска та конверта.</p>
<h3>Якщо платівка ще грає</h3>
<p>Зберігайте її вертикально, у конверті, подалі від батарей і прямого сонця: від тепла вініл веде хвилею. Не маєте програвача — подаруйте тому, хто має.</p>
<h3>Якщо вже не грає</h3>
<p>Подряпаний чи тріснутий диск може стати предметом інтер’єру: повісити конверт на стіну як постер, зібрати композицію з кількох платівок або зробити з них світильник. Саме з цього почався VINYLCULT.</p>
<p>Одна порада: не плавте вініл удома в духовці. Під час нагрівання ПВХ може виділяти шкідливі речовини.</p>
<h3>Трохи історії</h3>
<p>Довгограйну платівку на 33⅓ оберти компанія Columbia представила у червні 1948 року. На один бік вміщалося понад двадцять хвилин музики замість кількох, і слухати альбом цілком стало звичною справою.</p>
"""
}]

src = (ROOT / "index.html").read_text(encoding="utf-8")
css = re.search(r"<style>(.*?)</style>", src, re.S).group(1)
header = re.search(r"<header>.*?</header>", src, re.S).group(0)
header = header.replace('href="#"', 'href="/"').replace('src="photos/', 'src="/photos/')
footer = re.search(r"<footer>.*?</footer>", src, re.S).group(0).replace('href="#', 'href="/#')

EXTRA = """
.art{max-width:680px;margin:0 auto;padding-top:28px}
.art h1,.list h1{font:400 clamp(30px,5vw,48px)/1.15 Georgia,serif;letter-spacing:0;margin:10px 0 18px}
.art .cover{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;margin:22px 0}
.art .text{font:17px/1.7 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.art .text p{margin-bottom:16px}
.art h3{font:400 24px Georgia,serif;color:var(--red);margin:30px 0 10px}
.more{border-top:1px solid var(--fg);margin-top:44px;padding-top:22px}
.more b{text-transform:uppercase;color:var(--red)}
.more .row{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:16px 0 22px}
.more img{display:block;width:100%;aspect-ratio:4/5;object-fit:cover}
.more span{display:block;margin-top:8px;font-size:12px;overflow-wrap:anywhere}
.list{padding-top:36px}
.posts{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:40px 24px}
.posts img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover}
.posts h2{font:400 22px/1.3 Georgia,serif;margin:12px 0 8px}
.posts a:hover h2{color:var(--red)}
"""

THEME = """<script>
const root=document.documentElement,tb=document.getElementById("theme");
function setTheme(t){root.dataset.theme=t;tb.setAttribute("aria-checked",t==="dark");tb.setAttribute("aria-label","Темна тема");try{localStorage.setItem("theme",t)}catch(e){}}
let s;try{s=localStorage.getItem("theme")}catch(e){}
setTheme(s||(matchMedia("(prefers-color-scheme:dark)").matches?"dark":"light"));
tb.onclick=()=>setTheme(root.dataset.theme==="dark"?"light":"dark");
</script>"""

def page(path, title, desc, image, main):
    t, d = html.escape(title), html.escape(desc)
    return f"""<!DOCTYPE html>
<html lang="uk">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="icon" href="/photos/logo.png">
<title>{t} — VINYLCULT</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="VINYLCULT">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}/photos/{image}">
<meta name="twitter:card" content="summary_large_image">
<style>{css}{EXTRA}</style>
</head>
<body>
<div class="wrap">
{header}
<main>{main}</main>
{footer}
</div>
{THEME}
</body>
</html>
"""

def write(path, content):
    f = ROOT / path.strip("/") / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(content, encoding="utf-8")

for a in ARTICLES:
    path = f"/articles/{a['slug']}/"
    cards = "".join(f'<a href="/#{i}"><img src="/photos/{i}.jpg" alt="{PRODUCTS[i][0]}" loading="lazy"><span><b>{PRODUCTS[i][0]}</b><br>{PRODUCTS[i][1]} ₴</span></a>' for i in a["products"])
    main = f"""<article class="art"><a class="link" href="/articles/">← Усі статті</a>
<p class="eyebrow" style="margin-top:26px">{a['date']}</p><h1>{a['title']}</h1>
<img class="cover" src="/photos/{a['cover']}" alt="">
<div class="text">{a['body']}</div>
<section class="more"><b>Від VINYLCULT</b><div class="row">{cards}</div><a class="link" href="/#shop">Весь асортимент →</a></section></article>"""
    write(path, page(path, a["title"], a["lead"], a["cover"], main))

posts = "".join(f'<a href="/articles/{a["slug"]}/"><img src="/photos/{a["cover"]}" alt=""><p class="eyebrow" style="margin-top:12px">{a["date"]}</p><h2>{a["title"]}</h2><p>{a["lead"]}</p></a>' for a in ARTICLES)
write("/articles/", page("/articles/", "Статті", "Про вініл, музику й дизайн.", ARTICLES[0]["cover"], f'<section class="list"><h1>Статті</h1><div class="posts">{posts}</div></section>'))
print("ok")
