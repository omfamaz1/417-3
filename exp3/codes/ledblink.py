import serial
import time

print("Arduino'ya bağlanıyor...")
arduino = serial.Serial('COM4', 9600, timeout=2)
print("✓ Port açıldı")

time.sleep(3)
arduino.reset_input_buffer()

# READY bekle
for i in range(10):
    if arduino.in_waiting > 0:
        msg = arduino.readline().decode('utf-8', errors='ignore').rstrip()
        print(f"Arduino: {msg}")
        if "READY" in msg:
            break
    time.sleep(0.5)

print("✓ Arduino hazır!\n")


def send_command(cmd):
    print(f">>> Komut: {cmd}")
    arduino.write((cmd + '\n').encode('utf-8'))
    arduino.flush()
    time.sleep(0.3)

    if arduino.in_waiting > 0:
        response = arduino.readline().decode('utf-8', errors='ignore').rstrip()
        print(f"    Arduino: {response}")


print("=== LED Kontrol ===")
print("Komutlar: ON, OFF, BLINK, STOP, EXIT\n")

# Otomatik test
print("Test: BLINK başlatılıyor (5 saniye)...")
send_command("BLINK")
time.sleep(5)

print("\nTest: STOP...")
send_command("STOP")
time.sleep(1)

# Manuel kontrol
print("\n=== Manuel Mod ===")
try:
    while True:
        cmd = input("\nKomut: ").strip().upper()

        if cmd == "EXIT":
            send_command("OFF")
            break
        elif cmd in ["ON", "OFF", "BLINK", "STOP"]:
            send_command(cmd)
            if cmd == "BLINK":
                print("  (LED sürekli yanıp sönüyor... durdurmak için 'STOP' yazın)")
        else:
            print("Geçersiz! (ON, OFF, BLINK, STOP, EXIT)")

except KeyboardInterrupt:
    send_command("OFF")

arduino.close()
print("\n✓ Bitti")