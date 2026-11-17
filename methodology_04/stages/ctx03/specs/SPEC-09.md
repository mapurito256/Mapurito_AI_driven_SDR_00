# SPEC-09 — Spectral estimator and channel power over 256 kHz
Kind: algorithm · Class: spectral-estimator · Status: done
Depends on: SPEC-08 (consumes the I/Q captures, their sample rate, dwell and loss flags) · Ctx 02 refs: DEC-15, CMP-08

## 1. What this module must satisfy
- LIM-08 (rf-environment): necessary bandwidth of a stereophonic FM emission <= 256 kHz (techo, declarado) — cita "La anchura de banda necesaria máxima para la clase de emisión dada es: Señales Estereofónicas: 256 kHz." [SRC-01]
- REQ-09 (funcional): "The system shall record, for each channel in each full-band scan, a calibrated received channel power in dBm at the receiver reference plane." —   
  - AC-09: metric "share of channel-scan records carrying a calibrated power in dBm at the receiver reference plane"; >= 100 %; method inspection; condition "saved screening reports; integration bandwidth as in REQ-69"
- REQ-50 (no-funcional): "By default, the system shall map spectral content to channel frequency with an error of at most 5 kHz at 100 MHz." — <= 5 kHz
  - AC-50: metric "channel-mapping error plus the expanded uncertainty of the source frequency"; <= 5 kHz; method test; condition "continuous-wave tones at the centre of at least five channels, including the lowest and the highest, with at least one channel for each capture; default configuration"
- REQ-56 (funcional): "The system shall record, per device, the state of its frequency reference and any correction needed to preserve the mapping of spectrum to channel frequency." —   
  - AC-56: metric "share of devices with a recorded frequency-reference state"; >= 100 %; method inspection; condition "device records"
- REQ-69 (funcional): "The system shall integrate the received power of each channel over a bandwidth of 256 kHz." — = 256 kHz
  - AC-69: metric "integration bandwidth used for the channel power"; >= 256 kHz; method inspection; condition "configuration record of the calibration and of each scan"
- CMP-08 "Spectral estimation and channel power" (software, Ctx 02): turn I/Q into a power spectrum and integrated channel power, map spectrum to channel frequency; characteristics: turn I/Q into a power spectrum and integrated channel power, map spectrum to channel frequency; closure criterion: "Parameters, schema and tests are specified in Ctx 03."
- OP-07 (open): Stock crystal tolerance (LIM-05) is not its drift over temperature up to 40 degC; the channel-mapping error REQ-50 must be shown with that drift and REQ-56 requires the frequency-reference state to be recorded
- OP-09 (open): Channel spacing 100 kHz against 256 kHz integration bandwidth: neighbouring integration windows overlap (Ctx 01 warning kept); the effect on adjacent-channel power and on the 10 dB Free margin must be handled in the estimator and detector

## 2. Inputs, outputs and boundaries
- Inputs: SCH-05 `capture_block` (3 per scan) and SCH-06 `acquisition_counters` of SPEC-08 (signed 8-bit I/Q at 10 Msps, 39 frames per block, gains, flags); SCH-09 `estimator_control` (frequency correction, defined here, produced by the calibration manager of SPEC-10); the mapping error limit of SCH-02 (SPEC-06).
- Outputs: SCH-07 `channel_power_scan` (199 channel entries per scan: uncalibrated power in dBFS over 105 bins, flags) and SCH-08 `spectrum_snapshot` (819 points per step, uncalibrated), both to the calibration manager CMP-09 (SPEC-10), which applies the calibration offset.
- What this module does not do: it does not apply the amplitude calibration or give a value in dBm (SPEC-10), decide occupancy or estimate a noise floor (SPEC-12), or build records (SPEC-14); it does not measure the frequency offset of the SDR crystal itself (it provides the tone-frequency estimate that SPEC-10 and SPEC-11 use); it does not use the filter-bank or the single-channel tuning families (Ctx 02 DEC-15 chose the averaged FFT, S1).

## 3. Method
Family (Ctx 02 DEC-15): averaged FFT power spectrum (periodogram family, S1); channel power by integrating over the channel bandwidth.

Data in. x[n] = (I[n] + j Q[n]) / 128 (PAR-71), n = 0 to L-1 with L = 39 x 131072 = 5,111,808 samples per capture; levels in dBFS (full-scale unit). The mean of the capture is subtracted from I and from Q (DC offset of the zero-IF receiver).

