# Kondiedző – kondiedzo.hu

Edzésterv a terem gépeiből: bejelölöd, mit edzenél, és megkapod a gyakorlatokat képpel, ismétlésszámmal, pihenővel.

- `docs/` – a kész weboldal, ezt szolgálja ki a GitHub Pages a kondiedzo.hu címen
- `forras/` – a forrás: adatok (`app/data.py`), működés (`app/logic.js`), sablonépítők, képek (`up/`), weboldal-építő (`web/build_web.py`)
- `android/` – a Google Play-alkalmazás (a weboldalt nyitja meg teljes képernyőn)

Frissítés: `python3 forras/app/build3.py && python3 forras/web/build_web.py`, majd a `site/` tartalma a `docs/`-ba.
Android-csomag: Actions → „Android alkalmazás” → Run workflow; a kész .aab fájl a futás alján tölthető le.
