# Değişiklik günlüğü

## 0.10.1

* **Kaydedilen çekimden arka plan gürültüsünü giderme:** kaydedilmiş bir çekimde **Kaydı dinle** düğmesinin yanında bir
  **Orijinal | Gürültüsüz** anahtarı vardır. **Gürültüsüz**, eğitimde, referans klipte ve Konuşma'da arka plan gürültüsü
  giderilmiş bir kopyayı kullanır; **Orijinal**, kaydı değiştirilmemiş hâliyle geri getirir. Gürültü siz kayıt yaparken
  giderilir (Ceva'nın DPDFNet2'si; DeepFilterNet tabanlı, işlemcide çalışan 10 MB'lık bir model), böylece ekran kartı
  olmayan bir bilgisayarda bile kaydı durdurduğunuzda kopya hazırdır. Çekim çalarken geçiş yapınca çalma aynı yerden
  sürer, bu yüzden ikisini karşılaştırmak kolaydır. Ayarlar > Modüller'deki isteğe bağlı **Daha iyi gürültü giderme**
  bileşeni daha temiz kopyalar verir (Inworld Voice Isolator); bunlar **Gürültüsüz**'e ilk bastığınızda oluşturulur. Bu
  sürüm bir kurulum güncellemesi gerektiriyor.
  macOS 13'te yalnızca **Daha iyi gürültü giderme** çalışır, çünkü DPDFNet2 macOS 14 gerektirir.
* **Üretilen konuşma yapay zekâ üretimi olarak işaretlenir:** Konuşma, Kitap, Düzenleme ve Tasarım'ın ürettiği her ses
  (API ve MCP üzerinden de) duyulmayan bir filigran (Resemble AI'ın Perth'ü), dosyaları da dışa aktarmalarda ve
  videolarda korunan bir "AI-generated with Mimvox" etiketi taşır.
* **Bol bellek varken eğitim artık bellek yetersizliğinden durdurulmuyor:** Linux'ta kısa bir takılma, örneğin bir
  eğitimin ilerlemesini kaydetmesi, RAM'in çoğu boşken bile belleğin azalması sayılıyordu. Mimvox artık bir modeli
  yalnızca bilgisayar belleği bir de diskten geri okumak zorunda kaldığında durduruyor.
* **OmniVoice, GTX 1650 gibi kartlarda yeni bir sesi kullanabiliyor:** yeni bir referans klibin kontrolü bu kartlarda
  başarısız oluyordu, çünkü Whisper'ın yarı hassasiyetli ağırlıkları bu tür kartlarda geçersiz sonuçlar veriyor. Whisper
  artık tam hassasiyetle yeniden çalışıyor ve oturumun geri kalanında böyle kalıyor.
* **MCP modelleri listeler:** yeni `list_models` aracı, kurulu her ses klonlama modelini dilleri ve kullandığı konuşma
  işaretleriyle birlikte verir. Kitap ve yeniden seslendirme araçları işaretlerin orada da çalıştığını söyler; araçlar
  artık Redub'a uygulamadaki gibi Düzenleme (Edit) diyor.
* **Uygulama dilini değiştirmek her metni bir anda değiştirir:** kayıt kartları yeni dilde yeniden yüklenir, eski hata
  satırları kaybolur ve kurulum adımları adlarını yeni dilde gösterir.
* **Ukraynacada Konuşma'nın model listesine Otomatik geri geldi:** HolosTTS kuruluyken liste HolosTTS'i gösteriyor ama
  Otomatik'i göstermiyordu.
* **Metinler kenarlardan uzak durur:** iki satırlık başlığı olan bir kayıt bölümünün üstünde ve altında boşluk kalır,
  Konuşma'nın Sonuçlar kartındaki dışa aktarma düğmesi de her dilde kartın içinde kalır.

## 0.10.0

* **Uygulama 15 dilde:** üst çubuktaki bayrak düğmesi dili seçer: İngilizce, Ukraynaca, Rusça, Almanca, Fransızca,
  İspanyolca, İtalyanca, Japonca, Basitleştirilmiş Çince, Brezilya Portekizcesi, Korece, Hintçe, Türkçe, Lehçe ve
  Endonezce. İlk açılışta sistemin dili seçilir. Her ekran bu dili izler: kurulum, Ses, Konuşma, Kitap, Düzenleme,
  Tasarım, Ayarlar, oynatıcı, güncellemeler, dosya pencereleri, hata mesajları ve konuşma motorunun kendi mesajları
  (hatalar, kurulum adımları, kayıt notları, okuma düzeyleri ve hazır ayarlar). Tasarım'daki VoxCPM2 açıklamaları
  İngilizce kalır, çünkü onları model okur. API ve MCP istemcileri, `engine.language` ile başka bir dil istemedikçe
  İngilizce alır.
* **Sürüm notları sizin dilinizde:** Güncellemeler penceresi ve güncelleme bildirimi, her sürümün notlarını uygulamanın
  dilinde gösterir.
* **Menü satırı ve mikrofon sorusu çevrildi:** uygulamanın Linux menüsündeki satırı ve macOS'un mikrofon erişimi için
  sorduğu soru, aynı 15 dilde sistemin dilini izler.
* **README 15 dilde,** her biri kendi indirme düğmeleriyle; başlığın altındaki dil çubuğu aralarında geçiş yapar.
* **Her metin en küçük pencereye sığar:** 15 dilin hepsinde 1040×620 boyutunda Düzenleme'nin mod başlıkları bir sonraki
  karta taşmak yerine iki satıra bölünür, Kitap ekranı okuma ve duraklatma düğmelerini görünür tutar (sesler bölümü
  kaydırılır), dil menüsü pencerenin dışına taşmak yerine kaydırılır, dışa aktarma menüsü tüm fotoğraf denetimlerini
  gösterir ve "…" ile kesilen metinler artık alt satıra geçer. Bir test, her ekranı her dilde bu boyutta denetler.
* **Her model için konuşma işaretleri:** bir ses için `[laugh]`, `[sigh]`, `[oh]`, `[ah]` ya da `[hmm]`, cümlenin geri
  kalanını o tarzda okutmak için `[whisper]`, `[shout]`, `[sad]`, `[happy]` ya da `[angry]`, hızı için de `[slow]` ya da
  `[fast]` yazın. Konuşma'daki **İşaretler** düğmesi bunları ekler ve seçili modelin hangi grupları kullanmadığını,
  hangi modelin kullandığını söyler; işaretler metinde vurgulanır ve altındaki bir satır modelin atladığı işaretleri
  listeler. Aynı işaretler Kitap, Düzenleme, API ve MCP'de de çalışır
  ([#213](https://github.com/tarpetos/mimvox/issues/213)).
* **Konuşma'da bir kılavuz:** İşaretler listesindeki **İşaretler nasıl çalışır**, konuşma işaretlerini, kelime vurgusunu
  (vurgulu ünlüden önce `+`) ve OmniVoice fonemlerini her biri için bir örnekle açıklar; kılavuzdaki ok listeye geri
  götürür. Kelime sayısı ve konuşma süresi metin kutusunun altındaki satıra taşındı, **Metin dosyası aç** da bir simgeye
  dönüştü; böylece metnin üstündeki satır her dile sığar.
* **Konuşma, başka dildeki metni fark eder:** metin seçilen dilden başka bir dilde görünüyorsa **Dil** alanının
  altındaki bir satır bunu söyler, **Değiştir** de metnin dilini seçer.
* **Dört sekme:** Ses (Kayıt ve Eğitim "1 Kayıt | 2 Eğitim" anahtarının arkasında, eğitim ilerlemesi sekmenin üzerinde),
  Konuşma, Düzenleme (eski adı Redub), Tasarım; sekmeler her dilde adları kadar geniştir.
* **Video oynatıcı çubuğunda oynar:** görüntüsü her ekranda başlığın yanında küçük bir resim olarak görünür. Bir tıklama
  onu büyük gösterir; orada bir tıklama duraklatır ya da devam ettirir; Esc, yanına bir tıklama ya da başka bir sekme
  onu yerine geri koyar. Çift tıklama (ya da tam ekran düğmesi) yalnızca görüntüyü tüm ekranda gösterir; Esc bundan
  çıkar.
* **Oynatıcı çubuğunda ses düzeyi:** bir kaydırıcı ve sesi kapatma düğmesi; düzey bir sonraki açılış için saklanır.
* **Mesajlar artık düğmeleri örtmüyor:** mesaj artık üst çubuğun altında görünür; önceden birkaç saniye boyunca ekranın
  altındaki Oluştur'u ve diğer düğmeleri örtüyordu.
* **Ses olmadan Düzenleme:** ses eklemenizi isteyen satır, ana düğmenin altına girmek yerine alt satıra geçer.
* **Kitap modu uzun kitaplarda da hızlı kalır:** yalnızca listenin görünen kısmına yakın bölümler oluşturulur ve okunmuş
  bir kitabın bölümleri artık her yeniden çizimde yeniden hash'lenmez. 46 bölümlük bir kitapla Konuşma'nın bir yeniden
  çizimi 1,3-2,1 ms yerine 0,85 ms sürer, işaretçinin üzerinde gezinmesi de kare başına 0,5 yerine 0,35 ms. Geliştirme
  derlemeleri bağımlılıklarını optimize edilmiş olarak derler; bu da onları yaklaşık üç kat hızlandırır.
* **Yoğun bir Mac modelleri durdurmak yerine çalıştırır:** çok sayıda program açıkken macOS, bir model yüklenirken
  onların boştaki belleğini takas alanına taşır ve Mimvox bu yüzden RAM'in %30'u boşken OmniVoice'u durduruyordu; hiçbir
  şey konuşamıyordu. Artık bir model yalnızca Mac takas edilen belleği geri okuduğunda durdurulur, çünkü Mac tam da o
  zaman yavaşlar. Chrome, Telegram ve Cursor açık olan 24 GB'lık bir Mac'te OmniVoice yeniden konuşuyor; 13 GB'ı sürekli
  meşgul tutan bir programın yanında ise hâlâ bir saniye içinde durduruluyor.
