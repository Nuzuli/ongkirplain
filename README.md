# ongkirplain

Hitung ongkos kirim dari **tabel tarif milikmu sendiri**. Offline, tanpa dependensi, tanpa tarif karangan: kamu yang menyediakan tarif per kg tiap rute, alat ini menghitung berat tertagih (aktual vs volumetrik, dibulatkan ke atas) dan totalnya.

## Pakai

Buat file `tarif.json` (contoh angka di bawah hanya contoh format, ganti dengan tarifmu):

```json
{"bogor->jakarta": 9000, "bogor->bandung": 11000}
```

```bash
ongkirplain --tarif tarif.json --dari bogor --ke jakarta --berat 1.2
ongkirplain --tarif tarif.json --dari bogor --ke jakarta --berat 0.5 --dimensi 60x40x30
```

## Kenapa tabel sendiri?

Tarif kurir berubah-ubah dan beda tiap agen/kontrak. Alat yang menanam tarif bawaan cepat basi dan bisa menyesatkan. Di sini tarif selalu punyamu, hasil hitung selalu bisa kamu periksa.
