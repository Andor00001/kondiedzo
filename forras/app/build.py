import json, re, sys
sys.path.insert(0, '/home/claude/izom/app')
from data import DATA, U

H = "font-family:'Archivo',sans-serif;font-stretch:78%;font-weight:800;text-transform:uppercase;letter-spacing:-0.01em"
LAB = "font-family:'Archivo Narrow',sans-serif;font-size:13px;font-weight:600;letter-spacing:0.14em;text-transform:uppercase"
WRAP = "max-width:1320px;margin:0 auto;padding-left:24px;padding-right:24px"
BTN = "min-height:52px;padding:0 26px;display:inline-flex;align-items:center;justify-content:center;gap:10px;font:inherit;font-weight:700;font-size:14px;letter-spacing:0.08em;text-transform:uppercase;cursor:pointer;text-decoration:none"
CARD = "background:#FBF8F3;border:1px solid #CFC7BA"

def pills(lst, v):
    return ('<div style="display:flex;flex-wrap:wrap;gap:8px"><sc-for list="{{L}}" as="V" hint-placeholder-count="4"><button type="button" onClick="{{V.pick}}" aria-pressed="{{V.pressed}}" '
            'style="min-height:44px;padding:0 16px;border:1.5px solid {{V.bd}};background:{{V.bg}};color:{{V.fg}};font:inherit;font-size:15px;font-weight:500;cursor:pointer">{{V.n}}</button></sc-for></div>').replace('L', lst, 1).replace('V', v)

def head(label, title, sub, img, alt, pos='50% 50%'):
    return f'''<section style="background:#0E0D0C;color:#ECE7DE;display:flex;flex-wrap:wrap">
<div style="flex:1 1 440px;min-width:0;box-sizing:border-box;padding:56px 32px 48px max(24px,calc((100vw - 1320px) / 2 + 24px));display:flex;flex-direction:column;justify-content:flex-end;gap:14px">
<p style="margin:0;{LAB};color:#E9A184">{label}</p><h1 style="margin:0;{H};font-size:clamp(44px,5.6vw,88px);line-height:0.92">{title}</h1><p style="margin:0;font-size:18px;line-height:1.5;max-width:46ch;color:#D8D2C8">{sub}</p></div>
<img src="{U[img]}" alt="{alt}" style="flex:1.3 1 520px;min-width:0;height:380px;object-fit:cover;object-position:{pos};display:block">
</section>'''

def sec_title(label, title, size='clamp(32px,3.6vw,52px)'):
    return f'<p style="margin:0 0 8px;{LAB};color:#9C3F20">{label}</p><h2 style="margin:0 0 28px;{H};font-size:{size};line-height:0.96">{title}</h2>'

def mini_list(lst):
    return ('<ul style="margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:12px"><sc-for list="{{' + lst + '}}" as="x" hint-placeholder-count="4">'
            '<li style="display:flex;gap:14px;align-items:center"><img src="{{x.img}}" alt="" style="width:112px;height:84px;object-fit:cover;flex:none;display:block"><div style="min-width:0">'
            '<div style="font-weight:700;font-size:16px">{{x.n}}</div><div style="font-size:14px;color:#5F5850">{{x.eqn}} · {{x.dose}}</div></div></li></sc-for></ul>')

def spots(lst):
    return ('<sc-for list="{{' + lst + '}}" as="s" hint-placeholder-count="6"><button type="button" onClick="{{s.pick}}" aria-pressed="{{s.pressed}}" aria-label="{{s.n}}" '
            'style="position:absolute;left:{{s.x}};top:{{s.y}};transform:translate(-50%,-50%);width:44px;height:44px;padding:0;border:0;background:transparent;cursor:pointer">'
            '<span style="display:block;width:16px;height:16px;margin:14px;box-sizing:border-box;border-radius:50%;background:{{s.dot}};border:3px solid {{s.bd}}"></span>'
            '<span style="position:absolute;top:50%;{{s.lpos}};transform:translateY(-50%);white-space:nowrap;padding:3px 8px;font-size:12px;font-weight:{{s.fw}};letter-spacing:0.02em;background:{{s.lb}};color:{{s.lf}}">{{s.n}}</span></button></sc-for>')

def body(img, lst, lab, alt):
    return (f'<figure style="margin:0;flex:1 1 240px;max-width:400px;min-width:0"><div style="position:relative"><img src="{U[img]}" alt="{alt}" style="display:block;width:100%;height:auto">{spots(lst)}</div>'
            f'<figcaption style="margin-top:8px;{LAB};font-size:12px;color:#5F5850">{lab}</figcaption></figure>')

CHECK = '<svg aria-hidden="true" width="22" height="22" viewBox="0 0 22 22" fill="none"><rect x="1.5" y="1.5" width="19" height="19" stroke="currentColor" stroke-width="2"></rect><path d="M6 11.5l3.4 3.4L16 8" stroke="{{x.ck}}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"></path></svg>'
FLAB = f"display:block;margin:0 0 10px;{LAB};color:#5F5850"

# ---------------- LOGIN ----------------
def feature(img, alt, tag, title, text, flip=False):
    order = 'order:2;' if flip else ''
    return f'''<div style="display:flex;flex-wrap:wrap;gap:40px;align-items:center">
<img src="{U[img]}" alt="{alt}" style="{order}flex:1.3 1 520px;min-width:0;width:100%;aspect-ratio:16 / 10;object-fit:cover;display:block">
<div style="flex:1 1 360px;min-width:0;display:flex;flex-direction:column;gap:14px"><p style="margin:0;{LAB};color:#9C3F20">{tag}</p><h2 style="margin:0;{H};font-size:clamp(34px,3.8vw,56px);line-height:0.95">{title}</h2><p style="margin:0;font-size:18px;line-height:1.55;color:#3B3530">{text}</p></div>
</div>'''

