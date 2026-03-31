# Modules
import numpy as np
from gnuradio import gr

# Baseband Chirp Generator
class blk(gr.sync_block):  # Baseband Chirp Generator
    """
    Baseband Chirp Generator Block.
    Generates a linear frequency-modulated (chirp) signal
    with a specified start frequency, end frequency, and sweep duration.
    """

    def __init__(self):
        gr.sync_block.__init__(
            self,
            name='Baseband Chirp Generator',
            in_sig=[],
            out_sig=[np.complex64]
        )

        # Chirp parameters
        self.fs = 4e6              # Sample rate (Hz)
        self.f_start = -5e6         # Start frequency (Hz)
        self.f_end = 5e6            # End frequency (Hz)
        self.T = 0.1               # Sweep duration (1 ms)
        
        # Derived parameters
        self.k = (self.f_end - self.f_start) / self.T  # Sweep rate (Hz/s)
        self.phase_acc = 0
        self.t_sample = 0

    # Signal output
    def work(self, input_items, output_items):
        out = output_items[0]
        N = len(out)
        t = (np.arange(N) + self.t_sample) / self.fs

        # Phase of linear chirp
        phase = 2 * np.pi * (self.f_start * t + 0.5 * self.k * t**2)
        out[:] = np.exp(1j * phase).astype(np.complex64)

        self.t_sample += N
        return len(out)
