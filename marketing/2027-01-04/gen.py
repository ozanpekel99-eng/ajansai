"""ajansAI 4–10 Ocak 2027 haftası: gönderi/carousel (1080x1350) ve Reels kareleri (1080x1920).
Şablon: marketing/2026-10-27/gen.py + base.css. Kullanım: python3 gen.py  → *.png ve frames/r*_N.png
Örnek üretilmiş görsel/video yok; tümü tipografik ve arayüz anlatımı."""
import pathlib
from playwright.sync_api import sync_playwright
HEAD='<!doctype html><html lang="tr"><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>.chk{{display:flex;gap:22px;align-items:center;font-size:40px;font-weight:500}}.chk i{{font-style:normal;width:54px;height:54px;border-radius:50%;background:var(--indigo);display:grid;place-items:center;font-size:30px;flex:none;color:#fff}}.vs{{display:grid;grid-template-columns:1fr 1fr;gap:18px}}.col{{background:#15152A;border:1px solid #2E2E4C;border-radius:26px;padding:30px;display:flex;flex-direction:column;gap:14px}}.col.on{{background:var(--indigo);border-color:var(--indigo)}}.col p{{font-size:30px;line-height:1.3}}.lab{{font-size:24px;font-weight:700;color:var(--mut);letter-spacing:.04em}}.on .lab{{color:#DCDCFF}}{css}</style></head><body class="{cls}"><div class="glow"></div><div class="grid"></div>{body}</body></html>'
FOOT='<div class="foot"><img class="logo" src="logo-on-dark.png" style="height:36px"><span><b>ajansai.tr</b></span></div>'
def ui(prompt, done):
    return f'<div class="bubble" style="align-self:flex-end;max-width:880px">{prompt}</div><div style="display:flex;gap:16px;align-items:center;font-size:32px;color:var(--soft);font-weight:700"><span style="width:46px;height:46px;border-radius:50%;background:var(--indigo);color:#fff;display:grid;place-items:center">✓</span>{done}</div>'
S={}
# 1 Pzt 4 Ocak — İşletmeler: ajans sözleşmesini yenilemeden önce
S['g1']=('', '''<div class="pad" style="justify-content:center;gap:48px"><span class="tag" style="align-self:flex-start">Yeni yıl, yeni bütçe</span>
<h1 style="font-size:104px">Ajans sözleşmeni<br>yenilemeden önce<br><span class="ind">bunu bir dene.</span></h1>
'''+ui('“Kış indirimim için gönderi, görsel ve reklam hazırla”','Hepsi hazır, kontrol sende')+'''
<p class="mut" style="font-size:36px;line-height:1.4">Türkçe yaz; fikir, görsel, video ve tek tıkla<br>Instagram reklamı dakikalar içinde hazır.</p></div>'''+FOOT)
# 2 Sal 5 Ocak — İşletmeler: haftalık rutin carousel (6)
S['g2_1']=('', '''<div class="pad" style="justify-content:center;gap:50px"><span class="tag" style="align-self:flex-start">Kaydır →</span>
<h1 style="font-size:112px">Sosyal medyanı<br>kendin yönetmenin<br><span class="ind">haftalık rutini.</span></h1><p class="mut" style="font-size:42px">4 gün, günde birkaç dakika.</p></div>'''+FOOT)
rt=[('Pazartesi','Fikir','Haftanın gönderi fikirlerini ve metinlerini al.','“Fırınım için bu haftanın 5 gönderi fikri”','Fikirler hazır'),
    ('Salı','Görsel','Ürün fotoğrafını yükle, kampanyanı yaz.','“Kış menümüz başladı görseli, fotoğraf ekte”','Görsel hazır'),
    ('Çarşamba','Video','Görselini tek cümleyle Reels videosuna çevir.','“Bu görseli Reels videosu yap”','Video hazır'),
    ('Perşembe','Reklam','Bütçeni ve bölgeni seç, reklamı tek tıkla ver.','“Günlük 200 TL, İzmir, Instagram”','Reklam yayında')]
