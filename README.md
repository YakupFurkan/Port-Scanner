# 🔍 Basic Port Scanner

Gelişmiş özelliklere sahip, Python tabanlı port tarama aracı.

## 📋 Özellikler

- ✅ Hızlı multi-threading ile tarama
- ✅ Özelleştirilebilir port aralığı
- ✅ Servis tespiti (HTTP, SSH, FTP, vb.)
- ✅ Renkli terminal çıktısı
- ✅ Progress bar ile ilerleme takibi
- ✅ JSON formatında sonuç kaydetme
- ✅ IP validasyonu
- ✅ Zaman aşımı (timeout) ayarı

## 🚀 Kurulum

### Gereksinimler
- Python 3.7 veya üzeri

### Kütüphaneleri Yükleme
```bash
pip install -r requirements.txt
```

## 💻 Kullanım

### Temel Kullanım
```bash
python scanner.py -t 192.168.1.1 -s 1 -e 1000
```

### Parametreler

| Parametre | Kısa | Açıklama | Varsayılan |
|-----------|------|----------|------------|
| --target | -t | Hedef IP adresi (zorunlu) | - |
| --start | -s | Başlangıç port numarası | 1 |
| --end | -e | Bitiş port numarası | 1000 |
| --threads | -th | Thread sayısı | 100 |
| --output | -o | Sonuç dosyası adı | Otomatik |

### Kullanım Örnekleri

**Localhost Tarama:**
```bash
python scanner.py -t 127.0.0.1 -s 1 -e 100
```

**Hızlı Tarama (Daha Fazla Thread):**
```bash
python scanner.py -t 192.168.1.1 -s 1 -e 5000 -th 500
```

**Belirli Port Aralığı:**
```bash
python scanner.py -t 192.168.1.1 -s 80 -e 443
```

**Sonuçları Kaydetme:**
```bash
python scanner.py -t 192.168.1.1 -s 1 -e 1000 -o scan_results.json
```

## 📊 Çıktı Örneği
```
╔═══════════════════════════════════════════╗
║     🔍 ADVANCED PORT SCANNER v1.0 🔍     ║
║          Cyber Security Tool              ║
╚═══════════════════════════════════════════╝

[*] Hedef: 192.168.1.1
[*] Port Aralığı: 1-1000
[*] Thread Sayısı: 100
[*] Tarama başlatılıyor...

Taranıyor: 100%|████████████████████| 1000/1000 [00:15<00:00]

[+] Port 22 OPEN - Service: SSH
[+] Port 80 OPEN - Service: HTTP
[+] Port 443 OPEN - Service: HTTPS

==================================================
[*] Tarama tamamlandı!
[*] Süre: 15.23 saniye
[*] Toplam açık port: 3
==================================================

Açık Portlar:

PORT       DURUM      SERVİS              
----------------------------------------
22         open       SSH                 
80         open       HTTP                
443        open       HTTPS               

[+] Sonuçlar kaydedildi: scan_results.json
```

## 🛡️ Güvenlik Uyarısı

⚠️ **DİKKAT:** Bu araç yalnızca yasal ve etik amaçlar için kullanılmalıdır.

- Sadece kendi ağınızı veya izniniz olan sistemleri tarayın
- İzinsiz port taraması yasal olmayabilir
- Eğitim ve güvenlik testi amacıyla kullanın

## 📁 Proje Yapısı
```
port-scanner/
│
├── scanner.py          # Ana tarama motoru
├── utils.py            # Yardımcı fonksiyonlar
├── requirements.txt    # Gerekli kütüphaneler
├── README.md           # Proje dokümantasyonu
└── .gitignore         # Git ignore dosyası
```

## 🔧 Teknik Detaylar

- **Dil:** Python 3
- **Threading:** Concurrent tarama için multi-threading
- **Socket:** TCP bağlantı testi için Python socket modülü
- **Timeout:** Her port için 1 saniyelik varsayılan timeout

## 📝 Yaygın Portlar

| Port | Servis |
|------|--------|
| 21 | FTP |
| 22 | SSH |
| 80 | HTTP |
| 443 | HTTPS |
| 3306 | MySQL |
| 3389 | RDP |

## 🤝 Katkıda Bulunma

Katkılarınızı bekliyorum! Pull request göndermekten çekinmeyin.

## 📄 Lisans

Bu proje eğitim amaçlıdır ve MIT lisansı altındadır.

## 👤 Geliştirici

Yakup Furkan Batal - Cyber Security Analyst

---

⭐ Projeyi beğendiyseniz yıldız vermeyi unutmayın!