#!/usr/bin/env python3
# 腕時計のななぷれ 成人式・新社会人特集 生成スクリプト
import sys, html, re
OUT = sys.argv[1]
IMG = "https://image.rakuten.co.jp/nanaple/cabinet/"
URL = "https://item.rakuten.co.jp/nanaple/"

def item(id, img, brand, name, point, price, tag, kara=False):
    return dict(id=id, img=img, brand=brand, name=name, point=point, price=price, tag=tag, kara=kara)

CH = [
  dict(key="u10k", num="01", kicker="UNDER ¥10,000", title="1万円までの、<br>はじめての一本。",
       lead="成人式のスーツに、入社式の朝に。まずは手ごろな一本から。シンプルな文字盤なら、どんな服にもなじみます。",
       hero=item("km1-211-71","reguno/km1-211-71.jpg","CITIZEN REGUNO","シチズン レグノ ソーラーテック<br>KM1-211-71 ブルー",
                 "光で動くソーラー式で、電池交換の手間が少ないのがうれしいところ。ブルーの文字盤は、紺のスーツとよく合います。",
                 "9,600", "MEN", kara=True),
       tip="はじめての一本なら、白・黒・紺の文字盤を。スーツの色を選びません。",
       items=[
         item("mtp-1370d-7a2vdf","casio13/mtp-1370d-7a2vdf.jpg","CASIO","スタンダード MTP-1370D","細身の針と、すっきりしたメタルベルト。","6,680","MEN"),
         item("rs25-0033b","citizen2/rs25-0033b.jpg","CITIZEN REGUNO","ソーラーテック RS25-0033B","くせのない丸型。ソーラー式。","7,900","MEN"),
         item("ltp-v005d","casio13/ltp-v005d-a.jpg","CASIO","LTP-V005D","小ぶりな顔で、手首がすっきり。色が選べます。","3,580","LADIES",kara=True),
         item("rs26-0031c","citizen2/rs26-0031c.jpg","CITIZEN REGUNO","ソーラーテック RS26-0031C","華奢なつくりの、ソーラー式。","7,900","LADIES"),
       ]),
  dict(key="u30k", num="02", kicker="¥10,000 – ¥30,000", title="毎日つけるなら、<br>1万〜3万円。",
       lead="通勤にも、休日にも。毎日つけても安心な、ソーラーや電波ソーラーの一本がそろう価格帯です。",
       hero=item("sbtr021","seiko-s2/seiko-sbtr.jpg","SEIKO SELECTION","セイコー セレクション<br>8Tクロノ SBTR",
                 "レビュー780件以上の、ななぷれの定番クロノグラフ。文字盤とベルトの色の組み合わせから選べるので、スーツの色に合わせて選べます。",
                 "26,000", "MEN", kara=True),
       tip="クロノグラフは、白か黒の文字盤ならビジネスでも落ち着いて見えます。",
       items=[
         item("bm6770-51g","citizen-c/bm6770-51g.jpg","CITIZEN COLLECTION","エコ・ドライブ BM6770-51G","日本製のソーラー。黒文字盤のメタルベルト。","18,480","MEN",kara=True),
         item("seiko-sbth","seiko-s2/seiko-sbth.jpg","SEIKO SELECTION","Sシリーズ SBTH","日付と曜日が見える、デイデイト。","21,120","MEN",kara=True),
         item("ks3-115-50","reguno/ks3-115-50.jpg","CITIZEN REGUNO","電波ソーラー KS3-115-50","時刻合わせいらずの電波ソーラー。革ベルト。","21,560","MEN"),
         item("bv1120-15l","citizen-c/bv1120-15l.jpg","CITIZEN COLLECTION","エコ・ドライブ BV1120-15L","ネイビーの文字盤に、黒の革ベルト。","25,410","MEN"),
         item("kh9-965-91","wicca/kh9-965-91.jpg","CITIZEN wicca","ソーラー KH9-965-91","ピンクゴールドの、やさしい色合い。","14,630","LADIES",kara=True),
         item("kh3-525-90","wicca/kh3-525-90.jpg","CITIZEN wicca","ソーラー KH3-525-90","ベージュの革ベルトで、やわらかい印象に。","15,400","LADIES"),
         item("fra36-2432","citizen3/fra36-2432.jpg","CITIZEN COLLECTION","ソーラー FRA36-2432","白い文字盤の、きれいめな一本。","16,940","LADIES",kara=True),
         item("eg2043-57a","kii/eg2043-57a-aa.jpg","CITIZEN Kii","スクエア エコ・ドライブ","四角い顔で、手もとをきちんと。","29,700","LADIES",kara=True),
       ]),
  dict(key="u60k", num="03", kicker="¥30,000 – ¥60,000", title="少し背伸びして、<br>3万〜6万円。",
       lead="自動巻きや電波ソーラーのクロノグラフなど、つくりにこだわった一本へ。成人のお祝いや、就職祝いの贈りものにも。",
       hero=item("mech-szsb-ss","seiko4/mech-szsb-ss.jpg","SEIKO MECHANICAL","セイコー メカニカル<br>自動巻き SZSB",
                 "ゼンマイで動く、機械式の腕時計。腕の動きで巻き上がるので、毎日つけるほど調子よく動きます。レビュー330件以上のネット流通限定モデルです。",
                 "58,300", "MEN"),
       tip="機械式は、裏ぶたから動きが見えるものも。長く大切に使いたい人に。",
       items=[
         item("h38411183","watch11/h38411183.jpg","HAMILTON","ジャズマスター H38411183","小さな秒針がのぞく、品のある顔立ち。","55,800","MEN"),
         item("rn-ap0105y","orient4/rn-ap0105y.jpg","ORIENT","バンビーノ 自動巻き RN-AP0105Y","アイボリーの文字盤に、ブラウンの革。","31,570","MEN"),
         item("seiko-sbpy","seiko-s2/seiko-sbpy-a.jpg","SEIKO SELECTION","ソーラー クロノグラフ SBPY","グレー・ネイビー・黒から選べます。","39,600","MEN",kara=True),
         item("as1064-53e","citizen-c2/as1064-53e.jpg","CITIZEN COLLECTION","電波ソーラー AS1064-53E","ペアモデルもある、黒文字盤の一本。","34,650","MEN",kara=True),
         item("xc-special","xc/xc-special.jpg","CITIZEN xC","電波ソーラー 小さい文字盤","小ぶりでも電波ソーラー。","50,050","LADIES",kara=True),
         item("em1166-01z","citizen-l/em1166-01z.jpg","CITIZEN L","ROUND Collection EM1166-01Z","グレーの文字盤に、細い革ベルト。","47,300","LADIES"),
         item("14503462","coach3/coach-preston-a.jpg","COACH","プレストン セラミック","小さめの丸い顔。色が選べます。","32,000","LADIES",kara=True),
         item("eg7043-50w","kii/eg7043-50w-a.jpg","CITIZEN Kii","エコ・ドライブ EG7043","白いシェルの文字盤が、やさしく光ります。","27,500","LADIES",kara=True),
       ]),
  dict(key="over60k", num="04", kicker="OVER ¥60,000", title="長く使う、<br>人生の節目の一本。",
       lead="二十歳の記念に、社会人になった自分へ。何年たっても手放したくない、とっておきの一本を。", dark=True,
       hero=item("sbxy053","astron/sbxy053-a.jpg","SEIKO ASTRON","セイコー アストロン ネクスター<br>SBXY053 ネイビー",
                 "日本製の電波ソーラーで、軽いチタン素材。時刻合わせも電池交換も気にせず、毎日のスーツに合わせられます。深いネイビーの文字盤が、手もとを引きしめます。",
                 "158,400", "MEN"),
       tip="節目の一本は、毎日つけられるシンプルな顔を選ぶと長く使えます。",
       items=[
         item("h24411232","hamilton/h24411232.jpg","HAMILTON","ベンチュラ H24411232","三角形のケースが目を引く、ハミルトンの名作。","125,800","MEN"),
         item("ssvw212","lukia2/ssvw212.jpg","SEIKO LUKIA","Grow 電波ソーラー SSVW212","日本製。黒の革ベルトで、きちんと感を。","62,480","LADIES"),
         item("es9496-64w","xc/es9496-64w.jpg","CITIZEN xC","サクラピンク ES9496-64W","チタンの電波ソーラー。やわらかな桜色。","79,200","LADIES",kara=True),
         item("ya015560","gucci2/gucci-1500.jpg","GUCCI","1500 ダイヤモンド","バングルのような、細いブレス。","60,800","LADIES"),
       ]),
]

