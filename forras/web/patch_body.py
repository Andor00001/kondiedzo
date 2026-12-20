# A weboldal sablonja: body0.html (eredeti) -> body.html (bővített). Újrafuttatható.
import re
R = '/home/claude/izom/web/'
b = open(R + 'body0.html').read()

T = {
 '$SEC': "max-width:1320px;margin:0 auto;padding-left:24px;padding-right:24px",
 '$H2': "margin:0;font-family:'Archivo',sans-serif;font-stretch:78%;font-weight:800;text-transform:uppercase;letter-spacing:-0.01em;font-size:clamp(32px,3.6vw,52px);line-height:0.96",
 '$H3': "margin:0;font-family:'Archivo',sans-serif;font-stretch:78%;font-weight:800;text-transform:uppercase;letter-spacing:-0.01em;font-size:28px;line-height:1.02",
 '$KICK': "margin:0;font-family:'Archivo Narrow',sans-serif;font-size:12px;font-weight:600;letter-spacing:0.14em;text-transform:uppercase;color:#5F5850",
 '$BTN': "min-height:52px;padding:0 26px;box-sizing:border-box;display:inline-flex;align-items:center;justify-content:center;gap:10px;font:inherit;font-weight:700;font-size:14px;letter-spacing:0.08em;text-transform:uppercase;cursor:pointer;text-decoration:none;align-self:flex-start",
 '$PRI': "background:#C4532D;color:#FFFFFF;border:0",
 '$OUT': "background:transparent;color:#151311;border:2px solid #151311",
 '$DARK': "background:#151311;color:#F3EFE8;border:2px solid #151311",
 '$LIGHT': "background:#ECE7DE;color:#151311;border:0",
 '$INP': "width:100%;box-sizing:border-box;min-height:52px;padding:0 14px;border:1.5px solid #8E877E;background:#FFFFFF;color:#151311;font:inherit;font-size:17px",
 '$LAB': "display:block;margin:0 0 8px;font-family:'Archivo Narrow',sans-serif;font-size:13px;font-weight:600;letter-spacing:0.14em;text-transform:uppercase;color:#5F5850",
 '$P': "margin:0;font-size:18px;line-height:1.5;color:#3B3530",
 '$LINK': "min-height:44px;background:transparent;border:0;padding:0;font:inherit;font-size:15px;text-decoration:underline;color:#151311;cursor:pointer;text-align:left",
 '$MSG': "margin:0;padding:14px 16px;background:#FBF8F3;border:1.5px solid #151311;color:#151311;font-size:16px;line-height:1.5",
 '$FILE': "position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:pointer",
 '$CHIP': "min-height:44px;padding:0 16px;border:1.5px solid {{o.bd}};background:{{o.bg}};color:{{o.fg}};font:inherit;font-size:15px;font-weight:500;cursor:pointer",
 '$BIG': "font-family:'Archivo',sans-serif;font-stretch:78%;font-weight:800;text-transform:uppercase;letter-spacing:-0.01em",
 '$HERO': "background:#0E0D0C;color:#ECE7DE;display:flex;flex-wrap:wrap",
 '$HEROT': "flex:1 1 440px;min-width:0;box-sizing:border-box;padding:56px 32px 48px max(24px,calc((100vw - 1320px) / 2 + 24px));display:flex;flex-direction:column;justify-content:flex-end;gap:14px",
 '$HEROK': "margin:0;font-family:'Archivo Narrow',sans-serif;font-size:13px;font-weight:600;letter-spacing:0.14em;text-transform:uppercase;color:#E9A184",
 '$H1': "margin:0;font-family:'Archivo',sans-serif;font-stretch:78%;font-weight:800;text-transform:uppercase;letter-spacing:-0.01em;font-size:clamp(44px,5.6vw,88px);line-height:0.92",
 '$HEROP': "margin:0;font-size:18px;line-height:1.5;max-width:46ch;color:#D8D2C8",
 '$HEROI': "flex:1.3 1 520px;min-width:0;height:380px;object-fit:cover;display:block",
}
def t(s):
    for k in sorted(T, key=len, reverse=True): s = s.replace(k, T[k])
    assert '$' not in s, s[s.index('$'):s.index('$') + 30]
    return s
def rep(old, new, n=1):
    global b
    assert b.count(old) == n, (b.count(old), old[:80])
    b = b.replace(old, new)
def cut(a, z, start=0):
    i = b.index(a, start); j = b.index(z, i) + len(z); return i, j