Segments and window. N = PAR-53 = 4096, hop H = PAR-56 = 2048 (overlap PAR-55 = 0.5), segments per capture M = PAR-57 = floor((L - N) / H) + 1 = 2495. Window (PAR-54): w[n] = 0.5 (1 - cos(2 pi n / N)), n = 0 to N-1. Window candidates: rectangular, Hann, 4-term Blackman-Harris (details in PAR-54); Hann chosen.

Power per segment and bin. X_m[k] = sum over n of x[mH + n] w[n] exp(-j 2 pi k n / N); P_m[k] = |X_m[k]|^2 / (N x sum(w^2)) with sum(w^2) = 3N/8 = 1536, so the sum of P over all bins equals the mean power of the segment (Parseval) and a tone of power A^2 puts A^2 in the main lobe. Averaged spectrum: Pbar[k] = (1/M) sum over m of P_m[k]. Bin spacing PAR-58 = 10e6 / 4096 = 2441.40625 Hz; bin k (after centring on DC) has offset (k - 2048) x 2441.40625 Hz from the LO.

DC treatment. The bins at offsets -3 to +3 (PAR-62) are replaced by the mean of Pbar at offsets +4 to +6 and -6 to -4 (PAR-63). Channels whose window contains a replaced bin are `dc_adjacent`: channels 22 and 23 (step 1, LO 90.25 MHz), 77 and 78 (step 2, 97.75 MHz), 172 and 173 (step 3, 105.25 MHz); they carry the extra uncertainty PAR-64 = 0.5 dB.

Channel power (REQ-09, REQ-69). For channel k, nominal centre f_k = 88.1 + 0.1 (k - 1) MHz measured in step s (SPEC-08 map: channels 1 to 60 in step 1, 61 to 135 in step 2, 136 to 199 in step 3). The true LO frequency is f_true = f_LO x (1 + c x 1e-6), with c the correction in ppm from SCH-09 (0 when none). Window centre bin b = round((f_k - f_true) / 2441.40625); the channel power is Pch = sum over j = b-52 to b+52 of Pbar[j] (PAR-59 = 105 bins, offsets -52 to +52). Integration bandwidth PAR-60 = 105 x 2441.40625 = 256,347 Hz >= 256 kHz (REQ-69, LIM-08, AC-69); it is recorded in every scan. Output power_dbfs = 10 log10(Pch); null when Pch is 0 or not finite (ERR-14).

Overlap of neighbouring windows (OP-09). Channels are 100 kHz apart and the window is 256.347 kHz wide, so two adjacent windows share 156.347 kHz = 64 bins (61 % of each window). Consequently the power of one occupied channel enters the integrated power of its neighbours; this module reports the raw integrated power as defined; SPEC-12 handles the effect on adjacent vacant channels.

Frequency mapping (REQ-50, REQ-56, AC-50). Error of mapping spectral content to a channel frequency at 100 MHz = rounding of the window centre to a bin (PAR-67 = 1.2207 kHz) + frequency estimate error bound (PAR-65 = 0.244 kHz, parabolic interpolation on the log of three bins: delta = 0.5 (a - c) / (a - 2b + c) bins with a, b, c the log powers of bins k0-1, k0, k0+1, tone frequency = f_bin(k0) + delta x 2441.40625 Hz) + crystal tolerance (PAR-66 = 2.0 kHz = 20 ppm x 100 MHz, LIM-05) = PAR-68 = 3.4648 kHz, 30.7 % below 5 kHz; at 107.9 MHz the crystal term is 2.158 kHz and the bound 3.6228 kHz. The correction c (SCH-09, measured by SPEC-10 against the reference tone, re-measured by SPEC-11) is applied by moving the window, not by retuning. The bound is computed per channel at every scan and compared with the user limit of SPEC-06; above it ERR-16 flags the channel records. The frequency reference state and the correction are recorded per device (REQ-56): `frequency_reference_state` of SCH-09.

Statistical uncertainty. For a noise-like signal the relative standard deviation of Pch is 1 / sqrt(M_eff x B_eff) with M_eff >= 2495/2 and B_eff = 105/1.5; PAR-70 = 0.015 dB (derived).

