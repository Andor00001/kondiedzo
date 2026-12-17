IDS = dict(
 mellgep='469b4323fdba2011e75c5a01a067268b', pillango='d1bf7a9487d5783e4207f9198410523e', lehuzo='3ed015b5f7caa0227df56398e5c45bf7', evezo='47d752389d19f38de8fbfebb579022f1',
 vallgep='e68315d057021bd7441e1f3c313a18dc', labtolo='db4fca29ac2f36bde021f1113a8f0b24', labnyujto='0a4f4be2b8d3fa195976734204fa19d1', labhajlito='254e6a2984f367803c16b8ba8a0806b9',
 csipotolo='24326c8ef21ddb86de33b14718ed70ef', hasgep='b481752ed755d1c157ed412a435819a2', kabel='ea750b110f6f62b6b7c651751bbaf4ef', sulyzo='b81a8c31156266590ae0db588d1341d2',
 labda='e9140c5539ff4b23696d8291dcab5a1d', kettlebell='d06de92c2a06218980c597051a58a1b3', futopad='bdeef21cbbf2a82aeb0169b7858ee6ff', kerekpar='5b74235ffbdbb36183754a414cd17633',
 hiper='d7ad57166a69940b5970daa7c0645e2e', vadligep='cb124949964c43b22838e285bac1a812',
 tape='0994b9a6f486e878c7a1da4b955d6b1e', gym2='71758c6fa19138751b5a0716dd9ea2c4', food1='b8806d582b2abf9969acc78795830a5f', food2='ca8b6b16683aaeb093ed700057f3a3bc', food3='8e56240b30130106c262afbce13f978f',
 hero='e21c1c9a6cdea7f1881b95831f66d40c', row='9349bb1663b5102b92a8aec8f7de9fc0', gym1='bb64255e14c778f9d71d664d7894118d', phone='3331e60055e9f6329660a88e5c06036e', trainer='3eb49224e4dcbddffcf456c89075ecb9',
 bodyf='a2d21f2402f5e7f6c112a3ffe0e470c8', bodyb='405ffbbdfd11dab92518183451f012d9', hands='9dafe4fbe65a5b378773b8422c22adf8', pin='f0ad33dcf578d86cec5207b2a047b922', hip='abfba4967a2b5c0bf26b1d7c292dfa03')
U = {k: '/_blob/' + v for k, v in IDS.items()}

MUSCLES = [['mell','Mell'],['vall','Váll'],['hat','Hát'],['bicepsz','Bicepsz'],['tricepsz','Tricepsz'],['has','Has'],['derek','Derék'],['farizom','Farizom'],['comb','Elülső comb'],['hcomb','Hátsó comb'],['vadli','Vádli']]

EQ_RAW = [
 ('mellgep','Mellgép','Gép'),('pillango','Pillangógép','Gép'),('lehuzo','Lehúzógép','Gép'),('evezo','Ülő evezőgép','Gép'),('vallgep','Vállból nyomó gép','Gép'),
 ('labtolo','Lábtoló gép','Gép'),('labnyujto','Lábnyújtó gép','Gép'),('labhajlito','Ülő lábhajlító gép','Gép'),('csipotolo','Csípőemelő gép','Gép'),('hasgep','Hasprés gép','Gép'),
 ('kabel','Kábeles torony','Gép'),('sulyzo','Kézisúlyzók és pad','Eszköz'),('labda','Gimnasztikai labda','Eszköz'),('kettlebell','Kettlebell','Eszköz'),
 ('futopad','Futópad','Gép'),('kerekpar','Szobakerékpár','Gép'),('hiper','Hiperextenziós pad','Eszköz'),('vadligep','Álló vádligép','Gép')]
EQ = {k: {'n': n, 'kind': kind, 'img': U[k]} for k, n, kind in EQ_RAW}
EQ['labtolo']['maker'] = '[A gyártó szövege kerül ide: beállítás, terhelhetőség, karbantartási tudnivalók.]'