# ---- fejléc ----
rep('>Terem:</span>', '>{{placeLab}}</span>')
rep('>Minden terem</button>', '>Helyek és gépek</button>')
i = b.index('<sc-if value="{{loginOpen}}"'); j = b.index('</header>', i)
panel = b[i:b.index('>', b.index('<div', i)) + 1]
b = b[:i] + panel + t('''
<sc-if value="{{kbOff}}"><p style="margin:6px;font-size:16px;line-height:1.5">A belépés beállítás alatt áll. Addig minden adatod ezen az eszközön marad.</p></sc-if>
<sc-if value="{{kbOn}}">
<sc-if value="{{notLogged}}">
<sc-if value="{{authMail}}"><div style="display:flex;flex-direction:column;gap:10px;padding:6px">
<sc-if value="{{hasGoogle}}"><button type="button" onClick="{{googleIn}}" style="$BTN;$OUT;align-self:stretch;display:flex;align-items:center;justify-content:center;gap:10px"><svg width="20" height="20" viewBox="0 0 48 48" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.5 0 6.6 1.2 9.1 3.6l6.8-6.8C35.8 2.4 30.3 0 24 0 14.6 0 6.6 5.4 2.6 13.3l7.9 6.1C12.4 13.7 17.7 9.5 24 9.5z"/><path fill="#4285F4" d="M46.5 24.5c0-1.6-.1-3.1-.4-4.5H24v9h12.7c-.6 3-2.3 5.5-4.8 7.2l7.7 6c4.5-4.2 6.9-10.3 6.9-17.7z"/><path fill="#FBBC05" d="M10.5 28.6c-.5-1.4-.8-3-.8-4.6s.3-3.2.8-4.6l-7.9-6.1C.9 16.6 0 20.2 0 24s.9 7.4 2.6 10.7l7.9-6.1z"/><path fill="#34A853" d="M24 48c6.5 0 11.9-2.1 15.9-5.8l-7.7-6c-2.1 1.4-4.9 2.3-8.2 2.3-6.3 0-11.6-4.2-13.5-9.9l-7.9 6.1C6.6 42.6 14.6 48 24 48z"/></svg>Google-fiókkal</button>
<p style="margin:2px 0;text-align:center;font-size:14px;color:#5F5850">vagy e-maillel, jelszó nélkül</p></sc-if>
<div><label for="email-be" style="$LAB">E-mail-cím</label><input id="email-be" type="email" inputmode="email" autocomplete="email" value="{{email}}" onChange="{{onEmail}}" style="$INP"></div>
<button type="button" onClick="{{sendCode}}" style="$BTN;$PRI;align-self:stretch">Belépő linket kérek</button>
<p style="margin:0;font-size:14px;line-height:1.45;color:#5F5850">Első alkalommal is így megy: a levélben kattints a linkre, vagy írd be a kódot. Jelszó nem kell.</p>
</div></sc-if>
<sc-if value="{{authCode}}"><div style="display:flex;flex-direction:column;gap:10px;padding:6px">
<div><label for="kod-be" style="$LAB">Kód az e-mailből</label><input id="kod-be" type="text" inputmode="numeric" autocomplete="one-time-code" maxlength="10" value="{{code}}" onChange="{{onCode}}" style="$INP;font-size:24px;letter-spacing:0.24em;text-align:center"></div>
<button type="button" onClick="{{verify}}" style="$BTN;$PRI;align-self:stretch">Belépek</button>
<div style="display:flex;flex-wrap:wrap;gap:0 20px"><button type="button" onClick="{{sendCode}}" style="$LINK">Új kódot kérek</button><button type="button" onClick="{{authBack}}" style="$LINK">Másik cím</button></div>
</div></sc-if>
<sc-if value="{{hasAuthMsg}}"><p role="status" style="margin:0 6px 6px;font-size:15px;line-height:1.45">{{authMsg}}</p></sc-if>
</sc-if>
<sc-if value="{{logged}}"><div style="display:flex;flex-direction:column;gap:4px;padding:6px"><p style="margin:0;font-size:15px;overflow-wrap:anywhere">{{userMail}}</p><button type="button" onClick="{{goOsszef}}" style="$LINK">Összefoglalóim</button><button type="button" onClick="{{logout}}" style="$LINK">Kilépés</button></div></sc-if>
</sc-if>
</div></sc-if></div>
</div>''') + b[j:]
rep("gap:6px;right:0;width:300px;max-width:calc(100vw - 32px)", "gap:6px;right:0;width:340px;max-width:calc(100vw - 32px)")

# ---- edzés: nagyobb kép, ajánlás, idő ----
rep('{{nextTxt}}</p></div>', '{{nextTxt}}</p><p style="margin:6px 0 0;font-size:18px;font-weight:700">{{planTxt}}</p></div>')
rep('<div style="flex:1 1 440px;min-width:0;position:relative;background:#0E0D0C"><img src="{{x.pic}}"', '<div style="flex:1.3 1 480px;min-width:0;min-height:clamp(300px,38vw,600px);position:relative;background:#0E0D0C"><img src="{{x.pic}}"')
rep('<div style="flex:1.2 1 440px;min-width:0;box-sizing:border-box;padding:28px 32px;display:flex;flex-direction:column;gap:16px">', '<div style="flex:1 1 420px;min-width:0;box-sizing:border-box;padding:28px 32px;display:flex;flex-direction:column;gap:16px">')
rep('<sc-for list="{{x.stats}}" as="st" hint-placeholder-count="3"><div style="flex:1 1 120px;', '<sc-for list="{{x.stats}}" as="st" hint-placeholder-count="3"><div style="flex:1 1 104px;')
i = b.index('<sc-for list="{{x.stats}}"'); j = b.index('</sc-for></div>', i) + len('</sc-for></div>')
b = b[:j] + '<p style="margin:-6px 0 0;font-size:15px;color:#5F5850">{{x.clock}}</p>' + b[j:]
rep('">Naptár</button></div></sc-if>', '">Naptár</button><button type="button" onClick="{{goOsszef}}" style="min-height:52px;padding:0 26px;display:inline-flex;align-items:center;justify-content:center;gap:10px;font:inherit;font-weight:700;font-size:14px;letter-spacing:0.08em;text-transform:uppercase;cursor:pointer;text-decoration:none;background:#ECE7DE;color:#151311;border:2px solid #ECE7DE">Napi összefoglaló</button></div></sc-if>')