LOGIN = f'''<sc-if value="{{{{isLogin}}}}" hint-placeholder-val="{{{{@@HL@@}}}}">
<section style="position:relative;background:#0E0D0C;color:#ECE7DE;overflow:hidden">
<img src="{U['hero']}" alt="Férfi a lehúzógépen, sötét teremben, felülről eső fényben" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:75% 30%">
<div style="position:relative;{WRAP};padding-top:22px;padding-bottom:64px;min-height:780px;box-sizing:border-box;display:flex;flex-direction:column;gap:40px">
<header style="display:flex;justify-content:space-between;align-items:center;gap:16px"><strong style="{H};font-size:24px">Izomtérkép</strong><a href="#belepes" style="{LAB};color:#ECE7DE;min-height:44px;display:inline-flex;align-items:center">Belépés</a></header>
<div style="margin-top:auto;max-width:720px;display:flex;flex-direction:column;gap:22px">
<p style="margin:0;{LAB};color:#E9A184">Edzőprogram a saját termed gépeire</p>
<h1 style="margin:0;{H};font-size:clamp(44px,5.2vw,76px);line-height:0.94">A gép tudja, mit edz.<br>Mi tudjuk, melyik kell.</h1>
<p style="margin:0;font-size:19px;line-height:1.5;max-width:50ch;color:#D8D2C8">Megmutatjuk képpel, melyik gépen, hogyan, hányszor és mennyi ideig. Te pipálsz, mi a végén összesítünk.</p>
<div id="belepes" style="max-width:520px;background:#F3EFE8;color:#151311;padding:24px;display:flex;flex-direction:column;gap:14px">
<button type="button" onClick="{{{{login}}}}" style="{BTN};background:#151311;color:#F3EFE8;border:0;width:100%">Belépés Google-fiókkal</button>
<div><label for="email-be" style="{FLAB}">vagy kérj belépőlinket e-mailben</label><div style="display:flex;flex-wrap:wrap;gap:8px"><input id="email-be" type="email" autocomplete="off" placeholder="nev@pelda.hu" value="{{{{email}}}}" onChange="{{{{onEmail}}}}" style="flex:1 1 220px;min-width:0;min-height:48px;padding:0 12px;border:1.5px solid #8E877E;background:#FFFFFF;color:#151311;font:inherit;font-size:16px;box-sizing:border-box"><button type="button" onClick="{{{{login}}}}" style="{BTN};min-height:48px;background:#C4532D;color:#FFFFFF;border:0">Linket kérek</button></div></div>
<button type="button" onClick="{{{{login}}}}" style="min-height:44px;background:transparent;border:0;padding:0;text-align:left;font:inherit;font-size:15px;text-decoration:underline;color:#151311;cursor:pointer">Belépés e-mail-címmel és jelszóval</button>
<p style="margin:0;font-size:13px;color:#5F5850">Demó: bármelyik gombbal belépsz, adatot nem kér és nem küld.</p>
</div></div></div></section>
<section style="{WRAP};padding-top:96px;padding-bottom:96px;display:flex;flex-direction:column;gap:88px">
{feature('labtolo','Lábtoló gép a teremben','A lényeg','Kép a gépről, mellette a teendő.','Minden gyakorlat mellett ott a gép vagy az eszköz fotója a saját termedből. Alatta három lépésben, hogyan csináld, hányszor és mennyi ideig.')}
{feature('pin','Kéz a súlyoszlop rögzítőtüskéjén','Pipálás','Ami megvan, kipipálod.','A végén összesítünk: hány gyakorlat, hány sorozat, mennyi idő, mely izmok. A kész edzés bekerül a naptáradba.',True)}
{feature('tape','Mérőszalag és jegyzetfüzet az öltözői padon','Mérés, étkezés, cikkek','Látod, merre tartasz.','Beírod a súlyod és a körméreteid, mi grafikont rajzolunk belőle. Mellé kiszámoljuk, mennyi fehérje kell, és érthetően megírjuk, miért.')}
</section>
<section style="background:#C4532D;color:#FFFFFF"><div style="{WRAP};padding-top:72px;padding-bottom:72px;display:flex;flex-wrap:wrap;gap:32px 64px;align-items:center"><h2 style="margin:0;flex:1 1 420px;{H};font-size:clamp(40px,4.6vw,68px);line-height:0.94">Nem az edződ helyett. Mellette.</h2><p style="margin:0;flex:1 1 420px;font-size:19px;line-height:1.55">Az Izomtérkép nem személyi edző. Ha van edződ, mutasd meg neki a tervet, és ő a te mozgásodhoz igazítja. Ha nincs, akkor sem maradsz magadra a gépek között.</p></div></section>
<section style="{WRAP};padding-top:88px;padding-bottom:88px;display:flex;flex-wrap:wrap;gap:40px;align-items:center">
<img src="{U['gym1']}" alt="Edzőterem nagy ablakokkal (illusztráció)" style="flex:1.2 1 480px;min-width:0;width:100%;aspect-ratio:16 / 9;object-fit:cover;display:block">
<div style="flex:1 1 380px;display:flex;flex-direction:column;gap:16px"><p style="margin:0;{LAB};color:#9C3F20">Termek</p><h2 style="margin:0;{H};font-size:clamp(34px,3.8vw,56px);line-height:0.95">Máshol edzel? Váltasz, és az ottani gépekből kapod a tervet.</h2><p style="margin:0;font-size:18px;line-height:1.55;color:#3B3530">Az első terem az Oxygen Wellness Naphegy. A többi most csatlakozik: minden terem maga tölti fel a gépeit és az eszközeit, a labdától a lábtolóig.</p><a href="#belepes" style="{BTN};align-self:flex-start;background:#151311;color:#F3EFE8">Belépek és kipróbálom</a></div>
</section>
</sc-if>'''

# ---------------- NAV ----------------
NAV = f'''<header style="background:#0E0D0C;color:#ECE7DE"><div style="{WRAP};padding-top:8px;padding-bottom:8px;display:flex;flex-wrap:wrap;align-items:center;gap:6px 24px">
<strong style="{H};font-size:22px">Izomtérkép</strong>
<nav aria-label="Fő" style="display:flex;flex-wrap:wrap;gap:2px;flex:1 1 auto"><sc-for list="{{{{tabs}}}}" as="t" hint-placeholder-count="7"><button type="button" onClick="{{{{t.go}}}}" aria-current="{{{{t.cur}}}}" style="min-height:44px;padding:0 14px;background:transparent;border:0;border-bottom:3px solid {{{{t.bd}}}};color:{{{{t.fg}}}};font:inherit;font-size:14px;font-weight:600;letter-spacing:0.08em;text-transform:uppercase;cursor:pointer">{{{{t.n}}}}</button></sc-for></nav>
<button type="button" onClick="{{{{goTermek}}}}" style="min-height:44px;padding:0 14px;background:transparent;border:1px solid #6B645C;color:#ECE7DE;font:inherit;font-size:14px;cursor:pointer">{{{{gymName}}}} · váltás</button>
<button type="button" onClick="{{{{logout}}}}" style="min-height:44px;padding:0 8px;background:transparent;border:0;color:#BDB6AB;font:inherit;font-size:14px;text-decoration:underline;cursor:pointer">Kilépés</button>
</div></header>'''

# ---------------- TERV ----------------
TERV = f'''<sc-if value="{{{{isTerv}}}}" hint-placeholder-val="{{{{@@HT@@}}}}">
<section style="{WRAP};padding-top:64px;padding-bottom:88px">
<p style="margin:0 0 10px;{LAB};color:#9C3F20">Személyre szabás · {{{{gymName}}}}</p>
<h1 style="margin:0 0 40px;{H};font-size:clamp(44px,5.6vw,88px);line-height:0.92">Bökj rá, mit edzenél.</h1>
<div style="display:flex;flex-wrap:wrap;gap:56px;align-items:flex-start">
<div style="flex:1.2 1 520px;min-width:0;display:flex;flex-wrap:wrap;gap:16px;justify-content:center">{body('bodyf','spotsF','Elölről','Sportoló teste elölről, rajta kattintható izompontok')}{body('bodyb','spotsB','Hátulról','Sportoló teste hátulról, rajta kattintható izompontok')}</div>
<div style="flex:1 1 420px;min-width:0;display:flex;flex-direction:column;gap:28px">
<div><p style="{FLAB}">1 · Melyik izmokat edzed? <span style="color:#151311">({{{{count}}}})</span></p>{pills('muscles','m')}</div>
<div><p style="{FLAB}">2 · Mi a célod?</p>{pills('goals','g')}</div>
<div><p style="{FLAB}">3 · Hetente hányszor jössz?</p>{pills('dayOpts','d')}</div>
<div><p style="{FLAB}">4 · Van, amire figyeljünk?</p>{pills('flagOpts','f')}<p style="margin:10px 0 0;font-size:13px;line-height:1.5;color:#5F5850">Ha bejelölöd, az érintett gyakorlatoknál figyelmeztetést kapsz. Egészségadatot csak a hozzájárulásoddal tárolunk. Tartós panasznál orvos vagy gyógytornász dönt, nem mi.</p></div>
<button type="button" onClick="{{{{goMa}}}}" style="{BTN};align-self:flex-start;background:#C4532D;color:#FFFFFF;border:0">Mutasd a mai edzésem</button>
</div></div></section>
</sc-if>'''

