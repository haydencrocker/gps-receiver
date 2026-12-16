import numpy as np
import matplotlib.pyplot as plt

data = np.fromfile('fm.bin', dtype=np.uint8) #read 8-bits at a time
data_min = np.min(data)
data_max = np.max(data)

I = data[0::2]
Q = data[1::2]

float_I = I.astype(float)
float_Q = Q.astype(float)

centered_I = float_I - 127.5
centered_Q = float_Q - 127.5

complex_arr = centered_I + 1j * centered_Q

chunk = complex_arr[0:4096]
spectrum = np.fft.fft(chunk)
shifted_spectrum = np.fft.fftshift(spectrum)

fs = 2.4e6
freqs = np.fft.fftfreq(len(chunk), d = (1 / fs))
shifted_freqs = np.fft.fftshift(freqs)

center_freq = 100e6
centered_freq = (shifted_freqs + center_freq) / 1e6

mag = np.abs(shifted_spectrum)
dBs = 20 * np.log10(mag + 1e-12)

plt.plot(centered_freq, dBs)
plt.xlabel("frequency in MHz")
plt.ylabel("strength in dB")
plt.title("FM band spectrum, 100 MHz center (RTL-SDR, 4096-point FFT)")

print(data[0:20])
print(len(data))
print(f"Min: {data_min}, Max: {data_max}")
print(I[0:5])
print(Q[0:5])
print(len(complex_arr))
print(complex_arr[0:5])
print(len(shifted_spectrum))
print(shifted_spectrum[0:5])
print(centered_freq[0])
print(centered_freq[-1])
print(dBs[0:5])
print(len(dBs))
plt.show()