BRANDS = [("SEIKO","セイコー"),("CITIZEN","シチズン"),("CASIO","カシオ"),("HAMILTON","ハミルトン"),
          ("ORIENT","オリエント"),("CITIZEN xC","クロスシー"),("CITIZEN Kii","シチズン キー"),("SEIKO LUKIA","ルキア")]

def esc(s): return html.escape(s, quote=True)
def strip(s): return s.replace("<br>"," ")

def price(p, kara): return f'{p}<small>円{"〜" if kara else ""}（税込）</small>'

def nw(s): return re.sub(r"([A-Z0-9][A-Z0-9-]{5,})", r'<span class="nw">\1</span>', s)

def render_item(it):
    return f'''      <!-- ITEM: {it["brand"]} {it["id"]} -->
      <a class="item" href="{URL}{it["id"]}/">
        <div class="ph"><img src="{IMG}{it["img"]}" alt="{esc(it["brand"]+" "+strip(it["name"]))}" width="640" height="640" loading="lazy"><span class="tag tag-{it["tag"].lower()}">{it["tag"]}</span></div>
        <p class="brand en">{it["brand"]}</p>
        <p class="name">{nw(it["name"])}</p>
        <p class="point">{it["point"]}</p>
        <p class="p">{it["price"]}<small>円{"〜" if it["kara"] else ""}</small></p>
      </a>'''