def ex(id, n, eq, pri, sec, how): return {'id': id, 'n': n, 'eq': eq, 'pri': pri, 'sec': sec, 'how': how}
EX = [
 ex('mell1','Ülő mellnyomás','mellgep','mell',['tricepsz','vall'],['Állítsd az ülést úgy, hogy a fogantyú a mellkasod közepével legyen egy vonalban.','Told előre a fogantyút két másodperc alatt. A könyököd a végén maradjon egy kicsit hajlítva.','Három másodperc alatt engedd vissza, amíg a mellizmod megnyúlik.']),
 ex('mell2','Pillangó','pillango','mell',[],['Ülj egyenes háttal, a lapockád érjen a háttámlához.','Zárd a karod magad előtt enyhén hajlított könyökkel, és tartsd meg egy pillanatra.','Lassan nyiss vissza, csak addig, amíg a vállad kényelmesen engedi.']),
 ex('mell3','Kézisúlyzós nyomás padon','sulyzo','mell',['tricepsz','vall'],['Feküdj a padra, a talpad legyen a földön, a súlyzók a mellkasod két oldalán.','Nyomd fel a súlyzókat a mellkasod fölé, a csuklód maradjon egyenes.','Lassan engedd le, amíg a felkarod nagyjából vízszintes.']),
 ex('mell4','Fekvőtámasz, lábbal a labdán','labda','mell',['tricepsz','has'],['Tedd a lábszárad a labdára, a tenyered vállszélességben a földön.','Feszítsd meg a hasad, hogy a tested egyenes vonal legyen.','Engedd le a mellkasod a föld közelébe, majd nyomd ki magad.']),
 ex('vall1','Vállból nyomás gépen','vallgep','vall',['tricepsz'],['Állítsd az ülést úgy, hogy a fogantyú a vállad magasságából induljon.','Nyomd fel a fogantyút a fejed fölé, a derekad maradjon a háttámlán.','Lassan engedd vissza vállmagasságig.']),
 ex('vall2','Oldalemelés kézisúlyzóval','sulyzo','vall',[],['Állj egyenesen, a súlyzók a combod mellett, a könyököd enyhén hajlítva.','Emeld a karod oldalra vállmagasságig, lendület nélkül.','Lassan engedd vissza. Ha közben felhúzod a vállad, a súly túl nehéz.']),
 ex('hat1','Lehúzás mellhez','lehuzo','hat',['bicepsz'],['Rögzítsd a combod a párna alá, és fogd a rudat vállszélességnél kicsit szélesebben.','Húzd a rudat a mellkasod felső részéhez. A könyököd lefelé és hátra mozogjon.','Lassan engedd vissza, amíg a karod kinyúlik. A törzsed ne dőljön hátra.']),
 ex('hat2','Ülő evezés','evezo','hat',['bicepsz'],['Támaszd meg a talpad, a térded maradjon enyhén hajlítva, a hátad egyenes.','Húzd a fogantyút a köldöködhöz, és zárd össze a lapockád.','Lassan nyújtsd ki a karod, a törzsed közben ne billegjen.']),
 ex('hat3','Egykezes evezés kézisúlyzóval','sulyzo','hat',['bicepsz'],['Támaszkodj egy kézzel és egy térddel a padra, a hátad legyen vízszintes.','Húzd a súlyzót a csípőd mellé, a könyököd a tested mellett mozogjon.','Lassan engedd le, amíg a karod kinyúlik, aztán cserélj oldalt.']),
 ex('bi1','Bicepszhajlítás kábelen','kabel','bicepsz',[],['Állítsd a csigát alsó állásba, és fogd meg a fogantyút alsó fogással.','Hajlítsd be a karod, a könyököd maradjon a törzsed mellett.','Lassan engedd vissza majdnem teljesen nyújtott karig.']),
 ex('bi2','Bicepszhajlítás kézisúlyzóval','sulyzo','bicepsz',[],['Állj egyenesen, a tenyered nézzen előre, a könyököd a törzsed mellett.','Hajlítsd be a karod lendület nélkül, fent szorítsd meg egy pillanatra.','Lassan engedd vissza. A felkarod végig maradjon mozdulatlan.']),
 ex('tri1','Tricepsz letolás kötéllel','kabel','tricepsz',[],['Állítsd a csigát felső állásba, és fogd meg a kötél két végét.','Told le a kötelet a combodig, a könyököd maradjon a törzsed mellett.','Lassan engedd vissza derékszögig.']),
 ex('tri2','Tricepsznyújtás fej fölött','sulyzo','tricepsz',[],['Ülj le a padra, és fogj két kézzel egy súlyzót a fejed fölé.','Engedd a súlyzót a tarkód mögé, a könyököd mutasson előre.','Nyújtsd ki a karod. A könyököd ne nyíljon oldalra.']),
 ex('has1','Hasprés gépen','hasgep','has',[],['Állítsd be az ülést, és fogd meg a fogantyúkat.','Kilégzésre gömbölyítsd előre a törzsed. A hasad dolgozzon, ne a karod húzzon.','Lassan engedd vissza, a súly ne koppanjon le.']),
 ex('has2','Hasprés labdán','labda','has',[],['Feküdj a labdára úgy, hogy a derekad megtámaszkodjon, a talpad a földön.','Kilégzésre emeld meg a vállad, a nyakad maradjon laza.','Lassan ereszkedj vissza, amíg a hasad megnyúlik.']),
 ex('derek1','Törzsemelés padon','hiper','derek',['farizom','hcomb'],['Állítsd a párnát a csípőcsontod alá, a sarkad rögzítsd a görgő alatt.','Egyenes háttal ereszkedj le, ameddig kényelmes.','Emelkedj vissza, amíg a tested egy vonalba kerül. Ne homoríts tovább.']),
 ex('derek2','Törzsemelés labdán','labda','derek',['farizom'],['Feküdj hassal a labdára, a lábfejed támaszd a falnak vagy a földnek.','Emeld meg a mellkasod, amíg a tested egyenes vonal.','Tartsd meg egy pillanatra, majd lassan ereszkedj vissza.']),
 ex('far1','Csípőemelés gépen','csipotolo','farizom',['hcomb'],['Támaszd a lapockád a párnának, a hevedert húzd a csípődre.','Told fel a csípőd, amíg a combod és a törzsed egy vonalba kerül, és szorítsd meg a farizmod.','Lassan engedd le. Az állad maradjon a mellkasod felé.']),
 ex('far2','Kettlebell lendítés','kettlebell','farizom',['hcomb','derek'],['Állj vállszélesnél kicsit szélesebb terpeszbe, a kettlebell előtted a földön.','Told hátra a csípőd egyenes háttal, majd a csípődből lendítsd a súlyt mellmagasságig.','A karod csak vezeti a súlyt. A munkát a csípőd végzi.']),
 ex('far3','Kábeles hátrarúgás','kabel','farizom',[],['Csatold a bokapántot az alsó csigához, és kapaszkodj meg a toronyban.','Nyújtott lábbal told hátra a lábad, a derekad ne homorítson.','Lassan engedd vissza, aztán cserélj lábat.']),
 ex('comb1','Lábtolás','labtolo','comb',['farizom'],['Tedd a talpad vállszélességben a lap közepére, a derekad simuljon a háttámlára.','Engedd le a súlyt, amíg a térded nagyjából derékszögben hajlik.','Told ki, de a térded ne feszítsd ki teljesen.']),
 ex('comb2','Lábnyújtás','labnyujto','comb',[],['Állítsd a háttámlát úgy, hogy a térded a gép forgáspontjával legyen egy vonalban.','Nyújtsd ki a lábad, fent tartsd meg egy másodpercig.','Lassan engedd vissza. A csípőd ne emelkedjen el az ülésről.']),
 ex('comb3','Serlegguggolás kettlebell-lel','kettlebell','comb',['farizom'],['Fogd a kettlebellt két kézzel a mellkasod elé, a lábad vállszélességben.','Guggolj le egyenes háttal, a térded a lábfejed irányába mozogjon.','A sarkadból told fel magad.']),
 ex('hcomb1','Ülő lábhajlítás','labhajlito','hcomb',[],['Állítsd a párnát a combod fölé, a görgőt a bokád mögé.','Hajlítsd be a lábad, amennyire tudod, és tartsd meg egy pillanatra.','Lassan engedd vissza majdnem nyújtott lábig.']),
 ex('hcomb2','Román felhúzás kézisúlyzóval','sulyzo','hcomb',['farizom','derek'],['Állj csípőszéles terpeszben, a súlyzók a combod előtt, a térded enyhén hajlítva.','Told hátra a csípőd, és engedd a súlyzókat a lábszárad közepéig egyenes háttal.','A farizmodból állj vissza. A súlyzók maradjanak közel a lábadhoz.']),
 ex('hcomb3','Lábhajlítás labdán','labda','hcomb',['farizom'],['Feküdj hanyatt, a sarkad a labdán, és emeld meg a csípőd.','Húzd a labdát a feneked felé a sarkaddal.','Lassan gurítsd vissza, a csípőd közben maradjon fent.']),
 ex('vadli1','Vádliemelés gépen','vadligep','vadli',[],['Állj a lépcső szélére a talpad elülső részével, a vállad a párnák alatt.','Emelkedj lábujjhegyre, fent tartsd meg egy másodpercig.','Lassan engedd le a sarkad a lépcső szintje alá.']),
 ex('vadli2','Vádliemelés kézisúlyzóval','sulyzo','vadli',[],['Állj egy lépcső szélére, egyik kezedben súlyzó, a másikkal kapaszkodj.','Emelkedj lábujjhegyre, és tartsd meg egy másodpercig.','Lassan engedd le a sarkad, amennyire a bokád engedi.']),
]
WARM = [
 {'id':'w1','n':'Bemelegítés szobakerékpáron','eq':'kerekpar','pri':'','sec':[],'time':'6–8 perc','pace':'könnyű','min':7,'how':['Állítsd az ülést csípőmagasságba.','Tekerj könnyű ellenállással, olyan tempóban, hogy közben tudj beszélni.','Az utolsó percben emeld meg egy kicsit a tempót.']},
 {'id':'w2','n':'Bemelegítés futópadon','eq':'futopad','pri':'','sec':[],'time':'6–8 perc','pace':'tempós séta','min':7,'how':['Indíts lassú sétával, és fogd a kapaszkodót, amíg a szalag felgyorsul.','Gyalogolj tempósan, enyhe emelkedőn.','A végén lassíts vissza sétára, mielőtt leszállsz.']},
]
CARDIO = {'id':'c1','n':'Gyaloglás emelkedőn','eq':'futopad','pri':'','sec':[],'time':'20–25 perc','pace':'beszélgetős','min':22,'how':['Állíts be enyhe emelkedőt.','Olyan tempót válassz, amelynél még tudsz beszélni, de énekelni már nem.','Az utolsó két percben lassíts vissza sétára.']}

