# -*- coding: utf-8 -*-
"""构建 why.kjpwr.com 全站静态页面、索引文件与 SEO/GEO/AI 数据。"""
import os, shutil, json, datetime, html as H
from urllib.parse import quote
import data as D
import data_en as DE
import bodygen as B

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")
SITE = D.SITE
C = D.COMPANY
TODAY = datetime.date.today().isoformat()

EN_MAT = {
 "alu-profile": "6063 / 6061 aluminium",
 "alu-wheel": "A356 / 6061 cast and forged aluminium",
 "mg-auto": "AZ91D / AM60B magnesium",
 "ti-medical": "TC4 (Ti-6Al-4V) / pure titanium",
 "al-sic": "SiCp/Al, Al-Si high-silicon alloy",
 "textile-alu": "6061 / 7075 aluminium",
 "building-alu": "6063 architectural profiles",
 "valve-wear": "ZL cast aluminium, aluminium bronze",
}

IMGS = ["p01", "p02", "p03", "p04", "p06", "p08", "p09", "p10", "p11"]
IMG_ALTS = {
 "p01": "双柜并列式大功率微弧氧化电源",
 "p02": "双极性微弧氧化电源整机柜",
 "p03": "双门微弧氧化电源正面与侧部散热风道",
 "p04": "机架式微弧氧化电源控制单元",
 "p06": "三门大功率微弧氧化电源整机",
 "p08": "风冷式微弧氧化电源机柜",
 "p09": "四门式微弧氧化电源柜（含触摸屏控制）",
 "p10": "单柜立式微弧氧化电源（42.5kW 级）",
 "p11": "高温老化室测试中的微弧氧化电源整机",
}

EN_KEY = {"bipolar-vs-dc": "bipolar", "voltage-current-thickness": "voltage",
          "frequency-duty": "frequency", "hardness-test": "hardness"}

def en_key(slug):
    return EN_KEY.get(slug, slug)

def esc(s):
    return H.escape(str(s), quote=True)

def absu(p):
    return SITE + "/" + p.lstrip("/")

CSS = """
:root{--ink:#13201e;--ink2:#45524f;--brand:#0d6a5e;--brand2:#0a4a43;--accent:#c8802a;--line:#e2e9e7;--bg:#f5f8f7;--white:#fff}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;font:16px/1.75 -apple-system,"PingFang SC","Microsoft YaHei",system-ui,sans-serif;color:var(--ink);background:var(--bg)}
a{color:var(--brand);text-decoration:none}
a:hover{color:var(--accent)}
img{max-width:100%;display:block}
.wrap{max-width:1200px;margin:0 auto;padding:0 20px}
header.hd{position:sticky;top:0;z-index:50;background:rgba(255,255,255,.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.hd-in{max-width:1200px;margin:0 auto;padding:10px 20px;display:flex;align-items:center;gap:18px}
.logo{display:flex;align-items:center;gap:9px;font-weight:700;color:var(--brand2);font-size:17px;letter-spacing:.5px;white-space:nowrap}
.logo b{width:34px;height:34px;border-radius:9px;background:linear-gradient(135deg,var(--brand),#12897a);color:#fff;display:grid;place-items:center;font-size:15px;font-weight:800}
nav.nv{margin-left:auto;display:flex;gap:4px;flex-wrap:wrap}
nav.nv a{padding:8px 12px;border-radius:8px;color:var(--ink2);font-size:15px}
nav.nv a:hover{background:#eef5f3;color:var(--brand)}
nav.nv a.on{color:var(--brand);font-weight:600;background:#eaf4f1}
.lang{margin-left:6px;font-size:14px;border:1px solid var(--line);border-radius:20px;padding:6px 12px;color:var(--ink2)}
.lang:hover{border-color:var(--brand);color:var(--brand)}
.hero{background:radial-gradient(900px 400px at 15% 0%,rgba(32,160,140,.35),transparent 60%),radial-gradient(700px 380px at 85% 20%,rgba(200,128,42,.28),transparent 62%),linear-gradient(135deg,#07211f,#0a342e 55%,#0e4239);color:#fff;padding:64px 0 52px}
.hero .wrap{display:grid;grid-template-columns:1.15fr .85fr;gap:40px;align-items:center}
.hero h1{font-size:clamp(28px,3.4vw,44px);line-height:1.25;margin:0 0 14px;letter-spacing:.5px}
.hero h1 span{color:#f0b25e}
.hero p{color:#cfe3de;font-size:17px;margin:0 0 22px;max-width:36em}
.btns{display:flex;gap:12px;flex-wrap:wrap}
.btn{display:inline-block;padding:12px 22px;border-radius:10px;font-weight:600;font-size:15px}
.btn.p{background:linear-gradient(135deg,#d3903f,#b9711f);color:#fff;box-shadow:0 8px 20px rgba(180,110,25,.28)}
.btn.g{border:1px solid rgba(255,255,255,.35);color:#fff}
.btn.g:hover{background:rgba(255,255,255,.1);color:#fff}
.hero-img{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:18px;padding:14px}
.hero-img img{margin:0 auto;max-height:420px;width:auto}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:var(--line);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.stats div{background:#fff;padding:22px 16px;text-align:center}
.stats strong{display:block;font-size:26px;color:var(--brand);letter-spacing:.5px}
.stats small{color:var(--ink2);font-size:13px}
section{padding:58px 0}
section.alt{background:#fff}
.t{display:flex;align-items:flex-end;gap:14px;margin-bottom:26px}
.t h2{margin:0;font-size:clamp(22px,2.4vw,30px);letter-spacing:.5px}
.t h2:before{content:"";display:inline-block;width:6px;height:22px;background:var(--accent);border-radius:3px;margin-right:10px;vertical-align:-2px}
.t p{margin:0 0 4px;color:var(--ink2);font-size:15px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.grid2{display:grid;grid-template-columns:repeat(2,1fr);gap:22px}
.card{background:#fff;border:1px solid var(--line);border-radius:14px;overflow:hidden;transition:.2s;display:flex;flex-direction:column}
.card:hover{transform:translateY(-3px);box-shadow:0 14px 30px rgba(13,60,52,.10);border-color:#cfe0db}
.card .ph{background:linear-gradient(180deg,#f2f6f4,#e9f0ee);padding:16px;display:grid;place-items:center;min-height:210px}
.card .ph img{max-height:200px;width:auto;object-fit:contain}
.card .bd{padding:16px 18px 20px;display:flex;flex-direction:column;gap:8px;flex:1}
.card h3{margin:0;font-size:17px;line-height:1.45}
.card .spec{color:var(--accent);font-size:13px;font-weight:600;letter-spacing:.3px}
.card p{margin:0;color:var(--ink2);font-size:14px;line-height:1.65}
.card .more{margin-top:auto;font-size:14px;color:var(--brand);font-weight:600}
.chip{display:inline-block;padding:5px 12px;border-radius:20px;background:#e9f3f0;color:var(--brand2);font-size:13px;margin:0 6px 8px 0}
.spec-table{width:100%;border-collapse:collapse;background:#fff;border:1px solid var(--line);border-radius:12px;overflow:hidden;font-size:14.5px}
.spec-table th,.spec-table td{padding:11px 14px;border-bottom:1px solid var(--line);text-align:left}
.spec-table th{background:#edf4f2;color:#22453f;font-weight:600;white-space:nowrap}
.spec-table tr:last-child td{border-bottom:0}
.spec-table td b{color:var(--brand2)}
.steps{display:grid;grid-template-columns:repeat(5,1fr);gap:14px}
.step{background:#fff;border:1px solid var(--line);border-radius:12px;padding:18px 16px}
.step i{display:block;font-style:normal;font-weight:800;color:#c9d9d5;font-size:26px;line-height:1}
.step h4{margin:8px 0 6px;font-size:15px}
.step p{margin:0;color:var(--ink2);font-size:13.5px;line-height:1.6}
.post{background:#fff;border:1px solid var(--line);border-radius:12px;padding:18px 20px}
.post h3{margin:0 0 8px;font-size:16.5px}
.post .dt{color:#8a9894;font-size:12.5px;margin-bottom:8px;display:block}
.post p{margin:0;color:var(--ink2);font-size:14px}
.prose{background:#fff;border:1px solid var(--line);border-radius:16px;padding:clamp(20px,3vw,44px)}
.prose h1{margin:0 0 10px;font-size:clamp(24px,2.8vw,34px);line-height:1.35}
.prose .meta{color:#8a9894;font-size:13px;margin-bottom:22px}
.prose h2{font-size:20px;margin:30px 0 12px;padding-left:12px;border-left:4px solid var(--accent)}
.prose p{margin:0 0 15px;color:#2c3a37;font-size:16px;line-height:1.9}
.prose ul{margin:0 0 18px;padding-left:22px;color:#2c3a37}
.prose li{margin-bottom:8px}
.bc{font-size:13px;color:#8a9894;margin:18px 0 14px}
.bc a{color:#8a9894}
.bc a:hover{color:var(--brand)}
.pager{display:flex;justify-content:space-between;gap:20px;margin-top:26px}
.pager a{background:#fff;border:1px solid var(--line);border-radius:10px;padding:12px 16px;font-size:14px;max-width:48%}
.cta{background:linear-gradient(135deg,#0a3a34,#0f5b4f);color:#fff;border-radius:18px;padding:38px clamp(20px,4vw,48px);display:grid;grid-template-columns:1.4fr 1fr;gap:24px;align-items:center}
.cta h2{margin:0 0 8px;font-size:26px}
.cta p{margin:0;color:#cfe3de}
form.inq{display:grid;gap:12px}
form.inq input,form.inq textarea{width:100%;padding:11px 13px;border:1px solid var(--line);border-radius:9px;font:15px/1.6 inherit}
form.inq textarea{min-height:100px;resize:vertical}
form.inq button{padding:12px 18px;border:0;border-radius:9px;background:linear-gradient(135deg,#d3903f,#b9711f);color:#fff;font-size:15px;font-weight:600;cursor:pointer}
footer.ft{background:#0a2723;color:#a9c2bd;padding:46px 0 26px;margin-top:10px;font-size:14px}
.ft-in{display:grid;grid-template-columns:1.5fr 1fr 1fr 1fr;gap:28px}
.ft h4{color:#fff;margin:0 0 10px;font-size:15px}
.ft a{color:#a9c2bd}
.ft a:hover{color:#f0b25e}
.ft .idx{border-top:1px solid #1c3f39;margin-top:26px;padding-top:18px;display:flex;flex-wrap:wrap;gap:8px 18px;font-size:12.5px;color:#7fa39c}
.svc{position:fixed;right:18px;bottom:18px;z-index:80;display:flex;flex-direction:column;gap:8px;align-items:flex-end}
.svc .box{background:#fff;border:1px solid var(--line);border-radius:12px;box-shadow:0 10px 26px rgba(6,40,35,.16);padding:10px 14px;font-size:13.5px;color:var(--ink)}
.svc .box b{color:var(--brand);display:block;font-size:12px}
.svc a.top{width:42px;height:42px;border-radius:50%;background:var(--brand);color:#fff;display:grid;place-items:center;font-size:18px;box-shadow:0 8px 18px rgba(13,106,94,.3)}
.mob-btn{display:none}
@media(max-width:980px){
 .hero .wrap{grid-template-columns:1fr}
 .grid3,.grid4{grid-template-columns:repeat(2,1fr)}
 .steps{grid-template-columns:repeat(2,1fr)}
 .ft-in{grid-template-columns:1fr 1fr}
 nav.nv{display:none}
 .mob-btn{margin-left:auto;display:inline-block;border:1px solid var(--line);border-radius:9px;padding:6px 11px;font-size:14px;background:#fff;white-space:nowrap}
 .lang{margin-left:0;padding:5px 9px;font-size:13px}
 .logo span{display:none}
 .logo{font-size:16px}
 .cta{grid-template-columns:1fr}
}
@media(max-width:620px){
 .grid3,.grid4,.grid2,.steps{grid-template-columns:1fr}
 .stats{grid-template-columns:repeat(2,1fr)}
 .ft-in{grid-template-columns:1fr}
 .svc .box{display:none}
 .hero{padding:40px 0 36px}
 .hero-img img{max-height:46vh;width:auto}
}
"""