# ---- összefoglaló (új képernyő) ----
OSSZ = t('''<sc-if value="{{isOsszef}}">
<section class="noprint" style="$HERO">
<div style="$HEROT"><p style="$HEROK">Összefoglaló</p><h1 style="$H1">Mit csináltál</h1><p style="$HEROP">Napra, hétre, hónapra. Megmutathatod az edződnek is.</p></div>
<img src="/_blob/9349bb1663b5102b92a8aec8f7de9fc0" alt="Nő ülő evezésen, ablakon besütő fényben" style="$HEROI;object-position:50% 35%">
</section>
<section style="$SEC;padding-top:40px;padding-bottom:88px;display:flex;flex-direction:column;gap:32px">
<div class="noprint" style="display:flex;flex-wrap:wrap;gap:8px"><sc-for list="{{pers}}" as="o"><button type="button" onClick="{{o.pick}}" aria-pressed="{{o.pressed}}" style="$CHIP">{{o.n}}</button></sc-for></div>
<div><p style="$KICK">Kondiedző · edzésösszefoglaló · {{sumPerTxt}}</p><h2 style="$H2;margin-top:8px">{{sumHead}}</h2><p style="margin:10px 0 0;font-size:16px;line-height:1.5;color:#3B3530">{{sumWho}}</p></div>
<div style="display:flex;flex-wrap:wrap;gap:16px 24px"><sc-for list="{{sumTiles}}" as="k"><div style="flex:1 1 150px;border-top:2px solid #151311;padding-top:10px"><div style="$KICK">{{k.l}}</div><div style="$BIG;font-size:34px;line-height:1.1;margin-top:2px">{{k.v}}</div></div></sc-for></div>
<sc-if value="{{noSum}}"><div class="noprint" style="display:flex;flex-direction:column;gap:14px;align-items:flex-start"><p style="$MSG">{{sumEmpty}}</p><button type="button" onClick="{{goEdzes}}" style="$BTN;$DARK">A mai edzéshez</button></div></sc-if>
<sc-if value="{{hasSumMusc}}"><div style="break-inside:avoid"><p style="$KICK;margin-bottom:12px">Ezek az izmok dolgoztak</p><div style="display:flex;flex-direction:column;gap:8px"><sc-for list="{{sumMusc}}" as="m"><div style="display:flex;align-items:center;gap:12px"><span style="flex:0 0 clamp(110px,30%,180px);font-size:15px">{{m.n}}</span><div style="flex:1 1 auto;height:14px;background:#E3DCCF"><div style="height:100%;width:{{m.w}};background:#151311;print-color-adjust:exact;-webkit-print-color-adjust:exact"></div></div><span style="flex:0 0 84px;font-size:14px;text-align:right">{{m.s}}</span></div></sc-for></div></div></sc-if>
<sc-for list="{{sumDays}}" as="d"><div style="background:#FBF8F3;border:1px solid #CFC7BA;padding:20px 22px;break-inside:avoid"><div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:4px 16px;align-items:baseline"><strong style="font-size:20px">{{d.date}}</strong><span style="font-size:15px;color:#5F5850">{{d.place}}</span></div><p style="margin:4px 0 12px;font-size:15px;color:#3B3530">{{d.line}}</p><ul style="margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:8px"><sc-for list="{{d.items}}" as="it"><li style="display:flex;gap:10px;font-size:16px;line-height:1.4;opacity:{{it.op}}"><span style="flex:0 0 18px;font-weight:800" title="{{it.st}}">{{it.mark}}</span><span style="flex:1 1 auto;min-width:0">{{it.n}} <span style="color:#5F5850">· {{it.e}}</span></span><span style="flex:none;font-weight:600;text-align:right;max-width:45%">{{it.d}}</span></li></sc-for></ul></div></sc-for>
<sc-if value="{{hasNote}}"><p style="margin:0;font-size:16px;line-height:1.5"><strong>Megjegyzés:</strong> {{note}}</p></sc-if>
<div class="noprint" style="display:flex;flex-wrap:wrap;gap:24px 48px;align-items:flex-start;border-top:2px solid #151311;padding-top:28px">
<div style="flex:1 1 320px;min-width:0;display:flex;flex-direction:column;gap:14px"><h3 style="$H3">Megmutatod az edződnek?</h3>
<div><label for="s-nev" style="$LAB">Neved</label><input id="s-nev" type="text" maxlength="60" autocomplete="name" value="{{name}}" onChange="{{onName}}" style="$INP"></div>
<div><label for="s-megj" style="$LAB">Megjegyzés az edzőnek</label><input id="s-megj" type="text" maxlength="240" value="{{note}}" onChange="{{onNote}}" style="$INP"></div></div>
<div style="flex:1 1 320px;min-width:0;display:flex;flex-direction:column;gap:12px;padding-top:6px"><button type="button" onClick="{{share}}" style="$BTN;$PRI">Megosztom</button><a href="{{mailHref}}" style="$BTN;$OUT">Elküldöm e-mailben</a><button type="button" onClick="{{printIt}}" style="$BTN;$OUT">Nyomtatás vagy PDF</button><sc-if value="{{hasShareMsg}}"><p role="status" style="$MSG">{{shareMsg}}</p></sc-if></div>
</div>
</section>
</sc-if>''')

# ---- gépek: az egész képernyő újraépítve ----
gi = b.index('<sc-if value="{{isGepek}}"'); ge = b.index('<sc-if value="{{isUtmutato}}"')
G = b[gi:ge]
hero = G[:G.index('</section>') + 10].replace('Mindegyiknél ott van, mire való.', 'Mindegyiknél ott van, mire való, és mennyit ajánlunk belőle.')
assert 'mennyit ajánlunk' in hero
fi = G.index('<section', G.index('</section>')); fe = G.index('</section>', fi) + 10
foto = G[fi:fe]
a0 = foto.index('<sc-if value="{{ownAsk}}"'); a1 = foto.index('</sc-if>', a0) + 8
foto = foto[:a0] + t('<sc-if value="{{hasAskMsg}}"><p role="status" style="$MSG">{{askMsg}}</p></sc-if>') + foto[a1:]
oi = G.index('<ol style="flex:1 1 380px'); steps = G[oi:G.index('</ol>', oi) + 5]
assert G.rstrip().endswith('</sc-if>')

