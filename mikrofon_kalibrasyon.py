import time
import numpy as np
import sounddevice as sd


def get_input_devices():
    """Sistemdeki giriş (mikrofon) destekleyen tüm ses cihazlarını bulur."""
    devices = sd.query_devices()
    input_devices = []
    for idx, dev in enumerate(devices):
        if dev["max_input_channels"] > 0:
            input_devices.append((idx, dev["name"]))
    return input_devices


def main():
    print("=" * 70)
    print("    MİKROFON AKTİVASYON VE AKUSTİK SİNYAL KALİBRASYON REHBERİ")
    print("=" * 70)

    input_devices = get_input_devices()
    if not input_devices:
        print("\n❌ Sistemde aktif bir mikrofon giriş cihazı bulunamadı.")
        return

    print(f"\n🔍 Sistemde {len(input_devices)} adet giriş cihazı tespit edildi. Test başlıyor...\n")
    selected_device = None

    for dev_id, dev_name in input_devices:
        try:
            print("━" * 70)
            print(f"🎤 CİHAZ [{dev_id}]: {dev_name}")
            print("━" * 70)

            sd.default.device = dev_id

            print("\n⚠️  TEST TALİMATLARI:")
            print("   1. Mikrofona yakın olun (10-20 cm)")
            print("   2. Konuşun: 'Test, test, bir, iki, üç'")
            print("   3. El çırpın veya masaya vurun\n")

            secim = input(f"Cihaz [{dev_id}] test edilsin mi? (Enter: Başlat / 's': Atla): ").lower()
            if secim == "s":
                continue

            print("\n📊 10 saniyelik akustik ölçüm alınıyor - ŞİMDİ SES ÇIKARIN!\n")

            max_rms = 0.0
            max_peak = 0.0
            has_signal = False

            for i in range(20):
                recording = sd.rec(
                    int(0.5 * 44100),
                    samplerate=44100,
                    channels=1,
                    dtype="float64",
                    blocking=True,
                )
                sd.wait()

                rms = float(np.sqrt(np.mean(recording**2)) * 1000)
                peak = float(np.max(np.abs(recording)) * 1000)

                max_rms = max(max_rms, rms)
                max_peak = max(max_peak, peak)

                if rms > 0.5 or peak > 1.0:
                    has_signal = True
                    emoji = "🔴"
                elif rms > 0.1:
                    emoji = "🟡"
                else:
                    emoji = "🔵"

                bar = "█" * int(min(rms * 10, 40))
                print(f"{emoji} Ölçüm {i + 1:02d}/20: RMS={rms:6.3f}, Peak={peak:6.3f} [{bar:40s}]")
                time.sleep(0.1)

            print("\n📈 ÖLÇÜM SONUCU:")
            print(f"   Max RMS : {max_rms:.3f}")
            print(f"   Max Peak: {max_peak:.3f}")

            if has_signal and max_rms > 0.5:
                print("   ✅ BU MİKROFON AKTİF SİNYAL ÜRETİYOR!\n")
                response = input("Bu cihazı kalibrasyon için seçmek ister misiniz? (e/h): ").lower()
                if response == "e":
                    selected_device = dev_id
                    print(f"\n✅ Cihaz [{dev_id}] ({dev_name}) varsayılan olarak seçildi!")
                    break
            else:
                print("   ❌ Bu cihazdan yeterli sinyal alınamadı.\n")

        except Exception as e:
            print(f"   ⚠️  Cihaz [{dev_id}] açılamadı: {e}\n")

        time.sleep(0.5)

    print("\n" + "=" * 70)
    if selected_device is not None:
        print(f"Kalibrasyon tamamlandı! Seçilen Cihaz ID: {selected_device}")
    else:
        print("Test tamamlandı! Herhangi bir cihaz seçilmedi.")
    print("=" * 70)


if __name__ == "__main__":
    main()
