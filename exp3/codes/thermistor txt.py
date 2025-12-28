import matplotlib

matplotlib.use('TkAgg')

import serial
import matplotlib.pyplot as plt
import re
import time
from datetime import datetime

print("Arduino bağlantısı kuruluyor...")
arduino = serial.Serial('COM4', 9600, timeout=1)
time.sleep(2)
arduino.reset_input_buffer()
print("✓ Arduino bağlandı\n")

# Dosya oluştur
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
filename = f"thermistor_data_{timestamp}.txt"
file = open(filename, 'w')
file.write("Sample\tTime(s)\tVoltage(V)\tResistance(Ohm)\n")  # Header
file.write("-" * 60 + "\n")
print(f"✓ Dosya oluşturuldu: {filename}\n")

plt.ion()
fig, ax = plt.subplots(figsize=(12, 6))
plt.show()

resistance_data = []
voltage_data = []
sample_data = []
time_data = []
counter = 0
start_time = time.time()

print("Veri toplama başladı...\n")

try:
    while True:
        if arduino.in_waiting > 0:
            line_text = arduino.readline().decode('utf-8', errors='ignore').rstrip()

            if not line_text:
                continue

            print(line_text)

            # Voltage'ı parse et
            voltage_match = re.search(r'Voltage:\s*([\d.]+)\s*V', line_text)
            # Resistance'ı parse et
            resistance_match = re.search(r'Resistance:\s*([\d.]+)\s*ohm', line_text)

            if voltage_match and resistance_match:
                voltage = float(voltage_match.group(1))
                resistance = float(resistance_match.group(1))
                counter += 1
                elapsed_time = time.time() - start_time

                # Verileri kaydet
                resistance_data.append(resistance)
                voltage_data.append(voltage)
                sample_data.append(counter)
                time_data.append(elapsed_time)

                # TXT dosyasına yaz
                file.write(f"{counter}\t{elapsed_time:.3f}\t{voltage:.4f}\t{resistance:.2f}\n")
                file.flush()  # Hemen diske yaz

                # Grafiği güncelle
                ax.clear()
                ax.plot(sample_data, resistance_data, 'r-o', linewidth=2, markersize=4)

                if counter > 50:
                    ax.set_xlim(counter - 50, counter)

                if len(resistance_data) >= 3:
                    recent = resistance_data[-50:]
                    ax.set_ylim(min(recent) * 0.95, max(recent) * 1.05)

                ax.set_xlabel('Sample Number')
                ax.set_ylabel('Resistance (Ω)')
                ax.set_title(f'Sample: {counter} | {resistance:.1f}Ω | {voltage:.3f}V | Time: {elapsed_time:.1f}s')
                ax.grid(True, alpha=0.3)

                plt.draw()
                plt.pause(0.001)

                print(f"    >>> {counter}: V={voltage:.3f}V, R={resistance:.1f}Ω - KAYDEDILDI\n")

        time.sleep(0.01)

except KeyboardInterrupt:
    print("\n✓ Durduruldu")
finally:
    file.close()
    arduino.close()
    print(f"\n✓ Veriler kaydedildi: {filename}")
    print(f"✓ Toplam {counter} sample kaydedildi")
    plt.ioff()
    plt.show()