# ---------------- MA ----------------
MA = f'''<sc-if value="{{{{isMa}}}}" hint-placeholder-val="{{{{@@HM@@}}}}">
<section style="background:#0E0D0C;color:#ECE7DE"><div style="{WRAP};padding-top:56px;padding-bottom:44px;display:flex;flex-wrap:wrap;gap:32px 56px;align-items:flex-end;justify-content:space-between">
<div style="flex:1 1 480px;min-width:0"><p style="margin:0 0 12px;{LAB};color:#E9A184">Hétfő, december 14. · {{{{gymName}}}}</p><h1 style="margin:0;{H};font-size:clamp(48px,6vw,96px);line-height:0.9">Mai edzés</h1><p style="margin:14px 0 0;font-size:20px;color:#D8D2C8">{{{{focusToday}}}}</p></div>
<div style="flex:0 1 380px;min-width:240px"><p style="margin:0 0 10px;{LAB}">{{{{doneTxt}}}}</p><div style="height:10px;background:#2E2A27"><div style="height:100%;width:{{{{pctW}}}};background:#C4532D"></div></div><p style="margin:10px 0 0;font-size:14px;color:#BDB6AB">{{{{timeTxt}}}}</p></div>
</div></section>
<section style="{WRAP};padding-top:40px;padding-bottom:88px;display:flex;flex-direction:column;gap:24px">
<p style="margin:0;font-size:15px;line-height:1.5;color:#5F5850;max-width:80ch">Nem az edződ helyett: ha van személyi edződ, mutasd meg neki a tervet, és ő a te mozgásodhoz igazítja.</p>
<sc-if value="{{{{noPlan}}}}" hint-placeholder-val="{{{{false}}}}"><div style="padding:32px;border:1.5px dashed #8E877E"><p style="margin:0 0 16px;font-size:18px">Még nincs kijelölt izomcsoport, ezért terv sincs.</p><button type="button" onClick="{{{{goTerv}}}}" style="{BTN};background:#151311;color:#F3EFE8;border:0">Összeállítom a tervem</button></div></sc-if>
<sc-for list="{{{{today}}}}" as="x" hint-placeholder-count="5">
<article style="display:flex;flex-wrap:wrap;{CARD}">
<div style="flex:1 1 440px;min-width:0;position:relative;background:#0E0D0C"><img src="{{{{x.img}}}}" alt="{{{{x.alt}}}}" style="display:block;width:100%;height:100%;object-fit:cover"><span style="position:absolute;left:16px;top:16px;background:#F3EFE8;color:#151311;padding:6px 10px;{LAB};font-size:12px">{{{{x.kind}}}} · {{{{x.eqn}}}}</span></div>
<div style="flex:1.2 1 440px;min-width:0;box-sizing:border-box;padding:28px 32px;display:flex;flex-direction:column;gap:16px">
<div style="display:flex;flex-wrap:wrap;gap:6px 16px;align-items:baseline"><span style="{LAB};color:#9C3F20">{{{{x.num}}}}</span><span style="{LAB};color:#5F5850">{{{{x.musc}}}}</span></div>
<h2 style="margin:0;{H};font-size:clamp(28px,2.8vw,40px);line-height:0.98">{{{{x.n}}}}</h2>
<div style="display:flex;flex-wrap:wrap;gap:12px 20px"><sc-for list="{{{{x.stats}}}}" as="st" hint-placeholder-count="3"><div style="flex:1 1 120px;border-top:2px solid #151311;padding-top:8px"><div style="{LAB};font-size:12px;color:#5F5850">{{{{st.l}}}}</div><div style="{H};font-size:26px;line-height:1.1;margin-top:2px">{{{{st.v}}}}</div></div></sc-for></div>
<div><p style="margin:0 0 6px;{LAB};font-size:12px;color:#5F5850">Hogyan csináld</p><ol style="margin:0;padding-left:20px;display:flex;flex-direction:column;gap:6px;font-size:16px;line-height:1.5"><sc-for list="{{{{x.how}}}}" as="h" hint-placeholder-count="3"><li>{{{{h.t}}}}</li></sc-for></ol></div>
<sc-if value="{{{{x.hasCau}}}}" hint-placeholder-val="{{{{false}}}}"><p style="margin:0;padding:10px 12px;background:#F0DDD2;font-size:15px;line-height:1.45"><strong>Figyelj:</strong> {{{{x.cau}}}}</p></sc-if>
<sc-if value="{{{{x.hasMk}}}}" hint-placeholder-val="{{{{false}}}}"><div style="padding:12px;border:1.5px dashed #8E877E"><p style="margin:0 0 4px;{LAB};font-size:12px;color:#5F5850">A gyártó tájékoztatója · jóváhagyva</p><p style="margin:0;font-size:15px;line-height:1.45">{{{{x.mk}}}}</p></div></sc-if>
<button type="button" onClick="{{{{x.pick}}}}" aria-pressed="{{{{x.pressed}}}}" style="{BTN};margin-top:auto;align-self:flex-start;background:{{{{x.bbg}}}};color:{{{{x.bfg}}}};border:2px solid #151311">{CHECK}{{{{x.btn}}}}</button>
</div></article>
</sc-for>
<sc-if value="{{{{hasPlan}}}}" hint-placeholder-val="{{{{true}}}}">
<section style="margin-top:32px;background:#151311;color:#ECE7DE;padding:40px">
<p style="margin:0 0 8px;{LAB};color:#E9A184">A végén összesítünk</p><h2 style="margin:0 0 28px;{H};font-size:clamp(36px,4vw,60px);line-height:0.95">Összesítés</h2>
<div style="display:flex;flex-wrap:wrap;gap:24px 40px"><sc-for list="{{{{sum}}}}" as="k" hint-placeholder-count="3"><div style="flex:1 1 180px;border-top:2px solid #ECE7DE;padding-top:10px"><div style="{LAB};font-size:12px;color:#BDB6AB">{{{{k.l}}}}</div><div style="{H};font-size:44px;line-height:1.05">{{{{k.v}}}}</div></div></sc-for></div>
<p style="margin:28px 0 0;font-size:17px;line-height:1.5"><span style="{LAB};font-size:12px;color:#BDB6AB;display:block;margin-bottom:4px">Megmozgatott izmok</span>{{{{muscTxt}}}}</p>
<sc-if value="{{{{notFinished}}}}" hint-placeholder-val="{{{{true}}}}"><button type="button" onClick="{{{{finish}}}}" style="{BTN};margin-top:28px;background:#C4532D;color:#FFFFFF;border:0">Lezárom a mai edzést</button></sc-if>
<sc-if value="{{{{isFinished}}}}" hint-placeholder-val="{{{{false}}}}"><div style="margin-top:28px;display:flex;flex-wrap:wrap;gap:16px;align-items:center"><p style="margin:0;font-size:18px;font-weight:700">Lezárva. Bekerült a naptáradba.</p><button type="button" onClick="{{{{goNaptar}}}}" style="{BTN};background:transparent;color:#ECE7DE;border:2px solid #ECE7DE">Megnézem a naptárban</button></div></sc-if>
</section>
</sc-if>
</section>
</sc-if>'''