for i,(g,t,d,p,dn) in enumerate(rt,start=2):
    S[f'g2_{i}']=('', f'''<div class="pad" style="justify-content:center;gap:40px"><span class="mut" style="font-size:30px;font-weight:700">{i-1}/4 · {g.upper()}</span>
<h1 style="font-size:130px" class="ind">{t}</h1><p style="font-size:46px;line-height:1.35">{d}</p>{ui(p,dn)}</div>'''+FOOT)
S['g2_6']=('', '''<div class="pad" style="justify-content:center;gap:46px"><h1 style="font-size:104px">Ajans yok.<br>Bekleme yok.<br><span class="ind">Kontrol sende.</span></h1>
<p style="font-size:40px;line-height:1.4" class="mut">Kaydet, pazartesi başla. Ücretsiz paketle dene, teknik bilgi gerekmez.</p>
<span class="cta" style="align-self:flex-start">ajansai.tr</span></div>'''+FOOT)
# 4 Per 7 Ocak — Freelance: her müşteri kendi sesiyle carousel (5)
S['g4_1']=('', '''<div class="pad" style="justify-content:center;gap:50px"><span class="tag" style="align-self:flex-start">Freelance sosyal medya yöneticilerine</span>
<h1 style="font-size:120px">Her müşteri,<br><span class="ind">kendi sesiyle.</span></h1><p class="mut" style="font-size:42px">Farklı sektör, farklı ton, tek yerden. →</p></div>'''+FOOT)
fm=[('Kafe','Samimi ve sıcak','“Samimi bir dille kış içecekleri gönderisi hazırla”','Metin ve görsel hazır'),
    ('Mobilya mağazası','Sade ve şık','“Sade ve şık bir dille yeni koleksiyon duyurusu”','Metin ve görsel hazır'),
    ('Spor salonu','Enerjik ve kısa','“Enerjik bir dille Ocak üyelik kampanyası Reels’i”','Reels hazır')]
