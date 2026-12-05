"""ajansAI 14 – 20 Aralık 2026 haftası: tipografik gönderi/carousel (1080x1350) ve Reels kareleri (1080x1920).
Çalıştırma: npm i @fontsource/space-grotesk @fontsource/inter && cp ../../web/public/logo-on-dark.png . && python3 gen.py && bash reels.sh
Şablon: 2026-10-27/gen.py + base.css (aynı görsel dil). Üretilmiş örnek görsel/video kullanılmaz; yalnızca tipografi ve arayüz anlatımı.
"""
import pathlib
from playwright.sync_api import sync_playwright

HEAD = '<!doctype html><html lang="tr"><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>.chk{{display:flex;gap:22px;align-items:center;font-size:36px;font-weight:500;line-height:1.3}}.chk i{{font-style:normal;width:52px;height:52px;border-radius:50%;background:var(--indigo);color:#fff;display:grid;place-items:center;font-size:28px;flex:none}}.card{{background:#15152A;border:1px solid #2E2E4C;border-radius:28px;padding:36px 40px;display:flex;flex-direction:column;gap:24px}}.card.on{{background:var(--indigo);border-color:var(--indigo)}}.lab{{font-size:24px;font-weight:700;color:var(--mut);letter-spacing:.06em}}.on .lab{{color:#DCDCFF}}.li{{display:flex;justify-content:space-between;align-items:center;gap:24px;font-size:36px;font-weight:500;padding:4px 0}}.li b{{font-family:SG;font-size:38px;white-space:nowrap}}.sep{{height:1px;background:#33335A}}.strike{{color:var(--mut);text-decoration:line-through;text-decoration-color:var(--indigo);text-decoration-thickness:5px}}.chip{{display:inline-block;border:1px solid #3A3A62;color:var(--fg);font-size:28px;font-weight:500;padding:12px 22px;border-radius:999px}}.btn{{font-family:SG;font-weight:700;font-size:30px;padding:16px 30px;border-radius:16px;border:2px solid #3A3A62;color:var(--fg)}}.btn.pri{{background:var(--indigo);border-color:var(--indigo);color:#fff}}.dot{{display:inline-flex;align-items:center;gap:12px;font-size:28px;font-weight:700;color:#7CF2B0}}.dot:before{{content:"";width:16px;height:16px;border-radius:50%;background:#3DDC84}}.story .bubble{{font-size:48px;padding:36px 42px}}.story .tag{{font-size:34px!important}}{css}</style></head><body class="{cls}"><div class="glow"></div><div class="grid"></div>{body}</body></html>'
FOOT = '<div class="foot"><img class="logo" src="logo-on-dark.png" style="height:36px"><span><b>ajansai.tr</b></span></div>'


def ui(prompt, done):
    return (f'<div class="bubble" style="align-self:flex-end;max-width:880px">{prompt}</div>'
            f'<div style="display:flex;gap:16px;align-items:center;font-size:32px;color:var(--soft);font-weight:700">'
            f'<span style="width:46px;height:46px;border-radius:50%;background:var(--indigo);color:#fff;display:grid;place-items:center">✓</span>{done}</div>')


def chk(t):
    return f'<div class="chk"><i>✓</i><span>{t}</span></div>'


EXTRA = '.inb{background:#1E1E30;border:1px solid #30304E;border-radius:34px 34px 34px 10px;padding:30px 36px;font-size:38px;line-height:1.35;font-weight:500;align-self:flex-start;max-width:880px}.who{font-size:26px;font-weight:700;color:var(--mut);margin-bottom:10px;letter-spacing:.02em}.ok{font-family:IN;font-size:30px;font-weight:700;color:#7CF2B0;white-space:nowrap}.ans{font-size:44px;line-height:1.38;font-weight:500}'


def wait(prompt, note):
    return (f'<div class="bubble" style="align-self:flex-end;max-width:880px">{prompt}</div>'
            f'<div style="display:flex;gap:16px;align-items:center;font-size:32px;color:var(--mut);font-weight:700">'
            f'<span style="width:46px;height:46px;border-radius:50%;background:#2A2A3A;color:#8A8AA0;display:grid;place-items:center">…</span>{note}</div>')


S = {}

# 1 Pzt 14 Ara — Yılbaşına 17 gün: kampanyan kimseyi beklemesin (işletmeler)
S['g1'] = (EXTRA, '''<div class="pad" style="justify-content:center;gap:46px"><span class="tag" style="align-self:flex-start">Yılbaşına 17 gün</span>
<h1 style="font-size:104px">Kampanyan<br>kimseyi<br><span class="ind">beklemesin.</span></h1>
<div class="card"><span class="lab">YILBAŞI KAMPANYASI</span>
<div class="li"><span class="strike">Dönüş bekleniyor…</span></div><div class="sep"></div>
<div class="li"><span>Fikir ve metin</span><span class="ok">✓ Hazır</span></div><div class="sep"></div>
<div class="li"><span>Görsel ve Reels</span><span class="ok">✓ Hazır</span></div><div class="sep"></div>
<div class="li"><span>Instagram reklamı</span><span class="dot">Yayında</span></div></div>
<p class="mut" style="font-size:34px;line-height:1.4">Türkçe yaz, dakikalar içinde hazır. <b style="color:var(--fg)">Kontrol sende.</b></p></div>''' + FOOT)