NAV_ZH = [("index.html", "首页"), ("products/index.html", "产品"), ("applications/index.html", "应用材质"),
          ("technology/index.html", "技术文章"), ("news/index.html", "资讯"), ("about.html", "关于"), ("contact.html", "联系")]
NAV_EN = [("en/index.html", "Home"), ("en/products/index.html", "Products"), ("en/applications/index.html", "Applications"),
          ("en/technology/index.html", "Technology"), ("en/about.html", "About"), ("en/contact.html", "Contact")]

ORG_JSON = {
 "@context": "https://schema.org", "@type": "Organization",
 "name": C["name_zh"], "alternateName": C["name_en"],
 "url": SITE + "/", "logo": absu("assets/webp/p02-760.webp"),
 "description": "微弧氧化电源、双极性脉冲电源、等离子体电解氧化电源制造商",
 "telephone": "+86-" + C["phone"], "email": C["email"],
 "address": {"@type": "PostalAddress", "streetAddress": "世纪大道1617号", "addressLocality": "济南市章丘区", "addressRegion": "山东省", "addressCountry": "CN"},
 "sameAs": [],
}

ORG_JSON_EN = {
 "@context": "https://schema.org", "@type": "Organization",
 "name": C["name_en"], "alternateName": C["name_zh"],
 "url": SITE + "/en/", "logo": absu("assets/webp/p02-760.webp"),
 "description": "Manufacturer of bipolar pulse power supplies for micro-arc oxidation (MAO/PEO)",
 "telephone": "+86-" + C["phone"], "email": C["email"],
 "address": {"@type": "PostalAddress", "streetAddress": "No.1617 Shiji Avenue", "addressLocality": "Zhangqiu District, Jinan", "addressRegion": "Shandong", "addressCountry": "CN"},
 "sameAs": [],
}

def jl(obj):
    return '<script type="application/ld+json">%s</script>' % json.dumps(obj, ensure_ascii=False)

def head(title, desc, path, lang="zh", alt_path="", extra=""):
    t = esc(title)
    d = esc(desc)
    site_name = D.SITE_NAME_EN if lang == "en" else D.SITE_NAME_ZH
    org_json = ORG_JSON_EN if lang == "en" else ORG_JSON
    alts = []
    if lang == "zh":
        alts.append('<link rel="alternate" hreflang="zh-CN" href="%s">' % absu(path))
        alts.append('<link rel="alternate" hreflang="x-default" href="%s">' % absu(path))
        if alt_path:
            alts.append('<link rel="alternate" hreflang="en" href="%s">' % absu(alt_path))
        locale = "zh_CN"
    else:
        alts.append('<link rel="alternate" hreflang="en" href="%s">' % absu(path))
        if alt_path:
            alts.append('<link rel="alternate" hreflang="zh-CN" href="%s">' % absu(alt_path))
            alts.append('<link rel="alternate" hreflang="x-default" href="%s">' % absu(alt_path))
        locale = "en_US"
    return """<!DOCTYPE html>
<html lang="%s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="%s">
%s
<meta property="og:type" content="website">
<meta property="og:site_name" content="%s">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:url" content="%s">
<meta property="og:image" content="%s">
<meta property="og:locale" content="%s">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" href="/feed.xml" title="%s">
<style>%s</style>
%s
%s
</head>
<body>""" % (lang == "zh" and "zh-CN" or "en", t, d, absu(path), "\n".join(alts), esc(site_name),
                 t, d, absu(path), absu("assets/webp/p03-1200.webp"), locale,
                 esc(site_name), CSS, extra, jl(org_json))

def header(active, lang="zh"):
    nav = NAV_ZH if lang == "zh" else NAV_EN
    items = []
    for href, label in nav:
        cls = ' class="on"' if href == active else ""
        items.append('<a href="/%s"%s>%s</a>' % (href, cls, label))
    logo_home = "/index.html" if lang == "zh" else "/en/index.html"
    lang_link = "/en/index.html" if lang == "zh" else "/index.html"
    lang_label = "EN" if lang == "zh" else "中文"
    return """<header class="hd"><div class="hd-in">
<a class="logo" href="%s"><b>%s</b>%s<span style="font-weight:400;font-size:13px;color:#6b7b77">%s</span></a>
<button class="mob-btn" onclick="this.parentNode.querySelector('.nv').style.display=this.parentNode.querySelector('.nv').style.display=='flex'?'none':'flex';">%s</button>
<nav class="nv">%s</nav>
<a class="lang" href="%s">%s</a>
</div></header>""" % (logo_home, "科" if lang == "zh" else "K", esc(D.BRAND_ZH if lang == "zh" else D.BRAND_EN), "｜微弧氧化电源" if lang == "zh" else "｜MAO Power", "菜单" if lang == "zh" else "Menu", "".join(items), lang_link, lang_label)

def service_widget(lang="zh"):
    if lang == "zh":
        txt = """<div class="box"><b>售前选型</b><a href="tel:%s">%s</a></div>
<div class="box"><b>微信同号</b>%s</div>
<div class="box"><b>邮箱</b><a href="mailto:%s">%s</a></div>""" % (C["phone"], C["phone"], C["wechat"], C["email"], C["email"])
    else:
        txt = """<div class="box"><b>Sales / WhatsApp</b>%s</div>
<div class="box"><b>Email</b><a href="mailto:%s">%s</a></div>""" % (C["phone_intl"], C["email"], C["email"])
    return ('<div class="svc">%s<a class="top" href="#top" title="%s">↑</a></div>' % (txt, "回到顶部" if lang == "zh" else "Back to top"))

def footer(lang="zh"):
    if lang == "zh":
        cols = """<div><h4>%s</h4><p style="margin:0 0 8px">微弧氧化（MAO / PEO）双极性脉冲电源，覆盖 400～750 V、30～300 kW。</p><p style="margin:0">电话：<a href="tel:%s">%s</a><br>邮箱：<a href="mailto:%s">%s</a><br>微信：%s</p></div>
<div><h4>产品</h4><p style="margin:0"><a href="/products/index.html">全部产品</a><br><a href="/products/mao-600v-100kw.html">600V/100kW</a><br><a href="/products/mao-750v-200kw.html">750V/200kW</a><br><a href="/products/mao-400v-60kw.html">400V/60kW</a></p></div>
<div><h4>资料</h4><p style="margin:0"><a href="/technology/index.html">技术文章</a><br><a href="/applications/index.html">应用材质</a><br><a href="/news/index.html">行业资讯</a><br><a href="/faq.html">常见问题</a></p></div>
<div><h4>关于</h4><p style="margin:0"><a href="/about.html">公司介绍</a><br><a href="/contact.html">联系方式</a><br><a href="/sitemap.html">站点地图</a><br><a href="/llms.txt">llms.txt</a></p></div>""" % (esc(C["name_zh"]), C["phone"], C["phone"], C["email"], C["email"], C["wechat"])
        addr = C["addr_zh"]
    else:
        cols = """<div><h4>%s</h4><p style="margin:0 0 8px">Bipolar pulse supplies for micro-arc oxidation, 400-750 V, 30-300 kW.</p><p style="margin:0">Tel / WhatsApp: %s<br>Email: <a href="mailto:%s">%s</a></p></div>
<div><h4>Products</h4><p style="margin:0"><a href="/en/products/index.html">All products</a><br><a href="/en/products/mao-600v-100kw.html">600V/100kW</a><br><a href="/en/products/mao-750v-200kw.html">750V/200kW</a></p></div>
<div><h4>Resources</h4><p style="margin:0"><a href="/en/technology/index.html">Technology</a><br><a href="/en/applications/index.html">Applications</a><br><a href="/en/faq.html">FAQ</a><br><a href="/sitemap.html">Sitemap</a></p></div>
<div><h4>Company</h4><p style="margin:0"><a href="/en/about.html">About</a><br><a href="/en/contact.html">Contact</a><br><a href="/llms.txt">llms.txt</a></p></div>""" % (esc(C["name_en"]), C["phone_intl"], C["email"], C["email"])
        addr = C["addr_en"]
    return """<footer class="ft"><div class="wrap"><div class="ft-in">%s</div>
<div class="idx"><span>%s</span><span>%s<a href="/sitemap.xml">sitemap.xml</a> · <a href="/llms.txt">llms.txt</a> · <a href="/geo.json">geo.json</a> · <a href="/ai.txt">ai.txt</a> · <a href="/feed.xml">feed.xml</a></span></div>
</div></footer>%s""" % (cols, esc(addr), "数据索引：" if lang == "zh" else "Data index: ", service_widget(lang))