TOOLS = t('''<section style="$SEC;padding-top:56px;padding-bottom:64px">
<h2 style="$H2">A hely gépei és eszközei</h2>
<p style="$P;margin:14px 0 28px;max-width:60ch">Az ajánlás a célodhoz és a {{durTxt}}es edzéshez igazodik.</p>
<sc-if value="{{noTools}}"><p style="$MSG">Ide még nincs felvéve semmi. Lent hozzáadhatod, ami a helyen van.</p></sc-if>
<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,360px),1fr));gap:36px 28px"><sc-for list="{{tools}}" as="t"><article style="min-width:0;display:flex;flex-direction:column;background:#FBF8F3;border:1px solid #CFC7BA">
<img src="{{t.img}}" alt="" loading="lazy" style="width:100%;aspect-ratio:4 / 3;object-fit:cover;display:block;background:#D8D0C2">
<div style="padding:20px 22px 22px;display:flex;flex-direction:column;gap:10px">
<span style="$KICK">{{t.kind}} · {{t.musc}}</span>
<strong style="$H3;display:block">{{t.n}}</strong>
<div style="border-top:2px solid #151311;padding-top:10px"><div style="$KICK">Ajánlott</div><div style="$BIG;font-size:24px;line-height:1.1;margin-top:2px">{{t.rec}}</div><div style="font-size:15px;line-height:1.4;color:#3B3530;margin-top:4px">{{t.rec2}}</div></div>
<p style="margin:0;font-size:15px;line-height:1.45;color:#3B3530">{{t.exs}}</p>
<sc-if value="{{t.canDel}}"><button type="button" onClick="{{t.del}}" style="$LINK;align-self:flex-start">Törlöm innen</button></sc-if>
</div></article></sc-for></div>
</section>''')

EDIT = t('''<sc-if value="{{canEdit}}"><section style="background:#E9E3D8"><div style="$SEC;padding-top:64px;padding-bottom:72px;display:flex;flex-direction:column;gap:28px">
<div style="display:flex;flex-wrap:wrap;gap:32px 48px;align-items:flex-start">
<div style="flex:1 1 420px;min-width:0;display:flex;flex-direction:column;gap:16px">
<h2 style="$H2">{{editTitle}}</h2>
<p style="$P">Fotózd le, aztán koppints lent arra a képre, amelyik ugyanilyen. A saját fotód kerül a gyakorlatok mellé. Fotó nélkül is felveheted.</p>
<label style="$BTN;$PRI;position:relative">Fotó készítése<input type="file" accept="image/*" capture="environment" onChange="{{onPlacePhoto}}" aria-label="Fotó készítése a gépről vagy eszközről" style="$FILE"></label>
<sc-if value="{{hasAskMsg}}"><p role="status" style="$MSG">{{askMsg}}</p></sc-if>
</div>
<sc-if value="{{hasPend}}"><div style="flex:1 1 360px;min-width:0;display:flex;flex-direction:column;gap:12px"><img src="{{pend}}" alt="A most készült fotó" style="width:100%;aspect-ratio:4 / 3;object-fit:cover;display:block;background:#D8D0C2"><p style="margin:0;font-size:18px;font-weight:700">Megvan a fotó. Most válaszd ki lent, mi ez.</p><button type="button" onClick="{{askPlace}}" style="$LINK;align-self:flex-start">Nincs a képek között, megkérdezem</button></div></sc-if>
</div>
<sc-if value="{{hasAsks}}"><ul style="margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:12px"><sc-for list="{{myAsks}}" as="a"><li style="display:flex;flex-wrap:wrap;gap:14px;align-items:center;background:#FBF8F3;border:1px solid #CFC7BA;padding:10px"><img src="{{a.img}}" alt="A beküldött fotó" loading="lazy" style="width:150px;height:112px;object-fit:cover;flex:none;display:block"><div style="flex:1 1 200px;min-width:0;font-size:17px;font-weight:600">{{a.st}}</div><sc-if value="{{a.canAdd}}"><button type="button" onClick="{{a.add}}" style="$BTN;$DARK;min-height:44px">Hozzáadom</button></sc-if><button type="button" onClick="{{a.del}}" style="$LINK">Törlöm</button></li></sc-for></ul></sc-if>
<sc-for list="{{catalog}}" as="c"><div>
<button type="button" onClick="{{c.tog}}" aria-expanded="{{c.exp}}" style="width:100%;min-height:60px;display:flex;justify-content:space-between;align-items:center;gap:16px;padding:0;background:transparent;border:0;border-top:2px solid #151311;color:#151311;font:inherit;$BIG;font-size:26px;cursor:pointer;text-align:left"><span>{{c.g}}</span><span style="font-family:'Archivo Narrow',sans-serif;font-stretch:100%;font-size:13px;font-weight:600;letter-spacing:0.14em">{{c.cnt}}</span></button>
<sc-if value="{{c.open}}"><div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:24px;padding:12px 0 28px"><sc-for list="{{c.items}}" as="i"><button type="button" onClick="{{i.pick}}" aria-pressed="{{i.pressed}}" style="min-width:0;padding:0;border:3px solid {{i.bd}};background:#FBF8F3;color:#151311;font:inherit;text-align:left;cursor:pointer;display:flex;flex-direction:column"><img src="{{i.img}}" alt="" loading="lazy" style="width:100%;aspect-ratio:4 / 3;object-fit:cover;display:block;background:#D8D0C2"><span style="padding:14px 16px 4px;font-weight:700;font-size:20px;line-height:1.2">{{i.n}}</span><span style="padding:0 16px 12px;font-size:14px;color:#5F5850">{{i.sub}}</span><span style="margin:auto 16px 16px;min-height:44px;display:flex;align-items:center;justify-content:center;background:{{i.bbg}};color:#FFFFFF;font-weight:700;font-size:13px;letter-spacing:0.08em;text-transform:uppercase">{{i.lab}}</span></button></sc-for></div></sc-if>
</div></sc-for>
</div></section></sc-if>''')