DOSE = {
 'izom': {'sets':'3','setsN':3,'reps':'8–12','rest':'90 mp','min':7},
 'fogy': {'sets':'3','setsN':3,'reps':'12–15','rest':'45 mp','min':5},
 'ero': {'sets':'4','setsN':4,'reps':'4–6','rest':'2–3 perc','min':12},
 'forma': {'sets':'2','setsN':2,'reps':'10–12','rest':'60 mp','min':4},
}
CAUTION = [
 {'id':'terd','n':'Térd','ex':['comb1','comb2','comb3'],'t':'Térdpanasznál kis súllyal, fájdalommentes tartományban dolgozz. Ha fáj, hagyd ki.'},
 {'id':'derek','n':'Derék','ex':['derek1','derek2','far2','hcomb2'],'t':'Derékpanasznál kis súllyal kezdd, végig egyenes háttal. Ha fáj, hagyd ki.'},
 {'id':'vall','n':'Váll','ex':['vall1','vall2','mell1','mell3'],'t':'Vállpanasznál ne menj a fájdalmas tartományba: kisebb súly, rövidebb mozgás.'},
]
GYMS = {
 'oxy': {'n':'Oxygen Wellness Naphegy','c':'Budapest I. kerület','img':U['gym1'],'alt':'Edzőterem nagy ablakokkal',
         'eq':['mellgep','pillango','lehuzo','evezo','vallgep','labtolo','labnyujto','labhajlito','csipotolo','hasgep','kabel','sulyzo','hiper','vadligep','futopad','kerekpar']},
 'minta': {'n':'[MÁSIK TEREM NEVE]','c':'[VÁROS]','img':U['gym2'],'alt':'Kis edzőterem téglafalú műhelyben',
         'eq':['sulyzo','kabel','labda','kettlebell','labtolo','lehuzo','futopad']},
}
SPOTS = [['vall',32,22,'l','f'],['vall',66,22,'r','f'],['mell',42,27,'r','f'],['bicepsz',31,32,'l','f'],['has',50,37,'r','f'],['comb',57,66,'r','f'],
 ['hat',39,29,'r','b'],['vall',67,22,'r','b'],['tricepsz',27,33,'l','b'],['derek',50,39,'r','b'],['farizom',58,52,'r','b'],['hcomb',42,66,'l','b'],['vadli',61,77,'r','b']]
