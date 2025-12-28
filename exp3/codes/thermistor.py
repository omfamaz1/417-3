import pyvisa as visa
import numpy as np
from struct import unpack
from matplotlib import pyplot as plt

# Bağlantı
rm = visa.ResourceManager()
inst = rm.open_resource('USB0::0x0699::0x0368::C027902::INSTR')
inst.timeout = 10000  # 10 saniye timeout

print(inst.query("*IDN?"))

# Ayarlar
inst.write('DATA:SOURCE CH1')
inst.write('DATA:WIDTH 1')
inst.write('DATA:ENC RPB')

# Parametreleri al
ymult = float(inst.query('WFMPRE:YMULT?'))
yzero = float(inst.query('WFMPRE:YZERO?'))
yoff = float(inst.query('WFMPRE:YOFF?'))
xincr = float(inst.query('WFMPRE:XINCR?'))

print(f"ymult={ymult}, yzero={yzero}, yoff={yoff}, xincr={xincr}")

# CURVE komutunu düzgün gönder
inst.write('CURVE?')  # Soru işareti ekle
inst.read_termination = None  # Termination karakterini kaldır
inst.chunk_size = 20480  # Chunk size'ı artır

data = inst.read_raw()
print(f"Veri uzunluğu: {len(data)} byte")

# Parse et
headerlen = 2 + int(chr(data[1]))
ADC_wave = data[headerlen:-1]
ADC_wave = np.array(unpack('%sB' % len(ADC_wave), ADC_wave))

# Voltage'a çevir
Volts = (ADC_wave - yoff) * ymult + yzero
Time = np.arange(0, xincr * len(Volts), xincr)

# Plot
plt.plot(Time, Volts)
plt.xlabel('Time (s)')
plt.ylabel('Voltage (V)')
plt.title('Oscilloscope Waveform - CH1')
plt.grid(True)
plt.show()