Edges. A retune-failed or empty block gives no_data (ERR-13). A flagged scan (SCH-06) is still processed; its channels carry `scan_flagged` and SPEC-10 withholds the calibrated value. The first sample after the settle time is used (SPEC-08 discards the settle interval), so there is no start-up transient inside a capture. Processing runs after the capture of each scan; the three blocks (30.7 MB) are held until processed, and a backlog of more than one scan is never kept (ERR-15).

Spectrum for the web view (REQ-42). The averaged spectrum of the usable band (3276 bins of 8 MHz) is grouped by 4 bins into 819 points per step (9765.625 Hz), in dBFS; SPEC-10 turns it into dBm.

Per-segment operation count (PRC-04 step 3): window 2 x 4096 = 8192; transform 5 x N log2 N = 5 x 4096 x 12 = 245,760; power |X|^2 3 x 4096 = 12,288; accumulate 4096; total 270,336 flop. Per scan: 3 x 2495 x 270,336 = 2.0234 Gflop; with the time allocation PAR-69 = 2.5 s the demand is 0.809 Gflop/s (RB-14, `unverified`: no throughput is cited for the board).

### Items of this module
- **PRC-04 estimate_channel_power** (software) — turn the three capture blocks of a scan into the integrated power of each of the 199 channels and a decimated spectrum. Trigger: each scan, when the three blocks of SCH-05 and the counters SCH-06 of the scan are available. Duration: 2.5 s. Acceptance: none: a pure computation; results checked by the vector tests of the test spec. Outputs: SCH-07, SCH-08. Failure exits: ERR-13, ERR-14, ERR-15, ERR-16. Reproducibility: n/a: not site-dependent.
  1. for each block check retune_failed and frames; an empty or retune-failed block sets no_data for its channels and ends the steps for that block [pars: PAR-38] — expected: no_data set or processing continues
  2. convert each sample to complex float x = (I + jQ) / 128 and subtract the mean of the capture from I and from Q [pars: PAR-71] — expected: zero-mean complex samples
  3. for segment m = 0 to 2494 take 4096 samples starting at m x 2048, multiply by the Hann window w[n] = 0.5 (1 - cos(2 pi n / 4096)), compute the 4096-point transform X[k] and the power P[k] = |X[k]|^2 / (4096 x sum(w^2)) with sum(w^2) = 1536 [pars: PAR-53, PAR-54, PAR-55, PAR-56, PAR-57] — expected: 2495 power spectra
  4. average the 2495 spectra bin by bin [pars: PAR-57] — expected: one averaged power spectrum per step
  5. replace the bins at offsets -3 to +3 from DC by the mean of the bins at offsets 4 to 6 and -6 to -4 [pars: PAR-62, PAR-63] — expected: DC spike suppressed
  6. compute the true LO frequency f_true = f_nominal x (1 + c x 1e-6) with c from SCH-09; for each channel of the step find b = round((f_channel - f_true) / 2441.40625) and sum the averaged power over bins b-52 to b+52 [pars: PAR-58, PAR-59] — expected: linear channel power with 105 bins
  7. convert to dBFS: power_dbfs = 10 log10(sum); set null when the sum is 0 or not finite [pars: PAR-71] — expected: power_dbfs or invalid (ERR-14)
  8. set dc_adjacent for channels whose window contains a replaced bin and compute mapping_error_bound = PAR-67 + PAR-65 + PAR-66 x f / 100 MHz, compare with the limit of SPEC-06 [pars: PAR-62, PAR-65, PAR-66, PAR-67, PAR-68] — expected: flags set
  9. average groups of 4 bins of the usable band into 819 points per step and publish SCH-07 and SCH-08 to CMP-09 [pars: PAR-58] — expected: SCH-07 and SCH-08 published