RAMP = [
 {'w':'1. hét','t':'Betanulás. Gépbeállítás és technika, könnyű súly, két ismétlés maradjon benned.'},
 {'w':'2. hét','t':'Minden gyakorlatnál egy sorozattal több.'},
 {'w':'3. hét','t':'Ahol minden sorozat megvolt, ott 2,5–5 százalékkal több súly.'},
 {'w':'4. hét','t':'Könnyebb hét: fele annyi sorozat, pihensz.'},
]
FIELDS = [['suly','Testsúly','kg'],['mag','Magasság','cm'],['derek','Derék','cm'],['mell','Mellkas','cm'],['felkar','Felkar','cm'],['comb','Comb','cm']]
WHIST = [82.4, 82.1, 81.8, 81.3, 81.1, 80.8, 80.4]
CIRC = [['derek','Derék',92],['mell','Mellkas',101],['felkar','Felkar',35],['comb','Comb',57]]
THIST = [2, 3, 3, 2, 3, 3, 2]
FOOD = {
 'izom': {'ev':'Enyhe többlet','et':'Egy kicsivel többet egyél, mint amennyit elégetsz. Ha a súlyod hetek óta nem mozdul, tegyél a tányérra még egy kis adag köretet.',
          'lead':'Az izom edzéstől nő, de ételből épül. Két dolog számít: elég fehérje minden nap, és annyi energia, hogy legyen miből építkezni.'},
 'fogy': {'ev':'Mérsékelt hiány','et':'Kicsivel kevesebbet egyél, mint amennyit elégetsz. A heti fél kiló körüli tempó hosszú távon is tartható.',
          'lead':'A fogyás a konyhában dől el, az edzés azt védi, hogy közben izmot ne veszíts. Ezért a fehérje fogyás alatt is maradjon magasan.'},
 'ero': {'ev':'Szinten tartás','et':'Egyél annyit, amennyit elégetsz. Üres raktárral nem megy a nehéz súly.',
         'lead':'Az erőhöz feltöltött raktár kell. Ne éhesen menj edzeni, és a fehérjét oszd el a nap során.'},
 'forma': {'ev':'Szinten tartás','et':'Egyél annyit, amennyit elégetsz. Nem kell számolnod, elég a tányérszabály.',
           'lead':'Ha a cél a jó közérzet, nem kell számolgatnod. Elég, ha minden főétkezésben van fehérje és zöldség.'},
}
MEALS = [
 {'w':'Reggeli','n':'Túró zabpehellyel és almával, mellé két főtt tojás','p':'kb. 40 g fehérje'},
 {'w':'Ebéd','n':'Grillezett csirkemell rizzsel és párolt zöldséggel','p':'kb. 35 g fehérje'},
 {'w':'Edzés után','n':'Kefir vagy natúr joghurt egy banánnal','p':'kb. 10–15 g fehérje'},
 {'w':'Vacsora','n':'Háromtojásos rántotta teljes kiőrlésű kenyérrel, paradicsommal, paprikával','p':'kb. 25 g fehérje'},
]
SUPPS = [
 {'n':'Kreatin-monohidrát','v':'Megéri','t':'Napi 3–5 gramm, minden nap. Az erőedzéshez a legalaposabban vizsgált kiegészítő.','vbg':'#151311','vfg':'#F3EFE8','vbd':'1.5px solid #151311'},
 {'n':'Tejsavófehérje','v':'Ha kell','t':'Akkor hasznos, ha étellel nem jön össze a napi fehérje. Kényelmes, de nem kötelező.','vbg':'transparent','vfg':'#151311','vbd':'1.5px solid #151311'},
 {'n':'Koffein','v':'Ha kell','t':'Edzés előtt adhat egy kis lendületet. Késő délután inkább hagyd ki, az alvás többet ér.','vbg':'transparent','vfg':'#151311','vbd':'1.5px solid #151311'},
 {'n':'Zsírégető tabletták','v':'Hagyd ki','t':'A hatásuk csekély vagy nem igazolt. Amit biztosan fogyasztanak, az a pénztárcád.','vbg':'transparent','vfg':'#5F5850','vbd':'1.5px dashed #8E877E'},
 {'n':'BCAA','v':'Hagyd ki','t':'Ha elég fehérjét eszel, ugyanezt már megkaptad.','vbg':'transparent','vfg':'#5F5850','vbd':'1.5px dashed #8E877E'},
]
ARTS = [
 {'id':'a1','cat':'fogy','catN':'Fogyás','min':'3 perc','img':U['hip'],'alt':'Nő csípőemelő gépen, ablakfényben',
  't':'A hasgéptől nem megy le a has','lead':'Rossz hír és jó hír egyszerre.',
  'body':['Szinte mindenki így kezdi: hasprés, minden nap, mert a has a gond. Érthető. Csak a test nem így működik.',
          'A zsírt a szervezet az egész testről bontja, és nem onnan veszi el, ahol éppen az izom dolgozik. A kutatások többsége nem talált különbséget az edzett és a nem edzett testrész között. Néhány kisebb vizsgálat mutatott helyi hatást, de ez kevés ahhoz, hogy erre építs.',
          'Akkor mire jó a hasgép? Erősebb törzsre. Ez számít a tartásodnál, a guggolásnál, a cipekedésnél. És amikor a zsír lejjebb megy, lesz mit megmutatni alatta.',
          'Ami a hasi zsíron tényleg segít: kicsivel kevesebb kalória, mint amennyit elégetsz, elég fehérje, heti két-három erőedzés és sok séta. Unalmas. Működik.']},
 {'id':'a2','cat':'izom','catN':'Izomépítés','min':'3 perc','img':U['food2'],'alt':'Reggeli felülről: túró zabpehellyel, főtt tojás, kávé',
  't':'Mennyi fehérje kell valójában?','lead':'Kevesebb, mint a dobozon áll. Több, mint amit most eszel.',
  'body':['A fehérjeporos doboz szerint sosem elég. A valóság nyugodtabb.',
          'Aki rendszeresen edz, annak a sporttáplálkozási ajánlások szerint napi 1,4–2 gramm fehérje elég testsúly-kilónként. Egy 80 kilós embernél ez nagyjából 110–160 gramm.',
          'Ez étellel is összejön: túró, tojás, csirke, hal, hüvelyesek. A por kényelmi megoldás, nem belépő.',
          'Egy dolog számít még: oszd el. Három-négy étkezés, mindegyikben egy-két tenyérnyi fehérje. Az Étkezés fülön kiszámoljuk a te számodat.']},
 {'id':'a3','cat':'izom','catN':'Izomépítés','min':'3 perc','img':U['pin'],'alt':'Kéz a súlyoszlop rögzítőtüskéjén',
  't':'Az első négy hét: ne a súlyt hajszold','lead':'A kezdők leggyakoribb hibája nem a lustaság.',
  'body':['Hanem a sietség. Az első hetekben főleg az idegrendszered tanul: melyik izom mikor feszüljön. Ettől leszel erősebb, még mielőtt az izom látványosan nőne.',
          'Ezért az első hónapban a mozdulat a fontos. Olyan súlyt válassz, amellyel a sorozat végén még két ismétlés benned marad.',
          'Az izomláz nem a jó edzés mércéje. Ha két nap múlva nem tudsz lemenni a lépcsőn, az sok volt, nem hatásos.',
          'A terved is így épül: betanulás, aztán egy sorozattal több, aztán egy kicsivel több súly, végül egy könnyebb hét. Ha van edződ, mutasd meg neki. Ő a te mozgásodhoz igazítja.']},
 {'id':'a4','cat':'fogy','catN':'Fogyás','min':'3 perc','img':U['row'],'alt':'Nő ülő evezésen, ablakon besütő fényben',
  't':'Miért áll meg a mérleg a harmadik héten?','lead':'Nem rontottál el semmit.',
  'body':['Az első két hétben gyorsan megy. Aztán megáll, és jön a pánik.',
          'Az elején a leadott súly jó része víz. Amikor ez elfogy, a mérleg lassabb tempóra vált, pedig a zsír ugyanúgy megy tovább.',
          'Ezért ne a napi számot nézd. Mérd magad hetente két-háromszor, ugyanabban a napszakban, és a heti átlagot figyeld. A Mérés fülön ezt látod grafikonon.',
          'Ha három hétig tényleg semmi nem mozdul, nézd meg az adagokat és az alvást. És ne vágj tovább drasztikusan: az éhezést senki nem bírja sokáig.']},
]
DATA = {'muscles': MUSCLES, 'eq': EQ, 'ex': EX, 'warm': WARM, 'cardio': CARDIO, 'dose': DOSE, 'caution': CAUTION, 'gyms': GYMS, 'spots': SPOTS, 'ramp': RAMP,
        'fields': FIELDS, 'wHist': WHIST, 'circ': CIRC, 'tHist': THIST, 'food': FOOD, 'meals': MEALS, 'supps': SUPPS, 'arts': ARTS}

