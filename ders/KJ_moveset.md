# Proje: KJ moveset rework

Kaynak: kullanicinin eski `KJ_Moveset.piv` dosyasi (854x480, 12 fps, 1265 kare). Dosya depoya eklenmedi.
Yeni surum: `cikti/KJ_Moveset_rework.piv`, 24 fps. Uretim: `python3 kj_moveset.py "KJ_Moveset.piv"`.

## Eski dosyanin bolumleri (kare)
Ravage 0-86, Heavy Kick 87-145, Deadly Impact 146-266, Spin Rush 267-365, Ultimate 366-446, Stoic Bomb 447-650,
20-20-20 Dropkick 651-790, Five Seasons 791-950, Unlimited Flex Works 951-1165, kapanis 1166-1264.

## Kullanicinin tarifi
- KJ sakin, umursamaz, yari kapali gozler. Yikim devasa, yuz ifadesiz.
- Sira (TSB): M1, Ravage, Swift Sweep, Collateral Ruin, Spiraling Storm, Furious Slap, uyanis, Stoic Bomb, 20-20-20 Dropkick,
  Five Seasons, Unlimited Flex Works. "Sirayla her moveyi yenile."
- Ritim: uzun hareketsiz bekleyis, sonra ~0.5 sn'lik kesmelerle patlama. Darbede 1-2 kare siyah-beyaz.
- Renk: kirmizi-beyaz temel; bitiricilerde kirmizi-siyah, pembe, sari; en buyuk ultide yildizli uzay ve turkuaz.

## Motor (`kj_motor.py`)
- `Fig`: 3B iskelet. Govde acilari, `yaw` donus, `pitch` takla; eller gogse gore, ayaklar yerde sabit nokta.
- `touch`: yumruk/ayak temas karesinde hedefe tam oturur. Uzuv ~%90 acilacak mesafe secilir, yoksa kafalar ust uste biner.
- `Timeline`: tutus (hit-stop) hikaye zamanindan ayri; tutus temasin bir kare SONRASINDA, rakip tepkiye baslamisken.
  Aparkatta tam temasta (yumruk cenenin altinda, on kol dik).
- Uzak kol ve bacak bir ton koyu: ayni renkte uzuvlar okunur.
- Impact frame: siyah beyaz, birer kare, kamera sabit; sarsinti sonra.
- Yazi `FONT`: cizgilerden firca harf, yazi tipi gerekmez.

## Bitenler
1. M1 "WEAK SEASONS" (`kj_m1.py`)
2. RAVAGE (`kj_ravage.py`): 3 farkli 3B barrage acisi, 3B donus, bakis cekimi, tekme.
3. SWIFT SWEEP (`kj_sweep.py`): 3B supurme (sol ayak eksen, sag bacak 160 derece yay), ayni donusle kalkip kafaya tekme, rakip takla atip diz ustu kalir.
4. COLLATERAL RUIN (`kj_ruin.py`): iki rakip iki yandan; kirmizi-siyah halkalar daralip kalinlasir, patlar; yer catlar.

`Fig.above(t0, t1)`: yuvarlanirken / yatarken govde yerin altina girmesin diye kalcayi yukseltir.
5. SPIRALING STORM (`kj_storm.py`): "COME AT ME!" bekleyisi (sinema seritleri), yumrugun altindan gecis, gogse 2 vurus, kollardan tutup 3B iki tura yakin dondurme, firlatma.
   Donus: ayaklar sirayla basar (`spin_feet`), rakibin elleri KJ'nin ellerine kilitli, firtina = trail yaylari (`arc`).
6. FURIOUS SLAP (`kj_slap.py`): duvar x = WX. Iter, basi egik bekler, bakis, yere yumruk, sonra KJ'nin arkasindan 3B tokat (dunya +z = ekranda sol).
7. UYANIS "20 SERIES" (`kj_awaken.py`): basi egik, sakin cumle ("ENOUGH WARMING UP.", metni ben yazdim), iris parlar, tam ekran yazi, siyah zeminde alttan aura, kol itisi, sok dalgasi, aura soner.
8. STOIC BOMB (`kj_bomb.py`): sicrayis, gokte iki kol yukari, gogusde kavusma, bacaklar parlar (`fig(hot=...)`), alttan cekim, dalis, sari patlama, 4 siyah beyaz kare, krater (`bowl`), kayalar (`chunk`), KJ kollari bagli kalkar.
   Gok zemini kullanicinin kendi 'stoic bomb' gecisi (10).

`aura(dr, R, kare, guc, (dis, ic))`: koyu ic kutle + kirmizi diller; KJ ayni kirmizi oldugu icin araya koyu ton ve beyaz kontur sart.
9. 20-20-20 DROPKICK (`kj_dropkick.py`): kollar arkada gerilme, bacak cekimi, kosu (yandan + onden 3B), yumruk, KJ tepeye firlar, rakip agir agir yukari bakar,
   goz cekimi (gozbebeginde buyuyen KJ ayri `Cam` ile cizilir), kirmizi-beyaz isim karti altinda ucus, cift tekme, geri takla, kayarak durus. Zemin 14 kullanicinin kendi gecisi.
10. FIVE SEASONS (`kj_seasons.py`): yumruk dumani (`smoke`), yok olus, tepeden nisan (~4 sn, `reticle`, `top_runner`), gokte bes dev yumruk (`fist`), tek tek inis, isim karti, sakin inis.

Tuzak: `pitch` gibi bir kanal ilk kez cok sonra anahtarlanirsa 0'dan oraya BUTUN sahne boyunca kayar. Oncesine `pitch=0` anahtari koy.
11. UNLIMITED FLEX WORKS (`kj_flex.py`), sira kullanicinin 2. tarifinden: KJ diz ustunden kalkar, "BECAUSE WITH THIS... IT'S OVER!", alkis -> karanlik ellerden yayilir,
    default dance (`dance`: savrulma, kol-diz pompasi, comelis, yana tekme; `B`=10 kare/vurus, 16 vurus) + "KJ'S 21 SERIES", rakip gardini indirip bakar, alkis -> aydinlik + uzay,
    3 tur donus (`SPINY`, `spin_trail`) ve sert durus, gercekligi cam gibi kirar (`glass`, `FALL_`, `shards`), isim karti, dev yumruk (`fist` + `draw_city` + `trench`), KJ yurur gider.
    Ilk surum (kanat, pembe sis, uzayda kosu, X isigi) 850aded commit'inde duruyor.

## Durum
11 bolumun hepsi yapildi. Eski dosyadaki Heavy Kick, Deadly Impact, Spin Rush ve kapanis yazilari tarifte yoktu, yapilmadi.
