"""ajansAI 11–17 Ocak 2027 haftası: gönderi/carousel (1080x1350) ve Reels kareleri (1080x1920).
Şablon: marketing/2026-10-27/gen.py + base.css (aynı görsel dil). Kullanım: python3 gen.py → *.png ve frames/r*_N.png; sonra bash reels.sh
Örnek üretilmiş görsel/video yok; tümü tipografik ve arayüz anlatımı."""
import pathlib
from playwright.sync_api import sync_playwright
HEAD='<!doctype html><html lang="tr"><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>.dm{{align-self:flex-start;background:#22222E;border:1px solid #34344A;border-radius:34px 34px 34px 10px;padding:26px 34px;font-size:36px;line-height:1.35;font-weight:500;color:#DADAE6}}.who{{font-size:24px;font-weight:700;color:var(--mut);letter-spacing:.04em;margin-bottom:-14px}}{css}</style></head><body class="{cls}"><div class="glow"></div><div class="grid"></div>{body}</body></html>'
FOOT='<div class="foot"><img class="logo" src="logo-on-dark.png" style="height:36px"><span><b>ajansai.tr</b></span></div>'
def ui(prompt, done):
    return f'<div class="bubble" style="align-self:flex-end;max-width:880px">{prompt}</div><div style="display:flex;gap:16px;align-items:center;font-size:32px;color:var(--soft);font-weight:700"><span style="width:46px;height:46px;border-radius:50%;background:var(--indigo);color:#fff;display:grid;place-items:center">✓</span>{done}</div>'
S={}
# 1 Pzt 11 Ocak — İşletmeler: Ocak faturaları, bir kalemi sil
S['g1']=('.bill{background:#F4F4FA;color:#0A0A0A;border-radius:28px;padding:34px 40px;display:flex;flex-direction:column;gap:6px;transform:rotate(-1.5deg);box-shadow:0 30px 80px rgba(0,0,0,.5)}.bill .h{font-family:SG;font-weight:700;font-size:30px;letter-spacing:.06em;color:#6B6B80;margin-bottom:10px}.bill .l{display:flex;justify-content:space-between;align-items:center;font-size:38px;font-weight:500;padding:14px 0;border-bottom:2px dashed #D4D4E0}.bill .l:last-child{border:0}.bill .x{position:relative;color:#3A3A4C}.bill .x:after{content:"";position:absolute;left:-6px;right:-6px;top:50%;height:4px;background:var(--indigo);border-radius:2px;transform:rotate(-1deg)}.bill .l em{font-style:normal;color:#9A9AB0;font-size:30px}',
'''<div class="pad" style="justify-content:center;gap:46px"><span class="tag" style="align-self:flex-start">Ocak ayı</span>
<h1 style="font-size:100px">Ocak faturaları masada.<br><span class="ind">Bir kalemi sen sil.</span></h1>
<div class="bill"><div class="h">BU AYIN GİDERLERİ</div>
<div class="l">Kira<em>✓ ödenecek</em></div><div class="l">Elektrik ve su<em>✓ ödenecek</em></div><div class="l">Tedarikçi<em>✓ ödenecek</em></div><div class="l"><span class="x">Ajans ücreti</span><em style="color:var(--indigo);font-weight:700">artık yok</em></div></div>
<p class="mut" style="font-size:36px;line-height:1.4">Türkçe yaz; fikir, görsel, Reels ve Instagram<br>reklamın dakikalar içinde hazır. Kontrol sende.</p></div>'''+FOOT)
# 2 Sal 12 Ocak — İşletmeler: yarıyıl tatili, 4 işletme 4 cümle (6)
S['g2_1']=('', '''<div class="pad" style="justify-content:center;gap:50px"><span class="tag" style="align-self:flex-start">Kaydır →</span>
<h1 style="font-size:108px">Yarıyıl tatili<br>yaklaşıyor.<br><span class="ind">4 işletme,<br>4 cümle.</span></h1><p class="mut" style="font-size:42px">Çocuklu ailelere ulaşmanın en kısa yolu.</p></div>'''+FOOT)
yy=[('Kurs ve atölye','“Yarıyıl tatiline özel çocuk resim atölyesi duyurusu hazırla”','Görsel ve metin hazır'),
    ('Kafe','“Karne günü çocuklara sıcak çikolata ikramı görseli”','Görsel hazır'),
    ('Kitapçı ve kırtasiye','“Tatil için kitap önerileri ve ikinci dönem kırtasiye kampanyası”','Gönderi hazır'),
    ('Spor kulübü','“Tatilde iki haftalık yüzme kursu Reels videosu, reklamını da ver”','Reels hazır, reklam yayında')]