- **SCH-07 channel_power_scan** v1.0 (CMP-08 to CMP-09); format: JSON object per scan, UTF-8, header plus an array of 199 channel entries ordered by channel; compat: Minor: add an optional field. Major: change the unit, the dB reference, the channel order or the meaning of a field.; limits: at most 199 channel entries; about 40 KB per scan; 1 per scan period; retention: n/a
  | field | type | unit | range | required | meaning |
  |---|---|---|---|---|---|
  | scan_id | int64 | count | as SCH-05 | true | scan counter |
  | scan_start_utc_us | int64 | us | as SCH-01 | true | UTC stamp of the scan start copied from SCH-05 |
  | scan_start_sync_state | enum | none | synced | unsynced | stepped | true | copied from SCH-05 |
  | gains | object | dB | rf_amp_db 0 to 14, lna_db 0 to 40, baseband_db 0 to 40 | true | gain state of the scan, copied from SCH-05 |
  | bin_spacing_hz | float64 | Hz | 2441.40625 | true | PAR-58 |
  | integration_bandwidth_hz | float64 | Hz | 256347 | true | PAR-60, recorded with every scan (AC-69) |
  | window | string | none | Hann | true | PAR-54 |
  | fft_length | int | count | 4096 | true | PAR-53 |
  | segments | int | count | 2495 per step | true | PAR-57 |
  | frequency_correction_ppm | float | ppm | -100 to 100 | true | correction applied from SCH-09; 0 when none |
  | channels[].channel | int | none | 1 to 199 | true | channel number |
  | channels[].step | int | none | 1 to 3 | true | step in which the channel was measured |
  | channels[].power_dbfs | float | dBFS | -140 to 3, null when no_data or invalid | true | uncalibrated channel power over the 105 bins, dB relative to full scale (sample scale PAR-71) |
  | channels[].bins_used | int | count | 98 to 105 | true | bins summed after the DC mask replacement (105 normally) |
  | channels[].dc_adjacent | bool | none | true for channels 22, 23, 77, 78, 172, 173 when the DC bins fall in the window | true | window contains the replaced DC bins; uncertainty PAR-64 applies |
  | channels[].no_data | bool | none | true when the step was not measured or the block is empty | true | no power computed |
  | channels[].clipped | bool | none | copied from SCH-05 of the step | true | capture clipped |
  | channels[].scan_flagged | bool | none | copied from SCH-06 records_flag_scan | true | overflow or dropped frame in the scan |
  | channels[].mapping_error_bound_khz | float | kHz | 0 to 20 | true | PAR-67 + PAR-65 + PAR-66 x f / 100 MHz at the channel frequency |
  | channels[].mapping_limit_exceeded | bool | none | true when the bound exceeds the limit of SPEC-06 | true | mapping error bound above the configured limit |
- **SCH-08 spectrum_snapshot** v1.0 (CMP-08 to CMP-09); format: JSON object per scan: header and three arrays of 819 float32 values, UTF-8; compat: Minor: add an optional field. Major: change point spacing, unit or order.; limits: 3 x 819 x 4 B = 9828 B of values per scan; retention: n/a
  | field | type | unit | range | required | meaning |
  |---|---|---|---|---|---|
  | scan_id | int64 | count | as SCH-05 | true | scan counter |
  | steps[].step | int | none | 1 to 3 | true | step |
  | steps[].first_frequency_hz | float64 | Hz | 86250000 to 105250000 minus 4 MHz | true | frequency of the first point: step centre - 4 MHz (usable band lower edge) |
  | steps[].point_spacing_hz | float64 | Hz | 9765.625 | true | 4 bins averaged: 4 x 2441.40625 Hz |
  | steps[].points_dbfs | array of float32 | dBFS | 819 values, -140 to 3 | true | uncalibrated averaged power per point, power of 4 bins summed and referred to a 9765.625 Hz width |
- **SCH-09 estimator_control** v1.0 (CMP-09 to CMP-08); format: JSON object, UTF-8, sent at start-up and at every change of the calibration record; compat: Minor: add an optional field. Major: change the sign convention or the unit.; limits: at most 256 bytes; on change only; retention: n/a
  | field | type | unit | range | required | meaning |
  |---|---|---|---|---|---|
  | frequency_correction_ppm | float | ppm | -100 to 100 | true | relative frequency error of the SDR reference found at calibration or verification (positive: actual frequency higher than nominal); 0 when none (REQ-56) |
  | frequency_reference_state | enum | none | stock_uncorrected | stock_corrected | out_of_limit | true | state of the frequency reference of the device (REQ-56, AC-56) |
  | calibration_record_id | string | none | 0 to 64 bytes | true | identifier of the calibration record that holds the correction |

