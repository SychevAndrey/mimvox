# Catatan perubahan

## 0.10.0

* **Aplikasi dalam 15 bahasa:** tombol bendera di bilah atas memilih bahasanya: Inggris, Ukraina, Rusia, Jerman,
  Prancis, Spanyol, Italia, Jepang, Tionghoa Sederhana, Portugis Brasil, Korea, Hindi, Turki, Polandia, dan Indonesia.
  Saat pertama kali dijalankan, aplikasi memilih bahasa sistem. Setiap layar mengikutinya: instalasi, Suara, Bicara,
  Buku, Sunting, Desain, Pengaturan, pemutar, pembaruan, dialog file, pesan galat, dan pesan mesin ucapan itu sendiri
  (galat, langkah instalasi, catatan rekaman, tingkat bacaan, dan preset). Deskripsi Desain untuk VoxCPM2 tetap dalam
  bahasa Inggris, karena modelnya yang membaca deskripsi itu. Klien API dan MCP tetap mendapat bahasa Inggris kecuali
  mereka meminta bahasa lain dengan `engine.language`.
* **Catatan rilis dalam bahasa Anda:** jendela Pembaruan dan tawaran pembaruan menampilkan catatan setiap versi dalam
  bahasa aplikasi.
* **Baris menu dan permintaan mikrofon diterjemahkan:** baris aplikasi di menu Linux dan pertanyaan macOS untuk akses
  mikrofon mengikuti bahasa sistem dalam 15 bahasa yang sama.
* **README dalam 15 bahasa,** masing-masing dengan tombol unduhnya sendiri; bilah bahasa di bawah judul berpindah di
  antara semuanya.
* **Setiap teks muat di jendela terkecil:** dalam ke-15 bahasa pada 1040×620, judul mode di Sunting turun menjadi dua
  baris alih-alih menabrak kartu berikutnya, Buku menjaga tombol baca dan jeda tetap terlihat (bagian suara bisa
  digulir), menu bahasa bisa digulir alih-alih keluar dari jendela, menu ekspor menampilkan semua kontrol fotonya, dan
  teks yang dulu terpotong dengan “…” kini turun ke baris berikutnya. Sebuah tes memeriksa setiap layar dalam setiap
  bahasa pada ukuran itu.
* **Tanda ucapan untuk setiap model:** tulis `[laugh]`, `[sigh]`, `[oh]`, `[ah]`, atau `[hmm]` untuk sebuah suara,
  `[whisper]`, `[shout]`, `[sad]`, `[happy]`, atau `[angry]` untuk membacakan sisa kalimat dengan gaya itu, dan `[slow]`
  atau `[fast]` untuk kecepatannya. Tombol **Tanda** di Bicara menyisipkannya dan memberi tahu kelompok mana yang tidak
  dipakai model yang dipilih dan model mana yang memakainya; tanda disorot di dalam teks, dan sebuah baris di bawahnya
  mencantumkan tanda yang dilewati model. Tanda yang sama berlaku di Buku, Sunting, API, dan MCP
  ([#213](https://github.com/tarpetos/mimvox/issues/213)).
* **Panduan di Bicara:** **Cara kerja tanda** di daftar Tanda menjelaskan tanda ucapan, tekanan kata (`+` sebelum vokal
  yang bertekanan), dan fonem OmniVoice, masing-masing dengan contoh; panahnya kembali ke daftar. Jumlah kata dan durasi
  ucapan pindah ke baris di bawah kotak teks, dan **Buka file teks** menjadi ikon, sehingga baris di atas teks muat
  dalam setiap bahasa.
* **Bicara mengenali teks dalam bahasa lain:** jika teks tampaknya berbahasa lain daripada bahasa yang dipilih, sebuah
  baris di bawah **Bahasa** memberitahukannya, dan **Ganti** memilih bahasa teks tersebut.
* **Empat tab:** Suara (Rekam dan Latih di balik sakelar “1 Rekam | 2 Latih”, progres pelatihan tampil di tab), Bicara,
  Sunting (dulu Redub), Desain; lebar setiap tab mengikuti panjang namanya dalam setiap bahasa.
* **Video diputar di bilah pemutar:** gambarnya tampil sebagai gambar mini di samping judul di setiap layar. Satu klik
  menampilkannya dalam ukuran besar, dan di sana satu klik menjeda atau melanjutkannya; Esc, klik di sampingnya, atau
  tab lain mengembalikannya. Klik dua kali (atau tombol layar penuh) hanya menampilkan gambar di seluruh layar; Esc
  keluar darinya.
* **Volume di bilah pemutar:** sebuah penggeser dan tombol bisukan; levelnya disimpan untuk saat aplikasi dijalankan
  berikutnya.
* **Pesan tidak lagi menutupi tombol:** pesan kini muncul di bawah bilah atas; dulu pesan menutupi tombol Buat dan
  tombol lain di bagian bawah layar selama beberapa detik.
* **Sunting tanpa suara:** baris yang meminta Anda menambahkan suara kini turun ke baris berikutnya alih-alih masuk ke
  bawah tombol utama.
* **Mode Buku tetap cepat dengan buku yang panjang:** hanya bab di dekat bagian daftar yang terlihat yang dibuat, dan
  bab dari buku yang sudah dibacakan tidak lagi di-hash ulang setiap kali digambar ulang. Dengan buku 46 bab, menggambar
  ulang Bicara memakan waktu 0,85 ms, bukan 1,3 sampai 2,1 ms, dan penunjuk yang bergerak di atasnya 0,35 ms per
  bingkai, bukan 0,5. Build pengembangan mengompilasi dependensinya dengan optimasi, sehingga sekitar tiga kali lebih
  cepat.
* **Mac yang sibuk menjalankan model alih-alih menghentikannya:** saat banyak program terbuka, macOS memindahkan memori
  mereka yang menganggur ke swap selagi model dimuat, dan karena itu Mimvox menghentikan OmniVoice padahal 30% RAM masih
  tersedia, sehingga tidak ada yang bisa berbicara. Kini model dihentikan hanya saat Mac membaca kembali memori yang
  di-swap, yaitu saat Mac melambat. Di Mac 24 GB dengan Chrome, Telegram, dan Cursor terbuka, OmniVoice kembali
  berbicara; di samping program yang terus memakai 13 GB, model tetap dihentikan dalam satu detik.