for i,(c,p,dn) in enumerate(yy,start=2):
    S[f'g2_{i}']=('', f'''<div class="pad" style="justify-content:center;gap:44px"><span class="mut" style="font-size:30px;font-weight:700">{i-1}/4</span>
<h1 style="font-size:{110 if len(c)<14 else 96}px" class="ind">{c}</h1>{ui(p,dn)}</div>'''+FOOT)
S['g2_6']=('', '''<div class="pad" style="justify-content:center;gap:46px"><span class="tag" style="align-self:flex-start">Karne 22 Ocak · Tatil 25 Ocak</span><h1 style="font-size:100px">Tatil başlamadan<br><span class="ind">duyurun yayında.</span></h1>
<p style="font-size:40px;line-height:1.4" class="mut">Ajans yok, bekleme yok. Türkçe yaz, dakikalar içinde hazır.</p>
<span class="cta" style="align-self:flex-start">Ücretsiz dene → ajansai.tr</span></div>'''+FOOT)
# 4 Per 14 Ocak — Freelance: Şubat'ta iki sezon iç içe (5)
S['g4_1']=('', '''<div class="pad" style="justify-content:center;gap:50px"><span class="tag" style="align-self:flex-start">Freelance sosyal medya yöneticilerine</span>
<h1 style="font-size:104px">Şubat'ta iki sezon<br>iç içe:<br><span class="ind">Ramazan ve<br>14 Şubat.</span></h1><p class="mut" style="font-size:42px">Her müşteri iki kampanya ister. →</p></div>'''+FOOT)
fr=[('Pastane','“14 Şubat pasta kampanyası, bir de iftar sonrası tatlı menüsü görseli”','İki kampanya hazır'),
    ('Çiçekçi','“Sevgililer Günü ön sipariş Reels videosu”','Reels hazır'),
    ('Restoran','“İftar menüsü görseli ve Instagram reklamı”','Görsel hazır, reklam yayında')]