PLACES = t('''<section style="$SEC;padding-top:64px;padding-bottom:72px"><h2 style="$H2;margin-bottom:28px">Hol edzel?</h2>
<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,420px),1fr));gap:32px">
<sc-for list="{{gyms}}" as="g"><article style="min-width:0;background:#FBF8F3;border:1px solid #CFC7BA;display:flex;flex-direction:column"><img src="{{g.img}}" alt="{{g.alt}}" loading="lazy" style="width:100%;aspect-ratio:16 / 10;object-fit:cover;display:block;background:#D8D0C2"><div style="padding:24px 28px 28px;display:flex;flex-direction:column;gap:8px"><h3 style="$H3;font-size:32px">{{g.n}}</h3><p style="margin:0;font-size:15px;color:#5F5850">{{g.c}} · {{g.cnt}}</p><div style="display:flex;flex-wrap:wrap;gap:8px 20px;align-items:center;margin-top:8px"><button type="button" onClick="{{g.pick}}" aria-pressed="{{g.pressed}}" style="$BTN;background:{{g.bbg}};color:{{g.bfg}};border:2px solid #151311">{{g.btn}}</button><sc-if value="{{g.own}}"><button type="button" onClick="{{g.del}}" style="$LINK">Törlöm a helyet</button></sc-if></div></div></article></sc-for>
<article style="min-width:0;background:#151311;color:#ECE7DE;display:flex;flex-direction:column"><img src="img/rud.jpg" alt="Húzódzkodó rudak egy parkban, délutáni fényben" loading="lazy" style="width:100%;aspect-ratio:16 / 10;object-fit:cover;display:block"><div style="padding:24px 28px 28px;display:flex;flex-direction:column;gap:14px"><h3 style="$H3;font-size:32px">Saját hely</h3><p style="margin:0;font-size:16px;line-height:1.5;color:#D8D2C8">Játszótéri kondipark, otthon, kert. Felveszed, mi van ott, és abból kapod az edzést.</p>
<sc-if value="{{canPlace}}"><div><label for="uj-hely" style="$LAB;color:#BDB6AB">A hely neve</label><input id="uj-hely" type="text" maxlength="60" value="{{newPlace}}" onChange="{{onNewPlace}}" style="$INP"></div><button type="button" onClick="{{addPlace}}" style="$BTN;$PRI">Létrehozom</button></sc-if>
<sc-if value="{{needLogin}}"><p style="margin:0;font-size:16px;line-height:1.5">Saját helyhez lépj be. Ingyenes, jelszó nem kell.</p><button type="button" onClick="{{openLogin}}" style="$BTN;$PRI">Belépés</button></sc-if>
</div></article>
</div></section>''')

def fld(id, lab, key, typ='text', extra=''):
    return t('<div><label for="%s" style="$LAB;color:#BDB6AB">%s</label><input id="%s" type="%s" %s value="{{%s}}" onChange="{{on%s}}" style="$INP"></div>' % (id, lab, id, typ, extra, key, key[0].upper() + key[1:]))
REG = t('''<section style="background:#151311;color:#ECE7DE"><div style="$SEC;padding-top:64px;padding-bottom:72px;display:flex;flex-wrap:wrap;gap:48px;align-items:flex-start">
<div style="flex:1 1 420px;min-width:0;display:flex;flex-direction:column;gap:18px">
<h2 style="$H2">Termet regisztrálsz?</h2>
<p style="$P;color:#D8D2C8">A terem saját fiókot kap. Ti töltitek fel a gépeiteket, a vendégeitek pedig ezekből kapják az edzést.</p>
<sc-if value="{{regLogin}}"><p style="margin:0;font-size:17px;line-height:1.5">Azzal az e-mail-címmel lépj be, amelyik a terem honlapján is szerepel. Így tudjuk, hogy tényleg ti vagytok.</p><button type="button" onClick="{{openLogin}}" style="$BTN;$LIGHT">Belépés a terem címével</button></sc-if>
<sc-if value="{{regForm}}"><p style="margin:0;font-size:15px;color:#D8D2C8;overflow-wrap:anywhere">Belépve: {{userMail}}</p>''') + fld('t-nev', 'Terem neve', 'gymRegName', extra='maxlength="120"') + fld('t-varos', 'Város', 'gymRegCity', extra='maxlength="120"') + fld('t-web', 'Honlap', 'gymRegWeb', 'url', 'maxlength="300" inputmode="url"') + fld('t-kapcs', 'Kapcsolattartó neve', 'gymRegContact', extra='maxlength="120"') + t('''<button type="button" onClick="{{gymRegSend}}" style="$BTN;$LIGHT">Regisztrálom a termet</button></sc-if>
<sc-if value="{{hasMine}}"><div style="padding:18px 20px;border:1.5px solid #6B645C"><div style="$KICK;color:#BDB6AB">A termed</div><div style="$H3;margin-top:6px">{{mineName}}</div><p role="status" style="margin:10px 0 0;font-size:18px;font-weight:700">{{mineSt}}</p><p style="margin:6px 0 0;font-size:15px;line-height:1.45;color:#D8D2C8">{{mineNote}}</p></div>
<sc-if value="{{mineOk}}"><button type="button" onClick="{{goMine}}" style="$BTN;$LIGHT">Gépek feltöltése</button></sc-if>
<sc-if value="{{minePending}}"><button type="button" onClick="{{recheck}}" style="$LINK;color:#ECE7DE">Ellenőrzés újra</button></sc-if></sc-if>
<sc-if value="{{hasGymMsg}}"><p role="status" style="$MSG">{{gymMsg}}</p></sc-if>
</div>
''') + steps + '\n</div></section>'

