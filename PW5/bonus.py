import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import find_peaks


def bandpass(x, fs, a, b):
    N_samples = len(x)
    X = np.fft.fft(x)
    f = np.fft.fftfreq(N_samples, d=1 / fs)
    X[(np.abs(f) < a) | (np.abs(f) > b)] = 0
    return np.fft.ifft(X).real


os.makedirs("results", exist_ok=True)

df = pd.read_csv("data/Raw_Data.csv")
t = df["Time (s)"].to_numpy()
z = df["Acceleration z (m/s^2)"].to_numpy()

dt = np.diff(t)
print(f"dt min={dt.min():.6f} s, max={dt.max():.6f} s, mean={dt.mean():.6f} s")

fs = round(1.0 / np.mean(dt))
t_even = np.arange(t[0], t[-1], 1.0 / fs)
z_even = np.interp(t_even, t, z)


X = np.fft.fft(z_even)
f = np.fft.fftfreq(len(z_even), d=1 / fs)
amp = np.abs(X) / len(z_even) * 2
amp[0] /= 2 

fig, ax = plt.subplots(figsize=(9, 4))
pos = f >= 0
ax.plot(f[pos], amp[pos], linewidth=0.8)
ax.set_xlim(0, 50)
ax.set_xlabel("Frequency (Hz)")
ax.set_ylabel("Amplitude (m/s^2)")
ax.set_title("Phone Z-Acceleration Spectrum (0 Hz Gravity Peak)")
ax.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
fig.savefig("results/bonus_spectrum.png", dpi=150)
plt.show()


z_clean = bandpass(z_even, fs, 1.0, 40.0)
w = int(0.3 * fs)
env = np.convolve(np.abs(z_clean), np.ones(w) / w, mode="same")

peaks, _ = find_peaks(env, prominence=0.05 * np.max(env), distance=int(2.0 * fs))

fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(t_even, np.abs(z_clean), color="gray", alpha=0.5, linewidth=0.6, label="|z_clean|")
ax.plot(t_even, env, color="tab:blue", linewidth=1.3, label="Envelope (0.3 s)")
ax.plot(t_even[peaks], env[peaks], "ro", label="Detected drops")
ax.set_xlabel("Time (s)")
ax.set_ylabel("Acceleration (m/s^2)")
ax.set_title("Filtered Phone Z-Acceleration and Detected Drops")
ax.legend()
ax.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
fig.savefig("results/bonus_drops.png", dpi=150)
plt.show()


