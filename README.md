# PRAKTIKUM 10
## Implementasi Binary Search Tree (BST) Kustom & Simulasi Balanced Trees (AVL Rotation)

### Identitas Mahasiswa
- Nama: Fandi Eka Pratama
- NIM: 250403010024
- Kelas: B
- Mata Kuliah: INF105 – Struktur Data

### 1. Tujuan Praktikum
1. Mengimplementasikan Binary Search Tree dari nol.
2. Memahami operasi Insert, Search, dan Delete.
3. Memahami Inorder Traversal.
4. Menghitung Height dan Balance Factor.
5. Memahami simulasi rotasi AVL.
6. Melakukan pengujian otomatis menggunakan unittest.

### 2. Implementasi Program

Program dibuat menggunakan Python dengan dua kelas utama, yaitu BSTNode dan BinarySearchTree.

Operasi yang diimplementasikan:
- Insert: Menambahkan simpul ke dalam BST.
- Search: Mencari nilai dalam BST.
- Inorder Traversal: Menampilkan data secara ascending.
- Delete: Menghapus simpul dengan tiga kasus berbeda.
- Get Height: Menghitung tinggi pohon.
- Get Balance Factor: Menghitung keseimbangan pohon.

### 3. Hasil Pengujian Program

**Pengujian BST**
- Inorder Traversal menghasilkan [20, 30, 40, 50, 60, 70, 80].
- Search 40 menghasilkan True.
- Search 99 menghasilkan False.

**Pengujian Delete**
- Penghapusan 20: [30, 40, 50, 60, 70, 80].
- Penghapusan 30: [40, 50, 60, 70, 80].
- Penghapusan 50: [40, 60, 70, 80].
- Root baru: 60.

**Eksperimen Balanced dan Skewed BST**
- Balanced BST: Height 2, Balance Factor 0.
- Skewed BST: Height 6, Balance Factor -6.
- Setelah simulasi Left Rotation: Height 3, Balance Factor 0.

### 4. Jawaban Pertanyaan Analisis

#### Analisis 1 – Inorder Traversal
Operasi inorder_traversal() selalu menghasilkan urutan elemen dari kecil ke besar karena Binary Search Tree memiliki aturan bahwa nilai pada subtree kiri lebih kecil daripada root, sedangkan nilai pada subtree kanan lebih besar daripada root.

Metode Inorder Traversal mengunjungi simpul dengan urutan Left – Node – Right (L-N-R). Dengan mengunjungi subtree kiri terlebih dahulu, kemudian root, dan terakhir subtree kanan, seluruh elemen akan tersusun secara ascending.

#### Analisis 2 – In-Order Predecessor
In-Order Predecessor merupakan simpul dengan nilai terbesar pada subtree kiri dari simpul yang akan dihapus. Nilai tersebut dapat ditemukan dengan menelusuri anak kanan paling jauh pada subtree kiri.

Penggunaan In-Order Successor maupun In-Order Predecessor tetap menjaga validitas BST karena keduanya merupakan nilai pengganti yang berada pada posisi terdekat berdasarkan urutan nilai.

#### Analisis 3 – Red-Black Tree vs AVL Tree
Red-Black Tree lebih sering digunakan pada struktur penyimpanan key-value umum seperti std::map di C++ dan TreeMap di Java karena memiliki keseimbangan yang lebih fleksibel dibandingkan AVL Tree.

AVL Tree memiliki keseimbangan yang lebih ketat sehingga pencarian dapat sedikit lebih cepat karena tinggi pohonnya cenderung lebih rendah. Namun, proses penyisipan dan penghapusan pada AVL Tree dapat membutuhkan lebih banyak rotasi untuk mempertahankan keseimbangan.

Red-Black Tree memiliki aturan keseimbangan yang lebih fleksibel sehingga proses penyisipan dan penghapusan umumnya membutuhkan lebih sedikit rotasi.

### 5. Pengujian Otomatis

Pengujian dilakukan menggunakan modul unittest Python.

Perintah:
```bash
python -m unittest test_praktikum_10.py
```

Hasil:
- Total pengujian: 5
- Status: OK

### 6. Dokumentasi

#### Hasil Eksekusi Program
![Hasil Program](screenshots/hasil-program.png)

#### Hasil Unit Testing
![Hasil Unit Testing](screenshots/hasil-unittest.png)

### 7. Kesimpulan
Praktikum ini memberikan pemahaman mengenai implementasi Binary Search Tree, operasi penghapusan simpul, serta pengaruh urutan penyisipan terhadap keseimbangan pohon.

Melalui simulasi rotasi AVL, dapat dipahami bagaimana rotasi membantu mengurangi tinggi pohon dan memperbaiki keseimbangan struktur data.