# ---------------- NAPTÁR ----------------
WDAYS = ''.join(f'<div style="{LAB};font-size:12px;color:#5F5850;padding:0 2px 4px">{d}</div>' for d in ['H','K','Sze','Cs','P','Szo','V'])
def legend_box(style, text):
    return f'<span style="display:inline-flex;align-items:center;gap:8px;font-size:14px"><span aria-hidden="true" style="width:18px;height:18px;box-sizing:border-box;{style}"></span>{text}</span>'
NAPTAR = f'''<sc-if value="{{{{isNaptar}}}}" hint-placeholder-val="{{{{@@HN@@}}}}">
{head('Naptár · {{gymName}}','{{calTitle}}','Napra, hétre és hónapra előre látod, mikor mit edzel. Koppints egy napra a részletekért.','hands','Krétás kezek a kábelgép kötélfogantyúján','50% 40%')}
<section style="{WRAP};padding-top:40px;padding-bottom:88px;display:flex;flex-direction:column;gap:32px">
<div style="display:flex;flex-wrap:wrap;gap:16px 40px;align-items:center;justify-content:space-between">{pills('views','v')}
<div style="display:flex;flex-wrap:wrap;gap:8px 20px">{legend_box('background:#151311','Kész')}{legend_box('background:#C4532D','Ma')}{legend_box('background:#FBF8F3;border:1.5px solid #151311','Tervezve')}{legend_box('border:1.5px dashed #8E877E','Kimaradt')}</div></div>
<sc-if value="{{{{isHo}}}}" hint-placeholder-val="{{{{true}}}}">
<div style="display:flex;flex-wrap:wrap;gap:40px;align-items:flex-start">
<div style="flex:1.5 1 520px;min-width:0">
<div style="display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px">{WDAYS}
<sc-for list="{{{{cells}}}}" as="c" hint-placeholder-count="35"><sc-if value="{{{{c.blank}}}}" hint-placeholder-val="{{{{false}}}}"><div aria-hidden="true"></div></sc-if><sc-if value="{{{{c.isDay}}}}" hint-placeholder-val="{{{{true}}}}"><button type="button" onClick="{{{{c.pick}}}}" aria-pressed="{{{{c.pressed}}}}" aria-label="{{{{c.aria}}}}" style="min-height:92px;min-width:0;padding:8px;display:flex;flex-direction:column;justify-content:space-between;align-items:flex-start;text-align:left;background:{{{{c.bg}}}};color:{{{{c.fg}}}};border:1.5px {{{{c.bs}}}} {{{{c.bd}}}};box-shadow:{{{{c.sh}}}};font:inherit;cursor:pointer"><span style="{H};font-size:26px;line-height:1">{{{{c.d}}}}</span><span style="{LAB};font-size:11px;letter-spacing:0.06em">{{{{c.tag}}}} {{{{c.sub}}}}</span></button></sc-if></sc-for>
</div>
<p style="margin:14px 0 0;font-size:14px;line-height:1.5;color:#5F5850">{{{{legA}}}}<sc-if value="{{{{hasB}}}}" hint-placeholder-val="{{{{true}}}}"> · {{{{legB}}}}</sc-if>. A december 14. előtti napok mintaadatok.</p>
</div>
<div style="flex:1 1 380px;min-width:0;{CARD};box-sizing:border-box;padding:28px;display:flex;flex-direction:column;gap:16px">
<div><p style="margin:0 0 6px;{LAB};color:#9C3F20">{{{{selStatus}}}}</p><h2 style="margin:0;{H};font-size:32px;line-height:1">{{{{selTitle}}}}</h2></div>
<sc-if value="{{{{selHas}}}}" hint-placeholder-val="{{{{true}}}}">{mini_list('selItems')}</sc-if>
<sc-if value="{{{{selRest}}}}" hint-placeholder-val="{{{{false}}}}"><p style="margin:0;font-size:16px;line-height:1.5;color:#5F5850">Pihenőnap. Egy séta belefér, a gépek megvárnak.</p></sc-if>
</div></div>
</sc-if>
<sc-if value="{{{{isHet}}}}" hint-placeholder-val="{{{{false}}}}">
<div style="display:flex;flex-wrap:wrap;gap:16px"><sc-for list="{{{{week}}}}" as="w" hint-placeholder-count="7"><div style="flex:1 1 340px;min-width:0;box-sizing:border-box;padding:22px;border:1px solid #CFC7BA;background:{{{{w.bg}}}};display:flex;flex-direction:column;gap:14px">
<div style="display:flex;justify-content:space-between;gap:12px;align-items:baseline"><h2 style="margin:0;{H};font-size:26px">{{{{w.name}}}}</h2><span style="{LAB};font-size:12px;color:#5F5850">{{{{w.date}}}} · {{{{w.st}}}}</span></div>
<p style="margin:0;font-size:15px;color:#5F5850">{{{{w.focus}}}}</p>
<sc-if value="{{{{w.has}}}}" hint-placeholder-val="{{{{true}}}}">{mini_list('w.items')}</sc-if>
</div></sc-for></div>
</sc-if>
<div style="display:flex;flex-wrap:wrap;gap:24px 40px"><sc-for list="{{{{calStats}}}}" as="k" hint-placeholder-count="3"><div style="flex:1 1 180px;border-top:2px solid #151311;padding-top:10px"><div style="{LAB};font-size:12px;color:#5F5850">{{{{k.l}}}} {{{{monthIn}}}}</div><div style="{H};font-size:52px;line-height:1.05">{{{{k.v}}}}</div></div></sc-for></div>
<div>{sec_title('Havi bontás','Négy hét, négy lépcső')}<div style="display:flex;flex-wrap:wrap;gap:16px"><sc-for list="{{{{ramp}}}}" as="r" hint-placeholder-count="4"><div style="flex:1 1 240px;border-top:3px solid #C4532D;padding-top:12px"><strong style="{LAB}">{{{{r.w}}}}</strong><p style="margin:6px 0 0;font-size:16px;line-height:1.5">{{{{r.t}}}}</p></div></sc-for></div></div>
</section>
</sc-if>'''

# ---------------- MÉRÉS ----------------
dots = ''.join(f'<circle cx="{{{{wp.p{i}.x}}}}" cy="{{{{wp.p{i}.y}}}}" r="{6 if i==7 else 5}" fill="{"#C4532D" if i==7 else "#151311"}" stroke="#FBF8F3" stroke-width="2"><title>{{{{wp.p{i}.t}}}}</title></circle>' for i in range(8))
CHART_W = f'''<svg viewBox="0 0 640 250" role="img" aria-label="Testsúly az elmúlt nyolc hétben, vonaldiagram" style="width:100%;height:auto;display:block;font-family:'Archivo',sans-serif">
<line x1="48" y1="20" x2="616" y2="20" stroke="#E2DBCF" stroke-width="1"></line><line x1="48" y1="115" x2="616" y2="115" stroke="#E2DBCF" stroke-width="1"></line><line x1="48" y1="210" x2="616" y2="210" stroke="#8E877E" stroke-width="1"></line>
<text x="40" y="24" text-anchor="end" font-size="12" fill="#5F5850">{{{{wHi}}}}</text><text x="40" y="214" text-anchor="end" font-size="12" fill="#5F5850">{{{{wLo}}}}</text>
<polyline points="{{{{wPts}}}}" fill="none" stroke="#151311" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"></polyline>{dots}
<text x="616" y="{{{{wLastY}}}}" text-anchor="end" font-size="15" font-weight="700" fill="#151311">{{{{wLast}}}}</text>
<text x="48" y="236" font-size="12" fill="#5F5850">7 hete</text><text x="291" y="236" text-anchor="middle" font-size="12" fill="#5F5850">4 hete</text><text x="616" y="236" text-anchor="end" font-size="12" fill="#5F5850">most</text></svg>'''
def chart_card(title, note, inner):
    return f'<div style="flex:1 1 480px;min-width:0;box-sizing:border-box;{CARD};padding:24px;display:flex;flex-direction:column;gap:16px"><div><h3 style="margin:0;{H};font-size:24px">{title}</h3><p style="margin:4px 0 0;font-size:14px;color:#5F5850">{note}</p></div>{inner}</div>'
