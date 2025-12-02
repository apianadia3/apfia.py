# Data nilai siswa
siswa = [
    {"nama": "Andi", "nilai": [80, 90, 70]},
    {"nama": "Budi", "nilai": [75, 85, 65]},
    {"nama": "Citra", "nilai": [90, 95, 88]}
]

def hitung_grade(rata):
    if rata >= 90:
        return "A"
    elif rata >= 80:
        return "B"
    else:
        return "C"

# Proses perhitungan
for data in siswa:
    rata_rata = sum(data["nilai"]) / len(data["nilai"])
    grade = hitung_grade(rata_rata)
    print(f"Nama: {data['nama']}")
    print(f"Nilai: {data['nilai']}")
    print(f"Rata-rata: {rata_rata:.2f}")
    print(f"Grade: {grade}")
    print("-" * 30)
