import matplotlib

matplotlib.use('TkAgg')

import serial
import matplotlib.pyplot as plt
import re
import time

print("Arduino bağlantısı kuruluyor...")
arduino = serial.Serial('COM4', 9600, timeout=1)
time.sleep(2)
arduino.reset_input_buffer()
print("✓ Arduino bağlandı\n")

plt.ion()
fig, ax = plt.subplots(figsize=(12, 6))
plt.show()

resistance_data = []
sample_data = []
counter = 0

print("Veri toplama başladı...\n")

try:
    while True:
        if arduino.in_waiting > 0:
            line_text = arduino.readline().decode('utf-8', errors='ignore').rstrip()

            if not line_text:
                continue

            print(line_text)

            match = re.search(r'Resistance:\s*([\d.]+)\s*ohm', line_text)
            if match:
                resistance = float(match.group(1))
                counter += 1

                resistance_data.append(resistance)
                sample_data.append(counter)

                # GRAFİĞİ TAMAMEN YENİDEN ÇİZ
                ax.clear()  # Temizle
                ax.plot(sample_data, resistance_data, 'r-o', linewidth=2, markersize=4)

                # Eksenleri ayarla
                if counter > 50:
                    ax.set_xlim(counter - 50, counter)

                if len(resistance_data) >= 3:
                    recent = resistance_data[-50:]
                    ax.set_ylim(min(recent) * 0.95, max(recent) * 1.05)

                ax.set_xlabel('Sample Number')
                ax.set_ylabel('Resistance (Ω)')
                ax.set_title(f'Sample: {counter} | {resistance:.1f}Ω')
                ax.grid(True, alpha=0.3)

                # Güncelle
                plt.draw()
                plt.pause(0.001)

                print(f"    >>> {counter}: {resistance:.1f}Ω - GRAFİK GÜNCELLENDİ\n")

        time.sleep(0.01)

except KeyboardInterrupt:
    print("\n✓ Durduruldu")
finally:
    arduino.close()
    plt.ioff()
    plt.show()