BMI_SEG = ''.join(f'<div style="flex:{w} 1 0;min-width:0"><div style="height:12px;background:{c}"></div><div style="margin-top:6px;font-size:12px;line-height:1.3;color:#5F5850">{t}</div></div>' for w, c, t in [(14,'#DCD5C9','sovány<br>18,5 alatt'),(26,'#C2BAAD','normál<br>18,5–25'),(20,'#A39B8F','túlsúly<br>25–30'),(40,'#857D72','elhízás<br>30 fölött')])
MERES = f'''<sc-if value="{{{{isMeres}}}}" hint-placeholder-val="{{{{@@HE@@}}}}">
{head('Mérés','A számaid, egy helyen','Írd be, amit mértél. A grafikonok rögtön frissülnek, és az étkezési számaidat is ebből számoljuk.','tape','Mérőszalag és jegyzetfüzet az öltözői padon')}
<section style="{WRAP};padding-top:48px;padding-bottom:88px;display:flex;flex-direction:column;gap:40px">
<div>{sec_title('Testi adatok','Mit mértél ma?')}
<div style="display:flex;flex-wrap:wrap;gap:16px"><sc-for list="{{{{fields}}}}" as="f" hint-placeholder-count="6"><div style="flex:1 1 150px;min-width:0"><label for="{{{{f.id}}}}" style="{FLAB}">{{{{f.l}}}} ({{{{f.u}}}})</label><input id="{{{{f.id}}}}" type="text" inputmode="decimal" value="{{{{f.v}}}}" onChange="{{{{f.on}}}}" style="width:100%;box-sizing:border-box;min-height:56px;padding:0 14px;border:1.5px solid #8E877E;background:#FFFFFF;color:#151311;{H};font-size:28px"></div></sc-for></div>
<p style="margin:12px 0 0;font-size:13px;color:#5F5850">Ezek egészségadatok: csak a hozzájárulásoddal tároljuk, és bármikor törölheted.</p></div>
<div style="display:flex;flex-wrap:wrap;gap:24px 40px"><sc-for list="{{{{tiles}}}}" as="k" hint-placeholder-count="3"><div style="flex:1 1 260px;border-top:2px solid #151311;padding-top:10px"><div style="{LAB};font-size:12px;color:#5F5850">{{{{k.l}}}}</div><div style="{H};font-size:56px;line-height:1.05">{{{{k.v}}}}</div><p style="margin:6px 0 0;font-size:14px;line-height:1.45;color:#5F5850">{{{{k.t}}}}</p></div></sc-for></div>
<div style="display:flex;flex-wrap:wrap;gap:24px">
{chart_card('Testsúly, 8 hét','Kilogramm. A korábbi hetek mintaadatok, az utolsó pont a mostani súlyod.', CHART_W)}
{chart_card('Körméretek','Centiméter, 8 hete és most.', f"""<div style="display:flex;gap:20px;font-size:13px;color:#5F5850"><span style="display:inline-flex;align-items:center;gap:6px"><span aria-hidden="true" style="width:14px;height:8px;background:#8E877E"></span>8 hete (minta)</span><span style="display:inline-flex;align-items:center;gap:6px"><span aria-hidden="true" style="width:14px;height:8px;background:#151311"></span>most</span></div>
<div style="display:flex;flex-direction:column;gap:16px"><sc-for list="{{{{circ}}}}" as="c" hint-placeholder-count="4"><div><div style="display:flex;justify-content:space-between;gap:12px;font-size:15px;margin-bottom:6px"><strong>{{{{c.n}}}}</strong><span style="color:#5F5850">{{{{c.a}}}} → <strong style="color:#151311">{{{{c.b}}}}</strong> · {{{{c.diff}}}}</span></div><div style="display:flex;flex-direction:column;gap:2px"><div title="{{{{c.a}}}}" style="height:8px;width:{{{{c.wa}}}};background:#8E877E;border-radius:0 4px 4px 0"></div><div title="{{{{c.b}}}}" style="height:8px;width:{{{{c.wb}}}};background:#151311;border-radius:0 4px 4px 0"></div></div></div></sc-for></div>""")}
{chart_card('Edzések hetente','Darab. A korábbi hetek mintaadatok, az utolsó oszlop ez a hét.', f"""<div role="img" aria-label="Edzések száma hetente, oszlopdiagram" style="display:flex;align-items:flex-end;gap:10px;height:200px;border-bottom:1px solid #8E877E"><sc-for list="{{{{tBars}}}}" as="b" hint-placeholder-count="8"><div title="{{{{b.tt}}}}" style="flex:1 1 0;min-width:0;height:100%;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:6px"><span style="font-size:14px;font-weight:700">{{{{b.v}}}}</span><div style="width:100%;max-width:44px;height:{{{{b.h}}}};background:{{{{b.bg}}}};border-radius:4px 4px 0 0"></div></div></sc-for></div>
<div style="display:flex;gap:10px"><sc-for list="{{{{tBars}}}}" as="b" hint-placeholder-count="8"><span style="flex:1 1 0;min-width:0;text-align:center;font-size:12px;color:#5F5850">{{{{b.l}}}}</span></sc-for></div><p style="margin:0;font-size:12px;color:#5F5850">A számok azt jelzik, hány héttel ezelőtt.</p>""")}
{chart_card('Melyik izom mennyi munkát kap','Sorozat ezen a héten, a terved alapján.', f"""<sc-if value="{{{{hasLoad}}}}" hint-placeholder-val="{{{{true}}}}"><div style="display:flex;flex-direction:column;gap:14px"><sc-for list="{{{{loadRows}}}}" as="l" hint-placeholder-count="4"><div><div style="display:flex;justify-content:space-between;gap:12px;font-size:15px;margin-bottom:6px"><strong>{{{{l.n}}}}</strong><span>{{{{l.v}}}}</span></div><div title="{{{{l.v}}}}" style="height:10px;width:{{{{l.w}}}};min-width:4px;background:#151311;border-radius:0 4px 4px 0"></div></div></sc-for></div></sc-if>""")}
</div>
<div style="{CARD};padding:24px"><h3 style="margin:0 0 4px;{H};font-size:24px">Hol áll a BMI-d?</h3><p style="margin:0 0 28px;font-size:14px;color:#5F5850">Testtömegindex: a súly és a magasság aránya. Tájékoztató érték, nem diagnózis.</p>
<div style="position:relative"><sc-if value="{{{{hasBmi}}}}" hint-placeholder-val="{{{{true}}}}"><div aria-hidden="true" style="position:absolute;left:{{{{bmiPos}}}};top:-22px;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center"><span style="font-size:14px;font-weight:700">{{{{bmiTxt}}}}</span><span style="width:3px;height:22px;background:#C4532D"></span></div></sc-if><div style="display:flex;gap:2px">{BMI_SEG}</div></div></div>
</section>
</sc-if>'''

