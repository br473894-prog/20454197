# Naoya vs MKR (notlar)

`python3 nm_dovus.py <figur kaynagi .piv>` → `cikti/Naoya_vs_MKR.piv` (1108 kare, 24 fps, 854×480, 46 sn).

Kullanici kararlari: hikayeden **ayri dovus**, **2B + birkac 3B an**, kazanan "sen sec" (secilen: MKR).

Fikir: Naoya'nin teknigi saniyenin 24 karesini onceden cizmek; animasyon da 24 fps. Dokundugu kisi uyamazsa 24 kare camda donar.
Kural Naoya'yi da baglar: plani bozulunca kendisi cam olur.

| Kare (1'den) | Modul | Olay |
|---|---|---|
| 1–177 | nm_giris | MKR'nin yumrugu bosa (47), Naoya ustunden asar; kanca bosa (85); tekme (96), cene alti (113), donerek tekme (129) |
| 178–423 | nm_seri | Dort yerden dort vurus (206, 221, 237, 253) → dokunus, cam (268) → 3B: cam kagit gibi ince (279–322) → tekme, cam kirilir (330) |
| 424–708 | nm_donus | MKR kalas gibi dikilir (436) → ikinci cam (498) → basi camin icinde doner (526) → kolu cikip yakalar (541) → kafa (557), karin (577), cene (596), iki yana savurma (623, 643), firlatma (662) |
| 709–1108 | nm_son | Naoya son hizda (735) → yumruga kendi carpar (791), kendisi cam olur (797) → tiklatma → 3B gerilme (860) → sayac 0, yumruk (898) → 3B agir cekim → TOO SLOW (1005) |

## Motor (`nm.py`, `ikili.py` ustune)
- `Ciz.naoya(R, P)`: ana projedeki Naoya'nin 2B + 3B surumu. Profilde tek katman sac; 3B'de tutamlar iki yana dagitilip kafaya gore siralanir. `dag`: sac daginikligi (dayak yedikce artar).
- `Cam_`: cam kare. `arka()` figurden once, `on()` sonra. Kenardan bakinca `dr.ince` cizgileri inceltir, yoksa figur camdan kalin durur.
- `Kirik`: ucgen parcalar; 3B donerek ucar, yere yatar, tek tek kaybolur. `sec` ile yarisi figurun arkasina, yarisi onune.
- `atla(N, t0, t1, 2)` + `bzaman`: o aralikta yalniz Naoya iki karede bir cizilir. `atlama_izi`: gectigi karelerin bos cercevesi + kendi renginde firca izi (hayalet / saydamlik yok).
- `sayac`: 24'ten geri sayar; ikinci camda 13'te takilir ve cam kirilinca yere duser.
- `sahne2`: birden cok siyah-beyaz an alabilir.

## Ogrenilenler
- `Cam(scale, dist)`: hedefteki boy = scale. Genis aci icin scale'i koruyup dist'i kucult (dist 330 ≈ 85 derece).
- Vurus durakinda (`stops`) siyah-beyaz kareler bitince cam bir iki kare catlak halde ayakta kalmali; yoksa cam bir anda yok olur.
- Bilekten savurmada govdeyi elin yoluna bagla: `asili(t)` kalca = el + 97·yon, pitch = 90 − aci; kafa elden 2–3 kare geride kalir.
- Kesmelerde iki sahnenin arasindaki mesafeyi, ayak yerlerini ve yerdeki catlaklari ayni tut.
