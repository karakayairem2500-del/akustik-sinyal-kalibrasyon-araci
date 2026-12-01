# Akustik Sinyal Kalibrasyon ve Mikrofon Analiz Aracı

Python, SoundDevice ve NumPy kullanılarak geliştirilmiş; sistemdeki aktif ses giriş donanımlarını otomatik tespit eden, gerçek zamanlı **RMS (Root Mean Square)** ve **Peak** genlik değerlerini hesaplayarak görsel sinyal çubuğuyla kalibrasyon sağlayan akustik izleme aracı.

## Özellikler
- Sistemdeki tüm mikrofon ve ses giriş kanallarını dinamik olarak listeleme
- 44.1 kHz örnekleme hızında gerçek zamanlı RMS ve Peak sinyal ölçümü
- Eşik değer tabanlı anlık sinyal seviyesi sınıflandırması (`Düşük`, `Orta`, `Yüksek`)

## Kullanılan Teknolojiler
- **Dil:** Python 3
- **Kütüphaneler:** SoundDevice, NumPy

## Kurulum ve Çalıştırma
```bash
git clone [https://github.com/karakayairem2500-del/akustik-sinyal-kalibrasyon-araci.git](https://github.com/karakayairem2500-del/akustik-sinyal-kalibrasyon-araci.git)
cd akustik-sinyal-kalibrasyon-araci
pip install -r requirements.txt
python mikrofon_kalibrasyon.py