## 4. Parameters
| PAR | Name | Value | Unit | Range | Provenance | Critical | Rationale and sensitivity |
|---|---|---|---|---|---|---|---|
| PAR-53 | fft_length | 4096 | count | 2048 to 8192 count | propuesto | true | Candidates by parameter-rules: 2048 (bin 4.88 kHz: mapping bound 2.44 + 0.49 + 2.0 = 4.93 kHz, 1.4 % margin to 5 kHz), 4096 (bin 2.44 kHz: 3.46 kHz, 30.7 % margin), 8192 (bin 1.22 kHz: 0.61 + 0.12 + 2.0 = 2.73 kHz, 45 % margin, +8 % operations per sample). 4096 is the cheapest that meets AC-50 with a margin of about 30 %. Sensitivity: 2048 leaves a 1.4 % mapping margin; 8192 raises compute by 8 % for a better margin. (serves REQ-50, REQ-69, REQ-09; hw_check RB-14) |
| PAR-54 | window_family | Hann | dimensionless | Hann to Hann dimensionless | propuesto | true | w[n] = 0.5 (1 - cos(2 pi n / N)), n = 0..N-1. Candidates: rectangular (leakage from strong neighbouring FM carriers, ENV-06, spreads over many bins), Hann (ENBW 1.5 bins, side lobes fall quickly, the noise-equivalent width is closed-form), 4-term Blackman-Harris (ENBW about 2 bins, lower side lobes, wider main lobe, no gain with an 8-bit converter whose own noise floor is far above the side lobes). Sensitivity: A rectangular window raises leakage into vacant channels beside strong ones; a wider window blurs the 100 kHz channel boundary. (serves REQ-09, REQ-69; hw_check n/a: a window shape) |
| PAR-55 | segment_overlap | 0.5 | dimensionless | 0.5 to 0.75 dimensionless | propuesto | false | 50 % overlap with a Hann window uses every sample twice with similar weight and is the cheapest overlap that avoids the loss of data at the window edges. Sensitivity: 75 % doubles the segments and the compute for a small variance gain; 0 % wastes the samples at the Hann edges. (serves REQ-09; hw_check RB-14) |
| PAR-56 | hop_size | 2048 | count | 2048 to 2048 count | derivado: PAR-53 x (1 - PAR-55) = 4096 x 0.5 = 2048 samples | false | Samples between the starts of two segments. Sensitivity: Follows PAR-53 and PAR-55. (serves REQ-09; hw_check RB-14) |
| PAR-57 | segments_per_capture | 2495 | count | 2495 to 2495 count | derivado: capture 39 x 131072 = 5111808 samples; floor((5111808 - 4096) / 2048) + 1 = 2494 + 1 = 2495 | false | Number of segments averaged for one capture (the averaging count). Sensitivity: Follows PAR-38 of SPEC-08. (serves REQ-09; hw_check RB-14) |
| PAR-58 | bin_spacing | 2441.40625 | Hz | 2441.40625 to 2441.40625 Hz | derivado: PAR-25 / PAR-53 = 10e6 / 4096 = 2441.40625 Hz | false | Frequency spacing of the transform bins. Sensitivity: Follows PAR-25 and PAR-53. (serves REQ-50, REQ-69; hw_check n/a: derived width) |
| PAR-59 | integration_bins | 105 | count | 105 to 105 count | derivado: round(256000 Hz / 2441.40625 Hz) = round(104.86) = 105, odd so the window is symmetric about a centre bin; 105 x 2441.40625 = 256347 Hz >= 256000 Hz | true | Bins summed for one channel: the bins with centres within 128 kHz of the channel centre, offsets -52 to +52 bins; 105 bins cover at least 256 kHz. Sensitivity: 104 bins would cover 253.9 kHz, below the 256 kHz of REQ-69 and AC-69. (serves REQ-69, LIM-08; hw_check n/a: a bin count) |
| PAR-60 | integration_bandwidth | 256.347 | kHz | 256 to 260 kHz | derivado: PAR-59 x PAR-58 = 105 x 2441.40625 Hz = 256347 Hz = 256.347 kHz >= 256 kHz | true | Bandwidth over which the channel power is integrated (REQ-69): equals the number of bins times the bin spacing; at least the 256 kHz necessary bandwidth of a stereophonic FM emission (LIM-08). Sensitivity: Below 256 kHz AC-69 fails; above it the window of neighbouring channels overlaps more. (serves REQ-69, LIM-08; hw_check n/a: derived width) |
| PAR-61 | hann_equivalent_noise_bandwidth | 1.5 | dimensionless | 1.5 to 1.5 dimensionless | derivado: N x (3N/8) / (N/2)^2 = (3/8) / (1/4) = 1.5 | false | Noise-equivalent bandwidth of the Hann window in bins, used to normalise the power: sum(w) = N/2 and sum(w^2) = 3N/8 give ENBW = N x sum(w^2) / sum(w)^2 = 1.5 bins. Sensitivity: A different window changes this value and the normalisation 1 / (N x sum(w^2)). (serves REQ-09; hw_check n/a: a constant of the window) |
| PAR-62 | dc_mask_half_width | 3 | count | 2 to 6 count | propuesto | false | Bins removed on each side of the DC bin to suppress the zero-frequency spike of the SDR: the Hann main lobe is 2 bins wide on each side, so 3 bins cover it; 7 bins = 17.1 kHz of the 256 kHz window. Sensitivity: Fewer bins let the spike into the two affected channels; more bins remove real signal power. (serves REQ-09; hw_check n/a: a bin count) |
| PAR-63 | dc_interpolation_bins | 3 | count | 2 to 6 count | propuesto | false | The masked bins are replaced by the mean of the bins at offsets 4 to 6 on both sides (3 bins on each side). Sensitivity: A single bin on each side makes the replacement noisy; more bins reach into the signal skirt. (serves REQ-09; hw_check n/a: a bin count) |
| PAR-64 | dc_adjacent_uncertainty | 0.5 | dB | 0.2 to 2 dB | propuesto | false | Extra uncertainty written for the six channels whose window contains the masked bins (7 of 105 bins, 6.7 %, 0.29 dB if the replaced power were wrong by 100 %); 0.5 dB is the proposed bound. Sensitivity: A smaller value understates the error of the six channels; the calibration uncertainty budget of SPEC-10 adds it. (serves REQ-09, REQ-11; hw_check n/a: an uncertainty term) |
| PAR-65 | frequency_estimate_error_bound | 244.14 | Hz | 100 to 1220.7 Hz | propuesto | true | Error bound of the tone frequency found by parabolic interpolation on the logarithm of three bins: 0.1 bin = 244.14 Hz, an assumption verified with the synthetic tone vectors of the test spec. Sensitivity: At 0.5 bin (1220.7 Hz) the mapping bound rises to 4.44 kHz (still below 5 kHz). (serves REQ-50, REQ-56; hw_check n/a: an error bound) |
| PAR-66 | frequency_reference_tolerance_100mhz | 2.0 | kHz | 2.0 to 2.0 kHz | derivado: 20e-6 x 100e6 Hz = 2000 Hz = 2.0 kHz (LIM-05 'roughly ± 20 ppm') | true | Largest frequency error of the stock crystal at 100 MHz: the relative tolerance of LIM-05 (20 ppm) times 100 MHz. The temperature drift up to 40 degC beyond the stated tolerance is not in a source (OP-07) and is bounded by the verification of SPEC-11, which flags an offset above the bound. Sensitivity: A drift beyond 20 ppm raises the mapping bound 0.1 kHz per ppm at 100 MHz. (serves REQ-50, REQ-56, LIM-05; hw_check n/a: a tolerance) |
| PAR-67 | mapping_rounding_error | 1.2207 | kHz | 1.2207 to 1.2207 kHz | derivado: PAR-58 / 2 = 2441.40625 / 2 = 1220.70 Hz = 1.2207 kHz | true | Half a bin: the channel window is centred on the nearest bin, so the window centre can be off the channel centre by up to half the bin spacing. Sensitivity: Follows PAR-58; at 2048 points it doubles. (serves REQ-50; hw_check n/a: a derived error) |
| PAR-68 | mapping_error_bound_100mhz | 3.4648 | kHz | 0 to 5 kHz | derivado: 1220.70 + 244.14 + 2000 = 3464.84 Hz = 3.4648 kHz | true | Worst-case channel-mapping error at 100 MHz: rounding PAR-67 + interpolation PAR-65 + crystal tolerance PAR-66 = 1.2207 + 0.2441 + 2.0 = 3.4648 kHz, which is 30.7 % below the 5 kHz of REQ-50; at 107.9 MHz the crystal term is 2.158 kHz and the bound 3.6228 kHz (27.5 % margin). The expanded uncertainty of the test source adds to it in AC-50. Sensitivity: At 5 kHz the margin is zero; the user limit of SPEC-06 (1 to 20 kHz) is compared with this bound at every scan. (serves REQ-50, REQ-75; hw_check n/a: a derived error) |
| PAR-69 | estimator_time_allocation | 2.5 | s | 1 to 2.9 s | propuesto | false | Time given to the estimator for the three captures of a scan, from the 4.1665 s left after the active captures with a 30 % margin (usable 2.9166 s); 2.5 s leaves 40 %. Sensitivity: Above 2.9 s the margin falls under 30 % and the other stages of the chain starve (SPEC-21). (serves REQ-01; hw_check RB-16) |
| PAR-70 | statistical_uncertainty_bound | 0.015 | dB | 0.015 to 0.015 dB | derivado: 1 / sqrt(1247 x 70) = 1 / sqrt(87290) = 0.003385; 10 log10(1 + 0.003385) = 0.01467 dB | false | Statistical uncertainty of a channel power for a noise-like signal: relative standard deviation 1 / sqrt(M_eff x B_eff) with M_eff at least 2495 / 2 = 1247 independent segments (50 % overlap) and B_eff = 105 / 1.5 = 70 independent bins gives 0.00338, i.e. 0.0147 dB, rounded up to 0.015 dB; it enters the uncertainty budget of SPEC-10. Sensitivity: Shorter dwell (fewer frames) raises it with the square root; it is negligible against the 3 dB of REQ-10. (serves REQ-09, REQ-11; hw_check n/a: an uncertainty term) |
| PAR-71 | sample_scale | 128 | count | 128 to 128 count | derivado: 2^(8-1) = 128 (LIM-04 8 bits) | false | Each I and Q code is divided by 128 so that full scale of the 8-bit converter (LIM-04, codes -128 to +127) is magnitude 1; levels are in dBFS (full-scale unit: power of a complex sample with I = 1, Q = 0 is 0 dBFS). Sensitivity: A different scale shifts every level by a constant that the calibration absorbs, but dBFS would change meaning. (serves REQ-09; hw_check n/a: a scale) |

