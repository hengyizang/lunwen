# Dataset: A Vibration Dataset for Fault Diagnosis of Three-Phase 
# Induction Motors Under PLC-Controlled Variable Speed Conditions

## Description
Brief description of the dataset...

## Dataset Structure
LOAD_5KG/
  10HZ/
    NORMAL CASE.csv
    LOOSE.csv
    HORIZONTAL MIS 3MM.csv
    HORIZONTAL MIS 5MM.csv
    VERTICAL MIS 3MM.csv
    VERTICAL MIS 5MM.csv
  20HZ/ ...
  30HZ/ ...
  40HZ/ ...
  50HZ/ ...

NO_LOAD/
  (same structure)

## Column Description
- X1: Acceleration X-axis, Sensor 1 (bearing housing), unit: g
- Y1: Acceleration Y-axis, Sensor 1 (bearing housing), unit: g
- Z1: Acceleration Z-axis, Sensor 1 (bearing housing), unit: g
- X2: Acceleration X-axis, Sensor 2 (motor frame), unit: g
- Y2: Acceleration Y-axis, Sensor 2 (motor frame), unit: g
- Z2: Acceleration Z-axis, Sensor 2 (motor frame), unit: g
- Label: Fault condition (0=Normal, 1=Loose, 2=Hor_Mis_3mm, 
         3=Hor_Mis_5mm, 4=Ver_Mis_3mm, 5=Ver_Mis_5mm)

## Label Encoding
0: Normal
1: Loose
2: Horizontal Misalignment 3mm
3: Horizontal Misalignment 5mm
4: Vertical Misalignment 3mm
5: Vertical Misalignment 5mm

## Equipment
- Motor: MinhMotor 3-phase induction motor, 0.8kW
- PLC: Siemens S7-1500
- VFD: INVT GD20-1R5G-S2
- Accelerometer: ADXL355 (x2)
- DAQ: Teensy 4.1
- Sampling rate: 4000 Hz
- Recording duration: 10 seconds per file

## Operating Conditions
- speeds: 10, 20, 30, 40, 50 Hz
- Load conditions: 5kg load / No load