for i,(c,tn,p,dn) in enumerate(fm,start=2):
    S[f'g4_{i}']=('', f'''<div class="pad" style="justify-content:center;gap:44px"><span class="tag" style="align-self:flex-start">Müşteri: {c}</span>
<h1 style="font-size:110px">Ton:<br><span class="ind">{tn.lower()}.</span></h1>{ui(p,dn)}</div>'''+FOOT)
S['g4_5']=('', '''<div class="pad" style="justify-content:center;gap:46px"><h1 style="font-size:100px">Tonu sen söyle,<br><span class="ind">gerisi dakikalar.</span></h1>
<p style="font-size:40px;line-height:1.4" class="mut">Fikir, görsel, Reels ve tek tıkla reklam. Kalan zamanında yeni müşteri al.</p>
<span class="cta" style="align-self:flex-start">Ücretsiz dene → ajansai.tr</span></div>'''+FOOT)
# 5 Cum 8 Ocak — İşletmeler: reklam paneli karmaşık geldiyse
S['g5']=('.fld{background:#15152A;border:1px solid #2E2E4C;border-radius:22px;padding:26px 32px;display:flex;justify-content:space-between;align-items:center;font-size:36px}.fld span{color:var(--mut);font-size:30px}.fld b{font-family:SG;font-size:42px}.btn{background:var(--indigo);border-radius:22px;padding:30px;text-align:center;font-family:SG;font-weight:700;font-size:44px;color:#fff}',
'''<div class="pad" style="justify-content:center;gap:30px"><span class="tag" style="align-self:flex-start">Reklamı kendin ver</span>
<h1 style="font-size:96px;margin-bottom:14px">Reklam paneli<br><span class="ind">karmaşık mı geldi?</span></h1>
<div class="fld"><span>Günlük bütçe</span><b>200 TL</b></div>
<div class="fld"><span>Bölge</span><b>Antalya</b></div>
<div class="btn">Reklamı yayınla</div>
<div style="display:flex;gap:16px;align-items:center;font-size:32px;color:var(--soft);font-weight:700"><span style="width:46px;height:46px;border-radius:50%;background:var(--indigo);color:#fff;display:grid;place-items:center">✓</span>Reklam yayında</div>
<p class="mut" style="font-size:34px;line-height:1.4">Bütçeyi ve bölgeyi sen seçersin, gerisi tek tık.</p></div>'''+FOOT)
# 7 Paz 10 Ocak — İşletmeler: tek kişilik işletme, tam kadro
S['g7']=('.r{display:flex;justify-content:space-between;align-items:center;background:#15152A;border:1px solid #2E2E4C;border-radius:24px;padding:26px 34px;font-size:40px;font-weight:500}.r em{font-style:normal;color:var(--soft);font-weight:700;font-size:30px;display:flex;gap:12px;align-items:center}.r em i{font-style:normal;width:40px;height:40px;border-radius:50%;background:var(--indigo);color:#fff;display:grid;place-items:center;font-size:24px}',
'''<div class="pad" style="justify-content:center;gap:24px"><h1 style="font-size:92px;margin-bottom:22px">Tek kişilik işletme,<br><span class="ind">tam kadro<br>sosyal medya.</span></h1>
<div class="r">Fikir ve metin<em><i>✓</i>hazır</em></div>
<div class="r">Kampanya görseli<em><i>✓</i>hazır</em></div>
<div class="r">Reels videosu<em><i>✓</i>hazır</em></div>
<div class="r">Instagram reklamı<em><i>✓</i>yayında</em></div>
<p class="mut" style="font-size:34px;line-height:1.4;margin-top:16px">Ekibin: sen ve Türkçe yazdığın bir cümle.</p></div>'''+FOOT)
# Reels kareleri (1080x1920)
def rf(inner): return ('', f'<div class="pad" style="justify-content:center;gap:64px;padding:220px 84px">{inner}</div>')
R1=[ # Çar 6 Ocak — İşletmeler: müşteri arası
 rf('<span class="tag" style="align-self:flex-start;font-size:30px">Dükkân sahiplerine</span><h1 style="font-size:116px">İki müşteri<br>arası kadar<br><span class="ind">vaktin var mı?</span></h1>'),
 rf('<h1 style="font-size:120px">O kadarı<br>yeter. ↓</h1>'),
 rf('<span class="tag" style="align-self:flex-start;font-size:30px">1 · Fikir</span>'+ui('“Kuaförüm için bu haftanın kampanya fikri”','Fikir hazır')),
 rf('<span class="tag" style="align-self:flex-start;font-size:30px">2 · Görsel & video</span>'+ui('“Ocak’a özel bakım indirimi görseli ve Reels videosu”','Görsel ve video hazır')),
 rf('<span class="tag" style="align-self:flex-start;font-size:30px">3 · Reklam</span>'+ui('“Günlük 250 TL, Bursa, Instagram”','Reklam yayında')),
 rf('<h1 style="font-size:112px">Sıradaki müşteri<br>gelmeden<br><span class="ind">reklamın yayında.</span></h1>'),
 rf('<img class="logo" src="logo-on-dark.png" style="height:70px;align-self:flex-start"><h1 style="font-size:104px">Ajans masrafından<br><span class="ind">kurtul.</span></h1><span class="cta" style="align-self:flex-start;font-size:52px">ajansai.tr · ücretsiz dene</span>'),
]
R2=[ # Cmt 9 Ocak — Bireysel: özel ders verenler
 rf('<span class="tag" style="align-self:flex-start;font-size:30px">Özel ders verenlere</span><h1 style="font-size:116px">İkinci dönem<br>için öğrenci mi<br><span class="ind">arıyorsun?</span></h1>'),
 rf('<h1 style="font-size:104px">Matematik,<br>İngilizce,<br>piyano, resim…</h1>'),
 rf('<span class="tag" style="align-self:flex-start;font-size:30px">Türkçe yaz</span>'+ui('“İkinci dönem için birebir İngilizce dersi duyurusu hazırla”','Görsel ve metin hazır')),
 rf('<span class="tag" style="align-self:flex-start;font-size:30px">İstersen videoya çevir</span>'+ui('“Bunu Reels videosu yap”','Reels hazır')),
 rf('<h1 style="font-size:112px">Duyurun hazır,<br><span class="ind">sen derse<br>odaklan.</span></h1>'),
 rf('<img class="logo" src="logo-on-dark.png" style="height:70px;align-self:flex-start"><h1 style="font-size:110px">Ücretsiz<br>paketle<br><span class="ind">başla.</span></h1><span class="cta" style="align-self:flex-start;font-size:52px">ajansai.tr</span>'),
]
for k,frames in (('r1',R1),('r2',R2)):
    for i,f in enumerate(frames): S[f'{k}_{i}']=f
pathlib.Path('frames').mkdir(exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,(css,body) in S.items():
        story=name.startswith('r')
        pg=b.new_page(viewport={'width':1080,'height':1920 if story else 1350})
        f=pathlib.Path(f'_{name}.html'); f.write_text(HEAD.format(css=css,cls='story' if story else '',body=body))
        pg.goto('file://'+str(f.resolve())); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
        # taşma denetimi: içerik .pad dışına çıkıyorsa uyar
        ov=pg.evaluate('(()=>{const p=document.querySelector(".pad");return p.scrollHeight>p.clientHeight+2||p.scrollWidth>p.clientWidth+2})()')
        if ov: print('TAŞMA:',name)
        pg.screenshot(path=(f'frames/{name}.png' if story else f'{name}.png')); pg.close()
    b.close()
print(len(S),'kare')