# ---------------- ÉTKEZÉS ----------------
PLATE = ''.join(f'<div style="flex:1 1 220px;border-top:2px solid #151311;padding-top:10px"><div style="{H};font-size:24px">{a}</div><p style="margin:6px 0 0;font-size:16px;line-height:1.5">{b}</p></div>' for a, b in [
 ('1–2 tenyérnyi','fehérje: hús, hal, tojás, túró vagy hüvelyes.'),('1–2 ökölnyi','zöldség. Ebből ritkán van túl sok.'),('1–2 maréknyi','köret: rizs, burgonya, tészta, kenyér.'),('1–2 hüvelykujjnyi','zsiradék: olaj, vaj, olajos magvak.')])
ETKEZES = f'''<sc-if value="{{{{isEtkezes}}}}" hint-placeholder-val="{{{{@@HF@@}}}}">
{head('Étkezés','Amit a tányérra teszel','A terved mellé: mennyi fehérje, mennyi energia, mikor, miből. Számolgatás nélkül is működik.','food1','Ebéd felülről: grillezett csirkemell rizzsel és párolt zöldséggel','80% 50%')}
<section style="{WRAP};padding-top:48px;padding-bottom:88px;display:flex;flex-direction:column;gap:56px">
<div><p style="{FLAB}">A célod</p>{pills('goals','g')}<p style="margin:20px 0 0;font-size:20px;line-height:1.5;max-width:64ch">{{{{foodLead}}}}</p></div>
<div style="display:flex;flex-wrap:wrap;gap:24px 40px"><sc-for list="{{{{foodTiles}}}}" as="k" hint-placeholder-count="4"><div style="flex:1 1 250px;border-top:2px solid #151311;padding-top:10px"><div style="{LAB};font-size:12px;color:#5F5850">{{{{k.l}}}}</div><div style="{H};font-size:40px;line-height:1.08">{{{{k.v}}}}</div><p style="margin:6px 0 0;font-size:15px;line-height:1.45;color:#3B3530">{{{{k.t}}}}</p></div></sc-for></div>
<div>{sec_title('Mérleg nélkül','Egy tányér, kézzel mérve')}<div style="display:flex;flex-wrap:wrap;gap:24px 32px">{PLATE}</div><p style="margin:16px 0 0;font-size:15px;color:#5F5850">Kisebb testalkatnál egy, nagyobbnál két adag étkezésenként. A saját kezed a mérce, ezért mindenkinél arányos.</p></div>
<div>{sec_title('Egy minta nap','Így néz ki a gyakorlatban')}
<div style="display:flex;flex-wrap:wrap;gap:32px;align-items:stretch">
<img src="{U['food2']}" alt="Reggeli felülről: túró zabpehellyel és almával, főtt tojás, kávé" style="flex:1 1 440px;min-width:0;width:100%;min-height:360px;object-fit:cover;display:block">
<ol style="flex:1 1 440px;min-width:0;margin:0;padding:0;list-style:none;display:flex;flex-direction:column"><sc-for list="{{{{meals}}}}" as="m" hint-placeholder-count="4"><li style="padding:18px 0;border-bottom:1px solid #CFC7BA;display:flex;flex-direction:column;gap:4px"><span style="{LAB};font-size:12px;color:#9C3F20">{{{{m.w}}}}</span><span style="font-size:19px;font-weight:700;line-height:1.35">{{{{m.n}}}}</span><span style="font-size:15px;color:#5F5850">{{{{m.p}}}}</span></li></sc-for></ol>
</div><p style="margin:14px 0 0;font-size:14px;color:#5F5850">A fehérjeértékek kerekített közelítések, átlagos adagokkal. Nem eszel húst? Túró, tojás, hüvelyesek és tofu ugyanúgy megteszik.</p></div>
<div style="display:flex;flex-wrap:wrap;gap:32px;align-items:center">
<div style="flex:1 1 400px;min-width:0">{sec_title('Időzítés','Edzés előtt és után')}<p style="margin:0 0 12px;font-size:18px;line-height:1.55"><strong>Előtte egy-két órával:</strong> valami könnyű, szénhidráttal és kevés fehérjével. Például joghurt banánnal vagy egy szendvics.</p><p style="margin:0 0 12px;font-size:18px;line-height:1.55"><strong>Utána pár órán belül:</strong> egy rendes étkezés fehérjével.</p><p style="margin:0;font-size:16px;line-height:1.5;color:#5F5850">Nem kell stopperrel rohanni a turmixért. A napi összeg számít, nem a percek.</p></div>
<img src="{U['food3']}" alt="Vacsora: rántotta teljes kiőrlésű kenyérrel, paradicsommal és paprikával" style="flex:1.2 1 480px;min-width:0;width:100%;aspect-ratio:16 / 9;object-fit:cover;display:block">
</div>
<div>{sec_title('Kiegészítők','Őszintén: mi éri meg?')}
<ul style="margin:0;padding:0;list-style:none"><sc-for list="{{{{supps}}}}" as="p" hint-placeholder-count="5"><li style="padding:18px 0;border-bottom:1px solid #CFC7BA;display:flex;flex-wrap:wrap;gap:10px 24px;align-items:center"><strong style="flex:0 0 260px;{H};font-size:24px">{{{{p.n}}}}</strong><span style="flex:none;min-width:92px;box-sizing:border-box;text-align:center;padding:6px 10px;{LAB};font-size:12px;background:{{{{p.vbg}}}};color:{{{{p.vfg}}}};border:{{{{p.vbd}}}}">{{{{p.v}}}}</span><span style="flex:1 1 320px;font-size:16px;line-height:1.5">{{{{p.t}}}}</span></li></sc-for></ul></div>
<sc-if value="{{{{fatNote}}}}" hint-placeholder-val="{{{{false}}}}"><div style="border:2px solid #151311;padding:28px;display:flex;flex-wrap:wrap;gap:16px 40px;align-items:center"><h3 style="margin:0;flex:1 1 300px;{H};font-size:32px;line-height:1">Honnan megy le a zsír?</h3><p style="margin:0;flex:2 1 420px;font-size:17px;line-height:1.55">Egy testrészről célzottan nem lehet zsírt égetni. A hasgép az izmot erősíti, a zsír az egész testről megy le, étrenddel és mozgással.</p></div></sc-if>
<p style="margin:0;font-size:14px;line-height:1.6;color:#5F5850;max-width:90ch">Betegség, gyógyszerszedés, várandósság vagy 18 év alatti életkor esetén előbb orvossal vagy dietetikussal beszélj. Az itt látható számok általános tájékoztatók. Forrás: a Nemzetközi Sporttáplálkozási Társaság (ISSN) állásfoglalásai a fehérjéről és a kreatinról.</p>
</section>
</sc-if>'''

