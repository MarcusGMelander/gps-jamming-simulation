# GPS L1 C/A Jamming Simulation

Simulation, implementation and analysis of GPS L1 C/A jamming techniques using Python, GNU Radio, and SDR.

## Overview
This project investigates the impact of different jamming techniques on GPS L1 C/A signals through both simulation and real-world experimentation.

The focus is on understanding how interference affects signal quality, tracking, and receiver performance.

## Jamming Techniques
- Chirp jamming
- Single-carrier jamming
- PRN-based jamming

## Repository Structure
- `src/` – Python scripts for simulation and analysis  
- `gnuradio/` – GNU Radio flowgraphs  
- `figures/` – Generated plots and visualizations  
- `docs/` – Project report and presentation  

## Example Results

![PRN jamming spectrum](figures/gnss-l1-prn-interference-spectrum.png) 
![Chirp interference spectrum](figures/gnss-l1-chirp-interference-spectrum.png)
![Interference free spectrum](figures/gnss-l1-interference-free-spectrum.png)

## Requirements
- Python 3.11 
- NumPy, PyQt5, sip
- GNU Radio (tested w. v.3.10.12)
- HackRF (HackRF or similar)

## How to Use
1. Clone the repository  
2. Install Python dependencies: 
	pip install -r requirements.txt
3. Run scripts in `src/` or open GNU Radio flowgraphs in `gnuradio/`

## Data
Raw GNSS receiver data (SBF format) is not included due to file size.  
Analysis scripts and resulting figures are provided.

## Notes
This project was co-developed with C. Christopher Liebe as part of a mid-degree engineering project at DTU, focused on GNSS interference and signal analysis.