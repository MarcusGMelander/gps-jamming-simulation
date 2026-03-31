# Modules
import numpy as np
from gnuradio import gr

# PRN (Pseudo-Random Noise) Generator
class blk(gr.sync_block):  
    """
    Complex Gold Code Generator Block.
    Generates a complex Gold code sequence, which is a
    type of Pseudo-Random Noise (PRN) sequence."""

    def __init__(self):  # only default arguments here
        gr.sync_block.__init__(
            self,
            name='Complex Gold Code Generator',   # will show up in GRC
            in_sig=[],
            out_sig=[np.complex64]
        )
        # PRN sequence length (2^10 - 1)
        self.length = 1023  
        
        # Shifts registers
        self.reg1 = [1] * 10    # Common to both real and imag
        self.reg2 = [1] * 10    # Real
        self.reg3 = [1] * 10    # Imag

        # Tap settings (Feedback points for registers, comparable 
        # to PRN satellite codes)
        self.taps1 = [3, 10]                
        self.taps2 = [2, 3, 6, 8, 9, 10]    
        self.taps3 = [1, 4, 7, 8, 10]       

        # Next output
        self.idx = 0  

        # Pre-computations of the PRN sequence
        self.real_code = {
            self.generate_gold_code(self.reg1.copy(), 
            self.reg2.copy(), self.taps1, self.taps2) 
        }
        self.imag_code = {
            self.generate_gold_code(self.reg1.copy(), 
            self.reg3.copy(), self.taps1, self.taps3) 
        }
    
    # Feedback function for LFSR (Linear Feedback Shift Register)
    def feedback(self, reg, taps):  

        # XOR bits from register, based on tap positions
        xor = 0 
        for t in taps: 
            xor ^= reg[-t]
        return xor 
    
    # Generate Gold code sequence
    def generate_gold_code(self, reg1, reg2, taps1, taps2): 
        code = []

        # Looping the PRN sequence (1023 samples)
        for _ in range(self.length): 

            # XOR the last bits
            out1 = reg1[-1]
            out2 = reg2[-1] 
            gold_bit = out1 ^ out2  

            # Outputting bipolars (1 or -1)
            code.append(1.0 if gold_bit == 1 else -1.0) 

            # Shifting with feedback to aquire next state
            fb1 = self.feedback(reg1, taps1)
            fb2 = self.feedback(reg2, taps2)
            reg1 = [fb1] + reg1[:-1]
            reg2 = [fb2] + reg2[:-1]

        return np.array(code, dtype = np.float32)

    # Signal output
    def work(self, input_items, output_items):
        out = output_items[0] 

        for i in range(len(out)): 
            real = self.real_code[self.idx]     # Gold code 1
            imag = self.imag_code[self.idx]     # Gold code 2
            out[i] = complex(real, imag)
            self.idx = (self.idx + 1) % self.length
        return len(out)