## 5. Hardware and resource fit
| RB | Resource | Demand (operation written out) | Capacity (HW, SRC) | Margin | Verdict |
|---|---|---|---|---|---|
| RB-14 | compute (final) | operations per scan / time allocation = (3 captures x 2495 segments x 270336 flop) / 2.5 s = 0.809 Gflop/s | not cited Gflop/s (no throughput figure is cited for HW-02 (4 cores at 2.4 GHz only, SRC-03-01)) | n/a | unverified |
| RB-15 | memory (final) | three capture blocks held until processed + accumulators + spectra = 3 x 10223616 B + 3 x 4096 x 8 B + 3 x 819 x 4 B = 30.8 MB | 8000 MB (8 GB option of HW-02 (SRC-03-01)) | 99.6 % | fits |
| RB-16 | time (final) | estimator time allocation PAR-69 = 2.5 s | 4.1665 s (scan period PAR-40 6 s minus active capture time 1.8335 s (SPEC-08); with the 30 % time margin the usable part is 2.9166 s) | 40 % | fits |

## 6. Behaviour on errors
| ERR | Code | Condition | Response | Retries and limits | Final state |
|---|---|---|---|---|---|
| ERR-13 | E-EST-001 | a capture block is missing, empty or marked retune_failed | no power is computed for the channels of that step: power_dbfs null, no_data true; the other steps are processed | retries none; limit: per scan | estimator-partial (no_data channels) |
| ERR-14 | E-EST-002 | the integrated power of a channel is zero or not finite | power_dbfs null; the channel record carries no_data true | retries none; limit: per channel | estimator-partial (invalid channel) |
| ERR-15 | E-EST-003 | the estimator has not finished a scan within PAR-69 (2.5 s) of its blocks being available | flag the scan estimator_late in its health record; let the scan finish; if the next scan's blocks arrive before it finishes, discard the older unfinished scan (all its channels no_data) so no backlog above one scan builds up | retries none; limit: a backlog of more than 1 scan is never held | estimator-late (scan completed or discarded) |
| ERR-16 | E-EST-004 | the mapping error bound of a channel is larger than the mapping error limit of the site configuration (SPEC-06) | set mapping_limit_exceeded on the channel records; the power value is not withheld | retries none; limit: per scan | scan-flagged (mapping limit) |