# ---- 2026-12-15: profil, saját eszköz, mozgó képek ----
import json as _json, os as _os
IDS2 = dict(m_vekony='6307337bf79de96535ba815bac721d66', m_telt='e46094200eb5b01ecdc05fdeedd1040d', f_front='081cb344644d97b7f13f6804e5d440d9', f_back='4b6ba218cb0853bdf282a0758a6da83c',
            f_vekony='020c14f3c47b3904db56b409c95ecaf1', f_telt='e3a4fd05367cc27f4d8a84a402c1a2fc', gumi='a58285a1629b2fd18f42929b89a397a9', foto='28c0528253c241d2b7d7aee8d5354289')
U.update({k: '/_blob/' + v for k, v in IDS2.items()})
EQ['gumi'] = {'n': 'Gumiszalag', 'kind': 'Eszköz', 'img': U['gumi']}
EX += [
 ex('gumi1','Evezés gumiszalaggal','gumi','hat',['bicepsz'],['Rögzítsd a szalagot derékmagasságban egy stabil ponthoz, és fogd meg két kézzel.','Húzd a könyököd hátra a törzsed mellett, és zárd össze a lapockád.','Lassan engedd vissza, a szalag végig maradjon feszes.']),
 ex('gumi2','Széthúzás gumiszalaggal','gumi','vall',['hat'],['Fogd a szalagot vállszélességben, nyújtott karral a mellkasod előtt.','Húzd szét a szalagot, amíg a mellkasodhoz ér.','Lassan engedd vissza. A vállad ne húzd fel.']),
 ex('gumi3','Oldalra lépés gumiszalaggal','gumi','farizom',[],['Tedd a rövid szalagot a térded fölé, és ereszkedj enyhe guggolásba.','Lépj oldalra, a szalag végig maradjon feszes.','Tíz lépés az egyik irányba, tíz vissza.']),
 ex('gumi4','Guggolás gumiszalaggal','gumi','comb',['farizom'],['Állj a hosszú szalagra vállszélességben, a másik végét tartsd a vállad előtt.','Guggolj le egyenes háttal, a térded a lábfejed irányába mozogjon.','A sarkadból told fel magad a szalag ellenében.']),
]
_ap = '/home/claude/izom/app/anim.json'
ANIM = _json.load(open(_ap)) if _os.path.exists(_ap) else {}
for _x in EX:
    if _x['id'] in ANIM: _x['anim'] = '/_blob/' + ANIM[_x['id']]
SPOTS_F = [['vall',34,22,'l','f'],['vall',65,22,'r','f'],['mell',44,26,'r','f'],['bicepsz',33,29,'l','f'],['has',50,35,'r','f'],['comb',57,62,'r','f'],
 ['hat',40,30,'r','b'],['vall',61,22,'r','b'],['tricepsz',32,29,'l','b'],['derek',50,37,'r','b'],['farizom',56,49,'r','b'],['hcomb',42,64,'l','b'],['vadli',58,76,'r','b']]
DATA.update({
 'spots': {'ferfi': SPOTS, 'no': SPOTS_F},
 'maps': {'ferfi': {'f': U['bodyf'], 'b': U['bodyb']}, 'no': {'f': U['f_front'], 'b': U['f_back']}},
 'bodies': {'ferfi': [['vekony','Vékony',U['m_vekony']],['atl','Atletikus',U['bodyf']],['telt','Teltebb',U['m_telt']]],
            'no': [['vekony','Vékony',U['f_vekony']],['atl','Atletikus',U['f_front']],['telt','Teltebb',U['f_telt']]]},
 'ages': [['18','18–29'],['30','30–44'],['45','45–59'],['60','60+']],
 'own': [['kettlebell','Kettlebell'],['labda','Gimnasztikai labda'],['sulyzo','Kézisúlyzó'],['gumi','Gumiszalag']],
 'hard': ['far2','mell4','hcomb3'],
 'restUp': {'45 mp':'60 mp','60 mp':'90 mp','90 mp':'2 perc','2–3 perc':'3 perc'},
})