# ---------------- CIKKEK ----------------
CIKKEK = f'''<sc-if value="{{{{isCikkek}}}}" hint-placeholder-val="{{{{@@HC@@}}}}">
<sc-if value="{{{{isArtList}}}}" hint-placeholder-val="{{{{true}}}}">
<section style="{WRAP};padding-top:56px;padding-bottom:88px;display:flex;flex-direction:column;gap:40px">
<div style="display:flex;flex-wrap:wrap;gap:20px 40px;align-items:flex-end;justify-content:space-between"><div><p style="margin:0 0 10px;{LAB};color:#9C3F20">Izomépítés és fogyás, érthetően</p><h1 style="margin:0;{H};font-size:clamp(44px,5.6vw,88px);line-height:0.92">Cikkek</h1></div>{pills('cats','c')}</div>
<article style="display:flex;flex-wrap:wrap;background:#151311;color:#ECE7DE"><img src="{{{{lead.img}}}}" alt="{{{{lead.alt}}}}" style="flex:1.4 1 520px;min-width:0;width:100%;height:520px;object-fit:cover;display:block"><div style="flex:1 1 400px;min-width:0;box-sizing:border-box;padding:40px;display:flex;flex-direction:column;justify-content:flex-end;gap:16px"><p style="margin:0;{LAB};color:#E9A184">{{{{lead.catN}}}} · {{{{lead.min}}}}</p><h2 style="margin:0;{H};font-size:clamp(36px,4vw,60px);line-height:0.95">{{{{lead.t}}}}</h2><p style="margin:0;font-size:19px;line-height:1.5;color:#D8D2C8">{{{{lead.lead}}}}</p><button type="button" onClick="{{{{lead.open}}}}" style="{BTN};align-self:flex-start;background:#C4532D;color:#FFFFFF;border:0">Elolvasom</button></div></article>
<div style="display:flex;flex-wrap:wrap;gap:32px"><sc-for list="{{{{restArts}}}}" as="a" hint-placeholder-count="3"><article style="flex:1 1 340px;min-width:0;display:flex;flex-direction:column;gap:14px"><img src="{{{{a.img}}}}" alt="{{{{a.alt}}}}" style="width:100%;aspect-ratio:4 / 3;object-fit:cover;display:block"><p style="margin:0;{LAB};font-size:12px;color:#9C3F20">{{{{a.catN}}}} · {{{{a.min}}}}</p><h2 style="margin:0;{H};font-size:30px;line-height:1">{{{{a.t}}}}</h2><p style="margin:0;font-size:17px;line-height:1.5;color:#3B3530">{{{{a.lead}}}}</p><button type="button" onClick="{{{{a.open}}}}" style="min-height:44px;align-self:flex-start;background:transparent;border:0;border-bottom:2px solid #151311;padding:0;font:inherit;font-weight:700;font-size:14px;letter-spacing:0.08em;text-transform:uppercase;color:#151311;cursor:pointer">Elolvasom</button></article></sc-for></div>
</section>
</sc-if>
<sc-if value="{{{{isArt}}}}" hint-placeholder-val="{{{{false}}}}">
<article>
<img src="{{{{art.img}}}}" alt="{{{{art.alt}}}}" style="display:block;width:100%;height:520px;object-fit:cover">
<div style="max-width:760px;margin:0 auto;padding:48px 24px 88px;display:flex;flex-direction:column;gap:20px">
<button type="button" onClick="{{{{artBack}}}}" style="min-height:44px;align-self:flex-start;background:transparent;border:0;padding:0;font:inherit;font-size:15px;text-decoration:underline;color:#151311;cursor:pointer">← Vissza a cikkekhez</button>
<p style="margin:0;{LAB};color:#9C3F20">{{{{art.catN}}}} · {{{{art.min}}}} · Minta cikk · [SZERZŐ NEVE]</p>
<h1 style="margin:0;{H};font-size:clamp(40px,5vw,72px);line-height:0.94">{{{{art.t}}}}</h1>
<p style="margin:0;font-size:24px;line-height:1.4;font-weight:600">{{{{art.lead}}}}</p>
<sc-for list="{{{{art.body}}}}" as="p" hint-placeholder-count="4"><p style="margin:0;font-size:19px;line-height:1.65">{{{{p.t}}}}</p></sc-for>
<div style="margin-top:16px;padding-top:24px;border-top:2px solid #151311;display:flex;flex-wrap:wrap;gap:12px"><button type="button" onClick="{{{{goEtkezes}}}}" style="{BTN};background:#151311;color:#F3EFE8;border:0">Az én számaim az Étkezés fülön</button><button type="button" onClick="{{{{goMeres}}}}" style="{BTN};background:transparent;color:#151311;border:2px solid #151311">Mérés</button></div>
</div></article>
</sc-if>
</sc-if>'''

