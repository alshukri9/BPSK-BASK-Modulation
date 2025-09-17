import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

def text_to_bits(text):
    return ''.join(format(ord(c), '08b') for c in text)

def bpsk(bits, samples_per_bit, f):

    T = 1 / f
    t = np.linspace(0, len(bits) * T, len(bits) * samples_per_bit, endpoint=False)
    carrier = np.zeros_like(t)
    signal = np.zeros_like(t)

    for i, bit in enumerate(bits):
        phase = 0 if bit == '0' else np.pi
        t_bit = t[i*samples_per_bit:(i+1)*samples_per_bit]
        carrier[i*samples_per_bit:(i+1)*samples_per_bit] = np.sin(2*np.pi*f*t_bit + phase)
        signal[i*samples_per_bit:(i+1)*samples_per_bit] = int(bit)
    return t, carrier, signal 

def bask(bits, samples, f):

    T=1/f
    t = np.linspace(0, len(bits) * T, len(bits) * samples, endpoint=False)
    carrier = np.zeros_like(t)
    signal = np.zeros_like(t)

    for i, bit in enumerate(bits):
        t_bit = t[i*samples:(i+1)*samples]
        carrier[i*samples:(i+1)*samples] = np.sin(2*np.pi*f*t_bit)*int(bit)
        signal[i*samples:(i+1)*samples] = int(bit)
    return t, carrier, signal


def animate_bpsk(text):
    bits = text_to_bits(text)
    print(bits)
    f = 10000
    # samples ber bit
    samples = 80
    t, bpsk_carrier, bpsk_data = bpsk(bits, samples, f)
    t, bask_carrier, bask_data = bask(bits, samples, f)

    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(8, 8))

    ax1.set_title("BPSK Modulated Waveform (Zero-Crossing Phase Shift)")
    ax1.set_xlim(0, t[-1])
    ax1.set_ylim(-1.5, 1.5)
    line1, line2 = ax1.plot([], [], [], [],'g-', lw=2)

    ax2.set_title("BPSK Phasor Representation")
    ax2.set_xlim(-1.5, 1.5)
    ax2.set_ylim(-1.5, 1.5)
    ax2.set_aspect('equal')
    phasor_line, = ax2.plot([], [], 'r-', lw=2)
    ax2.grid(True)
    ax2.plot(0, 0, 'ko')

    ax3.set_title("BASK Modulated Waveform")
    ax3.set_xlim(0, t[-1])
    ax3.set_ylim(-1.5, 1.5)
    line3, line4 = ax3.plot([], [], [], [], lw=2)

    samples = len(t) // len(bits)

    def update(frame):
        # Update waveform
        line1.set_data(t[:frame], bpsk_carrier[:frame])
        line2.set_data(t[:frame], bpsk_data[:frame])

        # Update binary data
        line3.set_data(t[:frame], bask_carrier[:frame])
        line4.set_data(t[:frame], bask_data[:frame])

        # Update phasor
        bit_index = frame // samples
        if bit_index < len(bits):
            phase = 0 if bits[bit_index] == '0' else np.pi
            phasor_line.set_data([0, np.cos(phase)], [0, np.sin(phase)], )
        return line1, phasor_line, line2, line3, line4

    ani = FuncAnimation(fig, update, frames=len(t), interval=20, blit=True, repeat=False)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    user_text = input("Enter text to transmit: ")
    animate_bpsk(user_text)