## 7. Verification hooks
- AC-09 (every channel record carries calibrated power, inspection, shared with SPEC-10), AC-50 (mapping error plus source uncertainty <= 5 kHz, test with continuous-wave tones at the centre of at least five channels including the lowest and highest), AC-56 (frequency-reference state recorded, inspection), AC-69 (integration bandwidth >= 256 kHz, inspection of the scan header): defined in the test spec (SPEC-24).
- Vector tests (unit level): a synthetic tone of known frequency and power must give the programmed power within 0.05 dB and the frequency within 244 Hz; white noise of known variance must give the calculated channel power; a tone at a channel edge checks the 105-bin window; an all-zero block must give ERR-14.
- hardware-qualification: estimator time on three recorded captures at most 2.5 s on the board with all modules running (RB-14, closes OP-02 together with RB-03).

## 8. Worked check
- Bins: 10e6 / 4096 = 2441.40625 Hz; window bins 105 -> 256,347 Hz >= 256,000 Hz (AC-69 met, margin 0.14 %).
- Segments: (5,111,808 - 4096) / 2048 + 1 = 2494 + 1 = 2495.
- Mapping at 100 MHz: 1220.70 + 244.14 + 2000.00 = 3464.84 Hz <= 5000 Hz, margin 30.7 %; at 107.9 MHz: 1220.70 + 244.14 + 2158.00 = 3622.84 Hz, margin 27.5 %.
- Statistical: 1 / sqrt(1247 x 70) = 0.003385 -> 0.0147 dB <= 0.015 dB.
- Operations: 270,336 flop per segment x 7,485 segments = 2.0234 Gflop per scan; / 2.5 s = 0.809 Gflop/s.
- Time: 2.5 s of the 4.1665 s left after captures (RB-16): 40 % margin >= 30 %.
- Memory: 30.8 MB of 8000 MB (RB-15).
- Window overlap: 256.347 - 100 = 156.347 kHz shared by adjacent windows = 64 bins.