# 2 Sal 15 Ara — Instagram reklamını kendin vermeden önce 4 soru (carousel 6, işletmeler)
S['g2_1'] = (EXTRA, '''<div class="pad" style="justify-content:center;gap:50px"><span class="tag" style="align-self:flex-start">Kaydır →</span>
<h1 style="font-size:100px">Instagram<br>reklamını kendin<br>vermeden önce<br><span class="ind">4 soru.</span></h1><p class="mut" style="font-size:40px;line-height:1.35">En çok merak edilenleri kısaca yanıtladık.</p></div>''' + FOOT)
faq = [('Reklam paneli bilmem gerekir mi?', 'Hayır. Facebook hesabınla bağlanırsın; reklamını ajansAI\'da Türkçe, adım adım kurarsın.'),
       ('Reklam bütçesi krediden mi düşer?', 'Hayır. Bütçe kendi Meta reklam hesabından harcanır. Reklam taslağı hazırlamak kredi harcamaz.'),
       ('Yanlışlıkla yayına girer mi?', 'Hayır. Sen “Yayına al” demeden reklamın yayına girmez.'),
       ('Bütçeyi ve süreyi kim belirler?', 'Sen. Bütçeni, bölgeni, başlangıç ve bitiş tarihini sen seçersin.')]
for i, (q, a) in enumerate(faq, start=2):
    S[f'g2_{i}'] = (EXTRA, f'''<div class="pad" style="justify-content:center;gap:48px"><span class="mut" style="font-size:30px;font-weight:700">{i-1}/4</span>
<h1 style="font-size:88px">{q}</h1><div class="card on"><span class="lab">CEVAP</span><p class="ans">{a}</p></div></div>''' + FOOT)
S['g2_6'] = (EXTRA, '''<div class="pad" style="justify-content:center;gap:46px"><h1 style="font-size:104px">Reklamın senin,<br><span class="ind">kararlar senin.</span></h1>
<p class="mut" style="font-size:40px;line-height:1.4">Görselini ya da Reels videonu üret, tek tıkla Instagram reklamına çevir. Ajansa gerek yok.</p>
<span class="cta" style="align-self:flex-start">Ücretsiz dene → ajansai.tr</span></div>''' + FOOT)

# 4 Per 17 Ara — Freelancer: akşam 9'da gelen son dakika talebi (carousel 5)
S['g4_1'] = (EXTRA, '''<div class="pad" style="justify-content:center;gap:46px"><span class="tag" style="align-self:flex-start">Freelance sosyal medya yöneticilerine</span>
<div class="inb"><div class="who">MÜŞTERİ · 21:04</div>“Yarın indirim başlıyor, bir şey yetişir mi?”</div>
<h1 style="font-size:96px">Son dakika<br>talebi geldi.<br><span class="ind">Sorun değil.</span></h1><p class="mut" style="font-size:38px">Akşam yemeğinden önce hazır. →</p></div>''' + FOOT)
fr = [('1 · Fikir', 'İndirim duyurusunun fikri ve metni, hashtag\'leriyle.', '“Kozmetik müşterim için yarın başlayan %25 indirim duyurusu”', 'Fikir ve metin hazır'),
      ('2 · Görsel & video', 'Aynı kampanya, gönderi görseli ve 1080p Reels olarak.', '“Bu kampanyanın görseli ve Reels videosu”', 'Görsel ve video hazır'),
      ('3 · Reklam', 'Yarın sabah başlasın, indirim bitince dursun.', '“Başlangıç yarın 09:00, bitiş pazar akşamı”', 'Reklam kuruldu')]
for i, (t, d, p, dn) in enumerate(fr, start=2):
    S[f'g4_{i}'] = (EXTRA, f'''<div class="pad" style="justify-content:center;gap:40px"><span class="tag" style="align-self:flex-start">{t}</span>
<h1 style="font-size:80px">{d}</h1>{ui(p, dn)}</div>''' + FOOT)
S['g4_5'] = (EXTRA, '''<div class="pad" style="justify-content:center;gap:44px"><h1 style="font-size:96px">Son dakika talebi,<br><span class="ind">son dakika<br>stresi değil.</span></h1>
''' + chk('Fikir, görsel ve video tek oturumda') + chk('Tarihli reklam, tek tıkla') + chk('Müşterin mutlu, akşamın senin') + '''
<span class="cta" style="align-self:flex-start">Ücretsiz dene → ajansai.tr</span></div>''' + FOOT)

