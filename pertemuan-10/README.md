# Praktikum 10: Binary Search Tree (BST) Kustom & Simulasi Balanced Trees (AVL Rotation)

## Identitas Mahasiswa
* **Nama:** arsean riada bera
* **NIM:** 250403010005
* **Kelas:** [ praktikum kelas A]
* **Mata Kuliah:** INF 105 - Struktur Data

---

## Hasil Eksekusi Program & Unit Test (`unittest`)

![alt text](image-1.png)
---

## Jawaban Pertanyaan Analisis

### 1. Mengapa `inorder_traversal()` pada BST selalu menghasilkan urutan *ascending*?
Struktur *Binary Search Tree* (BST) memiliki aturan invarian ketat di setiap simpulnya: seluruh kunci pada *subtree* kiri selalu lebih kecil daripada kunci simpul induk (`left.key < node.key`), dan seluruh kunci pada *subtree* kanan selalu lebih besar (`right.key > node.key`). Karena metode `inorder_traversal()` mengunjungi simpul secara rekursif dengan urutan **Left -> Node (Root) -> Right**, setiap elemen terkecil di sisi kiri akan selalu dicetak terlebih dahulu sebelum induknya, diikuti elemen yang lebih besar di sisi kanan. Hal ini membuat hasil penelusuran otomatis terurut dari kecil ke besar (*ascending*) tanpa memedulikan urutan data saat pertama kali dimasukkan.

### 2. Di manakah letak *In-Order Predecessor* dan mengapa penggantiannya tetap menjaga validitas BST?
* **Letak:** *In-Order Predecessor* terletak pada simpul dengan **nilai kunci terbesar di dalam *subtree* kiri** dari simpul yang dihapus (dicari dengan bergerak satu langkah ke `node.left`, lalu terus ke kanan hingga `current.right is None`).
* **Alasan Validitas Terjaga:** 
  * Nilai *In-Order Predecessor* lebih besar daripada semua simpul lain di *subtree* kiri (karena ia elemen paling kanan di *subtree* kiri), dan tetap lebih kecil daripada semua simpul di *subtree* kanan.
  * Sebaliknya, *In-Order Successor* (nilai terkecil di *subtree* kanan) lebih kecil daripada semua simpul lain di *subtree* kanan, dan tetap lebih besar daripada semua simpul di *subtree* kiri.
  * Karena nilainya tepat bersebelahan dengan simpul yang dihapus, mengganti kunci simpul induk dengan salah satu dari keduanya tidak akan melanggar aturan `left < parent < right`.

### 3. Mengapa pustaka standar modern (`std::map` C++ / `TreeMap` Java) lebih memilih *Red-Black Tree* dibanding *AVL Tree*?
*AVL Tree* menjaga keseimbangan dengan sangat ketat (selisih tinggi *subtree* kiri dan kanan maksimal 1), sehingga pencarian (*lookup*) memang sedikit lebih cepat karena tinggi pohon paling minimal. Namun, keseimbangan ketat ini membuat operasi penyisipan (`insert`) dan penghapusan (`delete`) sering memicu **banyak rotasi beruntun** dari simpul daun hingga ke *root* ($O(\log N)$ rotasi).

Sebaliknya, *Red-Black Tree* memiliki aturan keseimbangan yang lebih longgar (jalur terpanjang maksimal dua kali jalur terpendek), sehingga operasi `insert` membutuhkan **maksimal 2 rotasi** dan `delete` membutuhkan **maksimal 3 rotasi** ($O(1)$ rotasi). Untuk penyimpanan *key-value* umum yang sering mengalami perubahan data (dinamis antara baca dan tulis), *Red-Black Tree* memberikan performa keseluruhan yang jauh lebih efisien.