"""ajansAI 28 Aralık 2026 – 3 Ocak 2027 haftası: tipografik gönderi/carousel (1080x1350) ve Reels kareleri (1080x1920).
Çalıştırma: npm i @fontsource/space-grotesk @fontsource/inter && cp ../../web/public/logo-on-dark.png . && python3 gen.py && bash reels.sh
Şablon: 2026-10-27/gen.py + base.css (aynı görsel dil). Üretilmiş örnek görsel/video kullanılmaz; yalnızca tipografi ve arayüz anlatımı.
"""
import pathlib
from playwright.sync_api import sync_playwright

HEAD = '<!doctype html><html lang="tr"><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>.chk{{display:flex;gap:22px;align-items:center;font-size:36px;font-weight:500;line-height:1.3}}.chk i{{font-style:normal;width:52px;height:52px;border-radius:50%;background:var(--indigo);color:#fff;display:grid;place-items:center;font-size:28px;flex:none}}.card{{background:#15152A;border:1px solid #2E2E4C;border-radius:28px;padding:36px 40px;display:flex;flex-direction:column;gap:22px}}.lab{{font-size:24px;font-weight:700;color:var(--mut);letter-spacing:.06em}}.li{{display:flex;justify-content:space-between;align-items:center;gap:24px;font-size:36px;font-weight:500;padding:4px 0}}.sep{{height:1px;background:#33335A}}.ok{{font-family:IN;font-size:30px;font-weight:700;color:#7CF2B0;white-space:nowrap}}.inb{{background:#1E1E30;border:1px solid #30304E;border-radius:34px 34px 34px 10px;padding:28px 36px;font-size:38px;line-height:1.35;font-weight:500;align-self:flex-start;max-width:880px}}.who{{font-size:24px;font-weight:700;color:var(--mut);margin-bottom:8px;letter-spacing:.06em}}.box{{display:flex;gap:26px;align-items:center;font-size:54px;font-weight:500;line-height:1.25}}.box i{{font-style:normal;width:72px;height:72px;border-radius:18px;border:4px solid #3A3A62;flex:none;display:grid;place-items:center;font-size:44px;color:#fff}}.box.on i{{background:var(--indigo);border-color:var(--indigo)}}.box.dim{{color:var(--mut)}}.story .bubble{{font-size:48px;padding:36px 42px}}.story .tag{{font-size:34px!important}}{css}</style></head><body class="{cls}"><div class="glow"></div><div class="grid"></div>{body}</body></html>'
FOOT = '<div class="foot"><img class="logo" src="logo-on-dark.png" style="height:36px"><span><b>ajansai.tr</b></span></div>'


def ui(prompt, done):
    return (f'<div class="bubble" style="align-self:flex-end;max-width:880px">{prompt}</div>'
            f'<div style="display:flex;gap:16px;align-items:center;font-size:32px;color:var(--soft);font-weight:700">'
            f'<span style="width:46px;height:46px;border-radius:50%;background:var(--indigo);color:#fff;display:grid;place-items:center">✓</span>{done}</div>')


def chk(t):
    return f'<div class="chk"><i>✓</i><span>{t}</span></div>'


S = {}

# 1 Pzt 28 Ara — Bu yıl kaç kez "Bunu kim tasarlayacak?" dedin? (işletmeler)
q = '“Bunu kim tasarlayacak?”'
S['g1'] = ('', f'''<div class="pad" style="justify-content:center;gap:30px"><span class="tag" style="align-self:flex-start">2026'nın en çok sorulan sorusu</span>
<div class="inb" style="opacity:.45"><div class="who">OCAK</div>{q}</div>
<div class="inb" style="opacity:.7"><div class="who">HAZİRAN</div>{q}</div>
<div class="inb"><div class="who">ARALIK</div>{q}</div>
<h1 style="font-size:100px;margin-top:18px">2027'de cevabı:<br><span class="ind">sen.</span></h1>
<p class="mut" style="font-size:36px;line-height:1.4">Türkçe yaz; fikrin, görselin ve videon dakikalar içinde hazır. <b style="color:var(--fg)">Ajans masrafı yok.</b></p></div>''' + FOOT)

