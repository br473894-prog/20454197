# Black vs White 2 (notlar)

`python3 black_white.py "<black vs white.piv>"` → `cikti/Black_vs_White_2.piv` (3489 kare, 11 fps, 1080×720, 317 sn). Kullanicinin 314 karesi aynen durur; devam 315'ten baslar (289 sn). Kaynak dosya repoda yok.

Istek: "devam ettir, en az 4-5+ dakika, hizli ol". Hikaye secimi bana ait.

| Kare (1'den) | Sahne (`bw_sahne.py`) | Olay |
|---|---|---|
| 315–529 | s1 | Beyaz gosteriyi kapatir, siyahi durter; siyah arkasindan kalkar |
| 530–762 | s2 | Ilk raunt: siyah ustun |
| 763–983 | s3 | Beyazin gozleri acilir, mavi dash |
| 984–1124 | s4 | Mavi toplar; siyah buyuk topu tutup geri atar |
| 1125–1360 | klon | Beyazin uc kopyasi |
| 1361–1489 | kovala | Kosarken top atma, takla, kayma, ucan tekme |
| 1490–1731 | s5 | Baslarindaki "!" ve "?" silah olur, kirilir |
| 1732–1897 | s6 | Hava kombosu, yere cakma, krater |
| 1898–2112 | kara | Siyah kalkar, dash; bacagindan tutup yere vurur |
| 2113–2345 | hizli | Hizlanan blok takasi |
| 2346–2502 | s7 | 3B yumruk yagmuru, ayni anda yuze |
| 2503–2700 | s8 | "infinity punch": siyah durdurur, kendi sonsuzlugunu acar |
| 2701–2872 | mola | Oturup topla oynarlar |
| 2873–3170 | s9 | Yorgun, agir yumruklar |
| 3171–3330 | s10 | Son "serious punch"; beyaz duser |
| 3331–3489 | s11 | El uzatir, tokalasirlar, ikisi birden yine gerilir; kesme, "coming soon!" |

## Motor (`bw.py`)
- 2B figurler Pivot'un yerlesik cop adami (tek nesne): elle duzenlenebilir. Yalniz 3B cekimler ve siyah-beyaz kareler ayri cizgilerdir.
- Hikaye zamani 22/sn, iki birim = bir kare; vurus zamanlari CIFT olmali.
- `kes(f, t)`: sonrasini siler, o anki hali sabitler; her hareket buradan baslar, bu yuzden sirayla eklenebilir.
- `Sahne.vur(a, d, t, tur, tepki)`, `seri`, `sav` (silah), `tokus`, `isinlan` (dash), `firlat`, `kalk` (otur/takla/kip).
- `cek`: her cekim, araligini tamamen kadraja alan SABIT kamera; cekimler arasi kesme. Zemin ekranin alt kenari.
- Dash, halka, goz ve yazilar kullanicinin kendi figurleri.
