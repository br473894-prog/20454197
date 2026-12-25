# Black vs White 2 (notlar)

`python3 black_white.py "<black vs white.piv>"` -> `cikti/Black_vs_White_2.piv` (9023 kare, **15 fps**, 1080x720, 602 sn). Kaynak dosya repoda yok.

Kullanici istekleri: "devam ettir" -> "fps 15, 10 dakika, tekrar eden sahne ve poz varsa degistir" -> "dovus cok yavas". Hikaye secimi bana ait.
Kullanicinin 314 karesinin cizimi degismedi; 15 fps'te ayni surede oynasin diye durgun kareleri uzatildi (428 kare).

| Kare (1'den) | Sahne | Olay |
|---|---|---|
| 1-428 | - | kullanicinin kendi bolumu |
| 429-708 | s1 | Beyaz kazandigini sanir; siyah kalkar. |
| 709-930 | s2 | Ilk raunt: siyah ofkeli. |
| 931-1148 | s3 | Beyazin gozleri acilir: mavi dash ile ustunluk. |
| 1149-1282 | s4 | Mavi toplar: siyah kacar, yakalar, geri atar. |
| 1283-1518 | klon | Beyaz kopyalarini cikarir; siyah uc kopyayi tek tek yok eder. |
| 1519-1661 | kovala | Beyaz kacar, geriye top atar; siyah atlar, kayar, dash atar, ucan tekme. |
| 1662-1846 | portal | Ekranin kenarindan cikan obur taraftan girer. |
| 1847-2023 | duvar | Duvar kenari: duvarda kosma, sonra duvar devrilir; siyah pencere boslugunda kalir. |
| 2024-2269 | ayna | Ayna oyunu: beyaz siyahin her hareketini aninda taklit eder, ta ki yakalanana kadar. |
| 2270-2536 | s5 | '?' ve '!' silah olur. |
| 2537-2857 | karanlik | Isigi kapatinca siyah gorunmez, acinca (beyaz zemin) beyaz gorunmez olur. |
| 2858-3026 | s6 | Gokyuzu: beyaz havaya kaldirir, dash ile vurur, yere cakar. |
| 3027-3237 | kara | Kraterden kalkar; siyah dash ile beyazin yaptigini ona yapar, bacagindan tutup yere vurur. |
| 3238-3427 | yuvarla | Dev top ikisini de kovalar; kosarken bile birbirlerine vururlar, sonunda topa yapisirlar. |
| 3428-3665 | dans | Dans kapismasi. |
| 3666-3984 | boks | Ringde uc kisa raunt; ipten sekme. |
| 3985-4231 | hizli | Hizli takas: her vurus bloklanir, aralar kisalir. |
| 4232-4420 | ucb | 3B kameralarla kisa dovus; tekmede zaman donar, kamera cevrelerinde doner. |
| 4421-4669 | zaman | Beyaz zamani durdurur, siyahin yumrugunu kendi yuzune cevirir. Ikincide siyah numara yapar. |
| 4670-4848 | masa | Bilek guresi. |
| 4849-5066 | tahta | Tahterevalli: her inis oburunu daha yuksege firlatir. |
| 5067-5300 | dev | Beyaz dev olur. |
| 5301-5540 | ip | Halat cekme; sonra halat kement olur. |
| 5541-5742 | merdiven | Merdivenden asagi inerek dovus; sonunda ikisi yuvarlanir. |
| 5743-6002 | blok | Tepelerine bloklar yagar; ustlerine sicrayip kulenin tepesinde dovusurler. |
| 6003-6196 | kalem | Siyah kalemle cizer: bomba, ors. Beyaz mavi kalemle karsilik verir. |
| 6197-6352 | s7 | 3B: yumruk yumruga yagmur. |
| 6353-6715 | imlec | Pivot'un kendi imleci figurleri cekistirir; ikisi birlesip imleci doverler. |
| 6716-6954 | yagmur | Mavi top yagmuru: siyah beyazi semsiye yapar. |
| 6955-7154 | mac | Mavi topla sut kapismasi: her vurus baska turlu, top hizlanir. |
| 7155-7383 | sarkac | Sallanan agir topun altinda dovus. |
| 7384-7592 | egim | Ekran egilir, kayarlar; sonunda ters doner ve ikisi goge duser. |
| 7593-7813 | dusus | Serbest dusus: bulutlarin arasindan gecerken dovusurler; siyah beyazi sorf tahtasi yapar. |
| 7814-8026 | s8 | INFINITY PUNCH: siyah bu kez durdurur ve kendi sonsuzlugunu acar. |
| 8027-8249 | mola | Mola: oturup mavi topla oynarlar; biri fazla sert atar. |
| 8250-8589 | s9 | Yorgun, agir yumruklar. |
| 8590-8758 | s10 | SERIOUS PUNCH: son yumruk. |
| 8759-9023 | s11 | El uzatir... ve ikisi birden: SERIOUS PUNCH. |

## Motor (`bw.py`, sahneler `bw_sahne.py` + `bw_sahne2.py`)
- 2B figurler Pivot'un yerlesik cop adami (tek nesne): elle duzenlenebilir. 3B cekimler ve siyah-beyaz kareler ayri cizgilerdir.
- Zaman: sahneler "birim"le yazilir, `S.hiz` birim/sn (dovus 28, sakin sahne 23-26). Hizi degistirmek icin yalniz bunu degistir. Vurus anlari her zaman tam bir kareye duser.
- `kes(f, t)`: sonrasini siler, o anki hali sabitler; her hareket buradan baslar.
- `vur` (17 tur vurus), `seri`, `sav`/`tokus` (silah), `isinlan` (dash), `firlat`, `kalk` (otur/yan/diz/takla/kip), `hop` (baska yukseklige), `koy` (gorunmeden yer degistir).
- `Kisi.olc` olcek (dev), `zem` taban yuksekligi, `yer(x, t)` engebeli zemin (merdiven, tahterevalli).
- `cek`: her cekim araligini kadraja alan SABIT kamera; `yol` hareketli kamera (+ donme), `kare` ozel 3B cekim.
- Tekrari azaltmak icin: karakter basina 9 gard, 4 yuz / 3 karin / 3 blok tepkisi, 4 ucus + yatis, 5 kalkis, 4 siyah-beyaz duzen; sayaclarla sirayla kullanilir. Sahnelerin `seed`'i farkli olmali.

## Ogrenilenler
- `gard(f, 0, 1)` ilk karede duz durus birakiyordu, her kesmede poz atliyordu: sahne dogrudan gardla baslamali.
- Vurusun mesafesi hedef eklemin o anki yerinden hesaplanmali (`UZAK`), sabit kalca mesafesi egik gardda bosa dusuyor.
- Tam ekran renk: uclari ekran disinda DIKEY kalin cizgi; yatay cizilirse yuvarlak ucu gorunur.