def write(path, content):
    full = os.path.join(DIST, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)

# ---------------- 页面片段 ----------------
def product_cards(products, lang="zh", limit=None):
    out = []
    for idx, p in enumerate(products[:limit] if limit else products):
        img = IMGS[idx % len(IMGS)]
        base = "en/products" if lang == "zh" else "en/products"
        href = ("/%s/%s.html" % (base, p["slug"])) if lang == "en" else ("/products/%s.html" % p["slug"])
        alt = IMG_ALTS[img] if lang == "zh" else "Micro-arc oxidation power supply cabinet"
        out.append("""<a class="card" href="%s"><div class="ph"><img src="/assets/webp/%s-760.webp" alt="%s" loading="lazy" width="760" height="700"></div>
<div class="bd"><span class="spec">%s</span><h3>%s</h3><p>%s</p><span class="more">%s →</span></div></a>""" % (
            href, img, esc(alt), ("%d V / %d kW" % (p["volt"], p["power"])), esc(p["title"] if lang == "zh" else p["title_en"]), esc(p["kw"] if lang == "zh" else "Bipolar pulse, 0-%d V, %d kW, 50-2000 Hz" % (p["volt"], p["power"])),
            "查看参数" if lang == "zh" else "Specs"))
    return "".join(out)

def app_cards(lang="zh"):
    out = []
    for idx, a in enumerate(D.APPS):
        href = ("/applications/%s.html" % a["slug"]) if lang == "zh" else ("/en/applications/%s.html" % a["slug"])
        name = a["name"] if lang == "zh" else a["name_en"]
        desc = a["value"] if lang == "zh" else DE.EN_APP[a["slug"]][0][:110] + "…"
        out.append('<a class="card" href="%s"><div class="bd"><h3>%s</h3><span class="spec">%s</span><p>%s</p><span class="more">%s →</span></div></a>' % (
            href, esc(name), esc(a["mat"] if lang == "zh" else EN_MAT[a["slug"]]), esc(desc), "查看" if lang == "zh" else "Read"))
    return "".join(out)

def tech_cards(lang="zh", limit=None):
    out = []
    for it in (D.TECH[:limit] if limit else D.TECH):
        if lang == "zh":
            href, title, desc = "/technology/%s.html" % it["slug"], it["title"], it["lead"][:66] + "…"
        else:
            href, title, desc = "/en/technology/%s.html" % it["slug"], DE.EN_TECH[en_key(it["slug"])][0], "Micro-arc oxidation technology"
        out.append('<a class="post" href="%s"><h3>%s</h3><p>%s</p></a>' % (href, esc(title), esc(desc)))
    return "".join(out)

def news_cards(limit=6):
    out = []
    for it in D.NEWS[:limit]:
        out.append('<a class="post" href="/news/%s.html"><span class="dt">%s</span><h3>%s</h3><p>%s</p></a>' % (
            it["slug"], it["date"], esc(it["title"]), esc(it["lead"][:90]) + "…"))
    return "".join(out)

def spec_table(p, volt, power, cur, curmax, lang="zh"):
    if lang == "zh":
        rows = [("型号", "MAO-%d/%d" % (volt, power)),
                ("输出功率", "%d kW（额定，可降额运行）" % power),
                ("输出电压", "0～%d V 连续可调，分辨率 1 V" % volt),
                ("输出电流", "%d A 额定，%d A 峰值（恒流限幅）" % (cur, curmax)),
                ("输出波形", "双极性脉冲方波，正负比 1:0.1～1:1 可调"),
                ("脉冲频率", "50～2000 Hz 连续可调"),
                ("占空比", "5%～95%"),
                ("控制模式", "恒流 / 恒压 / 恒功率，四段工艺曲线"),
                ("输入电源", "三相 380 V ±10%，50/60 Hz"),
                ("整机效率", "≥ 93%（额定工况）"),
                ("恒流精度", "±1%"),
                ("保护", "过压、过流、过温、缺相、短路、冷却异常"),
                ("冷却方式", "强制风冷 / 水冷（100 kW 以上建议水冷）"),
                ("防护等级", "IP21（柜内）/ IP54（可选）"),
                ("通信", "RS485 / Modbus RTU，可选以太网"),
                ("工作环境", "0～40 ℃，相对湿度 ≤ 85%，无腐蚀性气体"),
                ("外形尺寸", "按功率档定制，800～1800 mm 宽柜体")]
    else:
        rows = [("Model", "MAO-%d/%d" % (volt, power)),
                ("Rated power", "%d kW" % power),
                ("Output voltage", "0-%d V, 1 V resolution" % volt),
                ("Output current", "%d A continuous, %d A peak" % (cur, curmax)),
                ("Waveform", "Bipolar pulse, positive-to-negative 1:0.1 to 1:1"),
                ("Frequency", "50-2000 Hz"),
                ("Duty cycle", "5-95%"),
                ("Control", "Constant current / voltage / power, 4-stage profile"),
                ("Input", "3-phase 380 V ±10%, 50/60 Hz"),
                ("Efficiency", ">= 93% at rated load"),
                ("Current accuracy", "±1%"),
                ("Protection", "OVP, OCP, OTP, phase loss, short circuit, cooling fault"),
                ("Cooling", "Forced air / water (water above 100 kW)"),
                ("Ingress protection", "IP21 cabinet / IP54 optional"),
                ("Interface", "RS485 Modbus RTU, Ethernet optional"),
                ("Ambient", "0-40 C, RH <= 85%, non-corrosive"),
                ("Dimensions", "Cabinet 800-1800 mm wide, by power tier")]
    body = "".join("<tr><th>%s</th><td>%s</td></tr>" % (k, esc(v)) for k, v in rows)
    return '<table class="spec-table"><tbody>%s</tbody></table>' % body

# ---------------- 首页 ----------------
def build_home():
    hero = """<section class="hero" id="top"><div class="wrap">
<div><h1>微弧氧化电源<br><span>双极性脉冲 · 陶瓷膜层</span></h1>
<p>覆盖 400～750 V、30～300 kW，面向铝、镁、钛及铝基复合材料的等离子体电解氧化（MAO / PEO）工艺的双极性脉冲电源。电压、频率、占空比与正负比独立可调，恒流精度 ±1%，整机效率 ≥93%。</p>
<div class="btns"><a class="btn p" href="/products/index.html">查看产品系列</a><a class="btn g" href="/contact.html">按工件选型</a></div></div>
<div class="hero-img"><img src="/assets/webp/p03-1200.webp" alt="双门微弧氧化电源整机" width="1200" height="1498"></div>
</div></section>"""
    stats = """<div class="stats"><div><strong>400–750 V</strong><small>电压档位覆盖铝/镁/钛</small></div>
<div><strong>30–300 kW</strong><small>单槽产能按面积反推</small></div>
<div><strong>±1%</strong><small>恒流精度，膜厚可复现</small></div>
<div><strong>≥93%</strong><small>整机效率，电费可算</small></div></div>"""
    products = """<section class="alt"><div class="wrap"><div class="t"><h2>产品系列</h2><p>按电压档位与功率档位组合，覆盖试片机到量产线</p></div>
<div class="grid3">%s</div>
<p style="margin:22px 0 0"><a class="btn p" href="/products/index.html">全部 24 个规格 →</a></p></div></section>""" % product_cards(D.PRODUCTS, "zh", 6)
    apps = """<section><div class="wrap"><div class="t"><h2>适用材质与工件</h2><p>不同材质的起弧电压与工艺窗口差异明显，配方按牌号管理</p></div>
<div class="grid4">%s</div></div></section>""" % app_cards("zh")
    spec = """<section class="alt"><div class="wrap"><div class="t"><h2>600V / 100kW 参数速查</h2><p>以主力机型为例，其余档位参数见产品页</p></div>
<div class="grid2"><div>%s</div><div><h3 style="margin:0 0 10px">为什么选双极性</h3>
<p style="color:#45524f">负向脉冲打断正向放电形成的孔道，抑制同一位置连续起弧，把弧光打散成更多细小火花；正负比 1:0.1～1:1 可调，在致密度与生长速度之间取平衡。</p>
<p style="color:#45524f">相比直流与单向脉冲，双极性输出的膜层孔隙率更低、粗糙度更小，同槽膜厚极差可控制在 5 μm 以内，后续抛光余量明显减少。</p>
<p style="color:#45524f">四段工艺曲线（爬升—起弧—恒流生长—降压收尾）把单脉冲能量与总能量分开控制，薄壁件与异形件的烧蚀风险更低。</p>
<a class="btn p" href="/technology/bipolar-vs-dc.html">了解双极性原理 →</a></div></div></div></section>""" % spec_table(None, 600, 100, 125, 163)
    steps = """<section><div class="wrap"><div class="t"><h2>从选型到投产</h2><p>把工件信息换算成电源规格，再锁定配方</p></div><div class="steps">
<div class="step"><i>01</i><h4>提供工件</h4><p>材质牌号、单件面积、单槽装载量、目标膜厚与节拍。</p></div>
<div class="step"><i>02</i><h4>反推容量</h4><p>面积 × 电流密度（1～3 A/dm²）× 1.3 余量 = 额定电流。</p></div>
<div class="step"><i>03</i><h4>锁定电压档位</h4><p>铝 600 V、镁 400～500 V、钛 750 V，厚膜取高一档。</p></div>
<div class="step"><i>04</i><h4>试片验证</h4><p>30 V/min 爬升找起弧点，恒流 1.5～2 A/dm² 生长，测厚与盐雾。</p></div>
<div class="step"><i>05</i><h4>配方固化</h4><p>参数存为配方，首末件对比厚度，再批量投产。</p></div></div></div></section>"""
    tech = """<section class="alt"><div class="wrap"><div class="t"><h2>技术文章</h2><p>原理、参数、缺陷排查与维护，全部按现场可执行写</p></div>
<div class="grid3">%s</div>
<p style="margin:22px 0 0"><a class="btn p" href="/technology/index.html">全部技术文章 →</a></p></div></section>""" % tech_cards("zh", 6)
    news = """<section><div class="wrap"><div class="t"><h2>行业资讯</h2><p>汽车轻量化、3C 外壳、航空件与产线设备的动态</p></div>
<div class="grid3">%s</div>
<p style="margin:22px 0 0"><a class="btn p" href="/news/index.html">更多资讯 →</a></p></div></section>""" % news_cards(6)
    faq = """<section class="alt"><div class="wrap"><div class="t"><h2>常见问题</h2><p>选型、容量、正负比、效率与交付</p></div><div class="grid2">%s</div></div></section>""" % "".join(
        '<div class="post"><h3>%s</h3><p>%s</p></div>' % (esc(q), esc(a)) for q, a in D.FAQS[:4])
    cta = """<section><div class="wrap"><div class="cta"><div><h2>把工件参数发给我们，换一份选型方案</h2>
<p>材质牌号、面积、目标膜厚、节拍 —— 三个工作日内给出容量、电压档位、正负比与冷却方式建议。</p></div>
<div><a class="btn p" href="tel:%s" style="margin-bottom:10px;display:block;text-align:center">电话 %s</a>
<a class="btn g" href="/contact.html" style="display:block;text-align:center">在线留言</a></div></div></div></section>""" % (C["phone"], C["phone"])
    title = "微弧氧化电源_双极性脉冲电源_等离子体电解氧化电源厂家-科嘉电气"
    desc = "科嘉电气微弧氧化电源：400～750V、30～300kW 双极性脉冲输出，恒流精度±1%，适配铝合金、镁合金、钛合金及铝基复合材料陶瓷化处理。提供选型、试片与工艺参数支持。"
    page = head(title, desc, "index.html", "zh", "en/index.html") + header("index.html", "zh") + hero + stats + products + apps + spec + steps + tech + news + faq + cta + footer("zh") + "</body></html>"
    write("index.html", page)