# 2 Sal 29 Ara — Ocak indirimini yılbaşından önce kur (carousel 6, işletmeler)
S['g2_1'] = ('', '''<div class="pad" style="justify-content:center;gap:50px"><span class="tag" style="align-self:flex-start">Kaydır →</span>
<h1 style="font-size:108px">Ocak indirimini<br><span class="ind">yılbaşından önce</span><br>kur.</h1><p class="mut" style="font-size:40px;line-height:1.35">4 adım. Hepsi Türkçe yazarak.</p></div>''' + FOOT)
oc = [('İndirimini tek cümleyle anlat', 'Ne, ne kadar, ne zamana kadar? Bu kadarı yeter.', '“Ayakkabı mağazam için Ocak indirimi: tüm botlarda %30, 15 Ocak\'a kadar”', 'Kampanya metni hazır'),
      ('Duyuru görselini üret', 'Ürün fotoğrafını yükle, indirim yazısıyla görselin hazır.', '“Bu bot fotoğrafıyla %30 indirim görseli hazırla”', 'Görsel hazır'),
      ('Reels videosuna çevir', 'Aynı görselden 1080p, 6 saniyelik Reels videosu.', '“Bu görseli Reels videosu yap”', 'Reels hazır'),
      ('Reklamını tek tıkla ver', 'Bütçeni ve bölgeni seç, reklamın Instagram\'da yayında.', '“Günlük 200 TL, İzmir, 25–45 yaş”', 'Reklam yayında')]
for i, (t, d, p, dn) in enumerate(oc, start=2):
    S[f'g2_{i}'] = ('', f'''<div class="pad" style="justify-content:center;gap:40px"><span class="mut" style="font-size:30px;font-weight:700">{i-1}/4</span>
<h1 style="font-size:84px">{t}</h1><p class="mut" style="font-size:38px;line-height:1.35">{d}</p>{ui(p, dn)}</div>''' + FOOT)
S['g2_6'] = ('', '''<div class="pad" style="justify-content:center;gap:44px"><h1 style="font-size:104px">Yılbaşı bitmeden<br><span class="ind">Ocak hazır.</span></h1>
''' + chk('Teknik bilgi gerekmez, Türkçe yazman yeterli') + chk('Beğenmediğini tek cümleyle değiştir') + chk('Reklam bütçesi de kontrolü de sende') + '''
<span class="cta" style="align-self:flex-start">Kaydet, dene → ajansai.tr</span></div>''' + FOOT)

# 4 Per 31 Ara — Yeni yıl kutlaması (işletmeler)
S['g4'] = ('', '''<div class="pad" style="justify-content:center;gap:44px"><span class="tag" style="align-self:flex-start">31 Aralık · Mutlu yıllar</span>
<h1 style="font-size:108px">2027'de<br>sosyal medyan<br><span class="ind">senin elinde.</span></h1>
''' + ui('“Müşterilerime yeni yıl teşekkür gönderisi hazırla”', 'Gönderi ve metin hazır') + '''
<p class="mut" style="font-size:36px;line-height:1.4">Fikir senden; görseli, videosu ve reklamı dakikalar içinde. <b style="color:var(--fg)">Yeni yılın kutlu olsun.</b></p></div>''' + FOOT)