ADMIN = t('''<sc-if value="{{isAdmin}}"><section style="background:#E9E3D8"><div style="$SEC;padding-top:56px;padding-bottom:64px;display:flex;flex-direction:column;gap:20px">
<div><p style="$KICK">Csak te látod</p><h2 style="$H2;margin-top:6px">Jóváhagyásra vár</h2></div>
<sc-if value="{{admEmpty}}"><p style="$P">Most nincs teendő.</p></sc-if>
<sc-for list="{{admGyms}}" as="g"><div style="background:#FBF8F3;border:1px solid #CFC7BA;padding:20px 22px;display:flex;flex-direction:column;gap:6px"><span style="$KICK">Terem · {{g.when}}</span><strong style="font-size:22px">{{g.n}}</strong><span style="font-size:16px;overflow-wrap:anywhere">{{g.c}} · <a href="{{g.href}}" target="_blank" rel="noopener noreferrer">{{g.web}}</a></span><span style="font-size:16px;overflow-wrap:anywhere">{{g.mail}} · {{g.contact}}</span><span style="font-size:15px;line-height:1.45;color:#5F5850">{{g.note}}</span><div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:8px"><button type="button" onClick="{{g.ok}}" style="$BTN;$DARK">Jóváhagyom</button><button type="button" onClick="{{g.no}}" style="$BTN;$OUT">Elutasítom</button></div></div></sc-for>
<sc-for list="{{admAsks}}" as="a"><div style="background:#FBF8F3;border:1px solid #CFC7BA;padding:16px;display:flex;flex-wrap:wrap;gap:20px;align-items:flex-start"><img src="{{a.img}}" alt="Beküldött fotó egy ismeretlen gépről" loading="lazy" style="flex:1 1 300px;min-width:0;max-width:440px;aspect-ratio:4 / 3;object-fit:cover;display:block"><div style="flex:1 1 320px;min-width:0;display:flex;flex-direction:column;gap:10px"><span style="$KICK">Ismeretlen gép · {{a.place}}</span><strong style="font-size:18px">Mi ez? Koppints rá.</strong><div style="display:flex;flex-wrap:wrap;gap:6px"><sc-for list="{{a.opts}}" as="e"><button type="button" onClick="{{e.pick}}" style="min-height:44px;padding:0 12px;border:1.5px solid #8E877E;background:#FFFFFF;color:#151311;font:inherit;font-size:14px;cursor:pointer">{{e.n}}</button></sc-for></div></div></div></sc-for>
</div></section></sc-if>''')

NEWG = hero + '\n' + TOOLS + '\n' + EDIT + '\n<sc-if value="{{notEdit}}">' + foto + '</sc-if>\n' + PLACES + '\n' + REG + '\n' + ADMIN + '\n</sc-if>'
b = b[:gi] + OSSZ + NEWG + b[ge:]

# ---- útmutató ----
def guide(img, alt, kick, h, p, flip):
    return t('''<div style="display:flex;flex-wrap:wrap;gap:40px;align-items:center">
<img src="%s" alt="%s" loading="lazy" style="%sflex:1.3 1 520px;min-width:0;width:100%%;aspect-ratio:16 / 10;object-fit:cover;display:block">
<div style="flex:1 1 360px;min-width:0;display:flex;flex-direction:column;gap:14px"><p style="margin:0;font-family:'Archivo Narrow',sans-serif;font-size:13px;font-weight:600;letter-spacing:0.14em;text-transform:uppercase;color:#9C3F20">%s</p><h2 style="margin:0;$BIG;font-size:clamp(34px,3.8vw,56px);line-height:0.95">%s</h2><p style="margin:0;font-size:18px;line-height:1.55;color:#3B3530">%s</p></div>
</div>
''' % (img, alt, 'order:2;' if flip else '', kick, h, p))
anchor = 'Gyakorlatokat kapsz hozzá.</p></div>\n</div>\n</section>'
assert b.count(anchor) == 1
b = b.replace(anchor, 'Gyakorlatokat kapsz hozzá.</p></div>\n</div>\n'
  + guide('img/haspad.jpg', 'Döntött haspad egy parki kondiparkban', 'Saját hely', 'Játszótér, kert, otthon.', 'A Gépek fülön létrehozol egy saját helyet, és felveszed, mi van ott. Onnantól abból kapod az edzést.', True)
  + guide('/_blob/3331e60055e9f6329660a88e5c06036e', 'Telefon egy edzőtermi padon', 'Összefoglaló', 'Naponta, hetente, havonta.', 'Amit lezársz, bekerül az összefoglalóba. Megoszthatod vagy kinyomtathatod, ha megmutatnád az edződnek.', False)
  + guide('/_blob/3eb49224e4dcbddffcf456c89075ecb9', 'Edző telefonnal lefotóz egy mellgépet az üres teremben', 'Termeknek', 'A terem maga tölti fel a gépeit.', 'A terem a honlapján szereplő e-mail-címével regisztrál. Ellenőrzés után saját fiókot kap, és feltölti a gépeit.', True)
  + '</section>')