def build_en_home():
    hero = """<section class="hero" id="top"><div class="wrap">
<div><h1>Micro-arc Oxidation<br><span>Bipolar Pulse Power Supplies, 400–750 V</span></h1>
<p>Plasma electrolytic oxidation (PEO / MAO) supplies from 30 to 300 kW for aluminium, magnesium, titanium and metal-matrix composites. Independent voltage, frequency, duty cycle and charge ratio, ±1%% current accuracy, ≥93% efficiency.</p>
<div class="btns"><a class="btn p" href="/en/products/index.html">View products</a><a class="btn g" href="/en/contact.html">Size by part</a></div></div>
<div class="hero-img"><img src="/assets/webp/p09-1200.webp" alt="Micro-arc oxidation power supply cabinet" width="1200" height="980"></div>
</div></section>"""
    stats = """<div class="stats"><div><strong>400–750 V</strong><small>Al / Mg / Ti voltage bands</small></div>
<div><strong>30–300 kW</strong><small>Sized from work area</small></div>
<div><strong>±1%</strong><small>Current accuracy</small></div>
<div><strong>≥93%</strong><small>Full-load efficiency</small></div></div>"""
    products = """<section class="alt"><div class="wrap"><div class="t"><h2>Products</h2><p>Voltage band × power tier, from coupon units to production lines</p></div>
<div class="grid3">%s</div>
<p style="margin:22px 0 0"><a class="btn p" href="/en/products/index.html">All 24 models →</a></p></div></section>""" % product_cards(D.PRODUCTS, "en", 6)
    apps = """<section><div class="wrap"><div class="t"><h2>Applications</h2><p>Breakdown voltage and process window differ by alloy, so recipes are managed per grade</p></div>
<div class="grid4">%s</div></div></section>""" % app_cards("en")
    spec = """<section class="alt"><div class="wrap"><div class="t"><h2>600 V / 100 kW at a glance</h2><p>Reference model; other tiers are listed on product pages</p></div>
<div class="grid2"><div>%s</div><div><h3 style="margin:0 0 10px">Why bipolar</h3>
<p style="color:#45524f">The negative half-cycle interrupts the discharge channel created by the positive pulse, prevents the next arc from landing in the same spot and breaks one big arc into many small sparks.</p>
<p style="color:#45524f">Compared with DC and unipolar pulsing, bipolar output gives lower porosity and roughness; thickness spread across a tank typically stays within 5 um, cutting polishing allowance.</p>
<a class="btn p" href="/en/technology/bipolar.html">Bipolar explained →</a></div></div></div></section>""" % spec_table(None, 600, 100, 125, 163, "en")
    tech = """<section><div class="wrap"><div class="t"><h2>Technology</h2><p>Process windows, defects, maintenance, energy</p></div>
<div class="grid3">%s</div></div></section>""" % tech_cards("en", 6)
    cta = """<section class="alt"><div class="wrap"><div class="cta"><div><h2>Send the part data, get a sizing sheet</h2>
<p>Material, coated area, target thickness and cycle time - we come back within three working days with capacity, voltage band, charge ratio and cooling.</p></div>
<div><a class="btn p" href="/en/contact.html" style="display:block;text-align:center">Contact us</a></div></div></div></section>"""
    page = head("Micro-arc Oxidation Power Supply | Bipolar Pulse PEO Supplier - KJDQ",
                "Bipolar pulse power supplies for micro-arc oxidation (MAO/PEO): 400-750 V, 30-300 kW, ±1% current accuracy, for aluminium, magnesium, titanium and MMC parts.",
                "en/index.html", "en", "index.html") + header("en/index.html", "en") + hero + stats + products + apps + spec + tech + cta + footer("en") + "</body></html>"
    write("en/index.html", page)