# 5 Cum 1 Oca — Freelancer: müşteri toplantısında canlı revize (carousel 5)
S['g5_1'] = ('', '''<div class="pad" style="justify-content:center;gap:46px"><span class="tag" style="align-self:flex-start">Freelance sosyal medya yöneticilerine</span>
<div class="inb"><div class="who">MÜŞTERİ</div>“Renkler biraz daha sıcak olsa? Başlık da daha büyük…”</div>
<h1 style="font-size:100px">Not alma.<br><span class="ind">Toplantıda değiştir.</span></h1><p class="mut" style="font-size:38px">Revize turu yerine canlı düzenleme. →</p></div>''' + FOOT)
fr = [('1 · Dinle, yaz', 'Müşterinin isteğini olduğu gibi yaz.', '“Arka planı daha sıcak renk yap, başlığı büyüt”', 'Yeni sürüm hazır'),
      ('2 · Videoya çevir', 'Onaylanan görseli aynı toplantıda Reels\'e çevir.', '“Onaylanan görseli Reels videosu yap”', 'Reels hazır'),
      ('3 · Yayına al', 'Toplantı bitmeden reklam da yayında olsun.', '“Günlük 300 TL, Bursa, 25–54 yaş”', 'Reklam yayında')]
for i, (t, d, p, dn) in enumerate(fr, start=2):
    S[f'g5_{i}'] = ('', f'''<div class="pad" style="justify-content:center;gap:40px"><span class="tag" style="align-self:flex-start">{t}</span>
<h1 style="font-size:84px">{d}</h1>{ui(p, dn)}</div>''' + FOOT)
S['g5_5'] = ('', '''<div class="pad" style="justify-content:center;gap:44px"><h1 style="font-size:100px">Revize turu yok,<br><span class="ind">onay toplantıda.</span></h1>
''' + chk('Her değişiklik tek cümle') + chk('Görsel, Reels ve reklam aynı yerde') + chk('Daha az yazışma, daha çok müşteri') + '''
<span class="cta" style="align-self:flex-start">Ücretsiz dene → ajansai.tr</span></div>''' + FOOT)

# 7 Paz 3 Oca — Son sözü sen söylersin (işletmeler)
rows = ['Fikir ve metin', 'Görsel ve video', 'Reklam bütçesi', 'Yayına alma']
li = '<div class="sep"></div>'.join(f'<div class="li"><span>{r}</span><span class="ok">✓ Sende</span></div>' for r in rows)
S['g7'] = ('', f'''<div class="pad" style="justify-content:center;gap:42px"><span class="tag" style="align-self:flex-start">Kontrol kimde?</span>
<h1 style="font-size:108px">Son sözü<br><span class="ind">sen söylersin.</span></h1>
<div class="card"><span class="lab">AJANSAI'DA</span>{li}</div>
<p class="mut" style="font-size:36px;line-height:1.4">Türkçe yaz, beğenmediğini değiştir, onayla, tek tıkla yayına al. <b style="color:var(--fg)">Ajans masrafı yok.</b></p></div>''' + FOOT)


# Reels kareleri (1080x1920)
def rf(inner):
    return ('', f'<div class="pad" style="justify-content:center;gap:64px;padding:220px 84px">{inner}</div>')


def box(t, cls=''):
    return f'<div class="box {cls}"><i>{"✓" if "on" in cls else ""}</i><span>{t}</span></div>'