## 9. Decisions, provisional values and questions
- Critical values `propuesto`: PAR-53 (4096, by the candidate comparison in its rationale), PAR-54 (Hann), PAR-65 (0.1 bin, verified by the vector test). Derived: PAR-56 to PAR-61, PAR-66 to PAR-68, PAR-70, PAR-71.
- OP-07 (crystal drift against REQ-50) stays open: the bound uses LIM-05 as the tolerance; the drift over temperature to 40 degC is covered only by the verification of SPEC-11 that flags an offset above the bound.
- OP-09 (overlapping windows): the geometry is stated here; its effect on the 10 dB Free margin and on adjacent channels is handled in SPEC-12.
- Logged candidate for the V2 presentation: none beyond the values above; no choice trades something the person owns.

## 10. Digest (read by dependants)
- Published parameters: PAR-53 fft_length 4096; PAR-54 window Hann; PAR-56 hop 2048; PAR-57 segments 2495; PAR-58 bin spacing 2441.40625 Hz; PAR-59 integration bins 105; PAR-60 integration bandwidth 256.347 kHz; PAR-64 dc_adjacent uncertainty 0.5 dB; PAR-68 mapping error bound 3.4648 kHz at 100 MHz; PAR-69 estimator time 2.5 s; PAR-70 statistical uncertainty 0.015 dB; PAR-71 scale 128.
- Published schemas: SCH-07 channel_power_scan v1.0 (power in dBFS, full-scale unit); SCH-08 spectrum_snapshot v1.0; SCH-09 estimator_control v1.0 (to be produced by SPEC-10).
- Constraints the dependants must respect: powers are uncalibrated dBFS over a window of 105 bins; SPEC-10 must send SCH-09 with the correction in ppm (positive = actual frequency higher than nominal) and the frequency-reference state; adjacent channel windows share 64 of 105 bins; dc_adjacent channels are 22, 23, 77, 78, 172, 173 and carry 0.5 dB extra uncertainty; a flagged or clipped capture still gets a power value that must be withheld downstream; the statistical uncertainty is 0.015 dB and the tone frequency error bound is 244.14 Hz.