# ---------------- 产品页 ----------------
def build_products():
    cards = product_cards(D.PRODUCTS, "zh")
    page = head("微弧氧化电源产品系列_400V-750V_30kW-300kW-科嘉电气",
                "微弧氧化电源产品列表：400V/500V/600V/750V 电压档位，30/60/100/150/200/300 kW 功率档，双极性脉冲输出，含完整技术参数与选型建议。",
                "products/index.html", "zh", "en/products/index.html")
    body = header("products/index.html", "zh") + """<div class="wrap"><div class="bc"><a href="/index.html">首页</a> / 产品</div></div>
<section style="padding-top:10px"><div class="wrap"><div class="t"><h2>微弧氧化电源</h2><p>24 个标准规格，覆盖试片机到量产线；非标可定制</p></div>
<div class="grid3">%s</div></div></section>""" % cards
    body += """<section class="alt"><div class="wrap"><div class="t"><h2>怎么选到合适的规格</h2></div>
<div class="grid3"><div class="post"><h3>先定电压档位</h3><p>铝合金起弧 350～400 V，工作 600 V；镁合金 180～220 V，工作 400～500 V；钛合金 450～550 V，工作 600～800 V，选 750 V 档。厚膜工艺取高一档留余量。</p></div>
<div class="post"><h3>再算额定电流</h3><p>总工件面积 × 电流密度（1～3 A/dm²）× 1.3 余量。20 dm² 工件、2 A/dm² 约需 52 A；一槽 20 件并联则需 1000 A 级。</p></div>
<div class="post"><h3>最后定冷却与安装</h3><p>60 kW 以下可风冷；100 kW 以上建议水冷。输出电缆控制在 5 m 以内，配电容量按额定 1.2 倍配置。</p></div></div></div></section>"""
    body += footer("zh") + "</body></html>"
    write("products/index.html", page + body)

    for p in D.PRODUCTS:
        paras = B.product_body(p, p["slug"])
        html_paras = "".join("<p>%s</p>" % esc(x) for x in paras)
        idx = D.PRODUCTS.index(p)
        img = IMGS[idx % len(IMGS)]
        nav_prev = D.PRODUCTS[idx - 1] if idx > 0 else None
        nav_next = D.PRODUCTS[idx + 1] if idx + 1 < len(D.PRODUCTS) else None
        pager = ""
        if nav_prev or nav_next:
            pager = '<div class="pager">%s%s</div>' % (
                '<a href="/products/%s.html">← %s</a>' % (nav_prev["slug"], esc(nav_prev["model"] + " 微弧氧化电源")) if nav_prev else "",
                '<a href="/products/%s.html" style="text-align:right">%s →</a>' % (nav_next["slug"], esc(nav_next["model"] + " 微弧氧化电源")) if nav_next else "")
        extra = jl({"@context": "https://schema.org", "@type": "Product",
                    "name": p["title"], "sku": p["model"], "brand": {"@type": "Brand", "name": D.BRAND_ZH},
                    "description": "双极性微弧氧化电源，%d V / %d kW，额定电流 %d A，频率 50-2000 Hz。" % (p["volt"], p["power"], p["cur"]),
                    "image": absu("assets/webp/%s-760.webp" % img), "url": absu("products/%s.html" % p["slug"]),
                    "offers": {"@type": "Offer", "priceCurrency": "CNY", "price": "0", "priceValidUntil": "2027-12-31", "availability": "https://schema.org/InStock", "url": absu("products/%s.html" % p["slug"]), "seller": {"@type": "Organization", "name": C["name_zh"]}}})
        extra += jl({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "首页", "item": absu("index.html")},
            {"@type": "ListItem", "position": 2, "name": "产品", "item": absu("products/index.html")},
            {"@type": "ListItem", "position": 3, "name": p["model"]}]})
        page = head(p["title"], "科嘉电气 %s：%d V / %d kW 双极性微弧氧化电源，额定电流 %d A，频率 50～2000 Hz，占空比 5%%～95%%，正负比可调。附完整参数、适用材质与调试步骤。" % (p["model"], p["volt"], p["power"], p["cur"]),
                    "products/%s.html" % p["slug"], "zh", "en/products/%s.html" % p["slug"], extra)
        body = header("products/index.html", "zh") + """<div class="wrap"><div class="bc"><a href="/index.html">首页</a> / <a href="/products/index.html">产品</a> / %s</div>
<div class="grid2" style="align-items:start"><div class="prose"><h1>%s</h1><div class="meta">型号 %s ｜ 双极性脉冲 ｜ 0～%d V ｜ %d kW</div>
%s</div><div><div class="card"><div class="ph" style="min-height:320px"><img src="/assets/webp/%s-1200.webp" alt="%s" width="1200" height="1400"></div><div class="bd"><span class="spec">%d V / %d kW</span><h3>%s</h3><p>额定电流 %d A（峰值 %d A），效率 ≥93%%，恒流精度 ±1%%</p><a class="btn p" href="/contact.html" style="text-align:center">获取报价与交期</a></div></div></div></div>
<div class="prose" style="margin-top:22px">%s%s</div></div>""" % (
            esc(p["model"]), esc(p["title"]), esc(p["model"]), p["volt"], p["power"], html_paras, img, esc(IMG_ALTS[img]),
            p["volt"], p["power"], esc(p["model"]), p["cur"], p["cur_max"], spec_table(p, p["volt"], p["power"], p["cur"], p["cur_max"]), pager)
        body += footer("zh") + "</body></html>"
        write("products/%s.html" % p["slug"], page + body)

        # 英文产品页
        en_paras = B.product_body_en(p, p["slug"])
        en_html = "".join("<p>%s</p>" % esc(x) for x in en_paras)
        extra_en = jl({"@context": "https://schema.org", "@type": "Product", "name": p["title_en"], "sku": p["model"],
                       "brand": {"@type": "Brand", "name": "KJDQ"}, "image": absu("assets/webp/%s-760.webp" % img),
                       "url": absu("en/products/%s.html" % p["slug"]),
                       "description": "%d V / %d kW bipolar pulse supply for micro-arc oxidation, 50-2000 Hz, duty 5-95%%." % (p["volt"], p["power"])})
        page_en = head(p["title_en"], "%s: %d V / %d kW bipolar pulse supply for micro-arc oxidation (PEO), %d A rated, 50-2000 Hz, duty 5-95%%, adjustable charge ratio." % (p["model"], p["volt"], p["power"], p["cur"]),
                       "en/products/%s.html" % p["slug"], "en", "products/%s.html" % p["slug"], extra_en)
        body_en = header("en/products/index.html", "en") + """<div class="wrap"><div class="bc"><a href="/en/index.html">Home</a> / <a href="/en/products/index.html">Products</a> / %s</div>
<div class="grid2" style="align-items:start"><div class="prose"><h1>%s</h1><div class="meta">%s | bipolar pulse | 0-%d V | %d kW</div>%s</div>
<div><div class="card"><div class="ph" style="min-height:320px"><img src="/assets/webp/%s-1200.webp" alt="Micro-arc oxidation power supply" width="1200" height="1400"></div><div class="bd"><span class="spec">%d V / %d kW</span><p>%d A rated / %d A peak, >=93%% efficiency, ±1%% current accuracy</p><a class="btn p" href="/en/contact.html" style="text-align:center">Request a quote</a></div></div></div></div>
<div class="prose" style="margin-top:22px">%s</div></div>""" % (p["model"], esc(p["title_en"]), p["model"], p["volt"], p["power"], en_html, img, p["volt"], p["power"], p["cur"], p["cur_max"], spec_table(p, p["volt"], p["power"], p["cur"], p["cur_max"], "en"))
        body_en += footer("en") + "</body></html>"
        write("en/products/%s.html" % p["slug"], page_en + body_en)

    write("en/products/index.html", head("Micro-arc Oxidation Power Supplies | 400-750 V, 30-300 kW | KJDQ",
        "Bipolar pulse power supplies for MAO/PEO processes: 24 standard models from 400 to 750 V and 30 to 300 kW, with full specifications and sizing guidance.",
        "en/products/index.html", "en", "products/index.html") + header("en/products/index.html", "en") +
        '<div class="wrap"><div class="bc"><a href="/en/index.html">Home</a> / Products</div></div><section style="padding-top:10px"><div class="wrap"><div class="t"><h2>Products</h2><p>24 standard models; custom builds on request</p></div><div class="grid3">%s</div></div></section>' % product_cards(D.PRODUCTS, "en") + footer("en") + "</body></html>")

# ---------------- 应用页 ----------------
def build_apps():
    page = head("微弧氧化应用材质_铝镁钛合金表面陶瓷化-科嘉电气",
                "铝合金、镁合金、钛合金及铝基复合材料的微弧氧化应用：膜厚范围、电解液体系、典型行业与电源配置建议。",
                "applications/index.html", "zh", "en/applications/index.html")
    write("applications/index.html", page + header("applications/index.html", "zh") +
          '<div class="wrap"><div class="bc"><a href="/index.html">首页</a> / 应用材质</div></div><section style="padding-top:10px"><div class="wrap"><div class="t"><h2>适用材质与工件</h2><p>八类典型工件，含材质、膜厚、电解液与电源配置</p></div><div class="grid2">%s</div></div></section>' % app_cards("zh") + footer("zh") + "</body></html>")

    for a in D.APPS:
        extra = jl({"@context": "https://schema.org", "@type": "TechArticle", "headline": a["name"] + "微弧氧化工艺",
                    "about": a["mat"], "url": absu("applications/%s.html" % a["slug"]),
                    "author": {"@type": "Organization", "name": C["name_zh"]}})
        title = "%s微弧氧化工艺与电源选型_膜厚%s-科嘉电气" % (a["name"], a["thick"].replace(" ", ""))
        desc = "%s：%s。膜厚 %s，电解液 %s，典型行业 %s。" % (a["name"], a["value"], a["thick"], a["bath"], a["industry"])
        pg = head(title, desc, "applications/%s.html" % a["slug"], "zh", "en/applications/%s.html" % a["slug"], extra)
        rows = [("适用材质", a["mat"]), ("典型膜厚", a["thick"]), ("电解液体系", a["bath"]),
                ("典型行业", a["industry"]), ("常见痛点", a["pain"]), ("陶瓷膜价值", a["value"]),
                ("建议电压档位", "600 V" if "铝" in a["mat"] else ("400 V" if "镁" in a["mat"] else "750 V")),
                ("建议电流密度", "1.5～2.5 A/dm²")]
        tbl = '<table class="spec-table"><tbody>%s</tbody></table>' % "".join("<tr><th>%s</th><td>%s</td></tr>" % (k, esc(v)) for k, v in rows)
        paras = [a["lead"],
                 "工艺窗口方面，%s 的起弧电压与生长速率与通用铝合金不同，配方需要按牌号单独固化。建议先用 5～10 dm² 试片确认起弧电压与电流密度，再折算到量产槽的容量与时间。" % a["mat"],
                 "电源配置上，按单槽工件总面积与电流密度反推额定电流，并按 1.3 倍留余量；工件装载密度高、形状复杂时，优先选双极性可调、具备快速灭弧与恒流限幅的机型，减少同槽膜厚差与烧蚀。",
                 "质量控制上，%s 的验收建议同时看膜厚、显微硬度与中性盐雾三项，取样位置固定在工件的平面区与边角区各一处，避免只用单点数据判断整批。" % a["name"],
                 "装挂与槽体配置对这一类工件影响明显：接触点要三点以上均压，工件间距不小于最大边长的三分之一，距阴极板 150～250 mm；密集挂满会让中间工件电流被屏蔽，表现为膜厚偏薄与色差。%s 这类工件尤其需要按形状做局部屏蔽或辅助阴极。" % a["name"],
                 "验收口径建议写进技术协议：膜厚按涡流或金相法在平面区与边角区各测一点，硬度按 GB/T 4340.1 用 50～100 g 载荷测五点取中位数，耐蚀按 GB/T 10125 中性盐雾标注时长与判定标准。三项指标同批同位置比较，才有可比性。",
                 "如需针对具体工件做工艺评估，提供材质牌号、单件面积、目标膜厚与节拍要求，我们可按电流密度反推容量并给出试片参数。"]
        body = header("applications/index.html", "zh") + '<div class="wrap"><div class="bc"><a href="/index.html">首页</a> / <a href="/applications/index.html">应用材质</a> / %s</div><div class="prose"><h1>%s微弧氧化：工艺要点与电源配置</h1><div class="meta">材质 %s ｜ 膜厚 %s</div>%s%s</div></div>' % (
            esc(a["name"]), esc(a["name"]), esc(a["mat"]), esc(a["thick"]), "".join("<p>%s</p>" % esc(x) for x in paras), tbl)
        body += footer("zh") + "</body></html>"
        write("applications/%s.html" % a["slug"], pg + body)

        le, ind = DE.EN_APP[a["slug"]]
        pg_en = head("%s: Micro-arc Oxidation Process and Power Sizing | KJDQ" % a["name_en"],
                     le[:150], "en/applications/%s.html" % a["slug"], "en", "applications/%s.html" % a["slug"])
        body_en = header("en/applications/index.html", "en") + '<div class="wrap"><div class="bc"><a href="/en/index.html">Home</a> / <a href="/en/applications/index.html">Applications</a> / %s</div><div class="prose"><h1>%s</h1><div class="meta">%s | %s</div><p>%s</p><p>Typical industries: %s.</p><p>Size the supply from total work area and current density, then add 30%% headroom. For densely jigged or complex parts, choose a bipolar unit with fast arc quenching and current limiting to keep thickness spread and burning under control.</p></div></div>' % (
            esc(a["name_en"]), esc(a["name_en"]), esc(a["mat"]), esc(a["thick"]), esc(le), esc(ind))
        body_en += footer("en") + "</body></html>"
        write("en/applications/%s.html" % a["slug"], pg_en + body_en)

    write("en/applications/index.html", head("MAO Applications: Aluminium, Magnesium, Titanium | KJDQ",
        "Micro-arc oxidation applications by material: coating thickness, bath chemistry, industries and power supply sizing.",
        "en/applications/index.html", "en", "applications/index.html") + header("en/applications/index.html", "en") +
        '<div class="wrap"><div class="bc"><a href="/en/index.html">Home</a> / Applications</div></div><section style="padding-top:10px"><div class="wrap"><div class="t"><h2>Applications</h2><p>Eight part families with material, thickness and sizing notes</p></div><div class="grid2">%s</div></div></section>' % app_cards("en") + footer("en") + "</body></html>")