# 5 Cum 18 Ara — Hafta sonu paylaşımların öğle arasında hazır (işletmeler)
S['g5'] = (EXTRA, '''<div class="pad" style="justify-content:center;gap:42px"><span class="tag" style="align-self:flex-start">Cuma öğle arası</span>
<h1 style="font-size:92px">Hafta sonu<br>paylaşımların<br><span class="ind">öğle arasında hazır.</span></h1>
''' + ui('“Butiğim için hafta sonuna bir gönderi ve bir Reels hazırla”', 'Hazır') + '''
<div class="card"><span class="lab">HAFTA SONU PLANI</span>
<div class="li"><span>Cumartesi · Gönderi</span><span class="ok">✓ Hazır</span></div><div class="sep"></div>
<div class="li"><span>Pazar · Reels</span><span class="ok">✓ Hazır</span></div><div class="sep"></div>
<div class="li"><span>Hafta sonu reklamı</span><span class="dot">Kuruldu</span></div></div></div>''' + FOOT)

# 7 Paz 20 Ara — 2027 kararı: sosyal medyanı kendin yönet (işletmeler)
S['g7'] = (EXTRA, '''<div class="pad" style="justify-content:center;gap:44px"><span class="tag" style="align-self:flex-start">Yeni yıl kararı</span>
<h1 style="font-size:100px">2027'de<br>sosyal medyanı<br><span class="ind">kendin yönet.</span></h1>
<div class="card"><span class="lab">2027 KARARLARIM</span>''' + chk('Her hafta düzenli paylaşacağım') + chk('Reklam bütçemi kendim belirleyeceğim') + chk('Ajans takvimini beklemeyeceğim') + '''</div>
<span class="cta" style="align-self:flex-start">Ücretsiz başla → ajansai.tr</span></div>''' + FOOT)


# Reels kareleri (1080x1920)
def rf(inner):
    return (EXTRA, f'<div class="pad" style="justify-content:center;gap:64px;padding:220px 84px">{inner}</div>')


R1 = [  # Çar 16 Ara — işletme: aynı mesaj, iki farklı son
    rf('<span class="tag" style="align-self:flex-start">Aynı mesaj, iki farklı son</span><h1 style="font-size:120px">Yılbaşı<br>kampanyası<br><span class="ind">lazım.</span></h1>'),
    rf('<span class="tag" style="align-self:flex-start">Ajansa yazarsın</span>' + wait('“Yılbaşı için kampanya lazım, ne zaman görüşebiliriz?”', 'Dönüş bekleniyor')),
    rf('<h1 style="font-size:120px">Brief.<br>Toplantı.<br>Revize.<br><span class="mut">Onay…</span></h1>'),
    rf('<span class="tag" style="align-self:flex-start">ajansAI\'a yazarsın</span>' + ui('“Kafem için yılbaşı menüsü kampanyası: fikir, görsel ve Reels”', 'Fikir, görsel ve video hazır')),
    rf('<span class="tag" style="align-self:flex-start">Sonra reklam</span>' + ui('“Semtimde, günlük bütçeyle, 31 Aralık\'a kadar”', 'Reklam kuruldu')),
    rf('<img class="logo" src="logo-on-dark.png" style="height:70px;align-self:flex-start"><h1 style="font-size:110px">Sosyal medyanı<br><span class="ind">kendin yönet.</span></h1><span class="cta" style="align-self:flex-start;font-size:52px">ajansai.tr · ücretsiz dene</span>'),
]
R2 = [  # Cmt 19 Ara — bireysel: yılbaşı davetiyesi
    rf('<span class="tag" style="align-self:flex-start">Yılbaşını evde mi kutluyorsun?</span><h1 style="font-size:120px">Davetiyeni<br>bir cümleyle<br><span class="ind">hazırla.</span></h1>'),
    rf('<span class="tag" style="align-self:flex-start">Türkçe yaz</span>' + ui('“31 Aralık akşamı evde yılbaşı yemeği, arkadaşlarıma davetiye”', 'Davetiye görseli hazır')),
    rf('<span class="tag" style="align-self:flex-start">İstersen</span>' + ui('“Bunu kısa bir Reels videosu yap”', 'Reels hazır')),
    rf('<h1 style="font-size:108px">Tasarım<br>programı yok.<br>Şablon arama yok.<br><span class="ind">Sadece yaz.</span></h1>'),
    rf('<h1 style="font-size:116px">Story\'ne koy,<br>gruba gönder.<br><span class="ind">Hazır.</span></h1>'),
    rf('<img class="logo" src="logo-on-dark.png" style="height:70px;align-self:flex-start"><h1 style="font-size:110px">Yeni yıla<br><span class="ind">ücretsiz başla.</span></h1><span class="cta" style="align-self:flex-start;font-size:52px">ajansai.tr</span>'),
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
            pg.wait_for_timeout(400)
            over = pg.evaluate('''()=>{const p=document.querySelector('.pad');return p.scrollHeight>p.clientHeight||p.scrollWidth>p.clientWidth}''')
            if over:
                print('TAŞMA:', name)
            pg.screenshot(path=(f'frames/{name}.png' if story else f'{name}.png'))
            pg.close()
            f.unlink()
        b.close()
    print(len(S), 'kare')
