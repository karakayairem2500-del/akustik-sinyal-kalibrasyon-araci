import time
import numpy as np
import sounddevice as sd


def get_real_sample(fs=44100, duration=0.1):
    """Belirtilen sürede ortamdan akustik örnek alır ve sinyal genliğini (L2 norm) hesaplar."""
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, blocking=True)
    amplitude = np.linalg.norm(recording) * 100
    return round(float(amplitude), 4)


def main():
    print("--- BAT-TECH 5G Akustik Göz: Canlı Akış ---")
    print("Ortam gürültüsü kalibre ediliyor, lütfen bekleyin...")

    # Başlangıç ortam referans değeri
    baseline = get_real_sample()

    try:
        while True:
            current_val = get_real_sample()

            # Referans değerin üzerine +0.1 birimlik ani artış olursa engel uyarısı ver
            if current_val > (baseline + 0.1):
                print(f"!!! UYARI: Engel Tespit Edildi! (Sinyal Genliği: {current_val})")
            else:
                print(f"Güvenli: Yol Açık. (Sinyal Genliği: {current_val})")

            # Ortam gürültüsüne adaptif uyum (üstel hareketli ortalama)
            baseline = (baseline * 0.9) + (current_val * 0.1)
            time.sleep(0.05)

    except KeyboardInterrupt:
        print("\nSistem güvenli şekilde kapatıldı.")


if __name__ == "__main__":
    main()
