"""ajansAI 21 – 27 Aralık 2026 haftası: tipografik gönderi/carousel (1080x1350) ve Reels kareleri (1080x1920).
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

# 1 Pzt 21 Ara — Yılın en uzun gecesi, kampanyan 5 dakika (işletmeler)
S['g1'] = (EXTRA, '''<div class="pad" style="justify-content:center;gap:46px"><span class="tag" style="align-self:flex-start">21 Aralık · Yılın en uzun gecesi</span>
<h1 style="font-size:112px">Gece uzun.<br>Kampanyan<br><span class="ind">5 dakika.</span></h1>
''' + ui('“Pastanem için yılbaşı siparişleri kampanyası: fikir, görsel ve Reels”', 'Fikir, görsel ve video hazır') + '''
<p class="mut" style="font-size:36px;line-height:1.4">Ajans dönüşünü beklemek yok. Türkçe yaz, reklamını tek tıkla ver. <b style="color:var(--fg)">Kontrol sende.</b></p></div>''' + FOOT)

# 2 Sal 22 Ara — Yeni yılın 4 duyurusu, ajans beklemeden (carousel 6, işletmeler)
S['g2_1'] = (EXTRA, '''<div class="pad" style="justify-content:center;gap:50px"><span class="tag" style="align-self:flex-start">Kaydır →</span>
<h1 style="font-size:104px">Yeni yılın<br>4 duyurusu,<br><span class="ind">ajans beklemeden.</span></h1><p class="mut" style="font-size:40px;line-height:1.35">Her biri tek cümle. Sen yaz, görselin hazır olsun.</p></div>''' + FOOT)
ann = [('Tatil günü ve çalışma saatleri', 'Müşterin kapıya gelip kapalı bulmasın.', '“1 Ocak kapalıyız, 2 Ocak\'tan itibaren her gün 09:00–21:00 açığız duyurusu”', 'Duyuru görseli hazır'),
       ('Yeni fiyat listesi', 'Güncel fiyatlarını net ve okunaklı paylaş.', '“Kuaför salonum için 2027 fiyat listesi görseli, hizmetler ve fiyatlar şöyle: …”', 'Fiyat listesi hazır'),
       ('Yeni ürün ya da menü', 'Yeni yılda neyin değiştiğini herkes görsün.', '“Ocak\'ta menümüze eklenen kış çorbaları için tanıtım gönderisi”', 'Gönderi ve metin hazır'),
       ('Yılın ilk kampanyası', 'İlk haftanın satışını reklamla destekle.', '“Ocak\'ın ilk haftası tüm ürünlerde indirim: görsel, Reels ve reklam”', 'Görsel, video ve reklam hazır')]
for i, (t, d, p, dn) in enumerate(ann, start=2):
    S[f'g2_{i}'] = (EXTRA, f'''<div class="pad" style="justify-content:center;gap:40px"><span class="mut" style="font-size:30px;font-weight:700">{i-1}/4</span>
<h1 style="font-size:84px">{t}</h1><p class="mut" style="font-size:38px;line-height:1.35">{d}</p>{ui(p, dn)}</div>''' + FOOT)
S['g2_6'] = (EXTRA, '''<div class="pad" style="justify-content:center;gap:44px"><h1 style="font-size:100px">Duyurun hazır,<br><span class="ind">ajans faturası yok.</span></h1>
''' + chk('Teknik bilgi gerekmez, Türkçe yazman yeterli') + chk('Beğenmediğini tek cümleyle değiştir') + chk('İstersen tek tıkla Instagram reklamına çevir') + '''
<span class="cta" style="align-self:flex-start">Kaydet, dene → ajansai.tr</span></div>''' + FOOT)

# 4 Per 24 Ara — Freelancer: Ocak'ta yeni müşteri, ilk hafta ilk gün hazır (carousel 5)
S['g4_1'] = (EXTRA, '''<div class="pad" style="justify-content:center;gap:46px"><span class="tag" style="align-self:flex-start">Freelance sosyal medya yöneticilerine</span>
<div class="inb"><div class="who">YENİ MÜŞTERİ</div>“Ocak'ta başlayalım. İlk paylaşımları ne zaman görürüz?”</div>
<h1 style="font-size:96px">Cevabın:<br><span class="ind">“Bugün.”</span></h1><p class="mut" style="font-size:38px">İlk haftanın içeriği ilk gün hazır. →</p></div>''' + FOOT)
nc = [('1 · Tanı', 'Müşterini birkaç cümleyle anlat, ilk haftanın fikirleri gelsin.', '“Yeni müşterim bir diş kliniği. İlk hafta için 5 gönderi fikri ve metni”', 'Fikirler ve metinler hazır'),
      ('2 · Üret', 'Seçtiğin fikirleri görsele ve 1080p Reels videosuna çevir.', '“1. ve 3. fikrin görselini, 5. fikrin Reels videosunu hazırla”', 'Görseller ve video hazır'),
      ('3 · Yayınla', 'Müşterinin onayından sonra reklamı tek tıkla kur.', '“Kliniğin semtinde, günlük bütçeyle, 1 hafta”', 'Reklam kuruldu')]
for i, (t, d, p, dn) in enumerate(nc, start=2):
    S[f'g4_{i}'] = (EXTRA, f'''<div class="pad" style="justify-content:center;gap:40px"><span class="tag" style="align-self:flex-start">{t}</span>
<h1 style="font-size:80px">{d}</h1>{ui(p, dn)}</div>''' + FOOT)
S['g4_5'] = (EXTRA, '''<div class="pad" style="justify-content:center;gap:44px"><h1 style="font-size:96px">İlk izlenim<br><span class="ind">ilk gün.</span></h1>
''' + chk('Yeni müşterinin ilk haftası tek oturumda') + chk('Seçenek sun, beğenmediğini tek cümleyle değiştir') + chk('Reklamı da sen kur, müşterin sonucu görsün') + '''
<span class="cta" style="align-self:flex-start">Ücretsiz dene → ajansai.tr</span></div>''' + FOOT)

# 5 Cum 25 Ara — Küçük dükkân, büyük vitrin (işletmeler)
S['g5'] = (EXTRA, '''<div class="pad" style="justify-content:center;gap:42px"><span class="tag" style="align-self:flex-start">Mahallenin dükkânlarına</span>
<h1 style="font-size:104px">Küçük dükkân,<br><span class="ind">büyük vitrin.</span></h1>
<div class="card"><span class="lab">INSTAGRAM VİTRİNİN İÇİN</span>
<div class="li"><span class="strike">Ajans bütçesi</span></div><div class="sep"></div>
<div class="li"><span class="strike">Tasarım programı</span></div><div class="sep"></div>
<div class="li"><span>Türkçe bir cümle</span><span class="ok">✓ Yeter</span></div></div>
<p class="mut" style="font-size:34px;line-height:1.4">Fikir, görsel, Reels ve Instagram reklamı tek yerde. <b style="color:var(--fg)">Vitrinini kendin düzenle.</b></p></div>''' + FOOT)

# 7 Paz 27 Ara — Ocak'ın ilk haftası bu akşam planlı (işletmeler)
S['g7'] = (EXTRA, '''<div class="pad" style="justify-content:center;gap:42px"><span class="tag" style="align-self:flex-start">Yılın son pazarı</span>
<h1 style="font-size:96px">Ocak'ın ilk haftası<br><span class="ind">bu akşam planlı.</span></h1>
''' + ui('“Çiçekçim için Ocak\'ın ilk haftasına 3 gönderi ve 1 Reels”', 'Hazır') + '''
<div class="card"><span class="lab">4 – 10 OCAK</span>
<div class="li"><span>Gönderiler ve Reels</span><span class="ok">✓ Hazır</span></div><div class="sep"></div>
<div class="li"><span>Reklam · 4 Ocak'ta başlar</span><span class="dot">Kuruldu</span></div></div></div>''' + FOOT)


# Reels kareleri (1080x1920)
def rf(inner):
    return (EXTRA, f'<div class="pad" style="justify-content:center;gap:64px;padding:220px 84px">{inner}</div>')


R1 = [  # Çar 23 Ara — işletme: yılın en çok tekrarlanan cümlesi
    rf('<span class="tag" style="align-self:flex-start">2026\'ya bakınca</span><h1 style="font-size:112px">Yılın en çok<br>tekrarlanan<br><span class="ind">cümlesi?</span></h1>'),
    rf(wait('“Kampanya görselleri ne durumda?”', 'Dönüş bekliyoruz')),
    rf('<h1 style="font-size:124px">“Dönüş<br>bekliyoruz.”</h1><p class="mut" style="font-size:48px;line-height:1.35">Brief, toplantı, revize, onay…</p>'),
    rf('<span class="tag" style="align-self:flex-start">2027\'de böyle olsun</span>' + ui('“Mağazam için Ocak indirimi: fikir, görsel ve Reels”', 'Fikir, görsel ve video hazır')),
    rf('<span class="tag" style="align-self:flex-start">Reklam da senden</span>' + ui('“Bütçe ve bölgeyi ben seçeyim, tek tıkla yayına al”', 'Reklam yayında')),
    rf('<h1 style="font-size:120px">Beklemek yok.<br><span class="ind">Kontrol sende.</span></h1>'),
    rf('<img class="logo" src="logo-on-dark.png" style="height:70px;align-self:flex-start"><h1 style="font-size:110px">Ajans masrafından<br><span class="ind">kurtul.</span></h1><span class="cta" style="align-self:flex-start;font-size:52px">ajansai.tr · ücretsiz dene</span>'),
]
R2 = [  # Cmt 26 Ara — bireysel: 2027 hedefleri telefon ekranında
    rf('<span class="tag" style="align-self:flex-start">Yeni yıl kararı verenlere</span><h1 style="font-size:116px">2027 hedeflerin<br><span class="ind">gözünün önünde</span><br>dursun.</h1>'),
    rf('<span class="tag" style="align-self:flex-start">Türkçe yaz</span>' + ui('“2027 hedeflerim: ayda 2 kitap, haftada 3 koşu, İtalyanca. Telefon ekranım için sade bir görsel”', 'Görsel hazır · 9:16')),
    rf('<h1 style="font-size:116px">Kilit ekranı.<br>Story.<br><span class="ind">Ana ekran.</span></h1><p class="mut" style="font-size:48px">Nereye istersen.</p>'),
    rf('<span class="tag" style="align-self:flex-start">Beğenmedin mi?</span>' + ui('“Renkleri daha sakin yap”', 'Yeni hali hazır')),
    rf('<h1 style="font-size:112px">Tasarım<br>bilgisi yok.<br><span class="ind">Sadece yaz.</span></h1>'),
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