# ---- 2026-12-15b: új izomcsoportok (alkar, csuklya, nyak, has részei, belső/külső comb) ----
MUSCLES[:] = [['mell','Mell'],['vall','Váll'],['csuklya','Csuklyásizom'],['nyak','Nyak'],['hat','Hát'],['bicepsz','Bicepsz'],['tricepsz','Tricepsz'],['alkar','Alkar'],
 ['has','Egyenes hasizom'],['ferde','Ferde hasizom'],['alsohas','Alsó has'],['derek','Derék'],['farizom','Farizom'],['comb','Elülső comb'],['hcomb','Hátsó comb'],
 ['kozelito','Belső comb'],['tavolito','Külső comb, csípő'],['vadli','Vádli']]
for _x in EX:
    if _x['id'] in ('bi1','bi2','hat3'): _x['sec'] = _x['sec'] + ['alkar']
    if _x['id'] in ('hat2','gumi2'): _x['sec'] = _x['sec'] + ['csuklya']
    if _x['id'] == 'gumi3': _x['sec'] = _x['sec'] + ['tavolito']
    if _x['id'] == 'far3': _x['sec'] = _x['sec'] + ['tavolito']
EX += [
 ex('alk1','Csuklóhajlítás kézisúlyzóval','sulyzo','alkar',[],['Ülj a pad szélére, az alkarod feküdjön a combodon, tenyér felfelé.','Csak a csuklódból emeld fel a súlyzót, lassan.','Engedd le, amíg az ujjaid kicsit kinyílnak, aztán zárd újra.']),
 ex('alk2','Farmerséta kettlebell-lel','kettlebell','alkar',['csuklya','has'],['Fogj egy-egy kettlebellt két kézbe, állj egyenesen.','Sétálj rövid, nyugodt lépésekkel, a vállad maradjon lent.','Egy sorozat kb. 30 méter vagy 40 másodperc.']),
 ex('csu1','Vállvonogatás kézisúlyzóval','sulyzo','csuklya',['alkar'],['Állj egyenesen, a súlyzók lógjanak a tested mellett.','Húzd a vállad egyenesen a füled felé, ne körözz vele.','Tartsd meg egy pillanatra, és lassan engedd le.']),
 ex('csu2','Arcra húzás kötéllel','kabel','csuklya',['vall','hat'],['Állítsd a csigát fejmagasságba, fogd meg a kötél két végét.','Húzd a kötelet az arcod felé, a könyököd menjen kifelé és felfelé.','Szorítsd össze a lapockádat, aztán lassan engedd vissza.']),
 ex('nyak1','Nyak-izometria labdával a falnál','labda','nyak',[],['Állj a fal elé, a labdát szorítsd a homlokod és a fal közé.','Nyomd a labdát enyhén, a fejed ne mozduljon. Tartsd 10 másodpercig.','Ismételd hátul, a tarkóddal, majd oldalt. Csak enyhe nyomás, rántás nélkül.']),
 ex('fer1','Favágó mozdulat kábelen','kabel','ferde',['has','vall'],['Állítsd a csigát vállmagasság fölé, állj oldalt a toronyhoz.','Két kézzel húzd a fogantyút átlósan le, a csípőd ellentétes oldala felé.','A törzsed forduljon, a karod maradjon nyújtva. Lassan engedd vissza.']),
 ex('fer2','Törzsfordítás kettlebell-lel','kettlebell','ferde',['has'],['Ülj le, hajlított térddel, dőlj kicsit hátra egyenes háttal.','A kettlebellt a mellkasod előtt tartva fordulj jobbra, majd balra.','A vállad forduljon, ne csak a karod. Lassú, egyenletes tempó.']),
 ex('alh1','Térdhúzás labdán','labda','alsohas',['has','vall'],['Menj fekvőtámaszba, a sípcsontod legyen a labdán.','Húzd a térded a mellkasod felé, a labda guruljon előre.','Lassan told vissza, a derekad ne essen be.']),
 ex('alh2','Fordított hasprés padon','sulyzo','alsohas',['has'],['Feküdj a padra, fogd meg a pad végét a fejed mögött.','Emeld a térded a mellkasod felé, a csípőd jöjjön el kicsit a padtól.','Lassan engedd vissza, lendület nélkül.']),
 ex('koz1','Combközelítés kábelen','kabel','kozelito',[],['Rögzítsd a bokapántot az alsó csigán, állj oldalt a toronyhoz.','A belső lábadat húzd át a tested előtt a másik láb felé.','Lassan engedd vissza, a felsőtested maradjon egyenes.']),
 ex('tav1','Combtávolítás kábelen','kabel','tavolito',['farizom'],['Rögzítsd a bokapántot a külső lábadra, a torony a másik oldaladon legyen.','Emeld a lábad oldalra, amíg a csípőd nem billen.','Lassan engedd vissza középre.']),
]
SPOTS[:] = [q for q in SPOTS if q[0] != 'has'] + [['has',50,32,'r','f'],['alsohas',50,41,'l','f'],['ferde',60,37,'r','f'],['alkar',22,46,'l','f'],['nyak',50,17,'r','f'],
 ['kozelito',45,64,'l','f'],['tavolito',34,55,'l','f'],['csuklya',50,21,'l','b'],['alkar',79,42,'r','b'],['tavolito',37,48,'l','b']]
SPOTS_F[:] = [q for q in SPOTS_F if q[0] != 'has'] + [['has',50,31,'r','f'],['alsohas',50,40,'l','f'],['ferde',58,36,'r','f'],['alkar',25,46,'l','f'],['nyak',50,16,'r','f'],
 ['kozelito',46,63,'l','f'],['tavolito',37,52,'l','f'],['csuklya',50,20,'l','b'],['alkar',69,43,'r','b'],['tavolito',38,47,'l','b']]
CAUTION.append({'id':'nyak','n':'Nyak','ex':['nyak1','csu1','csu2'],'t':'Nyakpanasznál csak enyhe nyomással, rántás nélkül dolgozz. Ha fáj, hagyd ki.'})
GYMS['oxy']['eq'] = GYMS['oxy']['eq'] + ['labda','kettlebell']