for i,(c,p,dn) in enumerate(fr,start=2):
    S[f'g4_{i}']=('', f'''<div class="pad" style="justify-content:center;gap:44px"><span class="tag" style="align-self:flex-start">Müşteri {i-1}</span>
<h1 style="font-size:124px" class="ind">{c}</h1>{ui(p,dn)}</div>'''+FOOT)
S['g4_5']=('', '''<div class="pad" style="justify-content:center;gap:46px"><h1 style="font-size:100px">Şubat takvimini<br><span class="ind">Ocak'ta doldur.</span></h1>
<p style="font-size:40px;line-height:1.4" class="mut">Fikir, görsel, Reels ve tek tıkla reklam. Sezon gelince sen sadece yayını izle.</p>
<span class="cta" style="align-self:flex-start">Ücretsiz dene → ajansai.tr</span></div>'''+FOOT)
# 5 Cum 15 Ocak — İşletmeler: ilk reklamını bu hafta sonu ver
S['g5']=('.fld{background:#15152A;border:1px solid #2E2E4C;border-radius:22px;padding:24px 32px;display:flex;justify-content:space-between;align-items:center;font-size:36px}.fld span{color:var(--mut);font-size:30px}.fld b{font-family:SG;font-size:40px}.btn{background:var(--indigo);border-radius:22px;padding:28px;text-align:center;font-family:SG;font-weight:700;font-size:44px;color:#fff}',
'''<div class="pad" style="justify-content:center;gap:24px"><span class="tag" style="align-self:flex-start">İlk reklamın</span>
<h1 style="font-size:92px;margin-bottom:16px">Hiç reklam<br>vermediysen,<br><span class="ind">bu hafta sonu ver.</span></h1>
<div class="fld"><span>Konum</span><b>Eskişehir</b></div>
<div class="fld"><span>Günlük bütçe</span><b>150 TL</b></div>
<div class="fld"><span>Süre</span><b>Cumartesi – Pazar</b></div>
<div class="btn">Reklamı yayınla</div>
<p class="mut" style="font-size:31px;line-height:1.4;margin-top:6px">Bütçeni sen belirlersin; reklam bütçesi kendi Meta reklam hesabından harcanır, ajansAI kredisi harcamaz.</p></div>'''+FOOT)
# 7 Paz 17 Ocak — İşletmeler: müşterinin sorusu, yarınki gönderin
S['g7']=('.chips{display:flex;flex-wrap:wrap;gap:14px}.chips span{border:1px solid #3A3A5C;border-radius:999px;padding:12px 24px;font-size:28px;color:var(--mut)}',
'''<div class="pad" style="justify-content:center;gap:34px"><h1 style="font-size:96px;margin-bottom:10px">Müşterin ne<br>soruyorsa,<br><span class="ind">yarınki gönderin o.</span></h1>
<div class="who">MÜŞTERİDEN MESAJ</div><div class="dm">“Pazar günleri açık mısınız?”</div>
<div class="who" style="align-self:flex-end">SEN, AJANSAI'DA</div>'''+ui('“Pazar günleri de açığız gönderisi hazırla”','Gönderi hazır')+'''
<div class="chips"><span>Paket servis var mı?</span><span>Randevu nasıl alınır?</span><span>Otopark var mı?</span></div></div>'''+FOOT)
# Reels kareleri (1080x1920)
def rf(inner): return ('', f'<div class="pad" style="justify-content:center;gap:64px;padding:220px 84px">{inner}</div>')
R1=[ # Çar 13 Ocak — İşletmeler: Ramazan'a 4 hafta
 rf('<span class="tag" style="align-self:flex-start;font-size:30px">Restoran, pastane, market</span><h1 style="font-size:124px">Ramazan’a<br><span class="ind">4 hafta var.</span></h1><p class="mut" style="font-size:48px;line-height:1.35">Kampanyan ajans sırasında<br>beklemesin.</p>'),
 rf('<span class="tag" style="align-self:flex-start;font-size:30px">1 · Fikir</span>'+ui('“Restoranım için iftar menüsü kampanya fikirleri”','Fikirler hazır')),
 rf('<span class="tag" style="align-self:flex-start;font-size:30px">2 · Görsel</span>'+ui('“İftar menümüz görseli, fotoğraf ekte”','Görsel hazır')),
 rf('<span class="tag" style="align-self:flex-start;font-size:30px">3 · Video</span>'+ui('“Bu görseli Reels videosu yap”','Reels hazır')),
 rf('<span class="tag" style="align-self:flex-start;font-size:30px">4 · Reklam</span>'+ui('“Günlük 300 TL, Konya, Instagram”','Reklam yayında')),
 rf('<h1 style="font-size:116px">Menün hazır,<br><span class="ind">reklamın<br>yayında.</span></h1><p class="mut" style="font-size:48px">Hepsi bir öğle arasında.</p>'),
 rf('<img class="logo" src="logo-on-dark.png" style="height:70px;align-self:flex-start"><h1 style="font-size:104px">Ajans masrafından<br><span class="ind">kurtul.</span></h1><span class="cta" style="align-self:flex-start;font-size:52px">ajansai.tr · ücretsiz dene</span>'),
]
R2=[ # Cmt 16 Ocak — Bireysel: kullanmadıklarını sat
 rf('<span class="tag" style="align-self:flex-start;font-size:30px">Dolap temizliği yapanlara</span><h1 style="font-size:112px">Kullanmadıklarını<br>satmaya<br><span class="ind">karar verdin mi?</span></h1>'),
 rf('<h1 style="font-size:110px">Mont,<br>bisiklet,<br>bebek arabası…</h1>'),
 rf('<span class="tag" style="align-self:flex-start;font-size:30px">Fotoğrafını yükle, Türkçe yaz</span>'+ui('“Bu bisiklet için satış ilanı görseli hazırla, fotoğraf ekte”','İlan görseli hazır')),
 rf('<span class="tag" style="align-self:flex-start;font-size:30px">Metni de iste</span>'+ui('“İlan metnini de yaz, kısa ve samimi olsun”','Metin hazır')),
 rf('<h1 style="font-size:112px">İlanın hazır,<br><span class="ind">sen paketlemeye<br>başla.</span></h1>'),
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
        # taşma denetimi: içerik .pad dışına çıkıyorsa veya alt bilgiye çarpıyorsa uyar
        ov=pg.evaluate('''(()=>{const p=document.querySelector(".pad");if(p.scrollHeight>p.clientHeight+2||p.scrollWidth>p.clientWidth+2)return "pad";
          const ft=document.querySelector(".foot");if(!ft)return "";const fy=ft.getBoundingClientRect().top;let m=0;
          p.querySelectorAll("*").forEach(e=>{m=Math.max(m,e.getBoundingClientRect().bottom)});return m>fy-10?"foot":""})()''')
        if ov: print('TAŞMA:',name,ov)
        pg.screenshot(path=(f'frames/{name}.png' if story else f'{name}.png')); pg.close()
    b.close()
print(len(S),'kare')