rep('Minden gyakorlatnál látod a gépet, és azt, hogy hogyan, hányszor, mennyi ideig.', 'Minden gyakorlatnál látod a gépet, és azt, hogy hány sorozat, hány ismétlés, mennyi idő. Az edzés hosszához igazítjuk.')
rep('<p style="margin:0">Általános edzési javaslat, nem orvosi tanács.</p>', '<p style="margin:0">Általános edzési javaslat, nem orvosi tanács. <a href="adatvedelem.html">Adatkezelés</a></p>')
# 2026-12-18: sorozatgombok a gyakorlatkártyán
_k = '<button type="button" onClick="{{x.pick}}" aria-pressed="{{x.pressed}}"'
assert b.count(_k) == 1
b = b.replace(_k, open(R + 'wpanel.html').read().strip() + '<sc-if value="{{x.hasSets}}" hint-placeholder-val="{{false}}"><div><p style="margin:0 0 8px;font-family:\'Archivo Narrow\',sans-serif;font-weight:600;letter-spacing:0.14em;text-transform:uppercase;font-size:12px;color:#5F5850">Sorozatok</p><div style="display:flex;flex-wrap:wrap;gap:10px"><sc-for list="{{x.setRow}}" as="z" hint-placeholder-count="3"><button type="button" onClick="{{z.pick}}" aria-pressed="{{z.pressed}}" aria-label="{{z.lab}}" style="min-width:64px;min-height:60px;padding:0 14px;font-family:\'Archivo\',sans-serif;font-stretch:78%;font-weight:800;font-size:26px;cursor:pointer;background:{{z.bg}};color:{{z.fg}};border:2px solid #151311">{{z.t}}</button></sc-for></div><p style="margin:8px 0 0;font-size:14px;line-height:1.4;color:#5F5850">{{x.setHint}}</p></div></sc-if>\n' + _k)
# 2026-12-18: heti cél és emlékeztető a terv fölött
_s = 'padding-top:56px;padding-bottom:88px;display:flex;flex-direction:column;gap:24px">'
assert b.count(_s) == 1
b = b.replace(_s, _s + '\n' + open(R + 'wstreak.html').read().strip() + '\n' + open(R + 'wchat.html').read().strip() + '\n')
# 2026-12-18: szintfelmérés a heti cél fölött
b = b.replace(_s, _s + '\n' + open(R + 'wft.html').read().strip() + '\n')
# 2026-12-18: erőpontszám a Mérés fülön, a grafikonok elején
_g = '<div style="display:flex;flex-wrap:wrap;gap:24px">\n<div style="flex:1 1 480px;min-width:0;box-sizing:border-box;background:#FBF8F3;border:1px solid #CFC7BA;padding:24px;display:flex;flex-direction:column;gap:16px"><div><h3 style="margin:0;font-family:\'Archivo\',sans-serif;font-stretch:78%;font-weight:800;text-transform:uppercase;letter-spacing:-0.01em;font-size:24px">Testsúly, 8 hét'
assert b.count(_g) == 1, b.count(_g)
b = b.replace(_g, _g.replace('gap:24px">\n', 'gap:24px">\n' + open(R + 'wstr.html').read().strip() + '\n' + open(R + 'wprog2.html').read().strip() + '\n', 1))
b = b.replace('<svg viewBox="0 0 640 250" role="img" aria-label="Testsúly', '<svg class="kd-chart" viewBox="0 0 640 250" role="img" aria-label="Testsúly')
# 2026-12-18: programív a Naptár tetején
_c = 'padding-top:40px;padding-bottom:88px;display:flex;flex-direction:column;gap:32px">'
_i = b.index(_c, b.index('Naptár · {{gymName}}')) + len(_c)
b = b[:_i] + '\n' + open(R + 'wprog.html').read().strip() + '\n' + b[_i:]
# 2026-12-18: bemelegítő sor gombjai
_k2 = '<button type="button" onClick="{{x.pick}}" aria-pressed="{{x.pressed}}"'
b = b.replace(_k2, '<sc-if value="{{x.isWB}}" hint-placeholder-val="{{false}}"><div style="display:flex;flex-wrap:wrap;gap:10px"><button type="button" onClick="{{x.wbGuide}}" style="min-height:56px;padding:0 22px;font:inherit;font-weight:700;font-size:14px;letter-spacing:0.08em;text-transform:uppercase;cursor:pointer;background:#C4532D;color:#FFFFFF;border:0">{{x.wbGuideTxt}}</button><button type="button" onClick="{{x.wbSkip}}" style="min-height:56px;padding:0 20px;font:inherit;font-weight:700;font-size:14px;letter-spacing:0.08em;text-transform:uppercase;cursor:pointer;background:transparent;color:#151311;border:2px solid #151311">Kihagyom ma</button></div></sc-if>\n' + _k2, 1)
# 2026-12-18: Mérés valódi adatokból; lábléc
_w0 = '<svg class="kd-chart" viewBox="0 0 640 250" role="img" aria-label="Testsúly'
assert b.count(_w0) == 1
_wi = b.index(_w0); _we = b.index('</svg>', _wi) + len('</svg>')
b = b[:_wi] + '<sc-if value="{{wNo}}" hint-placeholder-val="{{false}}"><p style="margin:0;font-size:16px;line-height:1.5">{{wNoTxt}}</p></sc-if><sc-if value="{{wOk}}" hint-placeholder-val="{{true}}">' + b[_wi:_we] + '</sc-if>' + b[_we:]
b = b.replace('Centiméter, 8 hete és most.', 'Centiméter. Az első mérésed (legfeljebb 8 hete) és most.')
b = b.replace('background:#8E877E"></span>8 hete</span>', 'background:#8E877E"></span>első mérés</span>')
b = b.replace('Izomtérkép · kondiedzo.hu', 'Kondiedző · kondiedzo.hu')
b = b.replace('<a href="adatvedelem.html">', '<a href="adatvedelem.html" style="display:inline-block;padding:12px 0;min-height:44px;box-sizing:border-box">')
b = b.replace('{{c.a}} → <strong style="color:#151311">{{c.b}}</strong> · {{c.diff}}', '{{c.a}}{{c.arr}}<strong style="color:#151311">{{c.b}}</strong>{{c.dot}}{{c.diff}}')
b = b.replace('linear-gradient(90deg,rgba(14,13,12,0.9) 0%,rgba(14,13,12,0.72) 55%,rgba(14,13,12,0.55) 100%)', 'linear-gradient(90deg,rgba(14,13,12,0.78) 0%,rgba(14,13,12,0.45) 55%,rgba(14,13,12,0.2) 100%)')
b = b.replace('position:absolute;left:16px;top:16px;background:#F3EFE8', 'position:absolute;right:12px;bottom:12px;background:#F3EFE8', 1)
_ins = '<sc-if value="{{x.hasMap}}" hint-placeholder-val="{{true}}"><div aria-hidden="true" style="position:absolute;left:10px;top:10px;width:104px;background:rgba(251,248,243,0.94);padding:6px 6px 7px;box-sizing:border-box;box-shadow:0 2px 10px rgba(0,0,0,0.25)"><div style="position:relative;width:92px;height:137px;overflow:hidden"><img src="{{x.mapPic}}" alt="" style="display:block;width:100%;height:100%;object-fit:cover"><sc-for list="{{x.mapDots}}" as="d" hint-placeholder-count="2"><span style="position:absolute;left:{{d.x}};top:{{d.y}};width:{{d.sz}};height:{{d.sz}};transform:translate(-50%,-50%);border-radius:50%;background:#D62828;opacity:{{d.op}};border:2px solid #FFFFFF;box-sizing:border-box"></span></sc-for></div><div style="margin-top:5px;font-family:\'Archivo Narrow\',sans-serif;font-size:11px;font-weight:700;letter-spacing:0.06em;text-transform:uppercase;color:#B3201F;line-height:1.2">Piros = dolgozik</div></div></sc-if>'
_k = '<img src="{{x.pic}}" alt="{{x.alt}}" style="display:block;width:100%;height:100%;object-fit:cover">'
assert b.count(_k) == 1
b = b.replace(_k, _k + _ins)
_h3 = '<h3 style="margin:0;font-family:\'Archivo\',sans-serif;font-stretch:78%;font-weight:800;text-transform:uppercase;letter-spacing:-0.01em;font-size:clamp(28px,2.8vw,40px);line-height:0.98">{{x.n}}</h3>'
assert b.count(_h3) == 1, b.count(_h3)
b = b.replace(_h3, _h3 + '<sc-if value="{{x.hasMap}}" hint-placeholder-val="{{true}}"><p style="margin:0;display:flex;align-items:center;gap:8px;font-size:16px;line-height:1.4"><span aria-hidden="true" style="flex:0 0 auto;width:14px;height:14px;border-radius:50%;background:#D62828"></span><span><strong>Pirossal jelölve: {{x.mapTxt}}</strong> – ez dolgozik a legjobban. <span style="color:#5F5850">{{x.mapSec}}</span></span></p></sc-if>')
# 2026-12-19: a „Lezárom így” csak kész gyakorlat után látszik
_lz = '<button type="button" onClick="{{finish}}" style="min-height:44px;background:transparent;border:0;padding:0;font:inherit;font-size:15px;text-decoration:underline;color:#ECE7DE;cursor:pointer">Lezárom így</button>'
if b.count(_lz) == 1 and '{{canLeft}}' not in b:
    b = b.replace(_lz, '<sc-if value="{{canLeft}}" hint-placeholder-val="{{true}}">' + _lz + '</sc-if>')
