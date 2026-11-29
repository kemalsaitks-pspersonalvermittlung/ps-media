#!/usr/bin/env python3
"""Baut die Webador-Bausteine für fahrerjobs-direkt.de.

Aufruf:  python3 fahrerjobs/src/build.py
Ergebnis: fahrerjobs/00_KOPFBEREICH.html … 09_Danke.html (werden überschrieben).
Texte der Seiten stehen unten in den Funktionen page_*; Übersetzungen in i18n.py.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from i18n import LANGS, LANG_NAMES, JOBS, table  # noqa: E402

REPO = "kemalsaitks-pspersonalvermittlung/ps-media"
CDN = f"https://cdn.jsdelivr.net/gh/{REPO}@main/"
DOMAIN = "https://www.fahrerjobs-direkt.de"
WA = "491739505568"
TEL = "+49 173 9505568"
MAIL = "info@ps-personalvermittlung.de"
FORM = "https://formsubmit.co/info@ps-personalvermittlung.de"
T = table()

# ---------------------------------------------------------------- Logo
LOGO_MARK = ('<svg class="mk" viewBox="0 0 40 40" aria-hidden="true"><rect x="1" y="1" width="38" height="38" rx="10" fill="none" '
             'stroke="#C9A24B" stroke-width="2"/><path d="M14 33 L18.5 8 M26 33 L21.5 8" stroke="#F0D58C" stroke-width="2.4" '
             'stroke-linecap="round"/><path d="M20 30v-3.5M20 22v-3M20 14.5v-2.5" stroke="#C9A24B" stroke-width="2" '
             'stroke-linecap="round"/></svg>')
LOGO = f'<a class="logo" href="/" aria-label="Fahrerjobs direkt – Startseite">{LOGO_MARK}<span><b>FAHRERJOBS</b><i>direkt</i></span></a>'
FAVICON_SVG = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'><rect width='40' height='40' rx='10' fill='%23050C17'/>"
               "<rect x='2' y='2' width='36' height='36' rx='9' fill='none' stroke='%23C9A24B' stroke-width='2.5'/>"
               "<path d='M14 33 L18.5 8 M26 33 L21.5 8' stroke='%23F0D58C' stroke-width='2.8' stroke-linecap='round'/>"
               "<path d='M20 30v-3.5M20 22v-3M20 14.5v-2.5' stroke='%23C9A24B' stroke-width='2.4' stroke-linecap='round'/></svg>")

WA_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.8 14.2c-.2.7-1.4 '
          '1.3-1.9 1.3-.5.1-1.1.1-3.5-.9-2.9-1.2-4.8-4.2-5-4.4-.1-.2-1.2-1.6-1.2-3s.7-2.2 1-2.5c.3-.3.6-.4.8-.4h.6c.2 0 .4 0 .6.5l.9 '
          '2.1c.1.2.1.4 0 .6l-.4.6-.5.5c-.2.2-.3.4-.1.7.2.3.8 1.4 1.8 2.2 1.2 1.1 2.3 1.4 2.6 1.6.3.2.5.1.7-.1l.9-1.1c.2-.3.4-.2.7-.1l2 '
          '1c.3.1.5.2.6.3.1.2.1.8-.1 1.5z"/></svg>')

# ---------------------------------------------------------------- CSS
FONTS = (f"@font-face{{font-family:Montserrat;src:url({CDN}fonts/montserrat.woff2) format('woff2');font-weight:100 900;font-display:swap}}"
         f"@font-face{{font-family:Inter;src:url({CDN}fonts/inter-Regular.woff2) format('woff2');font-weight:400;font-display:swap}}"
         f"@font-face{{font-family:Inter;src:url({CDN}fonts/inter-Medium.woff2) format('woff2');font-weight:500;font-display:swap}}"
         f"@font-face{{font-family:Inter;src:url({CDN}fonts/inter-SemiBold.woff2) format('woff2');font-weight:600 700;font-display:swap}}")

# Webador-Rahmen neutralisieren (identisch zur PS-Seite)
WEBADOR = open(os.path.join(HERE, "webador-reset.css"), encoding="utf-8").read().strip()

R = ".psx-root"
CSS = """
§{--navy:#0B1F3A;--navy2:#0E2748;--ink:#050C17;--gold:#C9A24B;--gold2:#F0D58C;--soft:#E6EAF0;--mute:#9AA7B8;--line:rgba(255,255,255,.09)}
§,§ *{box-sizing:border-box}
§{background:var(--ink);color:#fff;font-family:Inter,'Segoe UI',Arial,sans-serif;line-height:1.6;-webkit-font-smoothing:antialiased;overflow-x:hidden;text-align:left}
§ a{color:inherit;text-decoration:none}
§ img,§ video{max-width:100%}
§ .w{max-width:1200px;margin:0 auto;padding:0 18px}
§ h1,§ h2,§ h3{font-family:Montserrat,sans-serif;margin:0;color:inherit;text-transform:none;overflow-wrap:break-word;hyphens:auto}
§ .eye{font:700 11px Montserrat,sans-serif;letter-spacing:2.5px;text-transform:uppercase;color:var(--gold);margin-bottom:16px;display:flex;align-items:center;gap:10px;flex-wrap:wrap}
§ .eye:before{content:"";width:24px;height:1px;background:var(--gold);flex:0 0 24px}
§ h2{font-weight:800;font-size:clamp(28px,4.4vw,52px);line-height:1.08;letter-spacing:-.02em}
§ h2 em,§ h1 em{font-style:normal;color:var(--gold)}
§ section{padding:72px 0;position:relative}
§ .lead{color:var(--soft);font-size:clamp(16px,1.5vw,20px);max-width:680px}
§ .btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:50px;padding:13px 24px;border-radius:999px;border:1.5px solid rgba(255,255,255,.35);background:none;color:#fff;font:800 13px Montserrat,sans-serif;letter-spacing:1.5px;text-transform:uppercase;cursor:pointer;transition:all .25s;text-align:center;max-width:100%}
§ .btn:hover{border-color:var(--gold);color:var(--gold2)}
§ .btn.solid{background:var(--gold);border-color:var(--gold);color:var(--ink)}
§ .btn.solid:hover{background:var(--gold2);color:var(--ink)}
§ .cta{display:flex;flex-wrap:wrap;gap:12px}
/* Navigation */
§ nav{position:fixed;top:0;left:0;right:0;z-index:50;background:rgba(5,12,23,.82);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
§ nav .w{display:flex;align-items:center;justify-content:space-between;height:66px;gap:12px}
§ .logo{display:flex;align-items:center;gap:10px;min-width:0}
§ .logo .mk{width:36px;height:36px;flex:0 0 36px}
§ .logo span{display:flex;flex-direction:column;line-height:1;min-width:0}
§ .logo b{font:900 14px Montserrat,sans-serif;letter-spacing:2px}
§ .logo i{font:700 13px Montserrat,sans-serif;font-style:normal;color:var(--gold);letter-spacing:1px;margin-top:3px}
§ .links{position:fixed;top:66px;left:0;right:0;display:flex;flex-direction:column;background:#050C17;padding:8px 18px 24px;max-height:calc(100vh - 66px);overflow:auto;transform:translateY(-130%);transition:transform .35s;border-bottom:1px solid var(--line)}
§ .links.open{transform:none}
§ .links a{padding:14px 0;border-bottom:1px solid var(--line);font-size:17px;color:var(--soft)}
§ .links a.on,§ .links a:hover{color:var(--gold2)}
§ .links a.btn{margin-top:16px;border-bottom:1.5px solid var(--gold);color:var(--ink)}
§ .nr{display:flex;align-items:center;gap:6px;flex:0 0 auto}
§ .lang{min-height:40px;height:40px;padding:0 28px 0 12px;border-radius:999px;border:1px solid rgba(255,255,255,.25);background:rgba(5,12,23,.6) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 10 6'%3E%3Cpath d='M1 1l4 4 4-4' stroke='%23C9A24B' fill='none' stroke-width='1.5'/%3E%3C/svg%3E") no-repeat right 11px center/10px;color:#fff;font:700 13px Inter;appearance:none;-webkit-appearance:none;cursor:pointer}
§ .burger{display:grid;place-items:center;background:none;border:0;color:#fff;width:44px;height:44px;cursor:pointer;padding:0}
§ .burger svg{width:26px;height:26px}
@media(min-width:1024px){§ .links{position:static;flex-direction:row;align-items:center;gap:22px;background:none;padding:0;transform:none;max-height:none;overflow:visible;border:0}§ .links a{padding:0;border:0;font-size:14px}§ .links a.btn{margin:0;min-height:42px;padding:8px 18px;font-size:11px}§ .burger{display:none}§ nav .w{height:74px}§ .links{top:74px}}
/* Kopfbereich der Seiten */
§ .ph{position:relative;min-height:62vh;display:flex;align-items:flex-end;padding:120px 0 56px;overflow:hidden;isolation:isolate}
§ .ph video,§ .ph img.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2}
§ .ph:after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgba(5,12,23,.92),rgba(5,12,23,.6) 60%,rgba(5,12,23,.35)),linear-gradient(180deg,rgba(5,12,23,.55),transparent 30%,transparent 60%,var(--ink))}
§ .ph.plain{min-height:44vh;background:radial-gradient(ellipse at 85% 10%,rgba(201,162,75,.22),transparent 55%),linear-gradient(160deg,var(--navy2),var(--ink))}
§ .ph.plain:after{display:none}
§ .ph h1{font-weight:900;font-size:clamp(34px,7.5vw,84px);line-height:1.02;letter-spacing:-.03em;max-width:16ch}
§ .ph .lead{margin:20px 0 26px}
§ .ph.home{min-height:88vh}
§ .free{display:inline-flex;align-items:center;gap:10px;margin:0 0 22px;padding:10px 16px;border-radius:14px;background:rgba(201,162,75,.14);border:1px solid rgba(201,162,75,.45);color:var(--gold2);font-weight:600;font-size:15px;max-width:100%}
§ .chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}
§ .chips span{padding:8px 14px;border-radius:999px;border:1px solid rgba(201,162,75,.4);font-size:13.5px;color:var(--gold2)}
/* Karten & Raster */
§ .grid{display:grid;grid-template-columns:minmax(0,1fr);gap:14px;margin-top:36px}
@media(min-width:640px){§ .grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(min-width:1024px){§ .grid.g3{grid-template-columns:repeat(3,minmax(0,1fr))}§ .grid.g4{grid-template-columns:repeat(4,minmax(0,1fr))}§ section{padding:100px 0}§ .w{padding:0 28px}}
§ .card{background:linear-gradient(160deg,rgba(14,39,72,.7),rgba(5,12,23,.6));border:1px solid var(--line);border-radius:20px;padding:24px;min-width:0}
§ .card h3{font-size:19px;margin-bottom:8px}
§ .card p{color:var(--soft);margin:0;font-size:15.5px}
§ .card .n{font:900 30px Montserrat;color:var(--gold);display:block;margin-bottom:10px}
§ .card ul{margin:12px 0 0;padding-left:18px;color:var(--soft);font-size:15px}
§ .split{display:grid;grid-template-columns:minmax(0,1fr);gap:30px;align-items:center}
@media(min-width:900px){§ .split{grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:56px}}
§ .split video{width:100%;border-radius:22px;border:1px solid var(--line);aspect-ratio:16/10;object-fit:cover}
§ .txt p{color:var(--soft);font-size:16.5px}
§ .band{border-radius:26px;padding:40px 22px;background:radial-gradient(ellipse at 80% 0%,rgba(201,162,75,.25),transparent 60%),linear-gradient(135deg,var(--navy2),var(--ink));border:1px solid rgba(201,162,75,.3)}
§ .band p{color:var(--soft);max-width:600px;font-size:17px;margin:16px 0 26px}
@media(min-width:900px){§ .band{padding:64px 56px}}
§ details{border-bottom:1px solid var(--line);padding:18px 0}
§ details summary{cursor:pointer;font:700 17px Montserrat;list-style:none;display:flex;justify-content:space-between;gap:16px}
§ details summary::-webkit-details-marker{display:none}
§ details summary:after{content:"+";color:var(--gold);font-size:24px;line-height:1}
§ details[open] summary:after{content:"–"}
§ details p{color:var(--soft);margin:12px 0 0;max-width:820px}
/* Formulare */
§ form{background:rgba(14,39,72,.75);border:1px solid rgba(201,162,75,.35);border-radius:24px;padding:22px 16px;display:flex;flex-direction:column;gap:16px;min-width:0;max-width:100%}
@media(min-width:640px){§ form{padding:32px}}
§ form label{display:flex;flex-direction:column;gap:7px;font-weight:600;font-size:14.5px;min-width:0}
§ input,§ select,§ textarea{width:100%;min-width:0;min-height:50px;border-radius:13px;border:1px solid rgba(255,255,255,.18);background:rgba(5,12,23,.6);color:#fff;padding:12px 14px;font:16px Inter,sans-serif}
§ textarea{min-height:110px;resize:vertical}
§ select option{color:#000}
§ input:focus,§ select:focus,§ textarea:focus{outline:2px solid var(--gold);outline-offset:1px}
§ .row2{display:grid;grid-template-columns:minmax(0,1fr);gap:14px}
@media(min-width:640px){§ .row2{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}}
§ .ck{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
§ .ck label{flex-direction:row;align-items:center;gap:8px;border:1px solid rgba(255,255,255,.2);border-radius:999px;padding:8px 13px;font-weight:500;cursor:pointer}
§ .ck input,§ .consent input{min-height:0;width:18px;height:18px;padding:0;accent-color:var(--gold);flex:0 0 auto}
§ .consent{flex-direction:row!important;align-items:flex-start;gap:12px!important;font-weight:400!important;font-size:13px!important;color:var(--mute)}
§ .consent input{margin-top:2px}
§ .files{display:grid;grid-template-columns:minmax(0,1fr);gap:12px}
@media(min-width:640px){§ .files{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}}
§ .file{position:relative;flex-direction:row!important;align-items:center;gap:12px!important;padding:14px;border:1.5px dashed rgba(201,162,75,.55);border-radius:15px;cursor:pointer;flex-wrap:wrap}
§ .file.ok{background:rgba(201,162,75,.1);border-style:solid}
§ .file input{position:absolute;inset:0;opacity:0;cursor:pointer;min-height:0}
§ .file b{display:grid;place-items:center;width:36px;height:36px;border-radius:50%;background:var(--gold);color:var(--ink);font-size:20px;flex:none}
§ .file span span{display:block;color:#fff}
§ .file small{display:block;color:var(--mute);font-size:12.5px;font-weight:400}
§ .file em{flex-basis:100%;font-style:normal;color:var(--gold2);font-size:13px;word-break:break-all}
§ .file em:empty{display:none}
§ .msg{margin:0;font-size:14px;color:var(--gold2)}
§ .small{font-size:12.5px;color:var(--mute);margin:0}
§ .small a,§ .alt{color:var(--gold2)}
§ .alt{text-align:center;font-size:14px;text-decoration:underline;text-underline-offset:4px}
§ .req{color:var(--gold)}
/* Stellen */
§ .filters{display:flex;flex-wrap:wrap;gap:8px;margin-top:28px}
§ .filters button{min-height:42px;padding:8px 16px;border-radius:999px;border:1px solid rgba(255,255,255,.22);background:none;color:#fff;font:600 14px Inter;cursor:pointer}
§ .filters button[aria-pressed=true]{background:var(--gold);border-color:var(--gold);color:var(--ink)}
§ .jobs{display:grid;grid-template-columns:minmax(0,1fr);gap:14px;margin-top:22px}
@media(min-width:760px){§ .jobs{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(min-width:1100px){§ .jobs{grid-template-columns:repeat(3,minmax(0,1fr))}}
§ .job{border:1px solid var(--line);border-radius:20px;padding:22px;background:linear-gradient(160deg,rgba(255,255,255,.04),rgba(255,255,255,0));display:flex;flex-direction:column;gap:10px;min-width:0}
§ .job.prem{border-color:rgba(201,162,75,.6);background:linear-gradient(160deg,rgba(201,162,75,.14),rgba(5,12,23,.3))}
§ .job .tag{align-self:flex-start;font:800 10.5px Montserrat;letter-spacing:1.5px;text-transform:uppercase;padding:5px 10px;border-radius:999px;background:rgba(201,162,75,.18);color:var(--gold2)}
§ .job h3{font-size:19px}
§ .job .meta{color:var(--mute);font-size:14px}
§ .job dl{display:grid;grid-template-columns:auto minmax(0,1fr);gap:4px 12px;margin:4px 0 0;font-size:14.5px}
§ .job dt{color:var(--mute)}
§ .job dd{margin:0;color:var(--soft)}
§ .job ul{margin:0;padding-left:18px;color:var(--soft);font-size:14.5px}
§ .job .btn{margin-top:auto;align-self:flex-start}
§ .empty{margin-top:22px;border:1px dashed rgba(201,162,75,.5);border-radius:20px;padding:28px 20px;text-align:center}
§ .empty h3{font-size:clamp(19px,2.4vw,24px);margin-bottom:10px}
§ .empty p{color:var(--soft);margin:0 auto 20px;max-width:560px}
/* Preise */
§ .prices{display:grid;grid-template-columns:minmax(0,1fr);gap:14px;margin-top:36px}
@media(min-width:900px){§ .prices{grid-template-columns:repeat(3,minmax(0,1fr))}}
§ .price{border:1px solid var(--line);border-radius:22px;padding:26px 22px;background:linear-gradient(160deg,rgba(14,39,72,.7),rgba(5,12,23,.6));display:flex;flex-direction:column;gap:12px;min-width:0}
§ .price.top{border-color:var(--gold);background:linear-gradient(160deg,rgba(201,162,75,.18),rgba(5,12,23,.5))}
§ .price h3{font-size:19px}
§ .price .p{font:900 clamp(32px,4vw,42px) Montserrat;color:var(--gold2);line-height:1}
§ .price .p small{display:block;font:600 13px Inter;color:var(--mute);margin-top:8px}
§ .price ul{margin:0;padding-left:18px;color:var(--soft);font-size:15px}
§ .price .btn{margin-top:auto}
§ .note{color:var(--mute);font-size:13.5px;margin-top:18px}
/* Recht */
§ .legal{max-width:860px}
§ .legal h2{font-size:clamp(21px,2.4vw,28px);margin:40px 0 12px}
§ .legal p,§ .legal li{color:var(--soft);font-size:16px;overflow-wrap:anywhere}
§ .legal a{color:var(--gold2)}
§ .contact a.c{display:block;padding:18px 0;border-bottom:1px solid var(--line);font:700 clamp(18px,2.2vw,24px) Montserrat;overflow-wrap:anywhere}
§ .contact a.c span{display:block;font:500 12.5px Inter;color:var(--mute);letter-spacing:1px;text-transform:uppercase}
§ .contact a.c:hover{color:var(--gold2)}
/* Footer */
§ footer{padding:44px 0 110px;border-top:1px solid var(--line);margin-top:70px;color:var(--mute);font-size:14px}
§ footer .w{display:flex;flex-wrap:wrap;justify-content:space-between;gap:22px}
§ footer .fl{display:flex;flex-wrap:wrap;gap:6px 4px}
§ footer .fl a{padding:8px 8px;display:inline-block}
§ footer a:hover{color:var(--gold2)}
§ footer .fr{color:var(--gold2);font-weight:600}
/* Einblenden */
§.js .rv{opacity:0;transform:translateY(26px);transition:opacity .8s,transform .8s cubic-bezier(.2,.8,.2,1)}
§.js .rv.in{opacity:1;transform:none}
@media(prefers-reduced-motion:reduce){§.js .rv{opacity:1;transform:none}}
@media(max-width:380px){§ .logo b{font-size:12.5px;letter-spacing:1.5px}§ .logo i{font-size:11.5px}§ .btn{letter-spacing:1px;padding:12px 18px}§ .lang{padding:0 24px 0 10px}}
"""
CSS = CSS.replace("§", R).replace("\n", "")
# 'R' kommt in den Texten oben nur als Platzhalter vor – Kontrolle:
assert "psx-rootoot" not in CSS


def style():
    return f"<style>{FONTS}</style><style>{CSS}{WEBADOR}</style>"


# ---------------------------------------------------------------- Bausteine
NAV_ITEMS = [("/stellen", "n_jobs", "stellen"), ("/bewerben", "n_apply", "bewerben"), ("/arbeitgeber", "n_emp", "arbeitgeber"),
             ("/ueber-uns", "n_about", "ueber"), ("/kontakt", "n_contact", "kontakt")]


def tx(key, lang="de"):
    return T[lang][key]


def t(key, tag="span", cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c} data-t="{key}">{T["de"][key]}</{tag}>'


def nav(active):
    links = "".join(f'<a href="{h}"{" class=\"on\"" if a == active else ""} data-t="{k}">{tx(k)}</a>' for h, k, a in NAV_ITEMS)
    opts = "".join(f'<option value="{l}">{LANG_NAMES[l]}</option>' for l in LANGS)
    return (f'<nav><div class="w">{LOGO}<div class="links" id="fjLinks">{links}'
            f'<a class="btn solid" href="/bewerben" data-t="n_cta">{tx("n_cta")}</a></div>'
            f'<div class="nr"><select class="lang" id="fjLang" aria-label="Sprache / Language">{opts}</select>'
            f'<button class="burger" type="button" aria-label="Menü" aria-controls="fjLinks" aria-expanded="false" '
            f'onclick="var l=document.getElementById(\'fjLinks\');this.setAttribute(\'aria-expanded\',l.classList.toggle(\'open\'))">'
            f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 7h18M3 12h18M3 17h18"/></svg>'
            f'</button></div></div></nav>')


FOOTER = (f'<footer><div class="w"><div><b style="color:#fff;font-family:Montserrat">Fahrerjobs direkt</b><br>'
          f'<span data-t="f_srv">{tx("f_srv")}</span> · Sulzfeld<br>'
          f'<span class="fr" data-t="f_free">{tx("f_free")}</span><br>'
          f'<span>Direktvermittlung – keine Zeitarbeit, keine Arbeitnehmerüberlassung</span></div>'
          f'<div class="fl"><a href="/stellen" data-t="n_jobs">Stellen</a><a href="/bewerben" data-t="n_apply">Bewerben</a>'
          f'<a href="/arbeitgeber" data-t="n_emp">Für Arbeitgeber</a><a href="/ueber-uns" data-t="n_about">Über uns</a>'
          f'<a href="/kontakt" data-t="n_contact">Kontakt</a><a href="/impressum">Impressum</a><a href="/datenschutz">Datenschutz</a>'
          f'<a href="https://www.ps-personalvermittlung.de/" target="_blank" rel="noopener">ps-personalvermittlung.de</a></div></div></footer>')

# Seiten-Skript: Sprache, Einblenden, Formulare
CORE_JS = r"""
(function(){var root=document.currentScript.closest('.psx-root');root.classList.add('js');
var $$=function(s){return Array.prototype.slice.call(root.querySelectorAll(s))};
var L=['de','en','pl','ro','sr','sq'],lang='de';
function pick(){var q=(location.search.match(/[?&]lang=([a-z]{2})/)||[])[1];if(q&&L.indexOf(q)>=0)return q;
 try{var s=localStorage.getItem('fj_lang');if(s&&L.indexOf(s)>=0)return s}catch(e){}
 var n=(navigator.language||'de').slice(0,2).toLowerCase();if(n==='bs'||n==='hr'||n==='me')n='sr';return L.indexOf(n)>=0?n:'de'}
function set(l){lang=l;var d=FJT[l]||FJT.de;$$('[data-t]').forEach(function(el){var v=d[el.getAttribute('data-t')];if(v!=null)el.textContent=v});
 var j=FJJOBS[l]||FJJOBS.de;$$('select[data-jobs]').forEach(function(s){var i=s.selectedIndex;Array.prototype.forEach.call(s.options,function(o,k){if(j[k])o.textContent=j[k]});s.selectedIndex=i});
 var ls=document.getElementById('fjLang');if(ls)ls.value=l;try{localStorage.setItem('fj_lang',l)}catch(e){}
 if(FJML)document.documentElement.lang=l;root.dispatchEvent(new CustomEvent('fjlang',{detail:l}))}
window.fjLang=function(){return lang};window.fjT=function(k){return (FJT[lang]&&FJT[lang][k])||(FJT.de&&FJT.de[k])||''};
var ls=document.getElementById('fjLang');if(ls)ls.addEventListener('change',function(){set(ls.value)});
set(pick());
/* Einblenden */
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(e){e.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{threshold:.1});$$('.rv').forEach(function(el){io.observe(el)})}else{$$('.rv').forEach(function(el){el.classList.add('in')})}
/* Formulare */
$$('form[data-kind]').forEach(function(f){
 $$('.file input').forEach(function(i){i.addEventListener('change',function(){var em=i.parentNode.querySelector('em');em.textContent=i.files[0]?'✓ '+i.files[0].name:'';i.parentNode.classList.toggle('ok',!!i.files[0])})});
 var q=location.search,st=(q.match(/[?&]stelle=([^&]+)/)||[])[1],be=(q.match(/[?&]bereich=([a-z]+)/)||[])[1];
 if(st&&f.Stelle)f.Stelle.value=decodeURIComponent(st);
 if(be&&f.Bereich){var map={lkw:0,bus:1,zustell:2};if(be in map)f.Bereich.selectedIndex=map[be]}
 f.addEventListener('submit',function(e){var d=new FormData(f),m=f.querySelector('.msg'),kind=f.getAttribute('data-kind'),need=f.getAttribute('data-need').split(','),ok=true;
  need.forEach(function(n){if(!String(d.get(n)||'').trim())ok=false});
  if(!ok){e.preventDefault();m.textContent=kind==='ag'?'Bitte alle Pflichtfelder (*) ausfüllen und der Datenverarbeitung zustimmen.':fjT('err');return}
  var tot=0;$$('form input[type=file]').forEach(function(i){if(i.files[0])tot+=i.files[0].size});
  if(tot>9.5*1024*1024){e.preventDefault();m.textContent=fjT('big');return}
  if(kind==='ag'){f._subject.value='Arbeitgeber-Anfrage (Fahrerjobs direkt): '+String(d.get('Firma')).trim()+' – '+d.get('Interesse');f._next.value=location.origin+'/danke?ag=1'}
  else{var bi=f.Bereich?f.Bereich.selectedIndex:0;var bde=FJJOBS.de[bi]||'';f.Bereich_DE.value=bde;
   f._subject.value='Neue Bewerbung (Fahrerjobs direkt): '+String(d.get('Name')).trim()+' – '+bde+' ('+String(d.get('Land')).trim()+')';
   f.Sprache.value=lang.toUpperCase();f._next.value=location.origin+'/danke?lang='+lang}
  m.textContent=kind==='ag'?'Wird gesendet …':fjT('wait');var b=f.querySelector('button[type=submit]');b.disabled=true;b.style.opacity=.6})});
var wa=document.getElementById('fjWaAlt');if(wa){var up=function(){wa.href='https://wa.me/WA?text='+encodeURIComponent(fjT('n_cta')+' – Fahrerjobs direkt')};up();root.addEventListener('fjlang',up)}
})();
""".replace("WA", WA).strip()

# Volle Breite in Webador-Spalten (wie PS-Seite)
FULLWIDTH = ("<script>(function(){var r=document.currentScript.previousElementSibling;function f(){r.style.marginLeft='0px';"
             "var l=r.getBoundingClientRect().left;r.style.marginLeft=(-l)+'px'}f();addEventListener('load',f);addEventListener('resize',f);"
             "setTimeout(f,800)})();</script>")


def i18n_script(body, multilingual):
    keys = set(re.findall(r'data-t="([a-z0-9_]+)"', body)) | {"err", "big", "wait", "n_cta", "j_lic", "j_de"}
    sub = {l: {k: T[l][k] for k in sorted(keys)} for l in LANGS}
    return ("<script>var FJT=" + json.dumps(sub, ensure_ascii=False, separators=(",", ":")) +
            ";var FJJOBS=" + json.dumps(JOBS, ensure_ascii=False, separators=(",", ":")) +
            ";var FJML=" + ("true" if multilingual else "false") + ";</script>")


def page(seo_title, seo_desc, slug, active, body, multilingual=True, extra_js=""):
    full = nav(active) + body + FOOTER
    head = (f"<!-- Fahrerjobs direkt · Webador-Seite: {slug}\n     Seitentitel (SEO): {seo_title}\n"
            f"     Beschreibung (SEO): {seo_desc}\n     Diesen Block komplett in ein HTML-Element der Seite einfügen. -->\n")
    return (head + style() + '\n<div class="psx-root">\n' + full + "\n" + i18n_script(full, multilingual) +
            "<script>" + CORE_JS + "</script>" + (f"<script>{extra_js}</script>" if extra_js else "") + "\n</div>" + FULLWIDTH + "\n")


def video(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<video{c} autoplay muted loop playsinline preload="metadata" poster="{CDN}{name}.jpg">'
            f'<source src="{CDN}{name}.mp4" type="video/mp4"></video>')


# ---------------------------------------------------------------- Formularteile
def hidden(kind):
    common = (f'<input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false">'
              f'<input type="hidden" name="_next" value=""><input type="text" name="_honey" tabindex="-1" autocomplete="off" '
              f'style="position:absolute;left:-9999px;width:1px;height:1px;opacity:0" aria-hidden="true">'
              f'<input type="hidden" name="Quelle" value="fahrerjobs-direkt.de">')
    if kind == "ag":
        return '<input type="hidden" name="_subject" value="Arbeitgeber-Anfrage (Fahrerjobs direkt)">' + common
    return ('<input type="hidden" name="_subject" value="Neue Bewerbung (Fahrerjobs direkt)">' + common +
            '<input type="hidden" name="Sprache" value="DE"><input type="hidden" name="Bereich_DE" value="">'
            '<input type="hidden" name="Stelle" value="">')


def lbl(key, inner, req=False):
    r = ' <b class="req">*</b>' if req else ""
    return f'<label><span><span data-t="{key}">{tx(key)}</span>{r}</span>{inner}</label>'


def job_select():
    opts = "".join(f'<option value="{j}">{j}</option>' for j in JOBS["de"])
    return f'<select name="Bereich" data-jobs>{opts}</select>'


def stat_select():
    vals = ["", "EU-Bürger (EU/EWR/Schweiz-Pass)", "Nicht-EU-Pass, Aufenthaltstitel in der EU", "Nicht-EU-Pass, lebt außerhalb der EU (Visum nötig)"]
    o = "".join(f'<option value="{v}" data-t="st{i}">{tx("st%d" % i)}</option>' for i, v in enumerate(vals))
    return f'<select name="Aufenthaltsstatus" required>{o}</select>'


def consent():
    return (f'<label class="consent"><input type="checkbox" name="Einwilligung" value="JA"><span data-t="consent">{tx("consent")}</span></label>')


def priv():
    return (f'<p class="small"><span data-t="priv">{tx("priv")}</span> <a href="/datenschutz" data-t="priv_l">{tx("priv_l")}</a></p>')


def form_short():
    return (f'<form class="rv" data-kind="bewerbung" data-need="Name,Telefon,Land,Aufenthaltsstatus,Einwilligung" action="{FORM}" '
            f'method="POST" enctype="multipart/form-data" novalidate>{hidden("b")}'
            + lbl("name", '<input name="Name" autocomplete="name" required>', True)
            + '<div class="row2">' + lbl("tel", '<input name="Telefon" type="tel" autocomplete="tel" inputmode="tel" placeholder="+49 …" required>', True)
            + lbl("job", job_select()) + '</div>'
            + '<div class="row2">' + lbl("where", '<input name="Land" autocomplete="country-name" required>', True)
            + lbl("stat", stat_select(), True) + '</div>'
            + consent()
            + f'<button class="btn solid" type="submit" data-t="send">{tx("send")}</button>'
            + f'<a class="alt" href="/bewerben" data-t="k_full">{tx("k_full")}</a>'
            + '<p class="msg" role="status"></p>' + priv() + '</form>')


def form_full():
    lic = ["CE", "C", "D", "DE", "B", "Code 95", "Fahrerkarte", "ADR"]
    ck = "".join(f'<label><input type="checkbox" name="Fuehrerschein" value="{v}">{v}</label>' for v in lic)
    dl = "".join(f'<option value="{v}"{" data-t=\"dl0\"" if i == 0 else ""}>{tx("dl0") if i == 0 else v}</option>'
                 for i, v in enumerate(["keine", "A1", "A2", "B1", "B2 oder besser"]))
    return (f'<form class="rv" data-kind="bewerbung" data-need="Name,Telefon,Land,Aufenthaltsstatus,Einwilligung" action="{FORM}" '
            f'method="POST" enctype="multipart/form-data" novalidate>{hidden("b")}'
            + lbl("name", '<input name="Name" autocomplete="name" required>', True)
            + '<div class="row2">' + lbl("tel", '<input name="Telefon" type="tel" autocomplete="tel" inputmode="tel" placeholder="+49 …" required>', True)
            + lbl("mail", '<input name="email" type="email" autocomplete="email">') + '</div>'
            + lbl("job", job_select())
            + f'<div><span style="font-weight:600;font-size:14.5px" data-t="lic_cls">{tx("lic_cls")}</span><div class="ck">{ck}</div></div>'
            + '<div class="row2">' + lbl("dl", f'<select name="Deutsch">{dl}</select>')
            + lbl("ex", '<input name="Erfahrung_Jahre" type="number" min="0" max="50" inputmode="numeric">') + '</div>'
            + '<div class="row2">' + lbl("where", '<input name="Land" autocomplete="country-name" required>', True)
            + lbl("nat", '<input name="Staatsangehoerigkeit" autocomplete="off">') + '</div>'
            + '<div class="row2">' + lbl("stat", stat_select(), True)
            + lbl("av", '<input name="Verfuegbar_ab" type="text" placeholder="z. B. sofort / 01.03.2027">') + '</div>'
            + lbl("note", '<textarea name="Nachricht"></textarea>')
            + '<div class="files">'
            + f'<label class="file"><input type="file" name="Lebenslauf" accept=".pdf,.doc,.docx,.jpg,.jpeg,.png,.heic"><b>+</b><span><span data-t="cv">{tx("cv")}</span><small data-t="cvs">{tx("cvs")}</small></span><em></em></label>'
            + f'<label class="file"><input type="file" name="Fuehrerschein_Zeugnis" accept=".pdf,.jpg,.jpeg,.png,.heic"><b>+</b><span><span data-t="lic">{tx("lic")}</span><small data-t="cvs">{tx("cvs")}</small></span><em></em></label>'
            + '</div>' + consent()
            + f'<button class="btn solid" type="submit" data-t="send">{tx("send")}</button>'
            + f'<a class="alt" id="fjWaAlt" href="https://wa.me/{WA}" target="_blank" rel="noopener" data-t="waalt">{tx("waalt")}</a>'
            + '<p class="msg" role="status"></p>' + priv() + '</form>')


# ---------------------------------------------------------------- Seiten
def p_start():
    body = (
        '<header class="ph home">' + video("lkw") + '<div class="w">'
        + t("h_eye", "div", "eye")
        + f'<h1><span data-t="h_t1">{tx("h_t1")}</span> <em data-t="h_t2">{tx("h_t2")}</em></h1>'
        + t("h_lead", "p", "lead")
        + f'<p class="free"><span data-t="f_free">{tx("f_free")}</span></p>'
        + f'<div class="cta"><a class="btn solid" href="/bewerben" data-t="n_cta">{tx("n_cta")}</a>'
        + f'<a class="btn" href="/stellen" data-t="h_cta2">{tx("h_cta2")}</a></div>'
        + f'<div class="chips">{t("c1")}{t("c2")}{t("c3")}</div></div></header>'
        # Vorteile
        + '<section><div class="w">' + t("b_eye", "div", "eye rv") + t("b_h", "h2", "rv")
        + '<div class="grid g4">'
        + "".join(f'<div class="card rv">{t(a, "h3")}{t(b, "p")}</div>' for a, b in
                  [("b1t", "b1p"), ("b2t", "b2p"), ("b3t", "b3p"), ("b4t", "b4p")])
        + '</div></div></section>'
        # Wen wir suchen
        + '<section style="padding-top:0"><div class="w split"><div class="txt rv">' + t("w_eye", "div", "eye") + t("w_h", "h2")
        + '<div class="grid" style="grid-template-columns:minmax(0,1fr)">'
        + "".join(f'<div class="card">{t(a, "h3")}{t(b, "p")}</div>' for a, b in [("w1t", "w1p"), ("w2t", "w2p"), ("w3t", "w3p")])
        + f'</div><p style="margin-top:18px">{t("w_from")}</p></div>' + video("bus", "rv") + '</div></section>'
        # Ablauf
        + '<section style="padding-top:0"><div class="w">' + t("s_eye", "div", "eye rv") + t("s_h", "h2", "rv")
        + '<div class="grid g4">'
        + "".join(f'<div class="card rv"><span class="n">0{i}</span>{t(a, "h3")}{t(b, "p")}</div>' for i, (a, b) in
                  enumerate([("s1t", "s1p"), ("s2t", "s2p"), ("s3t", "s3p"), ("s4t", "s4p")], 1))
        + '</div></div></section>'
        # Kurz-Bewerbung
        + '<section id="bewerben" style="padding-top:0"><div class="w split" style="align-items:start"><div class="txt rv">'
        + t("k_eye", "div", "eye") + t("k_h", "h2") + f'<p style="margin-top:16px">{t("k_p")}</p>'
        + f'<p class="free" style="margin-top:8px"><span data-t="f_free">{tx("f_free")}</span></p></div>'
        + form_short() + '</div></section>'
        # Arbeitgeber-Hinweis
        + '<section style="padding-top:0"><div class="w"><div class="band rv"><div class="eye">Für Arbeitgeber</div>'
        + '<h2>Sie suchen Fahrer?</h2><p>Stellenanzeige schalten oder Fahrer direkt vermitteln lassen – ohne Zeitarbeit, '
        + 'der Arbeitsvertrag läuft direkt zwischen Ihnen und dem Fahrer.</p>'
        + '<div class="cta"><a class="btn solid" href="/arbeitgeber">Angebote für Arbeitgeber&nbsp;→</a></div></div></div></section>'
    )
    return page("Fahrerjobs direkt – LKW- und Busfahrer-Jobs in Deutschland, ohne Zeitarbeit",
                "Festanstellung direkt beim Arbeitgeber: LKW-Fahrer CE, Busfahrer D und Zustellfahrer für Deutschland. "
                "Für Bewerber kostenlos. Bewerbung in 2 Minuten – auch auf Englisch, Polnisch, Rumänisch, Serbisch, Albanisch.",
                "Startseite (/)", "start", body)


STELLEN_JS = r"""
(function(){var root=document.currentScript.closest('.psx-root'),box=root.querySelector('#fjJobs'),emp=root.querySelector('#fjEmpty'),none=root.querySelector('#fjNone'),load=root.querySelector('#fjLoad');
var URLS=['https://raw.githubusercontent.com/REPO/main/fahrerjobs/stellen.json','https://cdn.jsdelivr.net/gh/REPO@main/fahrerjobs/stellen.json'],jobs=[],flt='alle';
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function today(){var d=new Date();return d.toISOString().slice(0,10)}
function draw(){var list=jobs.filter(function(j){return flt==='alle'||j.bereich===flt});box.innerHTML='';
 emp.hidden=jobs.length>0;none.hidden=!(jobs.length>0&&list.length===0);
 list.forEach(function(j){var a=document.createElement('article');a.className='job'+(j.premium?' prem':'');
  a.innerHTML=(j.premium?'<span class="tag">Top-Stelle</span>':'')+'<h3>'+esc(j.titel)+'</h3><div class="meta">'+esc(j.region)+(j.art?' · '+esc(j.art):'')+'</div>'+
  '<dl><dt>'+esc(fjT('j_lic'))+'</dt><dd>'+esc(j.fuehrerschein||'–')+'</dd><dt>'+esc(fjT('j_de'))+'</dt><dd>'+esc(j.deutsch||'–')+'</dd></dl>'+
  ((j.punkte&&j.punkte.length)?'<ul>'+j.punkte.map(function(p){return '<li>'+esc(p)+'</li>'}).join('')+'</ul>':'')+
  '<a class="btn solid" href="/bewerben?stelle='+encodeURIComponent(j.id+' '+j.titel)+'&bereich='+encodeURIComponent(j.bereich)+'">'+esc(fjT('n_cta'))+'</a>';
  box.appendChild(a)})}
function ld(){var old=document.getElementById('fjJobLd');if(old)old.remove();if(!jobs.length)return;
 var g=jobs.map(function(j){var o={'@context':'https://schema.org','@type':'JobPosting',title:j.titel,description:'<p>'+esc(j.beschreibung||((j.punkte||[]).join('. ')))+'</p>',
  datePosted:j.veroeffentlicht,validThrough:j.gueltig_bis?j.gueltig_bis+'T23:59':undefined,employmentType:'FULL_TIME',directApply:true,
  hiringOrganization:j.arbeitgeber?{'@type':'Organization',name:j.arbeitgeber}:{'@type':'Organization',name:'PS Personalvermittlung',sameAs:'https://www.ps-personalvermittlung.de/'},
  jobLocation:{'@type':'Place',address:{'@type':'PostalAddress',addressLocality:j.ort||j.region,postalCode:j.plz||undefined,addressRegion:j.bundesland||undefined,addressCountry:'DE'}},
  identifier:{'@type':'PropertyValue',name:'Fahrerjobs direkt',value:j.id}};return o});
 var s=document.createElement('script');s.type='application/ld+json';s.id='fjJobLd';s.text=JSON.stringify(g.length===1?g[0]:g);document.head.appendChild(s)}
Array.prototype.forEach.call(root.querySelectorAll('.filters button'),function(b){b.addEventListener('click',function(){flt=b.getAttribute('data-f');
 Array.prototype.forEach.call(root.querySelectorAll('.filters button'),function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});draw()})});
root.addEventListener('fjlang',draw);
function get(i){if(i>=URLS.length){load.hidden=true;draw();return}
 fetch(URLS[i]+(i===0?'?t='+Math.floor(Date.now()/300000):''),{cache:'no-cache'}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(d){
  var t=today();jobs=(Array.isArray(d)?d:(d.stellen||[])).filter(function(j){return j&&j.titel&&(!j.gueltig_bis||j.gueltig_bis>=t)});
  jobs.sort(function(a,b){return (b.premium?1:0)-(a.premium?1:0)||String(b.veroeffentlicht||'').localeCompare(String(a.veroeffentlicht||''))});
  load.hidden=true;draw();ld()}).catch(function(){get(i+1)})}
get(0)})();
""".replace("REPO", REPO).strip()


def p_stellen():
    flt = "".join(f'<button type="button" data-f="{f}" aria-pressed="{"true" if f == "alle" else "false"}" data-t="{k}">{tx(k)}</button>'
                  for f, k in [("alle", "fl_all"), ("lkw", "fl_lkw"), ("bus", "fl_bus"), ("zustell", "fl_zu")])
    body = (
        '<header class="ph">' + video("logistik") + '<div class="w">' + t("j_eye", "div", "eye")
        + f'<h1 data-t="j_h">{tx("j_h")}</h1>' + t("j_p", "p", "lead")
        + f'<div class="cta"><a class="btn solid" href="/bewerben" data-t="j_prof">{tx("j_prof")}</a></div></div></header>'
        + '<section style="padding-top:20px"><div class="w">'
        + f'<div class="filters" role="group" aria-label="Filter">{flt}</div>'
        + f'<p id="fjLoad" class="small" style="margin-top:18px" data-t="j_load">{tx("j_load")}</p>'
        + '<div class="jobs" id="fjJobs"></div>'
        + f'<p id="fjNone" class="small" style="margin-top:18px" hidden data-t="j_none">{tx("j_none")}</p>'
        + f'<div class="empty" id="fjEmpty" hidden>{t("j_empty", "h3")}{t("j_empty2", "p")}'
        + f'<div class="cta" style="justify-content:center"><a class="btn solid" href="/bewerben" data-t="j_prof">{tx("j_prof")}</a>'
        + f'<a class="btn" href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp&nbsp;→</a></div></div>'
        + '</div></section>'
    )
    return page("Stellen für LKW-Fahrer CE, Busfahrer D und Zustellfahrer | Fahrerjobs direkt",
                "Aktuelle Fahrerstellen in Deutschland – Festanstellung direkt beim Arbeitgeber, keine Zeitarbeit. "
                "Für Bewerber kostenlos. Jetzt Profil anlegen.", "Stellen (/stellen)", "stellen", body, extra_js=STELLEN_JS)


def p_bewerben():
    body = (
        '<header class="ph plain"><div class="w">' + t("ap_eye", "div", "eye") + f'<h1 data-t="ap_h">{tx("ap_h")}</h1>'
        + t("ap_p", "p", "lead") + f'<p class="free"><span data-t="f_free">{tx("f_free")}</span></p></div></header>'
        + '<section style="padding-top:10px"><div class="w" style="max-width:860px">' + form_full() + '</div></section>'
    )
    return page("Jetzt als Fahrer bewerben – kostenlos | Fahrerjobs direkt",
                "Bewerbung als LKW-Fahrer CE, Busfahrer D/DE oder Zustellfahrer für eine Festanstellung in Deutschland. "
                "Kostenlos, in 2 Minuten, mit oder ohne Lebenslauf.", "Bewerben (/bewerben)", "bewerben", body)


def p_arbeitgeber():
    interesse = ["Stellenanzeige (30 Tage)", "Premium-Anzeige (30 Tage)", "Vermittlung auf Erfolgsbasis", "Erst einmal beraten lassen"]
    gruppe = ["LKW-Fahrer CE", "Busfahrer D/DE", "Zustellfahrer Klasse B", "Andere Fahrer"]
    sel = lambda n, vals: f'<select name="{n}">' + "".join(f'<option>{v}</option>' for v in vals) + '</select>'
    lb = lambda txt, inner, req=False: f'<label><span>{txt}{" <b class=\"req\">*</b>" if req else ""}</span>{inner}</label>'
    form = (f'<form class="rv" data-kind="ag" data-need="Firma,Ansprechpartner,Telefon,email,Einwilligung" action="{FORM}" method="POST" '
            f'enctype="multipart/form-data" novalidate>{hidden("ag")}'
            + '<div class="row2">' + lb("Firma", '<input name="Firma" autocomplete="organization" required>', True)
            + lb("Ansprechpartner", '<input name="Ansprechpartner" autocomplete="name" required>', True) + '</div>'
            + '<div class="row2">' + lb("Telefon", '<input name="Telefon" type="tel" autocomplete="tel" inputmode="tel" required>', True)
            + lb("E-Mail", '<input name="email" type="email" autocomplete="email" required>', True) + '</div>'
            + lb("Interesse", sel("Interesse", interesse)) + lb("Gesuchte Fahrer", sel("Berufsgruppe", gruppe))
            + '<div class="row2">' + lb("Anzahl Fahrer", '<input name="Anzahl" type="number" min="1" inputmode="numeric">')
            + lb("Einsatzort", '<input name="Einsatzort">') + '</div>'
            + lb("Nachricht (Starttermin, Touren, Vergütung, Unterkunft …)", '<textarea name="Nachricht"></textarea>')
            + '<label class="consent"><input type="checkbox" name="Einwilligung" value="JA"><span>Ich bin einverstanden, dass meine Angaben '
              'zur Bearbeitung der Anfrage gespeichert und verarbeitet werden. Details in der <a href="/datenschutz" style="color:var(--gold2)">Datenschutzerklärung</a>.</span></label>'
            + '<button class="btn solid" type="submit">Anfrage senden</button><p class="msg" role="status"></p>'
            + '<p class="small">Unverbindlich. Sie erhalten ein schriftliches Angebot; verbindlich wird erst ein von beiden Seiten bestätigter Auftrag.</p></form>')

    def price(title, p, unit, items, cta, top=False):
        li = "".join(f"<li>{i}</li>" for i in items)
        return (f'<div class="price rv{" top" if top else ""}"><h3>{title}</h3><div class="p">{p}<small>{unit}</small></div>'
                f'<ul>{li}</ul><a class="btn{" solid" if top else ""}" href="#anfrage">{cta}</a></div>')
    body = (
        '<header class="ph">' + video("zustell") + '<div class="w"><div class="eye">Für Speditionen, Busunternehmen und Lieferdienste</div>'
        + '<h1>Fahrer finden. <em>Ohne Zeitarbeit.</em></h1>'
        + '<p class="lead">Schalten Sie Ihre Fahrerstelle bei Fahrerjobs direkt – oder lassen Sie uns passende Fahrer für Sie finden. '
        + 'Der Arbeitsvertrag läuft immer direkt zwischen Ihnen und dem Fahrer.</p>'
        + '<div class="cta"><a class="btn solid" href="#anfrage">Anfrage stellen&nbsp;→</a><a class="btn" href="#preise">Preise ansehen</a></div></div></header>'
        + '<section><div class="w"><div class="eye rv">Warum Fahrerjobs direkt</div><h2 class="rv">Eine Plattform nur für Fahrer.</h2>'
        + '<div class="grid g3">'
        + '<div class="card rv"><h3>Gezielte Zielgruppe</h3><p>Wir sprechen ausschließlich Berufskraftfahrer an: LKW CE, Bus D/DE und Zustellung – in Deutschland, der EU, auf dem Westbalkan und in Großbritannien.</p></div>'
        + '<div class="card rv"><h3>Mehrsprachig</h3><p>Bewerbung auf Deutsch, Englisch, Polnisch, Rumänisch, Serbisch/Bosnisch und Albanisch. So erreichen Sie Fahrer, die anderswo an der Sprache scheitern.</p></div>'
        + '<div class="card rv"><h3>Vorab gesichtet</h3><p>Bewerbungen kommen nicht ungefiltert. Wir prüfen die Angaben zu Führerschein, Code 95, Deutschkenntnissen und Aufenthaltsstatus, bevor wir sie weitergeben.</p></div>'
        + '</div></div></section>'
        + '<section id="preise" style="padding-top:0"><div class="w"><div class="eye rv">Preise</div><h2 class="rv">Klar und ohne Abo.</h2>'
        + '<div class="prices">'
        + price("Stellenanzeige", "299 €", "netto zzgl. USt · 30 Tage",
                ["Veröffentlichung auf fahrerjobs-direkt.de", "Mehrsprachige Bewerbung für Fahrer", "Bewerbungen gesammelt und vorab gesichtet",
                 "Firmenname auf Wunsch anonym"], "Anzeige anfragen")
        + price("Premium-Anzeige", "499 €", "netto zzgl. USt · 30 Tage",
                ["Alles aus der Stellenanzeige", "Hervorgehoben ganz oben in der Stellenliste", "Vorstellung in unseren Social-Media-Kanälen"],
                "Premium anfragen", top=True)
        + price("Vermittlung auf Erfolgsbasis", "ab 4.500 €", "netto zzgl. USt pro Fahrer · Preis nach Auftrag",
                ["Wir suchen aktiv in unserem Netzwerk", "Anonymisierte Kurzprofile – Sie entscheiden", "Begleitung bis zum Arbeitsantritt",
                 "Honorar erst bei Arbeitsantritt fällig"], "Vermittlung anfragen")
        + '</div><p class="note">Alle Preise zzgl. gesetzl. USt. Preise gültig ab 01.01.2027. Nur für Gewerbekunden. '
        + 'Verbindlich sind die Konditionen im schriftlichen Angebot.</p></div></section>'
        + '<section style="padding-top:0"><div class="w"><div class="eye rv">Ablauf</div><h2 class="rv">In drei Schritten.</h2><div class="grid g3">'
        + '<div class="card rv"><span class="n">01</span><h3>Anfrage</h3><p>Sie nennen Berufsgruppe, Anzahl, Einsatzort, Starttermin, Vergütung, Arbeitszeiten und Unterkunft.</p></div>'
        + '<div class="card rv"><span class="n">02</span><h3>Angebot</h3><p>Sie erhalten ein schriftliches Angebot. Nach Ihrer Freigabe geht die Anzeige online bzw. startet die Suche.</p></div>'
        + '<div class="card rv"><span class="n">03</span><h3>Bewerbungen</h3><p>Sie erhalten vorab gesichtete Bewerbungen bzw. Kurzprofile und entscheiden, wen Sie kennenlernen.</p></div>'
        + '</div></div></section>'
        + '<section id="anfrage" style="padding-top:0"><div class="w split" style="align-items:start"><div class="txt rv">'
        + '<div class="eye">Anfrage</div><h2>Fahrer gesucht? <em>Schreiben Sie uns.</em></h2>'
        + '<p style="margin-top:16px">Wir melden uns persönlich. Lieber direkt sprechen?</p>'
        + f'<div class="cta" style="margin-top:18px"><a class="btn" href="tel:{TEL.replace(" ", "")}">{TEL}</a>'
        + f'<a class="btn" href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp&nbsp;→</a></div></div>' + form + '</div></section>'
        + '<section style="padding-top:0"><div class="w"><div class="eye rv">Häufige Fragen</div><h2 class="rv">Kurz beantwortet.</h2><div style="margin-top:26px">'
        + '<details class="rv"><summary>Ist das Zeitarbeit?</summary><p>Nein. Der Fahrer wird direkt bei Ihnen angestellt. Wir betreiben keine Arbeitnehmerüberlassung.</p></details>'
        + '<details class="rv"><summary>Zahlen die Fahrer etwas?</summary><p>Nein, niemals. Für Bewerber ist Fahrerjobs direkt kostenlos. Bezahlt werden Anzeigen und Vermittlungen ausschließlich von Arbeitgebern.</p></details>'
        + '<details class="rv"><summary>Woher kommen die Fahrer?</summary><p>Aus Deutschland, der EU, vom Westbalkan, aus Großbritannien und weiteren Ländern. Bei jedem Profil sehen Sie Führerschein, Deutschkenntnisse und Aufenthaltsstatus.</p></details>'
        + '<details class="rv"><summary>Helfen Sie bei Fahrern aus Nicht-EU-Ländern?</summary><p>Ja. Wir begleiten Unterlagen, Führerscheinumschreibung und das Zustimmungsverfahren. Die Entscheidung über Visum und Zustimmung treffen die Behörden.</p></details>'
        + '<details class="rv"><summary>Wann wird das Vermittlungshonorar fällig?</summary><p>Erst wenn der Fahrer die Arbeit bei Ihnen aufnimmt. Die genauen Konditionen stehen im schriftlichen Angebot.</p></details>'
        + '</div></div></section>'
    )
    return page("Fahrer finden ohne Zeitarbeit – Stellenanzeige ab 299 € | Fahrerjobs direkt",
                "Stellenanzeigen für LKW-Fahrer CE, Busfahrer D und Zustellfahrer – mehrsprachig, vorab gesichtet. "
                "Oder Direktvermittlung auf Erfolgsbasis. Keine Zeitarbeit.", "Für Arbeitgeber (/arbeitgeber)", "arbeitgeber", body,
                multilingual=False)


def p_ueber():
    body = (
        '<header class="ph">' + video("bus") + '<div class="w"><div class="eye">Über uns</div>'
        + '<h1>Ein Service von <em>PS Personal&shy;vermittlung.</em></h1>'
        + '<p class="lead">Fahrerjobs direkt ist das Fahrer-Portal von PS Personalvermittlung aus Sulzfeld (Baden-Württemberg). '
        + 'Wir vermitteln Berufskraftfahrer direkt in Festanstellung – keine Zeitarbeit, keine Arbeitnehmerüberlassung.</p></div></header>'
        + '<section><div class="w"><div class="eye rv">Unsere Grundsätze</div><h2 class="rv">Wofür wir stehen.</h2><div class="grid g4">'
        + '<div class="card rv"><h3>Direkt angestellt</h3><p>Der Arbeitsvertrag läuft immer direkt zwischen Arbeitgeber und Fahrer.</p></div>'
        + '<div class="card rv"><h3>Kostenlos für Bewerber</h3><p>Wir nehmen nie Geld von Kandidaten. Bezahlt wird nur von Arbeitgebern.</p></div>'
        + '<div class="card rv"><h3>Ehrliche Angaben</h3><p>Wir versprechen Fahrern nur, was der Arbeitgeber zusagt – und Arbeitgebern nur, was der Fahrer mitbringt.</p></div>'
        + '<div class="card rv"><h3>Datenschutz</h3><p>Bewerbungen geben wir nur mit Einwilligung an Arbeitgeber weiter.</p></div>'
        + '</div></div></section>'
        + '<section style="padding-top:0"><div class="w split"><div class="txt rv"><div class="eye">Netzwerk</div><h2>International vernetzt.</h2>'
        + '<p style="margin-top:16px">Wir arbeiten mit eigenen Kandidatenkontakten und Recruiting-Partnern in der EU, auf dem Westbalkan und in Großbritannien – '
        + 'und mit Fahrern, die bereits in Deutschland leben.</p>'
        + '<p>PS Personalvermittlung besteht seit 2025. Inhaber ist Kemalj Sait.</p>'
        + '<div class="cta" style="margin-top:20px"><a class="btn" href="https://www.ps-personalvermittlung.de/" target="_blank" rel="noopener">ps-personalvermittlung.de&nbsp;→</a></div></div>'
        + video("logistik", "rv") + '</div></section>'
        + '<section style="padding-top:0"><div class="w"><div class="band rv"><h2>Fahrer oder Arbeitgeber?</h2><p>Wir freuen uns auf Ihre Nachricht.</p>'
        + '<div class="cta"><a class="btn solid" href="/bewerben">Als Fahrer bewerben&nbsp;→</a><a class="btn" href="/arbeitgeber">Für Arbeitgeber&nbsp;→</a></div></div></div></section>'
    )
    return page("Über uns – ein Service von PS Personalvermittlung | Fahrerjobs direkt",
                "Fahrerjobs direkt ist das Fahrer-Portal von PS Personalvermittlung, Sulzfeld. Direktvermittlung in Festanstellung, "
                "keine Zeitarbeit, für Bewerber kostenlos.", "Über uns (/ueber-uns)", "ueber", body, multilingual=False)


def p_kontakt():
    route = "https://www.google.com/maps/dir/?api=1&destination=Bahnhofstra%C3%9Fe+2%2C+75056+Sulzfeld"
    body = (
        '<header class="ph plain"><div class="w"><div class="eye">Kontakt</div><h1>Sprechen wir <em>direkt.</em></h1>'
        + '<p class="lead">Ob Fahrer oder Arbeitgeber – am schnellsten erreichen Sie uns per Telefon oder WhatsApp.</p>'
        + f'<div class="cta"><a class="btn solid" href="tel:{TEL.replace(" ", "")}">Anrufen&nbsp;→</a>'
        + f'<a class="btn" href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp&nbsp;→</a></div></div></header>'
        + '<section style="padding-top:20px"><div class="w split" style="align-items:start"><div class="contact rv">'
        + f'<a class="c" href="tel:{TEL.replace(" ", "")}"><span>Telefon</span>{TEL}</a>'
        + f'<a class="c" href="https://wa.me/{WA}" target="_blank" rel="noopener"><span>WhatsApp</span>Nachricht schreiben</a>'
        + f'<a class="c" href="mailto:{MAIL}"><span>E-Mail</span>{MAIL}</a>'
        + f'<a class="c" href="{route}" target="_blank" rel="noopener"><span>Büro · Route planen</span>Bahnhofstraße 2 · 75056 Sulzfeld</a></div>'
        + '<div class="grid" style="grid-template-columns:minmax(0,1fr);margin-top:0">'
        + '<div class="card rv"><h3>Für Fahrer</h3><p style="margin-bottom:18px">Bewerbung in 2 Minuten – kostenlos, auch ohne Lebenslauf.</p>'
        + '<a class="btn solid" href="/bewerben">Jetzt bewerben&nbsp;→</a></div>'
        + '<div class="card rv"><h3>Für Arbeitgeber</h3><p style="margin-bottom:18px">Stellenanzeige schalten oder Fahrer vermitteln lassen.</p>'
        + '<a class="btn" href="/arbeitgeber#anfrage">Anfrage stellen&nbsp;→</a></div></div></div></section>'
    )
    return page("Kontakt | Fahrerjobs direkt", "Kontakt zu Fahrerjobs direkt (PS Personalvermittlung, Sulzfeld): Telefon, WhatsApp, E-Mail.",
                "Kontakt (/kontakt)", "kontakt", body, multilingual=False)


def p_impressum():
    body = (
        '<header class="ph plain"><div class="w"><div class="eye">Impressum</div><h1>Impressum</h1>'
        + '<p class="lead">Rechtliche Angaben zu fahrerjobs-direkt.de</p></div></header>'
        + '<section style="padding-top:10px"><div class="w legal">'
        + '<h2>Angaben gemäß § 5 DDG</h2><p>Fahrerjobs direkt ist ein Angebot von:<br>PS-Personalvermittlung<br>Inhaber: Kemalj Sait<br>'
        + 'Bahnhofstraße 2<br>75056 Sulzfeld<br>Deutschland</p>'
        + f'<h2>Kontakt</h2><p>Telefon: <a href="tel:{TEL.replace(" ", "")}">{TEL}</a><br>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a></p>'
        + '<h2>Unternehmensangaben</h2><p>Tätigkeit: Private Arbeitsvermittlung (Direktvermittlung) und Betrieb des Stellenportals „Fahrerjobs direkt“. '
        + 'Keine Arbeitnehmerüberlassung.<br>Gründungsjahr: 2025</p>'
        + '<h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2><p>Kemalj Sait, Bahnhofstraße 2, 75056 Sulzfeld</p>'
        + '<h2>Verbraucherstreitbeilegung / Universalschlichtungsstelle</h2><p>Wir sind nicht bereit oder verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>'
        + '<h2>Haftung für Inhalte</h2><p>Als Diensteanbieter sind wir für eigene Inhalte auf diesen Seiten nach den allgemeinen Gesetzen verantwortlich. '
        + 'Wir sind jedoch nicht verpflichtet, übermittelte oder gespeicherte fremde Informationen zu überwachen oder nach Umständen zu forschen, die auf eine rechtswidrige Tätigkeit hinweisen. '
        + 'Verpflichtungen zur Entfernung oder Sperrung der Nutzung von Informationen nach den allgemeinen Gesetzen bleiben hiervon unberührt. '
        + 'Für die Inhalte von Stellenanzeigen sind die jeweiligen Arbeitgeber mitverantwortlich; wir prüfen Anzeigen vor der Veröffentlichung.</p>'
        + '<h2>Haftung für Links</h2><p>Unser Angebot enthält Links zu externen Websites Dritter, auf deren Inhalte wir keinen Einfluss haben. '
        + 'Deshalb können wir für diese fremden Inhalte auch keine Gewähr übernehmen. Für die Inhalte der verlinkten Seiten ist stets der jeweilige Anbieter oder Betreiber der Seiten verantwortlich.</p>'
        + '<h2>Urheberrecht</h2><p>Die durch den Seitenbetreiber erstellten Inhalte und Werke auf diesen Seiten unterliegen dem deutschen Urheberrecht. '
        + 'Die Vervielfältigung, Bearbeitung, Verbreitung und jede Art der Verwertung außerhalb der Grenzen des Urheberrechts bedürfen der schriftlichen Zustimmung des Erstellers.</p>'
        + '<h2>Bild- und Videonachweis</h2><p>Videos: Mixkit (mixkit.co), Nutzung gemäß Mixkit-Lizenz.</p></div></section>'
    )
    return page("Impressum | Fahrerjobs direkt", "Impressum von fahrerjobs-direkt.de – ein Angebot von PS-Personalvermittlung, Inhaber Kemalj Sait, Sulzfeld.",
                "Impressum (/impressum)", "", body, multilingual=False)


def p_datenschutz():
    body = (
        '<header class="ph plain"><div class="w"><div class="eye">Datenschutz</div><h1>Datenschutz&shy;erklärung</h1>'
        + '<p class="lead">Wie wir mit Ihren Daten auf fahrerjobs-direkt.de umgehen.</p></div></header>'
        + '<section style="padding-top:10px"><div class="w legal">'
        + '<h2>1. Datenschutz auf einen Blick</h2><p>Die folgenden Hinweise geben einen einfachen Überblick darüber, was mit Ihren personenbezogenen Daten passiert, '
        + 'wenn Sie diese Website besuchen, sich bewerben oder als Arbeitgeber eine Anfrage senden. Personenbezogene Daten sind alle Daten, mit denen Sie persönlich identifiziert werden können.</p>'
        + f'<h2>2. Verantwortliche Stelle</h2><p>PS-Personalvermittlung (Betreiber von Fahrerjobs direkt)<br>Kemalj Sait<br>Bahnhofstraße 2<br>75056 Sulzfeld<br>'
        + f'E-Mail: <a href="mailto:{MAIL}">{MAIL}</a><br>Telefon: {TEL}</p>'
        + '<h2>3. Hosting und Server-Logfiles</h2><p>Diese Website wird mit dem Homepage-Baukasten Webador erstellt und auf dessen Servern gehostet. '
        + 'Webador verarbeitet die Daten in unserem Auftrag; dabei können auch technisch notwendige Cookies gesetzt werden. Beim Aufruf der Website werden technisch notwendige Daten '
        + '(z. B. IP-Adresse, Datum und Uhrzeit, aufgerufene Seite, Browsertyp) in Server-Logfiles verarbeitet, um die Website sicher und stabil bereitzustellen. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO.</p>'
        + '<h2>4. Cookies, lokaler Speicher und externe Inhalte</h2><p>Wir setzen keine Cookies zu Analyse- oder Werbezwecken ein und verwenden keine Tracking-Tools. '
        + 'Den Cookie-Hinweis dieser Website stellt Webador bereit. Wenn Sie eine Sprache auswählen, speichern wir diese Auswahl im lokalen Speicher Ihres Browsers, '
        + 'damit die Seite in Ihrer Sprache angezeigt wird (§ 25 Abs. 2 TDDDG).</p>'
        + '<p><b>Videos, Bilder, Schriftarten und Stellenliste:</b> Für eine schnelle Darstellung laden wir Videos, Bilder, Schriftarten, Teile des Seiteninhalts und die Stellenliste '
        + 'aus unserem eigenen Speicher bei GitHub (GitHub Inc.) – direkt oder über das Content Delivery Network jsDelivr. Dabei wird Ihre IP-Adresse technisch notwendig an den jeweiligen Anbieter übertragen; '
        + 'eine Übermittlung in die USA ist möglich. Es werden keine Cookies gesetzt. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO.</p>'
        + '<p><b>Links zu WhatsApp, Google Maps und sozialen Netzwerken</b> sind einfache Links. Erst wenn Sie darauf klicken, werden Sie zum jeweiligen Anbieter weitergeleitet.</p>'
        + '<h2>5. Bewerbungen über unsere Website</h2><p>Wenn Sie sich über unser Bewerbungsformular bewerben, verarbeiten wir die von Ihnen übermittelten Daten '
        + '(z. B. Name, Telefonnummer, E-Mail-Adresse, Wohnland, Staatsangehörigkeit, Aufenthaltsstatus, Führerscheinklassen, Deutschkenntnisse, Lebenslauf, Führerschein oder Zeugnisse) zum Zweck der Arbeitsvermittlung.</p>'
        + '<p>Rechtsgrundlagen: Art. 6 Abs. 1 lit. b DSGVO (Vertragsanbahnung) sowie Ihre Einwilligung nach Art. 6 Abs. 1 lit. a DSGVO für die Weitergabe Ihrer Bewerbung an potenzielle Arbeitgeber.</p>'
        + '<p><b>Empfänger:</b> Mit Ihrer Einwilligung geben wir Ihre Bewerbung an passende Arbeitgeber in Deutschland, Österreich, der Schweiz, Polen, Kroatien oder Litauen weiter. '
        + 'Für die Schweiz liegt ein Angemessenheitsbeschluss der EU-Kommission vor.</p>'
        + '<p><b>Technischer Versand:</b> Die Formulare werden über den Dienst FormSubmit (formsubmit.co) als E-Mail an uns weitergeleitet. '
        + 'Dabei werden Ihre Angaben und Dateien an die Server dieses Dienstes übertragen und von dort an unser Postfach gesendet. Hochgeladene Dateien werden dort nicht dauerhaft gespeichert. '
        + 'Eine Verarbeitung außerhalb der EU kann dabei nicht ausgeschlossen werden. Wenn Sie das nicht möchten, können Sie sich alternativ per E-Mail, Telefon oder WhatsApp bewerben.</p>'
        + '<h2>6. Anfragen von Arbeitgebern</h2><p>Wenn Sie als Arbeitgeber unser Anfrageformular nutzen, verarbeiten wir Ihre Angaben (Firma, Ansprechpartner, Kontaktdaten, Angaben zum Personalbedarf) '
        + 'zur Bearbeitung der Anfrage und zur Erstellung eines Angebots. Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO. Für den technischen Versand gilt Ziffer 5 entsprechend.</p>'
        + '<h2>7. Kontakt per E-Mail, Telefon oder WhatsApp</h2><p>Wenn Sie uns kontaktieren, werden Ihre Angaben zur Bearbeitung der Anfrage und für Anschlussfragen bei uns gespeichert. '
        + 'Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO bei vertragsbezogenen Anfragen, ansonsten Art. 6 Abs. 1 lit. f DSGVO. WhatsApp wird von der WhatsApp Ireland Limited (Meta) angeboten; '
        + 'dabei verarbeitet auch der Anbieter Ihre Daten, eine Übermittlung in die USA ist möglich. Die Nutzung ist freiwillig.</p>'
        + '<h2>8. Speicherdauer</h2><p>Bewerbungsdaten werden nach Abschluss des Vermittlungsverfahrens gelöscht, es sei denn, Sie haben einer längeren Speicherung in unserem Kandidatenpool '
        + 'ausdrücklich zugestimmt oder gesetzliche Aufbewahrungsfristen stehen dem entgegen. Ihre Einwilligung können Sie jederzeit per Nachricht widerrufen.</p>'
        + '<h2>9. Ihre Rechte</h2><ul><li>Auskunft (Art. 15 DSGVO)</li><li>Berichtigung (Art. 16 DSGVO)</li><li>Löschung (Art. 17 DSGVO)</li>'
        + '<li>Einschränkung der Verarbeitung (Art. 18 DSGVO)</li><li>Datenübertragbarkeit (Art. 20 DSGVO)</li><li>Widerspruch (Art. 21 DSGVO)</li>'
        + '<li>Widerruf einer Einwilligung mit Wirkung für die Zukunft (Art. 7 Abs. 3 DSGVO)</li>'
        + '<li>Beschwerde bei einer Aufsichtsbehörde, z. B. beim Landesbeauftragten für den Datenschutz und die Informationsfreiheit Baden-Württemberg (Art. 77 DSGVO)</li></ul>'
        + f'<p>Für Fragen oder zur Ausübung Ihrer Rechte schreiben Sie uns an <a href="mailto:{MAIL}">{MAIL}</a>.</p>'
        + '<h2>10. Datensicherheit</h2><p>Diese Website nutzt eine SSL- bzw. TLS-Verschlüsselung. Wir treffen technische und organisatorische Maßnahmen, um Ihre Daten vor unbefugtem Zugriff, Verlust oder Missbrauch zu schützen.</p>'
        + '<h2>11. Änderung dieser Datenschutzerklärung</h2><p>Wir passen diese Datenschutzerklärung an, wenn sich unsere Leistungen oder die rechtlichen Anforderungen ändern.</p>'
        + '<p style="color:var(--mute)">Stand: November 2026</p></div></section>'
    )
    return page("Datenschutzerklärung | Fahrerjobs direkt", "Datenschutzerklärung von fahrerjobs-direkt.de (PS-Personalvermittlung, Sulzfeld).",
                "Datenschutz (/datenschutz)", "", body, multilingual=False)


DANKE_JS = r"""
(function(){var root=document.currentScript.closest('.psx-root');if(/[?&]ag=1/.test(location.search)){
root.querySelector('#fjTh').textContent='Danke für Ihre Anfrage!';root.querySelector('#fjTp').textContent='Wir haben Ihre Nachricht erhalten und melden uns persönlich bei Ihnen.';
root.querySelector('#fjTh').removeAttribute('data-t');root.querySelector('#fjTp').removeAttribute('data-t')}})();
""".strip()


def p_danke():
    body = (
        '<header class="ph plain" style="min-height:70vh"><div class="w"><div class="eye">Fahrerjobs direkt</div>'
        + f'<h1 id="fjTh" data-t="t_h">{tx("t_h")}</h1><p class="lead" id="fjTp" data-t="t_p">{tx("t_p")}</p>'
        + f'<div class="cta"><a class="btn solid" href="/" data-t="t_back">{tx("t_back")}</a>'
        + f'<a class="btn" href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp&nbsp;→</a></div></div></header>'
    )
    # DANKE_JS muss vor CORE_JS laufen? Nein: CORE übersetzt nur Elemente mit data-t; DANKE entfernt data-t vorher nicht.
    # Deshalb läuft DANKE_JS nach CORE_JS und überschreibt bei Arbeitgeber-Anfragen den Text.
    return page("Danke | Fahrerjobs direkt", "Danke für Ihre Nachricht an Fahrerjobs direkt.", "Danke (/danke) – im Menü ausblenden",
                "", body, extra_js=DANKE_JS)


# ---------------------------------------------------------------- Kopfbereich
def kopfbereich():
    ld = [{"@context": "https://schema.org", "@type": "EmploymentAgency", "name": "Fahrerjobs direkt",
           "alternateName": "fahrerjobs-direkt.de", "url": DOMAIN + "/", "telephone": TEL, "email": MAIL,
           "parentOrganization": {"@type": "Organization", "name": "PS Personalvermittlung", "url": "https://www.ps-personalvermittlung.de/"},
           "founder": {"@type": "Person", "name": "Kemalj Sait"},
           "address": {"@type": "PostalAddress", "streetAddress": "Bahnhofstraße 2", "postalCode": "75056", "addressLocality": "Sulzfeld",
                       "addressRegion": "Baden-Württemberg", "addressCountry": "DE"},
           "areaServed": "DE",
           "description": "Fahrer-Portal für LKW-Fahrer CE, Busfahrer D und Zustellfahrer: Direktvermittlung in Festanstellung, keine Zeitarbeit, für Bewerber kostenlos."},
          {"@context": "https://schema.org", "@type": "WebSite", "name": "Fahrerjobs direkt", "url": DOMAIN + "/", "inLanguage": LANGS}]
    css = (".fj-wa{position:fixed;right:16px;bottom:16px;z-index:2147483000;width:58px;height:58px;border-radius:50%;background:#25D366;"
           "display:grid;place-items:center;box-shadow:0 10px 28px rgba(0,0,0,.4);transition:transform .25s}.fj-wa:hover{transform:scale(1.08)}"
           ".fj-wa svg{width:30px;height:30px;fill:#fff}@media(min-width:900px){.fj-wa{right:22px;bottom:22px;width:62px;height:62px}}")
    js = ("(function(){function go(){if(document.getElementById('fjWa'))return;var a=document.createElement('a');a.id='fjWa';a.className='fj-wa';"
          f"a.href='https://wa.me/{WA}?text='+encodeURIComponent('Hallo, ich komme von fahrerjobs-direkt.de');a.target='_blank';a.rel='noopener';"
          "a.setAttribute('aria-label','WhatsApp');a.innerHTML='" + WA_SVG.replace("'", "\\'") + "';document.body.appendChild(a)}"
          "if(document.readyState!='loading')go();else document.addEventListener('DOMContentLoaded',go)})();")
    return ("<!-- Fahrerjobs direkt: Kopfbereich (wird vom Lader 00_KOPFBEREICH_LADER.html automatisch aus GitHub geladen) -->\n"
            '<meta name="theme-color" content="#050C17">\n'
            f'<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,{FAVICON_SVG}">\n'
            f"<style>{css}</style>\n<script>{js}</script>\n"
            '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>\n")


LADER = """<!-- Fahrerjobs direkt: Kopfbereich-Lader. EINMAL in Webador (Einstellungen > eigener Code > Kopfbereich) einfügen.
     Danach kommen alle Änderungen am Kopfbereich automatisch aus GitHub (fahrerjobs/00_KOPFBEREICH.html). -->
<script>(function(){var P='REPO',F='fahrerjobs/00_KOPFBEREICH.html';
var urls=['https://raw.githubusercontent.com/'+P+'/main/'+F+'?t='+Math.floor(Date.now()/300000),'https://cdn.jsdelivr.net/gh/'+P+'@main/'+F];
function put(h){var d=document.createElement('div');d.innerHTML=h;[].slice.call(d.childNodes).forEach(function(n){if(n.nodeName==='SCRIPT'){var s=document.createElement('script');for(var i=0;i<n.attributes.length;i++)s.setAttribute(n.attributes[i].name,n.attributes[i].value);s.text=n.text;document.head.appendChild(s)}else if(n.nodeType===1){document.head.appendChild(n)}})}
function go(i){if(i>=urls.length)return;fetch(urls[i],{cache:'no-cache'}).then(function(r){if(!r.ok)throw 0;return r.text()}).then(put).catch(function(){go(i+1)})}go(0)})();</script>
""".replace("REPO", REPO)

FILES = {
    "00_KOPFBEREICH.html": kopfbereich,
    "00_KOPFBEREICH_LADER.html": lambda: LADER,
    "01_Start.html": p_start,
    "02_Stellen.html": p_stellen,
    "03_Bewerben.html": p_bewerben,
    "04_Arbeitgeber.html": p_arbeitgeber,
    "05_Ueber-uns.html": p_ueber,
    "06_Kontakt.html": p_kontakt,
    "07_Impressum.html": p_impressum,
    "08_Datenschutz.html": p_datenschutz,
    "09_Danke.html": p_danke,
}

if __name__ == "__main__":
    for name, fn in FILES.items():
        html = fn()
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
            fh.write(html)
        print(f"{name}: {len(html.encode())} Bytes")
    sj = os.path.join(OUT, "stellen.json")
    if not os.path.exists(sj):
        with open(sj, "w", encoding="utf-8") as fh:
            fh.write("[]\n")
        print("stellen.json angelegt (leer)")