LOGO = '<img class="logo" src="logo-on-dark.png" style="height:70px;align-self:flex-start">'
R1 = [  # Çar 30 Ara — işletme: 2027 kararları listesi
    rf('<span class="tag" style="align-self:flex-start">İşletme sahibinin</span><h1 style="font-size:130px">2027<br>kararları<br><span class="ind">listesi</span></h1>'),
    rf('<h1 style="font-size:84px">Bu yıl kesin:</h1><div style="display:flex;flex-direction:column;gap:44px">' + box('Daha erken kalkmak') + box('Spora başlamak') + box('Ajansa her ay para ödemeyi bırakmak') + '</div>'),
    rf('<div style="display:flex;flex-direction:column;gap:44px">' + box('Daha erken kalkmak', 'dim') + box('Spora başlamak', 'dim') + box('Ajansa her ay para ödemeyi bırakmak', 'on') + '</div><h1 style="font-size:110px">Bunu bugün<br><span class="ind">bitirebilirsin.</span></h1>'),
    rf('<span class="tag" style="align-self:flex-start">1 · Yaz</span>' + ui('“Kafem için Ocak\'ın ilk haftasına gönderi fikirleri”', 'Fikirler hazır')),
    rf('<span class="tag" style="align-self:flex-start">2 · Üret</span>' + ui('“2. fikrin görselini ve Reels videosunu hazırla”', 'Görsel ve video hazır')),
    rf('<span class="tag" style="align-self:flex-start">3 · Yayınla</span>' + ui('“Günlük 250 TL, Kadıköy ve çevresi”', 'Reklam yayında')),
    rf(LOGO + '<h1 style="font-size:116px">Bir karar,<br><span class="ind">hemen tamam.</span></h1><span class="cta" style="align-self:flex-start;font-size:52px">ajansai.tr · ücretsiz dene</span>'),
]
R2 = [  # Cmt 2 Oca — bireysel: evden sipariş alanlar
    rf('<span class="tag" style="align-self:flex-start">Evden sipariş alıyorsan</span><h1 style="font-size:130px">Pastan<br>hazır.<br>Peki <span class="ind">menün?</span></h1>'),
    rf('<h1 style="font-size:112px">Pasta,<br>kurabiye,<br>ev yemeği,<br>takı, örgü…</h1><p class="mut" style="font-size:48px">Ne yapıyorsan, vitrini bir cümle.</p>'),
    rf('<span class="tag" style="align-self:flex-start">Menünü yaz</span>' + ui('“Siparişle yaptığım pastalar için menü görseli: çikolatalı 650 TL, frambuazlı 700 TL”', 'Menü görseli hazır')),
    rf('<span class="tag" style="align-self:flex-start">Reels\'e çevir</span>' + ui('“Bu menüyü Reels videosu yap”', 'Reels hazır')),
    rf('<span class="tag" style="align-self:flex-start">İstersen reklam ver</span>' + ui('“Günlük 100 TL, yalnızca benim ilçem”', 'Reklam yayında')),
    rf('<h1 style="font-size:120px">Sen<br>mutfakta ol,<br><span class="ind">vitrinin hazır.</span></h1>'),
    rf(LOGO + '<h1 style="font-size:116px">Ücretsiz<br>paketle<br><span class="ind">başla.</span></h1><span class="cta" style="align-self:flex-start;font-size:52px">ajansai.tr</span>'),
]
for k, frames in (('r1', R1), ('r2', R2)):
    for i, f in enumerate(frames):
        S[f'{k}_{i}'] = f

if __name__ == '__main__':
    pathlib.Path('frames').mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, (css, body) in S.items():
            story = name.startswith('r')
            pg = b.new_page(viewport={'width': 1080, 'height': 1920 if story else 1350})
            f = pathlib.Path(f'_{name}.html')
            f.write_text(HEAD.format(css=css, cls='story' if story else '', body=body))
            pg.goto('file://' + str(f.resolve()))
            pg.evaluate('document.fonts.ready')
            pg.wait_for_timeout(300)
            # taşma kontrolü: içerik kutusu sayfa sınırını aşıyor mu?
            over = pg.evaluate('''()=>{const p=document.querySelector('.pad');const H=innerHeight;let m=0;p.querySelectorAll('*').forEach(e=>{const r=e.getBoundingClientRect();m=Math.max(m,r.bottom)});const ft=document.querySelector('.foot');return [Math.round(m),H,ft?Math.round(ft.getBoundingClientRect().top):null,p.scrollWidth>1080]}''')
            if over[0] > (over[2] or over[1]) - 10 or over[3]:
                print('TAŞMA', name, over)
            pg.screenshot(path=f'frames/{name}.png' if story else f'{name}.png')
            pg.close()
        b.close()
    print(len(S), 'kare')