# ---------------- TERMEK ----------------
TERMEK = f'''<sc-if value="{{{{isTermek}}}}" hint-placeholder-val="{{{{@@HG@@}}}}">
{head('Termek','Válts termet, a terved jön veled.','Ha máshol edzel, kiválasztod a termet, és az ottani gépekből és eszközökből kapod a gyakorlatokat.','trainer','Edző állványos telefonnal lefotóz egy mellgépet az üres teremben')}
<section style="{WRAP};padding-top:48px;padding-bottom:64px;display:flex;flex-direction:column;gap:32px">
<div><label for="terem-keres" style="{FLAB}">Terem keresése</label><input id="terem-keres" type="search" placeholder="Város vagy terem neve" style="width:100%;max-width:520px;box-sizing:border-box;min-height:52px;padding:0 14px;border:1.5px solid #8E877E;background:#FFFFFF;color:#151311;font:inherit;font-size:17px"></div>
<div style="display:flex;flex-wrap:wrap;gap:32px"><sc-for list="{{{{gyms}}}}" as="g" hint-placeholder-count="2"><article style="flex:1 1 480px;min-width:0;{CARD};display:flex;flex-direction:column"><img src="{{{{g.img}}}}" alt="{{{{g.alt}}}}" style="width:100%;aspect-ratio:16 / 9;object-fit:cover;display:block"><div style="padding:24px 28px 28px;display:flex;flex-direction:column;gap:10px"><h2 style="margin:0;{H};font-size:34px;line-height:1">{{{{g.n}}}}</h2><p style="margin:0;font-size:15px;color:#5F5850">{{{{g.c}}}}</p><p style="margin:0;font-size:15px">{{{{g.cnt}}}}</p><button type="button" onClick="{{{{g.pick}}}}" aria-pressed="{{{{g.pressed}}}}" style="{BTN};margin-top:8px;align-self:flex-start;background:{{{{g.bbg}}}};color:{{{{g.bfg}}}};border:2px solid #151311">{{{{g.btn}}}}</button></div></article></sc-for></div>
<p style="margin:0;font-size:16px;line-height:1.55;color:#3B3530;max-width:80ch">Az első terem az Oxygen Wellness Naphegy. A többi most csatlakozik. Hiányzik a tiéd? Írd meg a nevét: [E-MAIL].</p>
</section>
<section style="{WRAP};padding-bottom:88px">{sec_title('{{gymName}}','Ami ebben a teremben van')}
<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:24px"><sc-for list="{{{{tools}}}}" as="t" hint-placeholder-count="8"><div style="min-width:0;display:flex;flex-direction:column;gap:8px"><img src="{{{{t.img}}}}" alt="" style="width:100%;aspect-ratio:4 / 3;object-fit:cover;display:block"><span style="{LAB};font-size:12px;color:#9C3F20">{{{{t.kind}}}}</span><strong style="font-size:18px;line-height:1.25">{{{{t.n}}}}</strong><span style="font-size:14px;color:#5F5850">{{{{t.musc}}}}</span></div></sc-for></div>
</section>
<section style="background:#E9E3D8"><div style="{WRAP};padding-top:72px;padding-bottom:88px;display:flex;flex-wrap:wrap;gap:48px;align-items:flex-start">
<div style="flex:1 1 460px;min-width:0;display:flex;flex-direction:column;gap:20px">
<div><p style="margin:0 0 8px;{LAB};color:#9C3F20">Termeknek</p><h2 style="margin:0;{H};font-size:clamp(32px,3.6vw,52px);line-height:0.96">Töltsd fel a gépeidet és az eszközeidet.</h2></div>
<div data-picture-slot style="width:100%;aspect-ratio:4 / 3;background:#D8D0C2;display:flex;align-items:center;justify-content:center;font-size:15px;color:#3B3530">Húzd ide a gép vagy eszköz fotóját</div>
<div><label for="up-nev" style="{FLAB}">Megnevezés</label><input id="up-nev" type="text" placeholder="pl. Gimnasztikai labda, 65 cm" value="{{{{upName}}}}" onChange="{{{{onUpName}}}}" style="width:100%;box-sizing:border-box;min-height:52px;padding:0 14px;border:1.5px solid #8E877E;background:#FFFFFF;color:#151311;font:inherit;font-size:17px"></div>
<div><p style="{FLAB}">Mi ez?</p>{pills('upKinds','k')}</div>
<div><p style="{FLAB}">Melyik izmot dolgoztatja?</p>{pills('upMuscles','m')}</div>
<button type="button" onClick="{{{{upSend}}}}" style="{BTN};align-self:flex-start;background:#151311;color:#F3EFE8;border:0">Beküldöm jóváhagyásra</button>
<sc-if value="{{{{upSent}}}}" hint-placeholder-val="{{{{false}}}}"><p role="status" style="margin:0;padding:14px 16px;background:#FBF8F3;border:1.5px solid #151311;font-size:16px;line-height:1.5">Beküldve. A feltöltés az Izomtérkép üzemeltetőjének jóváhagyása után jelenik meg a terem eszköztárában. (Demó: nem küld adatot.)</p></sc-if>
</div>
<div style="flex:1 1 420px;min-width:0;display:flex;flex-direction:column;gap:20px">
<div><p style="margin:0 0 8px;{LAB};color:#9C3F20">Gyártóknak</p><h2 style="margin:0;{H};font-size:clamp(32px,3.6vw,52px);line-height:0.96">Tájékoztató a géphez, engedéllyel.</h2></div>
<p style="margin:0;font-size:17px;line-height:1.55">A gép gyártója leírást fűzhet a saját gépéhez: beállítás, terhelhetőség, tudnivalók. A szöveg csak az üzemeltető jóváhagyása után jelenik meg a gyakorlat mellett.</p>
<div style="{CARD};padding:24px;display:flex;flex-direction:column;gap:12px"><p style="margin:0;{LAB};font-size:12px;color:#5F5850">Üzemeltetői nézet · csak te látod</p><strong style="font-size:19px">Lábtoló gép · [GYÁRTÓ NEVE]</strong><p style="margin:0;font-size:15px;line-height:1.5;color:#3B3530">[A gyártó szövege kerül ide: beállítás, terhelhetőség, karbantartási tudnivalók.]</p><p role="status" style="margin:0;font-size:15px;font-weight:700">Állapot: {{{{makerSt}}}}</p><div style="display:flex;flex-wrap:wrap;gap:10px"><button type="button" onClick="{{{{approve}}}}" style="{BTN};min-height:44px;background:#151311;color:#F3EFE8;border:0">Jóváhagyom</button><button type="button" onClick="{{{{reject}}}}" style="{BTN};min-height:44px;background:transparent;color:#151311;border:2px solid #151311">Elutasítom</button></div><p style="margin:0;font-size:13px;color:#5F5850">Jóváhagyás után a Ma fülön, a Lábtolás gyakorlatnál jelenik meg.</p></div>
</div></div></section>
</sc-if>'''

FOOT = f'''<footer style="margin-top:auto;background:#0E0D0C;color:#BDB6AB"><div style="{WRAP};padding-top:36px;padding-bottom:36px;display:flex;flex-wrap:wrap;justify-content:space-between;gap:16px 40px;font-size:13px;line-height:1.6"><p style="margin:0;max-width:820px">Demó. Az Oxygen Wellness Naphegy itt az első terem megjelölése, ez nem a terem hivatalos oldala. A fotók illusztrációk, a géplista minta: a valódi a teremben készült fotók után kerül be. A terv általános edzési javaslat, nem orvosi tanács és nem helyettesíti a személyi edzőt.</p><p style="margin:0">Izomtérkép · [CÉGNÉV] · [E-MAIL]</p></div></footer>'''

def build(start, title, h):
    flags = {'HL': 'login', 'HT': 'terv', 'HM': 'ma', 'HN': 'naptar', 'HE': 'meres', 'HF': 'etkezes', 'HC': 'cikkek', 'HG': 'termek'}
    inner = (f'<div style="min-height:100vh;display:flex;flex-direction:column;background:#F3EFE8;color:#151311;font-family:\'Archivo\',sans-serif">' + LOGIN +
             f'<sc-if value="{{{{isApp}}}}" hint-placeholder-val="{{{{@@HA@@}}}}">' + NAV + TERV + MA + NAPTAR + MERES + ETKEZES + CIKKEK + TERMEK + '</sc-if>' + FOOT + '</div>')
    for k, v in flags.items(): inner = inner.replace(f'@@{k}@@', 'true' if v == start else 'false')
    inner = inner.replace('@@HA@@', 'false' if start == 'login' else 'true')
    assert '@@' not in inner
    logic = open('/home/claude/izom/app/logic.js').read().replace('__START__', start).replace('__DATA__', json.dumps(DATA, ensure_ascii=False))
    return f'''<!doctype html>
<html lang="hu">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@75..100,400..800&family=Archivo+Narrow:wght@500;600&display=swap">
<style>
body{{margin:0}}
a{{color:inherit}}a:hover{{opacity:.8}}
sc-for,sc-if{{display:contents}}
button:focus-visible,input:focus-visible,a:focus-visible{{outline:3px solid #C4532D;outline-offset:2px}}
</style>
</helmet>
{inner}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{h}}}}}'>
{logic}
</script>
</body>
</html>
'''

SCREENS = [('Main.dc.html','login','Izomtérkép – Belépés',3500,'1 · Kezdőlap és belépés'),
 ('A2-Terv.dc.html','terv','Izomtérkép – Terv',1300,'2 · Terv: izmok és cél'),
 ('A3-Ma.dc.html','ma','Izomtérkép – Mai edzés',3700,'3 · Mai edzés, pipálással'),
 ('A4-Naptar.dc.html','naptar','Izomtérkép – Naptár',1800,'4 · Naptár'),
 ('A5-Meres.dc.html','meres','Izomtérkép – Mérés',2300,'5 · Mérés és grafikonok'),
 ('A6-Etkezes.dc.html','etkezes','Izomtérkép – Étkezés',3150,'6 · Étkezés'),
 ('A7-Cikkek.dc.html','cikkek','Izomtérkép – Cikkek',1700,'7 · Cikkek'),
 ('A8-Termek.dc.html','termek','Izomtérkép – Termek',4250,'8 · Termek és feltöltés')]
if __name__ == '__main__':
    for f, s, t, h, _ in SCREENS:
        out = build(s, t, h); open('/home/claude/izom/project/' + f, 'w').write(out); print(f, len(out))
    json.dump([[f, h, bt] for f, s, t, h, bt in SCREENS], open('/home/claude/izom/app/screens.json', 'w'), ensure_ascii=False)