# 2026-12-20: Előfizetés gomb a fejlécben (asztalon), a fülsor végén (telefonon) és a belépő menü alján
_ne = '</sc-for></nav>\n<div style="position:relative">\n<sc-if value="{{notLogged}}"'
_tl = '\n</div></sc-if></div>\n</div></header>'
if '{{openSub}}' not in b:
    if b.count(_ne) == 1 and b.count(_tl) == 1:
        _tab = '<sc-if value="{{hasSub}}"><button type="button" id="kd-sub-tab" onClick="{{openSub}}" style="min-height:44px;padding:0 14px;background:transparent;border:0;border-bottom:3px solid transparent;color:#E9B49C;font:inherit;font-size:14px;font-weight:600;letter-spacing:0.08em;text-transform:uppercase;cursor:pointer">{{subTxt}}</button></sc-if>'
        _btn = '<sc-if value="{{hasSub}}" hint-placeholder-val="{{true}}"><button type="button" id="kd-sub-btn" onClick="{{openSub}}" style="min-height:44px;padding:0 14px;display:inline-flex;align-items:center;background:rgba(14,13,12,0.35);color:#ECE7DE;border:1px solid #6B645C;font:inherit;font-weight:700;font-size:14px;letter-spacing:0.08em;text-transform:uppercase;cursor:pointer">{{subTxt}}</button></sc-if>\n'
        _men = '\n<sc-if value="{{hasSub}}"><button type="button" onClick="{{openSub}}" style="min-height:44px;margin:4px 6px 0;padding:8px 0 0;background:transparent;border:0;border-top:1px solid #C9C1B4;font:inherit;font-size:15px;font-weight:600;text-decoration:underline;color:#151311;cursor:pointer;text-align:left">Előfizetés és kupon</button></sc-if>'
        b = b.replace(_ne, '</sc-for>' + _tab + '</nav>\n' + _btn + '<div style="position:relative">\n<sc-if value="{{notLogged}}"')
        b = b.replace(_tl, _men + _tl)
    else:
        print('FIGYELEM: az Előfizetés gomb helye nem található')
open(R + 'body.html', 'w').write(b)
print('body ok', len(b))