def render_ch(c, i):
    h = c["hero"]
    rev = " reverse" if i % 2 else ""
    return f'''
<!-- =================== {c["num"]} {c["kicker"]} =================== -->
<section class="chapter{' dark' if c.get('dark') else ''}" id="{c["key"]}">
  <div class="ch-inner">
    <div class="ch-head fade">
      <p class="ch-num en">{c["num"]}</p>
      <div>
        <p class="ch-kicker en">{c["kicker"]}</p>
        <h2 class="ch-title">{c["title"]}</h2>
        <p class="ch-lead">{c["lead"]}</p>
      </div>
    </div>
    <!-- ITEM（主役）: {h["id"]} -->
    <div class="hero-item{rev} fade">
      <a class="hero-photo" href="{URL}{h["id"]}/"><img src="{IMG}{h["img"]}" alt="{esc(h["brand"]+" "+strip(h["name"]))}" width="640" height="640" loading="lazy"></a>
      <div class="hero-body">
        <p class="pick en">STAFF PICK<span>{h["tag"]}</span></p>
        <p class="brand en">{h["brand"]}</p>
        <h3 class="name">{h["name"]}</h3>
        <p class="copy">{h["point"]}</p>
        <p class="tip"><b>POINT</b>{c["tip"]}</p>
        <p class="price">{price(h["price"], h["kara"])}</p>
        <a class="btn" href="{URL}{h["id"]}/">商品ページを見る</a>
      </div>
    </div>
    <div class="items fade">
{chr(10).join(render_item(it) for it in c["items"])}
    </div>
  </div>
</section>'''

FV = [("sbtr021","seiko-s2/seiko-sbtr.jpg","セイコー セレクション 8Tクロノ"),
      ("eg2043-57a","kii/eg2043-57a-aa.jpg","シチズン キー スクエア"),
      ("mech-szsb-ss","seiko4/mech-szsb-ss.jpg","セイコー メカニカル"),
      ("xc-special","xc/xc-special.jpg","シチズン クロスシー")]

tpl = open(sys.argv[2], encoding="utf-8").read()
fv = "\n".join(f'        <a href="{URL}{i}/"><img src="{IMG}{im}" alt="{a}" width="640" height="640"></a>' for i,im,a in FV)
chs = "".join(render_ch(c,i) for i,c in enumerate(CH))
from urllib.parse import quote
brands = "\n".join(f'      <a href="https://search.rakuten.co.jp/search/mall/{quote(ja)}/?sid=239356"><span class="en">{en}</span><small>{ja}</small></a>' for en,ja in BRANDS)
out = tpl.replace("{{FV}}", fv).replace("{{CHAPTERS}}", chs).replace("{{BRANDS}}", brands)
open(OUT,"w",encoding="utf-8").write(out)
print("ok", len(out))
