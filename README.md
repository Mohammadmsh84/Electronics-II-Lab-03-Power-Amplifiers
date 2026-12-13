# Class A, B and AB power amplifiers

**Electronics II Laboratory · Experiment 03 · Sharif University of Technology**  
Mohammad Mahdi Shamsaei

Three 5 V output stages drive the same 100 Ω load at 1 kHz. At a 1 V peak drive, the diode-biased class AB pair reduces the simulated harmonic distortion from 44.12% in class B to 0.33%. The cost is an increase in idle supply power from 12.50 to 62.29 mW. The bench report covers classes A and B. The class AB results come from the pre-lab and simulations.

[Handout](docs/handout.pdf) · [Pre-lab](docs/prelab.pdf) · [Lab report](docs/report.pdf) · [Earlier pre-lab](docs/prelab-earlier.pdf) · [Earlier report](docs/report-earlier.pdf)

[Reproduction](#reproduction) · [Raw data](#simulation-data) · [Complete file index](FILES.md)

| Class A · single follower | Class B · complementary pair | Class AB · diode bias |
| :--- | :--- | :--- |
| ![Class A · single follower](docs/figures/handout-65.png) | ![Class B · complementary pair](docs/figures/handout-72.png) | ![Class AB · diode bias](docs/figures/handout-85.png) |

## How to compare the stages

The pre-lab uses BD135 and BD136 transistors. The output capacitor keeps the DC bias off the load. A steady 1 V peak sine is the common reference. Gain uses the fundamental of the two voltages. Power uses the full waveform, which matters when a pronounced notch appears at the zero crossing.

| Simulated quantity | A | B | AB |
| :--- | ---: | ---: | ---: |
| Idle supply power (mW) | 202.51 | 12.50 | 62.29 |
| Input impedance at bias (Ω) | 86.76 | 500 | 112.35 |
| Output impedance at bias (Ω) | 1.91 | 689,300 | 8.34 |
| Input impedance under drive (Ω) | 86.77 | 495.98 | 112.58 |
| Fundamental voltage gain (V/V) | 0.977 | 0.260 | 0.891 |
| Output extrema (V) | −0.972 to +0.980 | −0.362 to +0.362 | −0.888 to +0.888 |
| DC supply power (mW) | 202.67 | 16.04 | 64.11 |
| Load power (mW) | 4.769 | 0.404 | 3.971 |
| Efficiency (%) | 2.35 | 2.52 | 6.20 |
| Total harmonic distortion (%) | 0.38 | 44.12 | 0.33 |

For each settled interval, compute load power as mean(vout²) / 100 and supply power as −5 × mean(I(VCC)). The current sign follows the SPICE voltage-source convention. Efficiency is the ratio of these two powers, excluding the signal generator. The bias divider draws current even with the output pair off.

### Swing and compression

The pre-lab estimates the local voltage slope at each peak using samples 25 µs to either side. Both peak slopes must retain at least 90% of their own values at the reference drive. Sweep the source amplitude and inspect the last accepted step and its successor. For class B this test primarily detects rail compression. The crossover distortion is still present.

| Last selected operating point | A | B | AB |
| :--- | ---: | ---: | ---: |
| Drive (V peak) | 1.38 | 3.08 | 1.57 |
| Output (Vpp) | 2.674 | 4.771 | 2.719 |
| Supply power (mW) | 202.92 | 45.65 | 68.37 |
| Load power (mW) | 9.007 | 25.08 | 9.446 |
| Efficiency (%) | 4.44 | 54.95 | 13.82 |

## Class A

The 120 Ω and 330 Ω bias resistors give a 3.667 V Thévenin source with 88 Ω resistance. Base current lowers the base to about 3.645 V. A 2.945 V emitter voltage across 100 Ω gives 29.45 mA and leaves about 2.055 V across the transistor. The emitter resistor and AC load appear in parallel at midband. The transistor conducts throughout the reference cycle, which explains the high idle power and low distortion.

| Report schematic · A | Breadboard · A |
| :--- | :--- |
| ![Report schematic · A](report/images/schematic_A.png) | ![Breadboard · A](report/images/A01_board.jpg) |

| A01 · DC circuit | DC operating point |
| :--- | :--- |
| ![A01 · DC circuit](prelab/images/A01-Bias-CircuitA.png) | ![DC operating point](prelab/images/A01-Bias-Simulation.png) |

| A02 · gain and input test | Small-signal response |
| :--- | :--- |
| ![A02 · gain and input test](prelab/images/A02-AC-In-Gain-Circuit.png) | ![Small-signal response](prelab/images/A02-AC-In-Gain-Simulation.png) |

| A03 · output injection | Output impedance at bias |
| :--- | :--- |
| ![A03 · output injection](prelab/images/A03-AC-Out-Circuit.png) | ![Output impedance at bias](prelab/images/A03-AC-Out-Simulation.png) |

| A04 · 1 V peak drive | Nominal response |
| :--- | :--- |
| ![A04 · 1 V peak drive](prelab/images/A04-Nominal-Circuit.png) | ![Nominal response](prelab/images/A04-Nominal-Simulation1.png) |

<details>
<summary>A04 · six additional LTspice measurement and Fourier captures</summary>

| Nominal run · 2 of 7 | Nominal run · 3 of 7 |
| :--- | :--- |
| ![Nominal run · 2 of 7](prelab/images/A04-Nominal-Simulation2.png) | ![Nominal run · 3 of 7](prelab/images/A04-Nominal-Simulation3.png) |

| Nominal run · 4 of 7 | Nominal run · 5 of 7 |
| :--- | :--- |
| ![Nominal run · 4 of 7](prelab/images/A04-Nominal-Simulation4.png) | ![Nominal run · 5 of 7](prelab/images/A04-Nominal-Simulation5.png) |

| Nominal run · 6 of 7 | Nominal run · 7 of 7 |
| :--- | :--- |
| ![Nominal run · 6 of 7](prelab/images/A04-Nominal-Simulation6.png) | ![Nominal run · 7 of 7](prelab/images/A04-Nominal-Simulation7.png) |

</details>

| A05 · amplitude sweep | Compression with drive |
| :--- | :--- |
| ![A05 · amplitude sweep](prelab/images/A05-Swing-Sweep-Circuit.png) | ![Compression with drive](prelab/images/A05-Swing-Sweep-Simulation.png) |

| A06 · selected limit | Output at 1.38 V peak drive |
| :--- | :--- |
| ![A06 · selected limit](prelab/images/A06-Swing-Limit-Circuit.png) | ![Output at 1.38 V peak drive](prelab/images/A06-Swing-Limit-Simulation.png) |

### Bench observations for A

The report interprets the three meter photographs as base–emitter voltage, collector–emitter voltage and base voltage. Under that assignment the emitter is at 3.73 − 0.623 = 3.107 V and the inferred supply is 5.117 V. The probe connections cannot all be established from the displays alone. The visible output near 1.8 Vpp implies about 4.05 mW for a sine into 100 Ω. Some peaks run beyond the screen, limiting direct gain and swing estimates.

| 0.623 V · probable VBE | 2.01 V · probable VCE | 3.73 V · probable base voltage |
| :--- | :--- | :--- |
| ![0.623 V · probable VBE](report/images/A02_meter_0623.jpg) | ![2.01 V · probable VCE](report/images/A03_meter_201.jpg) | ![3.73 V · probable base voltage](report/images/A04_meter_373.jpg) |

| Generator display · 1.40 | Dual-channel trace |
| :--- | :--- |
| ![Generator display · 1.40](report/images/A05_signal_140.jpg) | ![Dual-channel trace](report/images/A06_dual_trace.jpg) |

| Increased drive · 2.64 | Highest displayed setting · 3.32 |
| :--- | :--- |
| ![Increased drive · 2.64](report/images/A07_signal_264.jpg) | ![Highest displayed setting · 3.32](report/images/A08_signal_332.jpg) |

![Report simulation for class A. Compare the nominal response and onset of peak compression.](report/images/simulation_A.png)

*Report simulation for class A. Compare the nominal response and onset of peak compression.*

## Class B

The complementary pair is biased near half the supply. With both transistors nearly off at rest, an AC test around this point gives a very high output impedance. A finite input turns each device on for part of its half-cycle. With a 100 µA collector-current threshold the nominal simulation gives about 112.5° of conduction for the NPN and 112.7° for the PNP. The remaining interval accounts for the flat region around zero.

| Report schematic · B | Measured midpoint · 2.53 V |
| :--- | :--- |
| ![Report schematic · B](report/images/schematic_B.png) | ![Measured midpoint · 2.53 V](report/images/B01_bias_253.jpg) |

| B01 · bias circuit | Bias listing |
| :--- | :--- |
| ![B01 · bias circuit](prelab/images/B01-Bias-Circuit.png) | ![Bias listing](prelab/images/B01-Bias-Simulation.png) |

| B02 · source and load | AC response about cutoff |
| :--- | :--- |
| ![B02 · source and load](prelab/images/B02-AC-In-Gain-Circuit.png) | ![AC response about cutoff](prelab/images/B02-AC-In-Gain-Simulation.png) |

| B03 · output test | Output impedance at bias |
| :--- | :--- |
| ![B03 · output test](prelab/images/B03-AC-Out-Circuit.png) | ![Output impedance at bias](prelab/images/B03-AC-Out-Simulation.png) |

![B04 · nominal transient setup with complementary devices](prelab/images/B04-Nominal-Circuit.png)

*B04 · nominal transient setup with complementary devices*

| B04 · voltage response | B04 · branch-current response |
| :--- | :--- |
| ![B04 · voltage response](prelab/images/B04-Nominal-Simulation3.png) | ![B04 · branch-current response](prelab/images/B04-Nominal-Simulation4.png) |

<details>
<summary>B04 · recorded nominal-run measurements</summary>

| Nominal log · first view | Nominal log · second view |
| :--- | :--- |
| ![Nominal log · first view](prelab/images/B04-Nominal-Simulation1.png) | ![Nominal log · second view](prelab/images/B04-Nominal-Simulation2.png) |

</details>

| B05 · two driven loads | 95 Ω and 105 Ω responses |
| :--- | :--- |
| ![B05 · two driven loads](prelab/images/B05-Rout-Driven-Circuit.png) | ![95 Ω and 105 Ω responses](prelab/images/B05-Rout-Driven-Simulation.png) |

| B06 · swing sweep | Output family |
| :--- | :--- |
| ![B06 · swing sweep](prelab/images/B06-Swing-Sweep-Circuit.png) | ![Output family](prelab/images/B06-Swing-Sweep-Simulation.png) |

| B07 · selected limit | Output at 3.08 V peak drive |
| :--- | :--- |
| ![B07 · selected limit](prelab/images/B07-Swing-Limit-Circuit.png) | ![Output at 3.08 V peak drive](prelab/images/B07-Swing-Limit-Simulation.png) |

| B08 · input-level sweep | Dependence on input level |
| :--- | :--- |
| ![B08 · input-level sweep](prelab/images/B08-Level-Sweep-Circuit.png) | ![Dependence on input level](prelab/images/B08-Level-Sweep-Simulation.png) |

### Bench observations for B

The 2.53 V reading is close to the 2.5 V divider midpoint. Increasing drive makes the conducting portions wider. The enlarged trace shows the transition between devices. The captures establish a crossover region but do not determine an independent maximum undistorted swing.

| Single-channel trace | Setting · 0.99 |
| :--- | :--- |
| ![Single-channel trace](report/images/B02_single_trace.jpg) | ![Setting · 0.99](report/images/B03_signal_099.jpg) |

| Setting · 1.05 | Crossover detail |
| :--- | :--- |
| ![Setting · 1.05](report/images/B04_signal_105.jpg) | ![Crossover detail](report/images/B05_crossover_zoom.jpg) |

| Setting · 1.98 | Class B simulation from the report |
| :--- | :--- |
| ![Setting · 1.98](report/images/B06_signal_198.jpg) | ![Class B simulation from the report](report/images/simulation_B.png) |

### Generator loading in the report

The [numerical results](report/simulation/results.json) include a 50 Ω generator model. The entries below assume the indicated number is the peak source voltage. The source divider is especially important for the 86.77 Ω input of class A. Treat these numbers as predictions under that assumption.

| Stage | Source peak (V) | Simulated output (Vpp) | Load power (mW) |
| :--- | ---: | ---: | ---: |
| A | 1.40 | 1.735 | 3.77 |
| A | 2.64 | 3.109 | 12.79 |
| A | 3.32 | 3.326 | 17.35 |
| B | 1.05 | 0.638 | 0.303 |
| B | 1.98 | 2.255 | 5.05 |

## Class AB

Two 1N4148 diodes supply the base-to-base bias. Two 220 Ω resistors feed the diode string. Each 10 Ω emitter resistor develops a voltage that opposes a rise in its own branch current. The calculated idle emitter current is about 4.23 mA with 8.23 mA in the diodes. Conduction overlaps near zero. As drive increases, falling diode current and reduced incremental gain limit the usable swing.

| AB01 · bias network | Bias listing |
| :--- | :--- |
| ![AB01 · bias network](prelab/images/AB01_Bias-Circuit.png) | ![Bias listing](prelab/images/AB01_Bias-Simulation.png) |

| AB02 · AC gain and input test | Small-signal response |
| :--- | :--- |
| ![AB02 · AC gain and input test](prelab/images/AB02-AC-In-Gain-Circuit.png) | ![Small-signal response](prelab/images/AB02-AC-In-Gain-Simulation.png) |

| AB03 · output injection | Output impedance at bias |
| :--- | :--- |
| ![AB03 · output injection](prelab/images/AB03-AC-Out-Circuit.png) | ![Output impedance at bias](prelab/images/AB03-AC-Out-Simulation.png) |

![AB04 · nominal drive and current probes](prelab/images/AB04-Nominal-Circuit.png)

*AB04 · nominal drive and current probes*

| Output voltage | First branch trace | Second branch trace |
| :--- | :--- | :--- |
| ![Output voltage](prelab/images/AB04-Nominal-Simulation3.png) | ![First branch trace](prelab/images/AB04-Nominal-Simulation4.png) | ![Second branch trace](prelab/images/AB04-Nominal-Simulation5.png) |

<details>
<summary>AB04 · nominal measurement log</summary>

| Measurements · first view | Measurements · second view |
| :--- | :--- |
| ![Measurements · first view](prelab/images/AB04-Nominal-Simulation1.png) | ![Measurements · second view](prelab/images/AB04-Nominal-Simulation2.png) |

</details>

| AB06 · amplitude sweep | Sweep results |
| :--- | :--- |
| ![AB06 · amplitude sweep](prelab/images/AB06-Swing-Sweep-Circuit.png) | ![Sweep results](prelab/images/AB06-Swing-Sweep-Simulation.png) |

| AB07 · selected drive | Output at 1.57 V peak drive |
| :--- | :--- |
| ![AB07 · selected drive](prelab/images/AB07-Swing-Limit-Circuit.png) | ![Output at 1.57 V peak drive](prelab/images/AB07-Swing-Limit-Simulation.png) |

| Emitter resistor drops in ngspice | Class B and AB near zero in ngspice |
| :--- | :--- |
| ![Emitter resistor drops in ngspice](prelab/images/AB-Emitter-Drops-ngspice.png) | ![Class B and AB near zero in ngspice](prelab/images/B-AB-Zero-Crossing-ngspice.png) |

## Driven output impedance

The A07, B05 and AB05 measurement logs contain failed scalar commands. The [calculation script](plot_loads.py) reads the saved transient samples at 395–400 ms, extracts the complex 1 kHz voltage for each of two loads and evaluates −(V105 − V95) / (V105 / 105 − V95 / 95). The current difference is small, so use the complex voltages before rounding. The [CSV](analysis/driven-loads.csv) includes both components.

| Class | Real (Ω) | Imaginary (Ω) | Magnitude (Ω) |
| :--- | ---: | ---: | ---: |
| A | 1.474 | −1.612 | 2.184 |
| B | 10.314 | −0.518 | 10.327 |
| AB | 9.938 | −1.623 | 10.069 |

Class B has the largest change from its quiescent result because the transistors conduct for a substantial part of the driven cycle. Class AB gives the lowest distortion of the three at the reference level and class A has the smallest driven output impedance.

![One settled cycle under each load. The curves nearly overlap in class A.](analysis/driven-loads.svg)

*One settled cycle under each load. The curves nearly overlap in class A.*

## Reproduction

1. Open a schematic in [A](LTspice/A), [B](LTspice/B) or [AB](LTspice/AB). Keep the model files with the schematics. The [alternate files](alternate/LTspice) preserve the earlier setup.
2. Run bias, AC input, AC output and nominal transient tests in order. With the source nulled and the load removed, a 1 A AC probe gives the output impedance directly. Use the paired-load test for a driven measurement. Run the swing sweeps last.
3. To regenerate the chart, restore the data below, install NumPy and Matplotlib with `python -m pip install numpy matplotlib`, then run `python plot_loads.py`. The [report simulations](report/simulation) retain their separate netlists and model library.
4. The [pre-lab source](prelab/Lab3_PreReport_Final.tex) and [report source](report/Lab3_Report.tex) use LuaLaTeX. Compile twice from each source directory. The [photo map](report/image_map.csv) connects the bench captures to the report.

See the [measurement status table](MEASUREMENTS.md) for LTspice commands that returned no scalar result. The original logs and waveforms are retained for comparison. The tables above identify which readings came from other analyses.

## Simulation data

The [data directory](data) contains 45 files in lossless archives. From the repository root, use Python 3.9 or later.

```bash
python restore.py --check
python restore.py
```

The first command verifies the archives against the [SHA-256 manifest](data/extracted.sha256) in memory. The second restores the files beside their matching circuits or numerical results. It stops before overwriting a different local file. Open a restored `.raw` in LTspice and select a node or branch current. The companion `.op.raw` records the operating point.

The PDFs retain the Persian explanations. The galleries include the original captures and figures extracted from the documents. Publication copies omit student numbers and personal file paths. The lab handout credits Abolfazl Rajaiyan and Soheil Moradi.