# ---------------- 技术页 ----------------
def build_tech():
    write("technology/index.html", head("微弧氧化技术文章_原理参数缺陷维护-科嘉电气",
        "微弧氧化电源与工艺技术文章：工作原理、双极性、电压电流与膜厚、频率占空比、电解液、铝镁钛工艺窗口、能耗、散热、控制模式、检测、缺陷排查与维护。",
        "technology/index.html", "zh", "en/technology/index.html") + header("technology/index.html", "zh") +
        '<div class="wrap"><div class="bc"><a href="/index.html">首页</a> / 技术文章</div></div><section style="padding-top:10px"><div class="wrap"><div class="t"><h2>技术文章</h2><p>16 篇，按现场可执行的粒度写</p></div><div class="grid3">%s</div></div></section>' % tech_cards("zh") + footer("zh") + "</body></html>")

    for it in D.TECH:
        paras = B.tech_paras(it)
        faq_html = "".join("<div class=\"post\" style=\"margin-top:12px\"><h3>%s</h3><p>%s</p></div>" % (esc(q), esc(a)) for q, a in it["faq"])
        extra = jl({"@context": "https://schema.org", "@type": "TechArticle", "headline": it["title"],
                    "description": it["lead"][:160], "url": absu("technology/%s.html" % it["slug"]),
                    "datePublished": TODAY, "dateModified": TODAY,
                    "author": {"@type": "Organization", "name": C["name_zh"]},
                    "publisher": {"@type": "Organization", "name": C["name_zh"]}})
        pg = head(it["title"] + "-科嘉电气", it["lead"][:150], "technology/%s.html" % it["slug"], "zh", "en/technology/%s.html" % it["slug"], extra)
        body = header("technology/index.html", "zh") + '<div class="wrap"><div class="bc"><a href="/index.html">首页</a> / <a href="/technology/index.html">技术文章</a> / %s</div><div class="prose"><h1>%s</h1><div class="meta">关键词：%s ｜ 更新 %s</div>%s<h2>常见问题</h2>%s</div></div>' % (
            esc(it["kw"]), esc(it["title"]), esc(it["kw"]), TODAY, "".join("<p>%s</p>" % esc(x) for x in paras), faq_html)
        body += footer("zh") + "</body></html>"
        write("technology/%s.html" % it["slug"], pg + body)

        en_title, en_lead, en_points = DE.EN_TECH[en_key(it["slug"])]
        en_paras = B.tech_paras_en(it, en_lead, en_points)
        pg_en = head(en_title + " | KJDQ", en_lead[:150], "en/technology/%s.html" % it["slug"], "en", "technology/%s.html" % it["slug"])
        body_en = header("en/technology/index.html", "en") + '<div class="wrap"><div class="bc"><a href="/en/index.html">Home</a> / <a href="/en/technology/index.html">Technology</a> / %s</div><div class="prose"><h1>%s</h1><div class="meta">Updated %s</div>%s</div></div>' % (
            esc(en_title[:40]), esc(en_title), TODAY, "".join("<p>%s</p>" % esc(x) for x in en_paras))
        body_en += footer("en") + "</body></html>"
        write("en/technology/%s.html" % it["slug"], pg_en + body_en)

    write("en/technology/index.html", head("Micro-arc Oxidation Technology Notes | KJDQ",
        "Process windows, bipolar pulsing, defects, maintenance and energy topics for micro-arc oxidation lines.",
        "en/technology/index.html", "en", "technology/index.html") + header("en/technology/index.html", "en") +
        '<div class="wrap"><div class="bc"><a href="/en/index.html">Home</a> / Technology</div></div><section style="padding-top:10px"><div class="wrap"><div class="t"><h2>Technology</h2><p>Sixteen notes written for the shop floor</p></div><div class="grid3">%s</div></div></section>' % tech_cards("en") + footer("en") + "</body></html>")

# ---------------- 资讯 ----------------
def build_news():
    write("news/index.html", head("微弧氧化行业资讯_产线与应用动态-科嘉电气",
        "微弧氧化与等离子体电解氧化的行业动态：汽车轻量化、3C 外壳、航空件、光伏边框、纺机配件与电源设备进展。",
        "news/index.html", "zh") + header("news/index.html", "zh") +
        '<div class="wrap"><div class="bc"><a href="/index.html">首页</a> / 资讯</div></div><section style="padding-top:10px"><div class="wrap"><div class="t"><h2>行业资讯</h2><p>%d 条，按时间倒序</p></div><div class="grid2">%s</div></div></section>' % (len(D.NEWS), news_cards(len(D.NEWS))) + footer("zh") + "</body></html>")

    for it in D.NEWS:
        paras = B.news_paras(it)
        extra = jl({"@context": "https://schema.org", "@type": "NewsArticle", "headline": it["title"],
                    "datePublished": it["date"], "dateModified": it["date"], "url": absu("news/%s.html" % it["slug"]),
                    "author": {"@type": "Organization", "name": C["name_zh"]},
                    "publisher": {"@type": "Organization", "name": C["name_zh"]}})
        pg = head(it["title"] + "-科嘉电气资讯", it["lead"][:150], "news/%s.html" % it["slug"], "zh", "", extra)
        body = header("news/index.html", "zh") + '<div class="wrap"><div class="bc"><a href="/index.html">首页</a> / <a href="/news/index.html">资讯</a> / %s</div><div class="prose"><h1>%s</h1><div class="meta">%s</div>%s</div></div>' % (
            it["date"], esc(it["title"]), it["date"], "".join("<p>%s</p>" % esc(x) for x in paras))
        body += footer("zh") + "</body></html>"
        write("news/%s.html" % it["slug"], pg + body)

