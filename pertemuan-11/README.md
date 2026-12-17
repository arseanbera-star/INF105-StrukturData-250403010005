# Praktikum 11: Pemodelan Graf (Adjacency Matrix & List) dan Algoritma Traversal (BFS & DFS)

## Identitas Mahasiswa
* **Nama:** Arsean Riada Bera
* **NIM:** 250403010005
* **Kelas:** [praktikum struktur data]


---

## Hasil Eksekusi Program & Unit Test (`unittest`)

![alt text](image.png)

---

## Jawaban Pertanyaan Analisis

### 1. Pola simetri pada Adjacency Matrix graf tak berarah vs berarah (`directed=True`)
Pada graf tak berarah (`directed=False`), matriks yang dihasilkan bersifat **simetris terhadap diagonal utama** (`matrix[u][v] == matrix[v][u]`) karena setiap sisi berlaku dua arah. Jika parameter `directed=True` diaktifkan, pola simetri tersebut akan hilang karena sisi hanya dicatat satu arah dari simpul asal `u` ke tujuan `v` (`matrix[u][v] = weight`), sedangkan arah sebaliknya (`matrix[v][u]`) tetap bernilai `0` kecuali ditambahkan sisi terpisah.

### 2. Mengapa `visited.add(neighbor)` pada `bfs()` wajib dieksekusi saat `enqueue`?
Menandai simpul saat *enqueue* (bukan saat *dequeue*) bertujuan mencegah **duplikasi simpul di dalam antrean**. Dalam graf yang memiliki siklus atau beberapa jalur menuju simpul yang sama, sebuah simpul bisa bertetangga dengan beberapa simpul yang sudah ada di antrean. Jika baru ditandai saat *dequeue*, simpul tersebut berpotensi dimasukkan ke antrean berkali-kali sehingga membuang memori dan waktu komputasi.

### 3. Mengapa BFS menjamin jalur terpendek berdasarkan jumlah sisi (*unweighted shortest path*), sedangkan DFS tidak?
BFS menelusuri graf secara **melebar lapis demi lapis (*level-by-level*)** menggunakan antrean (FIFO). Seluruh simpul berjarak 1 sisi dari `start` akan diperiksa lebih dulu sebelum melangkah ke jarak 2 sisi, dan seterusnya—sehingga saat simpul `goal` pertama kali ditemukan, jalur tersebut pasti memiliki jumlah sisi (*hop*) paling sedikit. Sebaliknya, DFS menelusuri satu cabang hingga **sedalam mungkin** terlebih dahulu, sehingga bisa saja menemukan `goal` melalui jalur memutar yang jauh lebih panjang.