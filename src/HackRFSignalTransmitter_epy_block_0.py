# Modules
import numpy as np
from gnuradio import gr

# Single Tone Generator
class blk(gr.sync_block):  
    """
    Single-Tone Complex Sine Generator Block
    Generates a complex sine wave at a specified frequency 
    and amplitude.
    """ 

    def __init__(self):
        gr.sync_block.__init__(
            self,
            name='Single Tone Generator',
            in_sig=[],
            out_sig=[np.complex64]
        )

        # Parameters
        self.fs = 4e6      # Sample rate (Hz)
        self.fc = 0          # Tone frequency (Hz)
        self.amplitude = 1.0

        self.t_sample = 0      # Global sample counter

    # Signal output
    def work(self, input_items, output_items):
        out = output_items[0]
        N = len(out)
        t = (np.arange(N) + self.t_sample) / self.fs

        # Phase of the complex tone
        phase = 2 * np.pi * self.fc * t
        out[:] = self.amplitude * np.exp(1j * phase).astype(np.complex64)

        self.t_sample += N
        return len(out)
