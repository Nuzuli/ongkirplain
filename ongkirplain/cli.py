import argparse
import sys

from . import format_rupiah, hitung_ongkir, muat_tarif


def main(argv=None):
    p = argparse.ArgumentParser(
        prog="ongkirplain",
        description="Hitung ongkir dari tabel tarif JSON milikmu sendiri (offline).",
    )
    p.add_argument("--tarif", required=True, help="file JSON tabel tarif")
    p.add_argument("--dari", required=True, dest="asal")
    p.add_argument("--ke", required=True, dest="tujuan")
    p.add_argument("--berat", required=True, type=float, help="berat aktual kg")
    p.add_argument("--dimensi", help="PxLxT cm, contoh 30x20x10")
    p.add_argument("--pembagi", type=float, default=6000, help="pembagi volumetrik")
    p.add_argument("--tambahan", type=float, default=0, help="biaya tambahan rupiah")
    args = p.parse_args(argv)

    dimensi = None
    if args.dimensi:
        bagian = args.dimensi.lower().split("x")
        if len(bagian) != 3:
            p.error("--dimensi harus berbentuk PxLxT, contoh 30x20x10")
        dimensi = tuple(float(b) for b in bagian)

    with open(args.tarif, encoding="utf-8") as f:
        tarif = muat_tarif(f.read())
    try:
        hasil = hitung_ongkir(tarif, args.asal, args.tujuan, args.berat,
                              dimensi, args.pembagi, biaya_tambahan=args.tambahan)
    except (KeyError, ValueError) as e:
        print(str(e).strip("'"), file=sys.stderr)
        return 1
    print(f"Rute: {hasil['rute']}")
    print(f"Berat tertagih: {hasil['berat_tertagih_kg']:g} kg")
    print(f"Tarif: {format_rupiah(hasil['tarif_per_kg'])}/kg")
    print(f"Total ongkir: {format_rupiah(hasil['total'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