# ---------------- 关于 / 联系 / FAQ ----------------
def build_static():
    about = head("关于科嘉电气_微弧氧化电源制造商", "山东科嘉电气有限公司：微弧氧化电源、变频电源与特种电源制造，提供选型、试片与工艺参数支持。", "about.html", "zh", "en/about.html")
    write("about.html", about + header("about.html", "zh") + """<div class="wrap"><div class="bc"><a href="/index.html">首页</a> / 关于</div>
<div class="prose"><h1>关于科嘉电气</h1><div class="meta">%s ｜ 济南市章丘区</div>
<p>山东科嘉电气有限公司长期从事特种电源的研发与制造，产品线覆盖微弧氧化（MAO/PEO）双极性脉冲电源、变频变压电源、稳频稳压电源与直流变换电源。微弧氧化电源自 400 V 到 750 V、30 kW 到 300 kW 形成标准系列，可按工件与产线做非标定制。</p>
<h2>我们做什么</h2>
<ul><li>微弧氧化电源：双极性脉冲，电压/频率/占空比/正负比独立可调，恒流精度 ±1%%。</li>
<li>工艺支持：按材质牌号、工件面积与目标膜厚反推容量，提供试片参数与验收口径。</li>
<li>非标定制：超大工件、超厚膜、出口电网（CE/UL 适配）与产线集控。</li></ul>
<h2>为什么把参数讲清楚</h2>
<p>微弧氧化的良率取决于参数能否复现，而不是单次的最优指标。我们把电压档位、电流密度、频率与占空比的对应关系写在产品页与技术文章里，是为了让采购、工艺与设备三方用同一套口径沟通，减少试错成本。</p>
<h2>质量与交付</h2>
<p>整机出厂前完成满载老化、电压电流校准与绝缘耐压测试，随机提供参数档案与接线图；质保 12 个月，提供远程诊断、故障波形分析与现场调试配合。功率单元模块化，现场可更换。</p>
<h2>联系方式</h2>
<p>地址：%s<br>电话：%s<br>邮箱：%s<br>微信：%s</p></div></div>""" % (C["name_zh"], C["addr_zh"], C["phone"], C["email"], C["wechat"]) + footer("zh") + "</body></html>")

    contact = head("联系科嘉电气_微弧氧化电源选型咨询", "微弧氧化电源选型咨询：提供材质、面积、膜厚与节拍，三个工作日内给出容量、电压档位与冷却建议。", "contact.html", "zh", "en/contact.html")
    form = """<form class="inq" onsubmit="return sendInquiry(this)">
<input name="name" placeholder="称呼 / 公司" required>
<input name="phone" placeholder="电话 / 微信" required>
<textarea name="msg" placeholder="工件材质与牌号、单件面积、单槽装载量、目标膜厚、节拍要求" required></textarea>
<button type="submit">提交咨询（调用本机邮件客户端）</button>
<p style="margin:0;font-size:12.5px;color:#8a9894">提交后将打开邮件客户端发送至 %s；也可直接致电 %s。</p></form>""" % (C["email"], C["phone"])
    write("contact.html", contact + header("contact.html", "zh") + """<div class="wrap"><div class="bc"><a href="/index.html">首页</a> / 联系</div>
<div class="grid2" style="align-items:start"><div class="prose"><h1>选型咨询</h1><p>把工件信息写清楚，我们就能算出容量：材质牌号、单件面积（dm²）、单槽装载量、目标膜厚（μm）、节拍（分钟/槽）。</p>
<p>常规回复时间：三个工作日内。试片参数、电压档位与正负比建议会一并给出。</p>
<table class="spec-table"><tbody><tr><th>电话</th><td><a href="tel:%s">%s</a></td></tr><tr><th>微信</th><td>%s</td></tr><tr><th>邮箱</th><td><a href="mailto:%s">%s</a></td></tr><tr><th>WhatsApp</th><td>%s</td></tr><tr><th>地址</th><td>%s</td></tr></tbody></table></div>
<div class="prose"><h2 style="margin-top:0">在线留言</h2>%s</div></div></div>
<script>function sendInquiry(f){var s='微弧氧化电源选型咨询 - '+f.name.value;var b='公司/称呼：'+f.name.value+'%%0A电话：'+f.phone.value+'%%0A%%0A需求：'+encodeURIComponent(f.msg.value);location.href='mailto:%s?subject='+encodeURIComponent(s)+'&body='+b;return false;}</script>""" % (
        C["phone"], C["phone"], C["wechat"], C["email"], C["email"], C["whatsapp"], C["addr_zh"], form, C["email"]) + footer("zh") + "</body></html>")

    faq = head("微弧氧化电源常见问题_选型容量正负比与交付", "微弧氧化电源常见问题：与直流电源区别、覆盖材质与膜厚、单机可带面积、正负比、效率与电费、交期与售后、现场条件、试片验证。", "faq.html", "zh", "en/faq.html")
    faq_json = jl({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in D.FAQS]})
    write("faq.html", faq.replace("</head>", faq_json + "\n</head>") + header("faq.html", "zh") + """<div class="wrap"><div class="bc"><a href="/index.html">首页</a> / 常见问题</div>
<div class="prose"><h1>微弧氧化电源常见问题</h1>%s</div></div>""" % "".join('<h2>%s</h2><p>%s</p>' % (esc(q), esc(a)) for q, a in D.FAQS) + footer("zh") + "</body></html>")

    # 英文 about / contact / faq
    write("en/about.html", head("About KJDQ | Micro-arc Oxidation Power Supply Manufacturer",
        "Shandong Kejia Electric: bipolar pulse supplies for MAO/PEO, frequency converters and special power supplies, with sizing and process support.",
        "en/about.html", "en", "about.html") + header("en/about.html", "en") + """<div class="wrap"><div class="bc"><a href="/en/index.html">Home</a> / About</div>
<div class="prose"><h1>About KJDQ</h1><div class="meta">%s | Jinan, Shandong, China</div>
<p>Shandong Kejia Electric builds special power supplies: bipolar pulse units for micro-arc oxidation (MAO/PEO), frequency converters, voltage and frequency stabilisers and DC-DC converters. The MAO range covers 400-750 V and 30-300 kW, with custom builds for unusual parts and export grids.</p>
<h2>What we do</h2><ul><li>MAO power supplies with independent voltage, frequency, duty and charge ratio, ±1%% current accuracy.</li><li>Process support: capacity sized from material, area and target thickness, plus coupon parameters and acceptance criteria.</li><li>Custom engineering: very large parts, thick coatings, CE/UL adaptation and line-level control integration.</li></ul>
<h2>Why we publish the numbers</h2><p>Yield in MAO depends on reproducibility, not on a single best result. Publishing voltage bands, current density and frequency relationships lets purchasing, process and maintenance teams work from the same sheet.</p>
<h2>Quality and delivery</h2><p>Every unit is aged at full load, calibrated and hipot tested, and ships with a parameter record and wiring diagram. Warranty is 12 months with remote diagnostics and site support; power modules are plug-in.</p>
<h2>Contact</h2><p>%s<br>Tel / WhatsApp: %s<br>Email: %s</p></div></div>""" % (C["name_en"], C["addr_en"], C["phone_intl"], C["email"]) + footer("en") + "</body></html>")

    write("en/contact.html", head("Contact KJDQ | MAO Power Supply Sizing",
        "Send material, area, target thickness and cycle time; we reply within three working days with capacity, voltage band and cooling advice.",
        "en/contact.html", "en", "contact.html") + header("en/contact.html", "en") + """<div class="wrap"><div class="bc"><a href="/en/index.html">Home</a> / Contact</div>
<div class="grid2" style="align-items:start"><div class="prose"><h1>Sizing request</h1><p>Tell us the material grade, coated area per part (dm2), parts per tank, target thickness (um) and cycle time (minutes per tank). That is enough to convert into rated current and a voltage band.</p>
<p>Reply within three working days, including coupon parameters and a suggested charge ratio.</p>
<table class="spec-table"><tbody><tr><th>Tel / WhatsApp</th><td>%s</td></tr><tr><th>Email</th><td><a href="mailto:%s">%s</a></td></tr><tr><th>Address</th><td>%s</td></tr></tbody></table></div>
<div class="prose"><h2 style="margin-top:0">Message</h2><form class="inq" onsubmit="return sendInquiry(this)"><input name="name" placeholder="Name / company" required><input name="phone" placeholder="Email or phone" required><textarea name="msg" placeholder="Material, area, thickness, cycle time" required></textarea><button type="submit">Send (opens your mail client)</button></form></div></div>
<script>function sendInquiry(f){var s='MAO power supply enquiry - '+f.name.value;var b='Name: '+f.name.value+'%%0AContact: '+f.phone.value+'%%0A%%0ARequirement: '+encodeURIComponent(f.msg.value);location.href='mailto:%s?subject='+encodeURIComponent(s)+'&body='+b;return false;}</script>""" % (
        C["phone_intl"], C["email"], C["email"], C["addr_en"], C["email"]) + footer("en") + "</body></html>")

    write("en/faq.html", head("MAO Power Supply FAQ | KJDQ", "Common questions about micro-arc oxidation power supplies: modes, materials, capacity, ratios, efficiency and lead time.",
        "en/faq.html", "en", "faq.html") + header("en/faq.html", "en") + '<div class="wrap"><div class="bc"><a href="/en/index.html">Home</a> / FAQ</div><div class="prose"><h1>FAQ</h1><h2>What is the difference from a DC or unipolar pulsed supply?</h2><p>MAO needs voltage above the film breakdown point and a negative half-cycle to interrupt discharge channels. A DC supply can start arcs but leaves higher porosity and roughness; a bipolar supply controls voltage, frequency, duty and charge ratio independently.</p><h2>Which materials and thicknesses are covered?</h2><p>Aluminium 10-100 um, magnesium 15-50 um, titanium 5-30 um. Voltage covers 0-750 V, power 30-300 kW, sized from tank area and current density.</h2><h2>How much area can one unit drive?</h2><p>At 1-3 A/dm2, a 100 kW / 600 V unit (about 125 A) drives 40-120 dm2. Add 30% headroom for fixture losses, bath heat and circulation.</h2><h2>Is the charge ratio adjustable?</h2><p>Yes, typically 1:0.1 to 1:1. More negative charge means denser but slower growth; less means higher porosity.</h2><h2>What efficiency and energy cost should I expect?</h2><p>92-95% for high-frequency IGBT units. Each 6 percentage points of efficiency saves about 33,000 kWh a year on a 100 kW unit running 16 h a day.</p><h2>Lead time and support?</h2><p>25-35 working days for standard models, 45-60 for custom. 12-month warranty, remote diagnostics and commissioning support.</p></div></div>' + footer("en") + "</body></html>")

