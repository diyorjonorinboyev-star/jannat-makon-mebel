# Jannat Makon Mebel: GitHub sayti

Bu repo do'konning ochiq (statik) saytini saqlaydi. Sayt GitHub Pages orqali shu manzilda ochiladi:
https://diyorjonorinboyev-star.github.io/jannat-makon-mebel/

Admin panelli to'liq sayt (buyurtmalar, narxni o'zgartirish) alohida `jannat-makon-server` papkasida. Uning qo'llanmasi o'sha papkadagi `README-UZ.md` faylida.

## Papkalar

| Joy | Nima bor |
|---|---|
| `index.html` | Tayyor sayt. Qo'lda o'zgartirmang, `manba/build.py` uni qayta yozadi. |
| `p/<raqam>/` | Do'kondagi asl suratlar (`1.webp`, `2.webp`, ...). |
| `premium/<raqam>.jpg` | Mahsulotning premium rasmi. Bor bo'lsa, galereyada birinchi chiqadi. |
| `s/` | Ulashish sahifalari: messenjerga yuborilganda rasm va narx bilan ko'rinadi. |
| `a/`, `fonts/`, `hero.webp`, `rooms.webp`, `icon.png` | Sayt rasmlari va shriftlari. |
| `manba/` | Saytning manbasi: `src.html` (dizayn va kod), `data.json` (mahsulotlar), `cut.txt`, `build.py`. |

Mahsulot raqami: `data.json` dagi `id` ning birinchi 3 raqami. Masalan, `104-solo-orex` uchun raqam `104`. Uni saytdagi manzildan ham bilish mumkin: `#p-104-solo-orex`.

## Saytni yangilash

Kerak bo'ladi: Python 3.9 yoki yangisi, Pillow (`pip install pillow`) va Git.

1. Reponi yuklab oling (bir marta): `git clone https://github.com/diyorjonorinboyev-star/jannat-makon-mebel.git`
2. `manba` papkasida kerakli buyruqni bajaring:

| Vazifa | Buyruq |
|---|---|
| Premium rasm qo'yish yoki almashtirish | `python build.py cover 104 rasm.jpg` |
| Premium rasmni olib tashlash | `python build.py nocover 104` |
| Narx, nom, rang yoki o'lchamni o'zgartirish | `data.json` ni tahrirlang, keyin `python build.py` |
| Dizaynni o'zgartirish | `src.html` ni tahrirlang, keyin `python build.py` |
| Admin server shablonini yangilash | `python build.py tpl ../../jannat-makon-server/public/index.tpl.html` |

`cover` buyrug'i rasmni 1200 px gacha kichraytiradi va shaklini saqlaydi. Galereya tartibi: avval premium rasm, keyin barcha asl suratlar (sayt eski suratlardan 5 tasini ko'rsatadi).

3. Tekshiring: `index.html` ni brauzerda oching.
4. Yuklang:
   ```
   git add -A
   git commit -m "Nima o'zgargani"
   git push
   ```
   GitHub Pages 1-2 daqiqada yangilanadi. Brauzerda Ctrl+F5 ni bosing.

`data.json` dagi asosiy maydonlar: `n` nom, `c` bo'lim, `p` narx (so'mda, yo'q bo'lsa "Narxini so'rang"), `e` taxminiy narx belgisi, `cl` rang [uz, ru, en], `s` o'lcham, `im` suratlar ro'yxati `[fayl nomi, eni/bo'yi nisbati]`.

## Muhim

- Bu repoga parol, token yoki `.env` faylini qo'shmang. Repo ochiq.
- Admin panelda qilingan o'zgarishlar bu saytga avtomatik o'tmaydi. Doimiy server ishga tushgach, mijozlarga server manzilini bering va mahsulotlarni faqat admin panelda o'zgartiring.
