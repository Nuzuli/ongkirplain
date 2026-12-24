import unittest

from ongkirplain import (
    berat_tertagih, berat_volumetrik, format_rupiah, hitung_ongkir, muat_tarif,
)

TARIF = muat_tarif('{"bogor->jakarta": 9000, "bogor->bandung": 11000}')


class TestOngkirplain(unittest.TestCase):
    def test_volumetrik(self):
        self.assertAlmostEqual(berat_volumetrik(30, 20, 10), 1.0)

    def test_tertagih_pakai_yang_terbesar(self):
        self.assertEqual(berat_tertagih(0.5, (60, 40, 30)), 12.0)

    def test_pembulatan_ke_atas(self):
        self.assertEqual(berat_tertagih(1.2), 2.0)

    def test_hitung(self):
        h = hitung_ongkir(TARIF, "Bogor", "Jakarta", 1.2)
        self.assertEqual(h["berat_tertagih_kg"], 2.0)
        self.assertEqual(h["total"], 18000)

    def test_rute_tidak_ada(self):
        with self.assertRaises(KeyError):
            hitung_ongkir(TARIF, "bogor", "surabaya", 1)

    def test_tarif_rusak_ditolak(self):
        with self.assertRaises(ValueError):
            muat_tarif('{"bogorjakarta": 9000}')

    def test_format_rupiah(self):
        self.assertEqual(format_rupiah(18000), "Rp18.000")


if __name__ == "__main__":
    unittest.main()