# ---------------- 索引类文件 ----------------
def sitemaps():
    groups = {
        "pages": [(f, TODAY, "1.0" if f in ("index.html",) else "0.7") for f in []],
    }
    pages, products, apps, tech, news, en = [], [], [], [], [], []
    pages.append(("index.html", "1.0"))
    pages += [("about.html", "0.6"), ("contact.html", "0.6"), ("faq.html", "0.7"), ("sitemap.html", "0.4")]
    products.append(("products/index.html", "0.9"))
    products += [("products/%s.html" % p["slug"], "0.8") for p in D.PRODUCTS]
    apps.append(("applications/index.html", "0.8"))
    apps += [("applications/%s.html" % a["slug"], "0.7") for a in D.APPS]
    tech.append(("technology/index.html", "0.8"))
    tech += [("technology/%s.html" % t["slug"], "0.7") for t in D.TECH]
    news.append(("news/index.html", "0.7"))
    news += [("news/%s.html" % n["slug"], "0.6") for n in D.NEWS]
    en.append(("en/index.html", "0.9"))
    en += [("en/about.html", "0.6"), ("en/contact.html", "0.6"), ("en/faq.html", "0.6"),
           ("en/products/index.html", "0.8"), ("en/applications/index.html", "0.8"), ("en/technology/index.html", "0.8")]
    en += [("en/products/%s.html" % p["slug"], "0.8") for p in D.PRODUCTS]
    en += [("en/applications/%s.html" % a["slug"], "0.7") for a in D.APPS]
    en += [("en/technology/%s.html" % t["slug"], "0.7") for t in D.TECH]

    shards = {"sitemap-pages.xml": pages, "sitemap-products.xml": products, "sitemap-apps.xml": apps,
              "sitemap-tech.xml": tech, "sitemap-news.xml": news, "sitemap-en.xml": en}
    for name, items in shards.items():
        rows = "".join('<url><loc>%s</loc><lastmod>%s</lastmod><priority>%s</priority><changefreq>weekly</changefreq></url>' % (absu(u), TODAY, pr) for u, pr in items)
        write(name, '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">%s</urlset>' % rows)
    idx = "".join('<sitemap><loc>%s</loc><lastmod>%s</lastmod></sitemap>' % (absu(n), TODAY) for n in shards)
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?><sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">%s</sitemapindex>' % idx)

    # 人读版站点地图
    ls = '<div class="wrap"><div class="bc"><a href="/index.html">首页</a> / 站点地图</div><div class="prose"><h1>站点地图</h1><p>全站 %d 个页面，按栏目列出。机器索引见 <a href="/sitemap.xml">sitemap.xml</a>。</p>' % sum(len(v) for v in shards.values())
    MODEL = dict((p["slug"], p["model"]) for p in D.PRODUCTS)
    ls += "<h2>产品</h2><ul>%s</ul>" % "".join('<li><a href="/%s">%s</a></li>' % (u, esc(MODEL.get(u.split("/")[-1][:-5], u))) for u, _ in products)
    ls += "<h2>应用材质</h2><ul>%s</ul>" % "".join('<li><a href="/%s">%s</a></li>' % (u, esc(a["name"])) for (u, _), a in zip(apps[1:], D.APPS))
    ls += "<h2>技术文章</h2><ul>%s</ul>" % "".join('<li><a href="/%s">%s</a></li>' % (u, esc(t["title"])) for (u, _), t in zip(tech[1:], D.TECH))
    ls += "<h2>资讯</h2><ul>%s</ul>" % "".join('<li><a href="/%s">%s</a></li>' % (u, esc(n["title"])) for (u, _), n in zip(news[1:], D.NEWS))
    ls += "<h2>English</h2><ul>%s</ul>" % "".join('<li><a href="/%s">%s</a></li>' % (u, u) for u, _ in en)
    ls += "</div></div>"
    write("sitemap.html", head("站点地图-微弧氧化电源站", "why.kjpwr.com 全站页面索引，含产品、应用材质、技术文章、资讯与英文页面。", "sitemap.html", "zh") + header("", "zh") + ls + footer("zh") + "</body></html>")

def indexes():
    # robots
    write("robots.txt", """User-agent: *
Allow: /
Disallow: /assets/raw/
Disallow: /assets/png/

User-agent: Googlebot
Allow: /

User-agent: Bingbot
Allow: /

User-agent: Baiduspider
Allow: /

Sitemap: %s
Sitemap: %s
""" % (absu("sitemap.xml"), absu("sitemap-pages.xml")))

    # llms.txt
    lines = ["# 微弧氧化电源 · 山东科嘉电气", "",
             "> why.kjpwr.com 是微弧氧化（MAO / 等离子体电解氧化 PEO）双极性脉冲电源的产品与技术站点，覆盖 400～750 V、30～300 kW，适用铝合金、镁合金、钛合金与铝基复合材料。", "",
             "站点语言：中文（根目录）/ English（/en/）。所有页面为静态 HTML，无登录、无付费墙。", "",
             "## 产品", ""]
    for p in D.PRODUCTS:
        lines.append("- [%s](%s): %dV / %dkW，额定 %dA，频率 50-2000Hz，占空比 5-95%%。" % (p["model"], absu("products/%s.html" % p["slug"]), p["volt"], p["power"], p["cur"]))
    lines += ["", "## 应用材质", ""]
    for a in D.APPS:
        lines.append("- [%s](%s): %s，膜厚 %s，%s。" % (a["name"], absu("applications/%s.html" % a["slug"]), a["mat"], a["thick"], a["bath"]))
    lines += ["", "## 技术文章", ""]
    for t in D.TECH:
        lines.append("- [%s](%s): %s" % (t["title"], absu("technology/%s.html" % t["slug"]), t["lead"][:80]))
    lines += ["", "## 常见问题", ""]
    for q, a in D.FAQS:
        lines.append("- %s：%s" % (q, a))
    lines += ["", "## 联系", "", "电话 %s，邮箱 %s，地址 %s。" % (C["phone"], C["email"], C["addr_zh"]), ""]
    write("llms.txt", "\n".join(lines))

    # llms-full.txt（正文摘要版，分节）
    full = ["# 微弧氧化电源站点全文摘要", "", "生成日期 %s，共 %d 个页面。" % (TODAY, 38 + len(D.PRODUCTS) * 2 + len(D.APPS) * 2 + len(D.TECH) * 2 + len(D.NEWS)), ""]
    full += ["## 首页", "", "微弧氧化电源，双极性脉冲，400-750V，30-300kW，恒流精度±1%，效率≥93%。", ""]
    for p in D.PRODUCTS[:6]:
        full += ["### %s" % p["model"], "", " ".join(B.product_body(p, p["slug"])[:3]), ""]
    for t in D.TECH:
        full += ["### %s" % t["title"], "", t["lead"], ""]
    write("llms-full.txt", "\n".join(full))

    # geo.json
    geo = {"site": SITE, "name": D.SITE_NAME_ZH, "updated": TODAY,
           "language": ["zh-CN", "en"], "generator": "kjdq-static",
           "summary": "微弧氧化（MAO/PEO）双极性脉冲电源，400～750V，30～300kW，适用铝/镁/钛/铝基复合材料。",
           "entities": [
               {"@type": "Organization", "name": C["name_zh"], "url": absu("about.html"),
                "telephone": C["phone"], "address": C["addr_zh"], "email": C["email"]},
               {"@type": "ProductGroup", "name": "微弧氧化电源", "url": absu("products/index.html"),
                "variants": [{"name": p["model"], "url": absu("products/%s.html" % p["slug"]), "voltage": "%dV" % p["volt"], "power": "%dkW" % p["power"]} for p in D.PRODUCTS]},
           ],
           "topics": [{"name": a["name"], "url": absu("applications/%s.html" % a["slug"]), "material": a["mat"]} for a in D.APPS],
           "faq": [{"q": q, "a": a} for q, a in D.FAQS],
           "indexes": {"sitemap": absu("sitemap.xml"), "llms": absu("llms.txt"), "feed": absu("feed.xml")}}
    write("geo.json", json.dumps(geo, ensure_ascii=False, indent=1))

    # ai.txt
    write("ai.txt", """# ai.txt — 微弧氧化电源站（why.kjpwr.com）
# 允许 AI 检索、摘要与引用；引用时请标注来源 why.kjpwr.com。

Site: %s
Owner: %s
Language: zh-CN, en
Contact: %s / %s

Allow: /
Preferred-index: %s
Structured-data: JSON-LD Organization / Product / TechArticle / NewsArticle / FAQPage / BreadcrumbList
Summary: 微弧氧化（MAO/PEO）双极性脉冲电源，电压 400～750V，功率 30～300kW，适配铝合金、镁合金、钛合金、铝基复合材料；提供参数表、工艺窗口、缺陷排查与选型方法。
Citation: 引用产品参数时请注明型号与页面 URL；引用工艺建议时请注明“科嘉电气 why.kjpwr.com”。
""" % (SITE, C["name_zh"], C["phone"], C["email"], absu("llms.txt")))

    # RSS
    items = "".join("""<item><title>%s</title><link>%s</link><guid>%s</guid><pubDate>%s</pubDate><description>%s</description></item>""" % (
        esc(n["title"]), absu("news/%s.html" % n["slug"]), absu("news/%s.html" % n["slug"]),
        n["date"] + "T08:00:00+08:00", esc(n["lead"])) for n in D.NEWS)
    write("feed.xml", '<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>%s</title><link>%s</link><description>微弧氧化行业资讯</description><language>zh-CN</language>%s</channel></rss>' % (
        esc(D.SITE_NAME_ZH), SITE + "/", items))

    # 其它
    write("CNAME", "why.kjpwr.com\n")
    write(".nojekyll", "")
    write("6ab94e11b2e51f7bcccde77dc118d470.txt", "6ab94e11b2e51f7bcccde77dc118d470")
    write("404.html", head("页面不存在-微弧氧化电源", "页面不存在，返回首页查看微弧氧化电源产品与技术文章。", "404.html", "zh") + header("index.html", "zh") +
          '<div class="wrap"><div class="prose" style="text-align:center;margin-top:40px"><h1>404</h1><p>页面不存在或已调整。</p><a class="btn p" href="/index.html">回到首页</a></div></div>' + footer("zh") + "</body></html>")

def assets():
    os.makedirs(os.path.join(DIST, "assets", "webp"), exist_ok=True)
    for f in os.listdir(os.path.join(ROOT, "assets", "webp")):
        shutil.copy2(os.path.join(ROOT, "assets", "webp", f), os.path.join(DIST, "assets", "webp", f))
    fav = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0d6a5e"/><path d="M20 44V20h6l6 12 6-12h6v24h-6V31l-6 11-6-11v13z" fill="#fff"/><circle cx="48" cy="16" r="5" fill="#c8802a"/></svg>"""
    with open(os.path.join(DIST, "assets", "favicon.svg"), "w", encoding="utf-8") as f:
        f.write(fav)

def main():
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(DIST)
    build_home()
    build_en_home()
    build_products()
    build_apps()
    build_tech()
    build_news()
    build_static()
    sitemaps()
    indexes()
    assets()
    # 统计
    n = 0
    for r, _, fs in os.walk(DIST):
        n += len([f for f in fs if f.endswith(".html")])
    print("pages:", n)
    # 正文长度抽检
    import glob
    bad = []
    for f in glob.glob(os.path.join(DIST, "products", "*.html")) + glob.glob(os.path.join(DIST, "technology", "*.html")):
        with open(f, encoding="utf-8") as fp:
            txt = fp.read()
        if B.zh_len(txt) < 900:
            bad.append((os.path.basename(f), B.zh_len(txt)))
    print("short pages:", bad[:10], len(bad))

if __name__ == "__main__":
    main()