# ---- 2026-12-17: szabadtéri kondipark, saját testsúly, katalógus a saját helyekhez ----
def exr(id, n, eq, pri, sec, how, reps=None):
    x = ex(id, n, eq, pri, sec, how)
    if reps: x['reps'] = reps
    return x
NEW_EQ = [('rud','Húzódzkodó rúd','Szabadtéri'),('korlat','Tolódzkodó korlát','Szabadtéri'),('alacsonyrud','Alacsony rúd','Szabadtéri'),('haspad','Döntött haspad','Szabadtéri'),
 ('k_mell','Szabadtéri mellnyomó gép','Szabadtéri'),('k_lehuzo','Szabadtéri lehúzó gép','Szabadtéri'),('k_evezo','Szabadtéri evezőgép','Szabadtéri'),('k_labtolo','Szabadtéri lábtoló gép','Szabadtéri'),
 ('k_ellipszis','Légjáró','Szabadtéri'),('k_csavaro','Derékcsavaró korong','Szabadtéri'),('pad','Pad vagy lépcső','Tárgy'),('talaj','Saját testsúly, matrac','Eszköz nélkül')]
LOCAL_IMGS = [k for k, _, _ in NEW_EQ]
for k, n, kind in NEW_EQ: EQ[k] = {'n': n, 'kind': kind, 'img': 'img/' + k + '.jpg'}
EX += [
 exr('rud1','Húzódzkodás','rud','hat',['bicepsz','alkar'],['Fogd meg a rudat felső fogással, vállszélességnél kicsit szélesebben, és függeszkedj nyújtott karral.','Húzd fel magad, amíg az állad a rúd fölé ér. A könyököd lefelé és hátra mozogjon.','Lassan ereszkedj vissza nyújtott karig. Ha még nem megy, ugorj fel, és csak a leengedést csináld lassan.'],'3–8'),
 exr('rud2','Függeszkedés','rud','alkar',['hat','vall'],['Fogd meg a rudat vállszélességben, és engedd le a lábad a földről.','A vállad húzd egy kicsit lefelé, a füledtől távol. Ne lógj lazán.','Tartsd meg, amíg a fogásod bírja, aztán lépj le. Ne ugorj.'],'20–30 mp'),
 exr('rud3','Térdemelés függésben','rud','alsohas',['has','alkar'],['Függeszkedj a rúdon nyújtott karral, a lábad legyen zárva.','Húzd fel a térded a mellkasod felé, lendület nélkül.','Lassan engedd vissza. Ha himbálózol, állj meg két ismétlés között.']),
 exr('kor1','Tolódzkodás','korlat','tricepsz',['mell','vall'],['Támaszkodj fel a két korlátra nyújtott karral, a vállad maradjon lent.','Ereszkedj le, amíg a felkarod nagyjából vízszintes. A könyököd hátrafelé mozogjon.','Nyomd ki magad nyújtott karig. Ha a vállad fáj, ne menj ilyen mélyre.'],'5–10'),
 exr('kor2','Térdemelés támaszban','korlat','alsohas',['has'],['Támaszkodj fel a korlátra nyújtott karral, a törzsed legyen egyenes.','Húzd fel a térded csípőmagasságig, és tartsd meg egy pillanatra.','Lassan engedd le a lábad. A vállad közben ne essen a füledhez.']),
 exr('ala1','Döntött húzódzkodás','alacsonyrud','hat',['bicepsz','csuklya'],['Feküdj a rúd alá, fogd meg vállszélességben, a sarkad a földön, a tested egyenes.','Húzd a mellkasod a rúdhoz, és zárd össze a lapockád.','Lassan engedd vissza nyújtott karig. Minél vízszintesebb a tested, annál nehezebb.']),
 exr('ala2','Döntött fekvőtámasz rúdon','alacsonyrud','mell',['tricepsz','vall'],['Támaszkodj a rúdra vállszélességben, lépj hátra, amíg a tested egyenes vonal.','Engedd a mellkasod a rúdhoz, a könyököd kb. 45 fokban álljon a törzsedhez.','Nyomd ki magad. A csípőd ne lógjon be.']),
 exr('hp1','Felülés döntött padon','haspad','has',[],['Akaszd be a lábfejed a görgő alá, a kezed tedd a mellkasodra.','Kilégzésre gömbölyítsd fel a törzsed, amíg a hasad teljesen megfeszül.','Lassan ereszkedj vissza, a derekad érjen le utoljára.']),
 exr('hp2','Felülés törzsfordítással','haspad','ferde',['has'],['Akaszd be a lábfejed, a kezed tedd a halántékodhoz.','Felülés közben fordítsd a törzsed, a könyököd menjen az ellentétes térded felé.','Lassan ereszkedj vissza, és a következőnél fordulj a másik oldalra.']),
 exr('km1','Mellnyomás szabadtéri gépen','k_mell','mell',['tricepsz','vall'],['Ülj be, a hátad támaszkodjon a háttámlának, és fogd meg a két fogantyút.','Told előre a fogantyúkat két másodperc alatt. A gép a saját testsúlyodat emeli.','Három másodperc alatt engedd vissza. Ha könnyű, lassíts még a visszaúton.']),
 exr('kl1','Lehúzás szabadtéri gépen','k_lehuzo','hat',['bicepsz'],['Ülj be, és fogd meg a fejed fölötti fogantyúkat.','Húzd le a fogantyúkat vállmagasságig. A könyököd lefelé és hátra mozogjon.','Lassan engedd vissza, amíg a karod kinyúlik.']),
 exr('ke1','Evezés szabadtéri gépen','k_evezo','hat',['bicepsz','csuklya'],['Ülj be, a talpad támaszd a lábtartóra, a hátad legyen egyenes.','Húzd magad felé a karokat, és zárd össze a lapockád.','Lassan nyújtsd ki a karod. A törzsed közben ne dőljön előre-hátra.']),
 exr('kt1','Lábtolás szabadtéri gépen','k_labtolo','comb',['farizom'],['Ülj be, a talpad tedd vállszélességben a lábtartó lapra.','Told ki magad, de a térded ne feszítsd ki teljesen.','Lassan engedd vissza, amíg a térded nagyjából derékszögben hajlik.']),
 exr('kc1','Törzscsavarás korongon','k_csavaro','ferde',['has'],['Állj a korongra, és fogd meg a kapaszkodót mindkét kézzel.','A vállad maradjon előre, a csípődet fordítsd jobbra, majd balra.','Lassan, kis mozgással dolgozz. Ne lendítsd, a derekad nem szereti.'],'10–15 oldalanként'),
 exr('pad1','Fellépés padra','pad','comb',['farizom'],['Állj a pad vagy a lépcső elé, és lépj fel rá az egyik lábaddal, teljes talppal.','Told fel magad a fenti lábadból, amíg kiegyenesedsz. A lenti láb ne rúgjon el.','Lassan lépj vissza, és a sorozat végén cserélj lábat.'],'8–12 lábanként'),
 exr('pad2','Tolódzkodás padon','pad','tricepsz',['vall'],['Ülj a pad szélére, a tenyered a csípőd mellett, az ujjaid előre néznek.','Csúsztasd le a feneked a padról, és ereszkedj le, amíg a könyököd derékszögben hajlik.','Nyomd ki magad. A hátad maradjon közel a padhoz.']),
 exr('pad3','Bolgár kitörés','pad','farizom',['comb'],['Állj egy nagy lépésnyire a pad elé, a hátsó lábfejed tedd fel a padra.','Ereszkedj le egyenes törzzsel, amíg az elülső combod nagyjából vízszintes.','Az elülső sarkadból told fel magad. A sorozat végén cserélj lábat.'],'6–10 lábanként'),
 exr('pad4','Vádliemelés lépcsőn','pad','vadli',[],['Állj a lépcső szélére a talpad elülső részével, és kapaszkodj meg.','Emelkedj lábujjhegyre, fent tartsd meg egy másodpercig.','Lassan engedd le a sarkad a lépcső szintje alá.'],'12–20'),
 exr('t1','Guggolás','talaj','comb',['farizom'],['Állj vállszéles terpeszbe, a lábfejed nézzen enyhén kifelé.','Told hátra a csípőd, és guggolj le egyenes háttal, amíg a combod vízszintes.','A sarkadból állj fel. A térded a lábfejed irányába mozogjon.'],'12–20'),
 exr('t2','Fekvőtámasz','talaj','mell',['tricepsz','vall'],['Támaszkodj a tenyeredre vállszélességben, a tested legyen egyenes vonal.','Engedd le a mellkasod a föld közelébe, a könyököd kb. 45 fokban álljon.','Nyomd ki magad. Ha nehéz, tedd le a térded.']),
 exr('t3','Plank','talaj','has',['ferde','vall'],['Támaszkodj az alkarodra és a lábujjadra, a könyököd a vállad alatt.','Feszítsd meg a hasad és a farizmod, a tested legyen egyenes vonal.','Tartsd meg egyenletes légzéssel. Ha a derekad beesik, hagyd abba.'],'20–40 mp'),
 exr('t4','Kitörés hátra','talaj','farizom',['comb'],['Állj egyenesen, a kezed tedd csípőre.','Lépj hátra egy nagyot, és ereszkedj le, amíg mindkét térded derékszögben hajlik.','Az elülső sarkadból told vissza magad. Váltott lábbal dolgozz.'],'8–12 lábanként'),
 exr('t5','Csípőemelés a földön','talaj','hcomb',['farizom'],['Feküdj hanyatt, a talpad a földön, a sarkad közel a fenekedhez.','Told fel a csípőd, amíg a térded, a csípőd és a vállad egy vonalba kerül.','Fent szorítsd meg a farizmod, majd lassan engedd le.'],'12–20'),
 exr('t6','Superman','talaj','derek',['farizom'],['Feküdj hasra, a karod nyújtsd a fejed elé.','Emeld meg egyszerre a karod és a lábad néhány centire a földtől.','Tartsd meg két másodpercig, majd lassan engedd le. A nyakad maradjon hosszú.'],'8–12'),
 exr('t7','Oldalsó plank','talaj','ferde',['has'],['Feküdj az oldaladra, támaszkodj az alkarodra, a könyököd a vállad alatt.','Emeld meg a csípőd, amíg a tested egyenes vonal.','Tartsd meg, aztán cserélj oldalt.'],'15–30 mp oldalanként'),
]
WARM += [
 {'id':'w3','n':'Bemelegítés légjárón','eq':'k_ellipszis','pri':'','sec':[],'time':'6–8 perc','pace':'könnyű','min':7,'how':['Állj a két pedálra, és fogd meg a kapaszkodót.','Lengesd a lábad előre-hátra nyugodt, sétáló tempóban.','Az utolsó percben nyújtsd meg egy kicsit a lépést.']},
 {'id':'w4','n':'Bemelegítés helyben','eq':'talaj','pri':'','sec':[],'time':'5–6 perc','pace':'könnyű','min':6,'how':['Egy perc helyben járás magas térdemeléssel.','Karkörzés előre és hátra, majd csípőkörzés, fél-fél percig.','Tíz lassú guggolás, aztán tíz oldalra lépés.']},
]
DATA['hard'] += ['rud1','kor1','pad3']
for _c in CAUTION:
    _c['ex'] = _c['ex'] + {'terd':['kt1','pad1','pad3','t1','t4'],'derek':['t6','hp1','hp2','kc1'],'vall':['rud1','kor1','ala2','km1','t2','pad2'],'nyak':['hp1','hp2']}.get(_c['id'], [])
DATA['catalog'] = [
 ['Szabadtéri kondipark', ['rud','korlat','alacsonyrud','haspad','k_mell','k_lehuzo','k_evezo','k_labtolo','k_ellipszis','k_csavaro']],
 ['Eszköz nélkül és kézi eszközök', ['talaj','pad','sulyzo','kettlebell','labda','gumi']],
 ['Teremgépek', ['mellgep','pillango','lehuzo','evezo','vallgep','labtolo','labnyujto','labhajlito','csipotolo','hasgep','kabel','hiper','vadligep','futopad','kerekpar']],
]
