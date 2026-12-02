# Vibrational Signals Dataset

## Dataset Statistics

- **Total Files**: 7,000 CSV files
- **Total Size**: ~15 GB
- **Sampling**: 20,000 samples per file
- **File Format**: CSV (Comma-Separated Values)

## Directory Structure

```
Vibrational Signals Dataset/
├── C1_v-belt/                                    (3 states × 100 files)
├── C2_v-belt_chain-drive/                        (5 states × 100 files)
├── C3_v-belt_25-gear/                            (9 states × 100 files)
├── C4_v-belt_50-gear/                            (9 states × 100 files)
├── C5_v-belt_25-gear_chain-drive/                (11 states × 100 files)
├── C6_v-belt_50-gear_chain-drive/                (11 states × 100 files)
├── C7_v-belt_25-gear_chain-drive_turbine/        (11 states × 100 files)
└── C8_v-belt_50-gear_chain-drive_turbine/        (11 states × 100 files)
```

### Hierarchy

1. **Configuration Folders (8 total)**: Represent different mechanical system configurations
2. **State Subfolders (70 total)**: Represent specific operational states (healthy or various fault types)
3. **CSV Files (100 per state)**: Individual measurement files

## System Configurations

The dataset includes 8 different mechanical system configurations, each with increasing complexity:

### C1: V-Belt Only
- **Components**: Single v-belt drive
- **Sensors**: 1 accelerometer (3-axis)
- **Data Columns**: `x1, y1, z1`
- **States**: 3

### C2: V-Belt + Chain Drive
- **Components**: V-belt drive with chain drive
- **Sensors**: 2 accelerometers (3-axis each)
- **Data Columns**: `x1, y1, z1, x2, y2, z2`
- **States**: 5

### C3: V-Belt + Gear System with 25-Tooth Driving Gear
- **Components**: V-belt drive with 25-tooth driving gear and 50-tooth driven gear
- **Sensors**: 2 accelerometers (3-axis each)
- **Data Columns**: `x1, y1, z1, x2, y2, z2`
- **States**: 9

### C4: V-Belt + Gear System with 50-Tooth Gear Driving Gear
- **Components**: V-belt drive with 50-tooth driving gear and 25-tooth driven gear
- **Sensors**: 2 accelerometers (3-axis each)
- **Data Columns**: `x1, y1, z1, x2, y2, z2`
- **States**: 9

### C5: V-Belt + Gear System with 25-Tooth Gear Driving Gear + Chain Drive
- **Components**: V-belt, 25-tooth gear system, and chain drive
- **Sensors**: 3 accelerometers (3-axis each)
- **Data Columns**: `x1, y1, z1, x2, y2, z2, x3, y3, z3`
- **States**: 11

### C6: V-Belt + Gear System with 50-Tooth Gear Driving Gear + Chain Drive
- **Components**: V-belt, 50-tooth gear system, and chain drive
- **Sensors**: 3 accelerometers (3-axis each)
- **Data Columns**: `x1, y1, z1, x2, y2, z2, x3, y3, z3`
- **States**: 11

### C7: V-Belt + Gear System with 25-Tooth Gear Driving Gear + Chain Drive + Turbine
- **Components**: Full system with 25-tooth gear configuration and turbine
- **Sensors**: 4 accelerometers (3-axis each)
- **Data Columns**: `x1, y1, z1, x2, y2, z2, x3, y3, z3, x4, y4, z4`
- **States**: 11

### C8: V-Belt + Gear System with 50-Tooth Gear Driving Gear + Chain Drive + Turbine
- **Components**: Full system with 50-tooth gear configuration and turbine
- **Sensors**: 4 accelerometers (3-axis each)
- **Data Columns**: `x1, y1, z1, x2, y2, z2, x3, y3, z3, x4, y4, z4`
- **File Size**: ~3.02 MB per file
- **States**: 11

## Fault Conditions

The dataset includes measurements from various fault conditions across different components:

### All configurations
- **healthy**: Normal operating condition

### V-Belt Faults
- **v-belt_torn-piece**: V-belt with torn section
- **v-belt_underside-cracked**: V-belt with cracks on underside

### Gear Faults
- **25-gear-driving_missing-tooth**: Driving gear (25 teeth) with missing tooth
- **25-gear-driving_root-crack**: Driving gear (25 teeth) with root crack
- **25-gear-driving_tooth-crack**: Driving gear (25 teeth) with tooth crack
- **25-gear-driven_missing-tooth**: Driven gear (25 teeth) with missing tooth
- **25-gear-driven_root-crack**: Driven gear (25 teeth) with root crack
- **25-gear-driven_scuffing**: Driven gear (25 teeth) with surface scuffing
- **50-gear-driving_missing-tooth**: Driving gear (50 teeth) with missing tooth
- **50-gear-driving_root-crack**: Driving gear (50 teeth) with root crack
- **50-gear-driving_tooth-crack**: Driving gear (50 teeth) with tooth crack
- **50-gear-driven_missing-tooth**: Driven gear (50 teeth) with missing tooth
- **50-gear-driven_root-crack**: Driven gear (50 teeth) with root crack
- **50-gear-driven_scuffing**: Driven gear (50 teeth) with surface scuffing

### Chain Drive Faults
- **chain-drive_broken-link**: Chain drive with broken link
- **chain-drive_tight-link**: Chain drive with excessively tight link

## Data Format

### CSV Structure

Each CSV file contains accelerometer measurements with the following structure:

```csv
x1,y1,z1
0.0061815,0.059241,1.1381019
0.0917046,-0.0276744,1.113216
0.0917280,-0.0289848,1.0949796
...
```

### Column Naming Convention

- **x#, y#, z#**: Three-axis accelerometer data (where # is the sensor number)
  - `x`: X-axis acceleration
  - `y`: Y-axis acceleration
  - `z`: Z-axis acceleration
  - Sensor numbering increases with position along the drivetrain

## Version History

- **Version 1.0**: Initial release with 7,000 files across 8 configurations and 70 conditions

---

**Last Updated**: January 2026