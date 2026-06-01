import sqlite3
import re
from typing import List, Dict, Set


class ForwardChainingEngine:
    def __init__(self, db_path='resep_masakanew.db'):
        self.db_path = db_path
        self.min_match = 1
        self.min_percentage = 50   # batas minimal rekomendasi tampil
        self.max_results = 10

        print(f"✅ Forward Chaining Engine initialized")
        print(f"   Database: {db_path}")

    def _connect_db(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _normalize(self, text: str) -> str:
        if not text:
            return ""
        return text.strip()

    def _parse_bahan(self, bahan_string: str) -> Set[str]:
        if not bahan_string:
            return set()

        bahan_list = re.split(r'[,]+', bahan_string)
        return set([
            self._normalize(b)
            for b in bahan_list
            if b.strip()
        ])

    def recommend(self, detected_ingredients: List[str]) -> List[Dict]:
        print("\n" + "=" * 70)
        print("🔍 FORWARD CHAINING - RECIPE RECOMMENDATION")
        print("=" * 70)

        # Normalisasi input hasil deteksi YOLO
        detected_set = set([
            self._normalize(ing)
            for ing in detected_ingredients
            if ing and str(ing).strip()
        ])

        print(f"Bahan terdeteksi: {detected_set}")

        if len(detected_set) == 0:
            return []

        conn = self._connect_db()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM resep")
        all_recipes = cursor.fetchall()

        kandidat = []

        for resep in all_recipes:
            bahan_db_raw = resep['bahan_diperlukan'] if resep['bahan_diperlukan'] else ""
            bahan_db_set = self._parse_bahan(bahan_db_raw)

            if not bahan_db_set:
                continue

            # Proses pencocokan bahan
            bahan_cocok_set = set()

            for d_ing in detected_set:
                for b_db in bahan_db_set:
                    if d_ing.lower() == b_db.lower():
                        bahan_cocok_set.add(b_db)
                        break

            match_count = len(bahan_cocok_set)
            total_bahan = len(bahan_db_set)

            if total_bahan == 0:
                continue

            # Hitung persentase kecocokan
            persentase = int((match_count / total_bahan) * 100)

            # FILTER: hanya tampilkan rekomendasi dengan kecocokan >= 50%
            if persentase < self.min_percentage:
                continue

            # Tetap simpan bahan yang kurang untuk ditampilkan di UI
            bahan_kurang_set = bahan_db_set.difference(bahan_cocok_set)

            # Masukkan ke kandidat rekomendasi
            kandidat.append({
                'nama': resep['nama_resep'],
                'skor': match_count,
                'persentase': persentase,
                'bahan_lengkap': resep['bahan_lengkap'],
                'langkah': resep['langkah_memasak'],
                'bahan_cocok': sorted(list(bahan_cocok_set)),
                'bahan_kurang': sorted(list(bahan_kurang_set)),
                'kategori': resep['kategori'] if resep['kategori'] else "Umum",
                'match_count': match_count,
                'total_bahan': total_bahan
            })

        conn.close()

        # SORTING: urutkan berdasarkan persentase tertinggi
        kandidat.sort(
            key=lambda x: (x['persentase'], x['match_count']),
            reverse=True
        )

        print(f"✅ Ditemukan {len(kandidat)} resep dengan kecocokan >= {self.min_percentage}%")

        return kandidat[:self.max_results]