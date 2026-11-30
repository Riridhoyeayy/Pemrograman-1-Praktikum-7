nilai = list(map(int, input().split()))

tertinggi = max(nilai)
terendah = min(nilai)
rata_rata = sum(nilai) / len(nilai)

print("Nilai urut :", nilai)
print("Tertinggi:", tertinggi)
print("Terendah:", terendah)
print(f"Rata-rata : {sum(nilai) / len(nilai):.2f}")