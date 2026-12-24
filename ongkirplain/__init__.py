"""ongkirplain: hitung ongkir dari tabel tarif milik pengguna sendiri.

Tidak ada tarif kurir bawaan dan tidak ada tarif karangan.
Pengguna menyediakan tabel tarifnya (JSON), alat ini menghitung
berat tertagih (aktual vs volumetrik) dan totalnya.
"""
import json
import math

__version__ = "0.1.0"


def berat_volumetrik(panjang_cm, lebar_cm, tinggi_cm, pembagi=6000):
    if min(panjang_cm, lebar_cm, tinggi_cm) <= 0:
        raise ValueError("dimensi harus lebih dari 0")
    if pembagi <= 0:
        raise ValueError("pembagi volumetrik harus lebih dari 0")
    return panjang_cm * lebar_cm * tinggi_cm / pembagi


def berat_tertagih(berat_kg, dimensi=None, pembagi=6000, pembulatan=1.0):
    """Berat yang ditagih: terbesar dari aktual/volumetrik, dibulatkan ke atas."""
    if berat_kg <= 0:
        raise ValueError("berat harus lebih dari 0")
    if pembulatan <= 0:
        raise ValueError("pembulatan harus lebih dari 0")
    berat = berat_kg
    if dimensi:
        berat = max(berat, berat_volumetrik(*dimensi, pembagi=pembagi))
    return math.ceil(berat / pembulatan) * pembulatan


def muat_tarif(teks_json):
    """Baca tabel tarif JSON: {\"asal->tujuan\": tarif_per_kg, ...}"""
    data = json.loads(teks_json)
    if not isinstance(data, dict) or not data:
        raise ValueError("tabel tarif harus objek JSON berisi pasangan rute: tarif_per_kg")
    tarif = {}
    for rute, harga in data.items():
        if "->" not in rute:
            raise ValueError(f"rute harus berbentuk 'asal->tujuan': {rute!r}")
        if not isinstance(harga, (int, float)) or harga < 0:
            raise ValueError(f"tarif per kg harus angka >= 0: {rute!r}")
        asal, tujuan = (b.strip().lower() for b in rute.split("->", 1))
        tarif[f"{asal}->{tujuan}"] = float(harga)
    return tarif


def hitung_ongkir(tarif, asal, tujuan, berat_kg, dimensi=None,
                  pembagi=6000, pembulatan=1.0, biaya_tambahan=0):
    rute = f"{asal.strip().lower()}->{tujuan.strip().lower()}"
    if rute not in tarif:
        raise KeyError(f"rute {rute!r} tidak ada di tabel tarifmu")
    tertagih = berat_tertagih(berat_kg, dimensi, pembagi, pembulatan)
    total = tarif[rute] * tertagih + biaya_tambahan
    return {
        "rute": rute,
        "tarif_per_kg": tarif[rute],
        "berat_tertagih_kg": tertagih,
        "biaya_tambahan": biaya_tambahan,
        "total": total,
    }


def format_rupiah(nilai):
    return "Rp" + f"{nilai:,.0f}".replace(",", ".")
