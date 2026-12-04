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
ax.semilogy(f[pos], amp[pos], linewidth=0.8) # since the amplitudes of recording is too small in scale
ax.set_xlim(-1, 50)
ax.plot(0, amp[0], "ro", label=f"0 Hz gravity = {amp[0]:.2f} m/s^2")
ax.set_xlabel("Frequency (Hz)")
ax.set_ylabel("Amplitude (m/s^2)")
ax.set_title("Phone Z-Acceleration Spectrum (0 Hz Gravity Peak)")
ax.grid(True, linestyle="--", alpha=0.5)
ax.legend()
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


heights = np.array([0.10, 0.20, 0.40, 0.80])  # m
m = 0.5   # kg (0.5 L water bottle)
g = 9.81  # m/s^2
energy = m * g * heights
log_energy = np.log10(energy)

A = env[peaks]
M_phone = np.log10(A / A[0])

results_df = pd.DataFrame({
    "Drop": [1, 2, 3, 4],
    "Height_cm": heights * 100,
    "Time_s": np.round(t_even[peaks], 2),
    "Peak_A": np.round(A, 5),
    "Energy_J": np.round(energy, 4),
    "log10_E": np.round(log_energy, 4),
    "M_phone": np.round(M_phone, 4),
})
results_df.to_csv("results/bonus_drops.csv", index=False)
print(results_df.to_string(index=False))

fig, ax = plt.subplots(figsize=(7, 5))
ax.plot(log_energy, M_phone, "o-", linewidth=1.5, markersize=7)
for i, h_cm in enumerate(heights * 100):
    ax.annotate(f"{h_cm:.0f} cm", (log_energy[i], M_phone[i]), textcoords="offset points", xytext=(6, 5))
ax.set_xlabel("log10(mgh) [log10(J)]")
ax.set_ylabel("M_phone = log10(A / A1)")
ax.set_title("Phone Magnitude vs. Drop Potential Energy")
ax.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
fig.savefig("results/bonus_magnitude.png", dpi=150)
plt.show()