# Laporan Praktikum 09 - Konstruksi Binary Tree Kustom & Algoritma Traversal (DFS & BFS)

- **Nama:** Arsean Riada Bera
- **NIM:** 250403010005
- **Mata Kuliah:**praktikum Struktur Data

---

## Hasil Eksekusi Program & Pengujian Unit (`unittest`)

```text
=== TUGAS 1: PROPERTI STRUKTURAL ===
Tinggi Pohon (Height): 2
Jumlah Simpul (Nodes): 6
Jumlah Daun (Leaves) : 3

=== TUGAS 2: TRAVERSAL DFS & UKURAN DIREKTORI ===
Pre-Order : ['A', 'B', 'D', 'E', 'C', 'F']
In-Order  : ['D', 'B', 'E', 'A', 'C', 'F']
Post-Order: ['D', 'E', 'B', 'F', 'C', 'A']
Total Ukuran Direktori Root: 18000 KB

=== TUGAS 3: TRAVERSAL BFS & REKONSTRUKSI POHON ===
Level-Order (BFS): ['A', 'B', 'C', 'D', 'E', 'F']
Post-Order Hasil Rekonstruksi: ['D', 'E', 'B', 'F', 'C', 'A']

Ran 4 tests in 0.061s
OK
```
![alt text](image.png)

---

## Jawaban Pertanyaan Analisis

### Pertanyaan Analisis 1: Kategori Binary Tree
Pohon biner yang dibangun pada Tugas 1 termasuk kategori **Binary Tree Umum (General Binary Tree)** dan **tidak** termasuk *Full*, *Complete*, *Perfect*, maupun *Skewed Binary Tree*.
- **Bukan Full Binary Tree:** Simpul `C` hanya memiliki 1 anak (anak kanan `F`) dan tidak memiliki anak kiri, padahal *Full Binary Tree* mewajibkan setiap simpul memiliki tepat 0 atau 2 anak.
- **Bukan Complete Binary Tree:** Pada level terakhir (level 2), pengisian simpul tidak rata dari kiri ke kanan karena anak kiri dari `C` kosong sementara anak kanannya (`F`) terisi.
- **Bukan Perfect Binary Tree:** Tidak semua simpul internal memiliki 2 anak dan jumlah daun tidak memenuhi kapasitas penuh level terakhir ($2^2 = 4$ daun, sedangkan pohon hanya memiliki 3 daun).
- **Bukan Skewed Binary Tree:** Pohon bercabang ke kedua sisi (kiri dan kanan), tidak condong ke satu arah saja.

### Pertanyaan Analisis 2: Penggunaan Post-Order Traversal pada Sistem File
Algoritma penghitungan ukuran folder atau penghapusan direktori wajib menggunakan pola **Post-Order Traversal (Left -> Right -> Node)** karena:
1. **Penghitungan Ukuran Folder:** Sebuah direktori induk tidak dapat diketahui ukuran totalnya sebelum seluruh berkas dan subdirektori di dalamnya dihitung terlebih dahulu. Post-Order memastikan seluruh *subtree* anak diproses lebih dulu sebelum hasilnya dijumlahkan ke simpul induk (`Root`).
2. **Penghapusan Direktori:** Sistem operasi tidak dapat menghapus folder induk apabila masih berisi berkas atau subfolder aktif di dalamnya. Dengan Post-Order, seluruh berkas/folder anak dihapus secara rekursif dari bawah ke atas hingga folder induk kosong dan aman dihapus terakhir.

### Pertanyaan Analisis 3: Rekonstruksi Pohon dari Pre-Order dan Post-Order
**Tidak dapat direkonstruksi secara unik** apabila pohon mengandung simpul yang hanya memiliki satu anak (bukan *Full Binary Tree*). Tanpa urutan **In-Order**, kita tidak dapat membedakan apakah satu anak tunggal berada pada posisi *subtree* kiri atau *subtree* kanan.

**Contoh dua pohon berbeda dengan urutan Pre-Order dan Post-Order yang sama:**
- **Pohon 1:** Root `A` memiliki anak kiri `B` (anak kanan kosong) $\rightarrow$ Pre-Order: `['A', 'B']`, Post-Order: `['B', 'A']`.
- **Pohon 2:** Root `A` memiliki anak kanan `B` (anak kiri kosong) $\rightarrow$ Pre-Order: `['A', 'B']`, Post-Order: `['B', 'A']`.