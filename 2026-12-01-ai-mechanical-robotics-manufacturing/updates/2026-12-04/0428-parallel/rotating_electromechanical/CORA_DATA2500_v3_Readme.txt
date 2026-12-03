 
This file has been created on 01-08-2025 by Joan Valls Pérez.
 

GENERAL INFORMATION
------------------

1. Dataset title:
Rotating electromechanical system dataset for condition monitoring


2. Authorship:
	Name: Saucedo Dorantes, Juan José
	Institution: Universidad Autónoma de Querétaro
	Email: juan.saucedo@uaq.mx
	ORCID: 0000-0001-9026-6694

	Name: Delgado Prieto, Miguel
	Institution: Universitat Politècnica de Catalunya
	Email: miguel.delgado@upc.edu
	ORCID: 0000-0001-9282-838X

	Name: Valls Pérez, Joan
	Institution: Universitat Politècnica de Catalunya
	Email: joan.valls.perez@upc.edu
	ORCID: 0009-0000-3393-203X

	Name: Elvira Ortiz, David Alejandro
	Institution: Universidad Autónoma de Querétaro
	Email: david.elvira@uaq.mx
	ORCID: 0000-0002-0780-1498



DESCRIPTION
----------

1. Dataset language:
English


2. Abstract:
This dataset provides monitoring data from a rotating electromechanical system under controlled and faulty conditions. The system is equipped with heterogeneous sensors, including accelerometers, current and voltage transducers, and temperature sensors trough both continuous signal and thermal images, to capture its physical behavior across a range of stationary and non-stationary rotation’s speeds. Differents faults, and some of the even with different severities, were systematically introduced in components of the electromechanical drivetrain—such as misalignments, bearing defects, and mechanical looseness—to simulate degradation scenarios typically encountered in industrial settings. The resulting multivariate time series data are suitable for a variety of applications, including machine learning-based diagnostics, signal processing, and condition monitoring. The availability of multiple sensor modalities enables advanced techniques such as information fusion and multi-sensor data analysis. All experiments were carried out under variable speed conditions, introducing dynamic complexities that enhance the dataset’s realism and usefulness for robust algorithm development. Environmental factors such as noise and voltage fluctuations further increase the dataset's value for tasks involving uncertainty quantification and signal preprocessing. This paper describes the experimental setup, sensor placement, fault injection procedures, and data acquisition parameters in detail. 

3. Keywords: 
Electric motor
Gearbox
Diagnosis
Condition monitoring
Vibration
Stator current
Temperature

4. Date of data collection (single date or date range):
2015-01-01 - 2024-12-31 

5. Publication Date:
2025-09-02


6. Grant information:

	Grant Agency: Generalitat de Catalunya
	Grant Number: 2021 SGR 00392


7. Geographical location/s of data collection:
Latitude: 20.389102
Longitude: -99.971736
City: San Juan del Río
Region: Querétaro
Country: México


ACCESS INFORMATION
------------------------

1. Creative Commons License of the dataset:
CC-BY-4.0  


2. Dataset DOI:
doi:10.34810/data2500

3. Related publication:

Is Cited By: Saucedo-Dorantes, J. J., Delgado-Prieto, M., Valls Pérez, J., & Elvira-Ortiz, D. A. (2026). Rotating electromechanical system dataset for condition monitoring. Scientific Data, 13(1). doi 10.1038/s41597-026-07224-0 https://doi.org/10.1038/s41597-026-07224-0


VERSIONING AND PROVENANCE
---------------

1. Last modification date:
2026-11-02 


2. Were data derived from another source?:
No 


3. Additional related data not included in this dataset:
Not applicable


METHODOLOGICAL INFORMATION
-----------------------

1. Description of the methods used to collect and generate the data:
The experimental test bench is based on a modular electromechanical system designed to replicate typical industrial machinery configurations. 
A methodical procedure was applied to the electromechanical study system considered to perform several operations involving component replacement to introduce different failure conditions, for which experiments were conducted in the different speed regimes.

Experimental setup:
- Measurements are recorded using a variety of sensors for capturing vibration signals, electrical current, temperature and rotational speed.
- It consists of three main components: a three-phase induction motor (IM), a gearbox (GB), and a direct current (DC) generator. 

2. Data processing methods:
The dataset consists of collected raw data.

3. Software or instruments needed to interpret the data:
None

4. Information about instruments, calibration and standards:
Vibration sensor: LIS3L02AS4, tri-axial, bandwith 1.5 kHz, 3 kHz sampling frequency, manufactured by ST
Current sensor: L08P050D15, open loop, bandwith 35 kHz, 4 kHz sampling frequency, manufactured by Tamura
Temperature sensor: RTD DM-301, pt100, 1 kHz, 1 kHz sampling frequency, manufactured by LABFACILITY
Thermal camera: Flir GF320, thermal sensitivity  50 mK, range -20 ºC to 120 ºC, manufactured by Flir
Speed sensor: E40H6-100-3-N-5, max. frequency 300 kHz, resolution 100 P/R, 1/30 sampling frequency, manufactured by Autonics

5. Environmental or experimental conditions:
Temperatur is specified for each experiment in the "information_environmental_conditions.txt" file.


FILE OVERVIEW
----------------------

1. Explain the file naming conversion, if applicable:

For csv files the name encods the experiment conditions such as:

1. Operating condition
2. Rotational speed set point
3. Operating regime
4. Physical magnitude
5. Number of iteration

For instance, for the file named "H_F5_T_C1_1.CSV"
Operating condition: healthy
Rotational speed set point: 5 Hz
Operating regime: transient
Physical magnitude: stator current 1
Number of iteration: 1


2. File list:

	File name:   Readme.txt
	Description: This file
          
    File name:   sample_frequency_and_units.txt
	Description: Information about sampling frequency, the total duration of the signals and their units

    File name:   information_environmental_conditions.txt
	Description: File name, temperature specifications for each experiment   
	
	File name:   information_about_database_files.txt
	Description: File name, operating condition, speed set point, operating regime, magnitude and sample/iteraiton specifications for each file

	File name:   BD_F15_T_C1_1.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   BD_F15_T_C1_2.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   BD_F15_T_C1_3.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   BD_F15_T_C1_4.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   BD_F15_T_C1_5.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   BD_F15_T_C2_1.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   BD_F15_T_C2_2.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   BD_F15_T_C2_3.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   BD_F15_T_C2_4.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   BD_F15_T_C2_5.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   BD_F15_T_C3_1.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   BD_F15_T_C3_2.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   BD_F15_T_C3_3.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   BD_F15_T_C3_4.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   BD_F15_T_C3_5.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   BD_F15_T_RPM_1.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   BD_F15_T_RPM_2.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   BD_F15_T_RPM_3.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   BD_F15_T_RPM_4.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   BD_F15_T_RPM_5.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   BD_F15_T_Vx_1.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   BD_F15_T_Vx_2.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   BD_F15_T_Vx_3.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   BD_F15_T_Vx_4.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   BD_F15_T_Vx_5.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   BD_F15_T_Vy_1.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   BD_F15_T_Vy_2.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   BD_F15_T_Vy_3.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   BD_F15_T_Vy_4.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   BD_F15_T_Vy_5.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   BD_F15_T_Vz_1.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   BD_F15_T_Vz_2.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   BD_F15_T_Vz_3.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   BD_F15_T_Vz_4.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   BD_F15_T_Vz_5.csv
	Description: condition=bearing defect; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   BD_F50_T_C1_1.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   BD_F50_T_C1_2.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   BD_F50_T_C1_3.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   BD_F50_T_C1_4.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   BD_F50_T_C1_5.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   BD_F50_T_C2_1.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   BD_F50_T_C2_2.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   BD_F50_T_C2_3.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   BD_F50_T_C2_4.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   BD_F50_T_C2_5.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   BD_F50_T_C3_1.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   BD_F50_T_C3_2.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   BD_F50_T_C3_3.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   BD_F50_T_C3_4.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   BD_F50_T_C3_5.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   BD_F50_T_RPM_1.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   BD_F50_T_RPM_2.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   BD_F50_T_RPM_3.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   BD_F50_T_RPM_4.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   BD_F50_T_RPM_5.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   BD_F50_T_Vx_1.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   BD_F50_T_Vx_2.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   BD_F50_T_Vx_3.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   BD_F50_T_Vx_4.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   BD_F50_T_Vx_5.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   BD_F50_T_Vy_1.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   BD_F50_T_Vy_2.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   BD_F50_T_Vy_3.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   BD_F50_T_Vy_4.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   BD_F50_T_Vy_5.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   BD_F50_T_Vz_1.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   BD_F50_T_Vz_2.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   BD_F50_T_Vz_3.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   BD_F50_T_Vz_4.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   BD_F50_T_Vz_5.csv
	Description: condition=bearing defect; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   BD_F5_T_C1_1.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   BD_F5_T_C1_2.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   BD_F5_T_C1_3.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   BD_F5_T_C1_4.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   BD_F5_T_C1_5.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   BD_F5_T_C2_1.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   BD_F5_T_C2_2.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   BD_F5_T_C2_3.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   BD_F5_T_C2_4.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   BD_F5_T_C2_5.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   BD_F5_T_C3_1.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   BD_F5_T_C3_2.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   BD_F5_T_C3_3.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   BD_F5_T_C3_4.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   BD_F5_T_C3_5.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   BD_F5_T_RPM_1.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   BD_F5_T_RPM_2.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   BD_F5_T_RPM_3.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   BD_F5_T_RPM_4.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   BD_F5_T_RPM_5.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   BD_F5_T_Vx_1.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   BD_F5_T_Vx_2.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   BD_F5_T_Vx_3.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   BD_F5_T_Vx_4.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   BD_F5_T_Vx_5.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   BD_F5_T_Vy_1.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   BD_F5_T_Vy_2.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   BD_F5_T_Vy_3.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   BD_F5_T_Vy_4.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   BD_F5_T_Vy_5.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   BD_F5_T_Vz_1.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   BD_F5_T_Vz_2.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   BD_F5_T_Vz_3.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   BD_F5_T_Vz_4.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   BD_F5_T_Vz_5.csv
	Description: condition=bearing defect; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   BD_F60_T_C1_1.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   BD_F60_T_C1_2.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   BD_F60_T_C1_3.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   BD_F60_T_C1_4.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   BD_F60_T_C1_5.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   BD_F60_T_C2_1.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   BD_F60_T_C2_2.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   BD_F60_T_C2_3.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   BD_F60_T_C2_4.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   BD_F60_T_C2_5.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   BD_F60_T_C3_1.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   BD_F60_T_C3_2.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   BD_F60_T_C3_3.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   BD_F60_T_C3_4.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   BD_F60_T_C3_5.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   BD_F60_T_RPM_1.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   BD_F60_T_RPM_2.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   BD_F60_T_RPM_3.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   BD_F60_T_RPM_4.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   BD_F60_T_RPM_5.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   BD_F60_T_Vx_1.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   BD_F60_T_Vx_2.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   BD_F60_T_Vx_3.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   BD_F60_T_Vx_4.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   BD_F60_T_Vx_5.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   BD_F60_T_Vy_1.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   BD_F60_T_Vy_2.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   BD_F60_T_Vy_3.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   BD_F60_T_Vy_4.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   BD_F60_T_Vy_5.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   BD_F60_T_Vz_1.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   BD_F60_T_Vz_2.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   BD_F60_T_Vz_3.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   BD_F60_T_Vz_4.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   BD_F60_T_Vz_5.csv
	Description: condition=bearing defect; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   HB_F15_T_C1_1.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   HB_F15_T_C1_2.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   HB_F15_T_C1_3.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   HB_F15_T_C1_4.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   HB_F15_T_C1_5.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   HB_F15_T_C2_1.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   HB_F15_T_C2_2.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   HB_F15_T_C2_3.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   HB_F15_T_C2_4.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   HB_F15_T_C2_5.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   HB_F15_T_C3_1.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   HB_F15_T_C3_2.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   HB_F15_T_C3_3.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   HB_F15_T_C3_4.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   HB_F15_T_C3_5.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   HB_F15_T_RPM_1.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   HB_F15_T_RPM_2.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   HB_F15_T_RPM_3.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   HB_F15_T_RPM_4.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   HB_F15_T_RPM_5.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   HB_F15_T_Vx_1.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   HB_F15_T_Vx_2.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   HB_F15_T_Vx_3.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   HB_F15_T_Vx_4.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   HB_F15_T_Vx_5.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   HB_F15_T_Vy_1.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   HB_F15_T_Vy_2.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   HB_F15_T_Vy_3.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   HB_F15_T_Vy_4.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   HB_F15_T_Vy_5.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   HB_F15_T_Vz_1.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   HB_F15_T_Vz_2.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   HB_F15_T_Vz_3.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   HB_F15_T_Vz_4.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   HB_F15_T_Vz_5.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   HB_F50_T_C1_1.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   HB_F50_T_C1_2.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   HB_F50_T_C1_3.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   HB_F50_T_C1_4.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   HB_F50_T_C1_5.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   HB_F50_T_C2_1.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   HB_F50_T_C2_2.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   HB_F50_T_C2_3.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   HB_F50_T_C2_4.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   HB_F50_T_C2_5.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   HB_F50_T_C3_1.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   HB_F50_T_C3_2.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   HB_F50_T_C3_3.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   HB_F50_T_C3_4.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   HB_F50_T_C3_5.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   HB_F50_T_RPM_1.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   HB_F50_T_RPM_2.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   HB_F50_T_RPM_3.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   HB_F50_T_RPM_4.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   HB_F50_T_RPM_5.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   HB_F50_T_Vx_1.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   HB_F50_T_Vx_2.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   HB_F50_T_Vx_3.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   HB_F50_T_Vx_4.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   HB_F50_T_Vx_5.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   HB_F50_T_Vy_1.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   HB_F50_T_Vy_2.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   HB_F50_T_Vy_3.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   HB_F50_T_Vy_4.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   HB_F50_T_Vy_5.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   HB_F50_T_Vz_1.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   HB_F50_T_Vz_2.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   HB_F50_T_Vz_3.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   HB_F50_T_Vz_4.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   HB_F50_T_Vz_5.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   HB_F5_T_C1_1.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   HB_F5_T_C1_2.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   HB_F5_T_C1_3.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   HB_F5_T_C1_4.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   HB_F5_T_C1_5.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   HB_F5_T_C2_1.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   HB_F5_T_C2_2.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   HB_F5_T_C2_3.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   HB_F5_T_C2_4.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   HB_F5_T_C2_5.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   HB_F5_T_C3_1.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   HB_F5_T_C3_2.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   HB_F5_T_C3_3.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   HB_F5_T_C3_4.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   HB_F5_T_C3_5.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   HB_F5_T_RPM_1.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   HB_F5_T_RPM_2.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   HB_F5_T_RPM_3.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   HB_F5_T_RPM_4.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   HB_F5_T_RPM_5.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   HB_F5_T_Vx_1.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   HB_F5_T_Vx_2.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   HB_F5_T_Vx_3.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   HB_F5_T_Vx_4.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   HB_F5_T_Vx_5.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   HB_F5_T_Vy_1.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   HB_F5_T_Vy_2.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   HB_F5_T_Vy_3.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   HB_F5_T_Vy_4.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   HB_F5_T_Vy_5.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   HB_F5_T_Vz_1.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   HB_F5_T_Vz_2.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   HB_F5_T_Vz_3.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   HB_F5_T_Vz_4.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   HB_F5_T_Vz_5.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   HB_F60_T_C1_1.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   HB_F60_T_C1_2.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   HB_F60_T_C1_3.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   HB_F60_T_C1_4.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   HB_F60_T_C1_5.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   HB_F60_T_C2_1.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   HB_F60_T_C2_2.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   HB_F60_T_C2_3.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   HB_F60_T_C2_4.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   HB_F60_T_C2_5.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   HB_F60_T_C3_1.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   HB_F60_T_C3_2.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   HB_F60_T_C3_3.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   HB_F60_T_C3_4.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   HB_F60_T_C3_5.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   HB_F60_T_RPM_1.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   HB_F60_T_RPM_2.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   HB_F60_T_RPM_3.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   HB_F60_T_RPM_4.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   HB_F60_T_RPM_5.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   HB_F60_T_Vx_1.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   HB_F60_T_Vx_2.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   HB_F60_T_Vx_3.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   HB_F60_T_Vx_4.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   HB_F60_T_Vx_5.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   HB_F60_T_Vy_1.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   HB_F60_T_Vy_2.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   HB_F60_T_Vy_3.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   HB_F60_T_Vy_4.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   HB_F60_T_Vy_5.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   HB_F60_T_Vz_1.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   HB_F60_T_Vz_2.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   HB_F60_T_Vz_3.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   HB_F60_T_Vz_4.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   HB_F60_T_Vz_5.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   H_F15_T_C1_1.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   H_F15_T_C1_2.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   H_F15_T_C1_3.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   H_F15_T_C1_4.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   H_F15_T_C1_5.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   H_F15_T_C2_1.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   H_F15_T_C2_2.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   H_F15_T_C2_3.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   H_F15_T_C2_4.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   H_F15_T_C2_5.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   H_F15_T_C3_1.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   H_F15_T_C3_2.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   H_F15_T_C3_3.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   H_F15_T_C3_4.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   H_F15_T_C3_5.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   H_F15_T_RPM_1.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   H_F15_T_RPM_2.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   H_F15_T_RPM_3.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   H_F15_T_RPM_4.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   H_F15_T_RPM_5.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   H_F15_T_Vx_1.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   H_F15_T_Vx_2.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   H_F15_T_Vx_3.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   H_F15_T_Vx_4.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   H_F15_T_Vx_5.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   H_F15_T_Vy_1.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   H_F15_T_Vy_2.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   H_F15_T_Vy_3.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   H_F15_T_Vy_4.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   H_F15_T_Vy_5.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   H_F15_T_Vz_1.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   H_F15_T_Vz_2.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   H_F15_T_Vz_3.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   H_F15_T_Vz_4.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   H_F15_T_Vz_5.csv
	Description: condition=healthy; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   H_F50_T_C1_1.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   H_F50_T_C1_2.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   H_F50_T_C1_3.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   H_F50_T_C1_4.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   H_F50_T_C1_5.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   H_F50_T_C2_1.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   H_F50_T_C2_2.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   H_F50_T_C2_3.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   H_F50_T_C2_4.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   H_F50_T_C2_5.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   H_F50_T_C3_1.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   H_F50_T_C3_2.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   H_F50_T_C3_3.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   H_F50_T_C3_4.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   H_F50_T_C3_5.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   H_F50_T_RPM_1.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   H_F50_T_RPM_2.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   H_F50_T_RPM_3.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   H_F50_T_RPM_4.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   H_F50_T_RPM_5.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   H_F50_T_Vx_1.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   H_F50_T_Vx_2.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   H_F50_T_Vx_3.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   H_F50_T_Vx_4.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   H_F50_T_Vx_5.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   H_F50_T_Vy_1.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   H_F50_T_Vy_2.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   H_F50_T_Vy_3.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   H_F50_T_Vy_4.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   H_F50_T_Vy_5.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   H_F50_T_Vz_1.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   H_F50_T_Vz_2.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   H_F50_T_Vz_3.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   H_F50_T_Vz_4.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   H_F50_T_Vz_5.csv
	Description: condition=healthy; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   H_F5_T_C1_1.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   H_F5_T_C1_2.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   H_F5_T_C1_3.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   H_F5_T_C1_4.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   H_F5_T_C1_5.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   H_F5_T_C2_1.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   H_F5_T_C2_2.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   H_F5_T_C2_3.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   H_F5_T_C2_4.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   H_F5_T_C2_5.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   H_F5_T_C3_1.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   H_F5_T_C3_2.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   H_F5_T_C3_3.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   H_F5_T_C3_4.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   H_F5_T_C3_5.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   H_F5_T_RPM_1.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   H_F5_T_RPM_2.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   H_F5_T_RPM_3.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   H_F5_T_RPM_4.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   H_F5_T_RPM_5.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   H_F5_T_Vx_1.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   H_F5_T_Vx_2.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   H_F5_T_Vx_3.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   H_F5_T_Vx_4.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   H_F5_T_Vx_5.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   H_F5_T_Vy_1.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   H_F5_T_Vy_2.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   H_F5_T_Vy_3.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   H_F5_T_Vy_4.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   H_F5_T_Vy_5.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   H_F5_T_Vz_1.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   H_F5_T_Vz_2.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   H_F5_T_Vz_3.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   H_F5_T_Vz_4.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   H_F5_T_Vz_5.csv
	Description: condition=healthy; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   H_F60_T_C1_1.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   H_F60_T_C1_2.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   H_F60_T_C1_3.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   H_F60_T_C1_4.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   H_F60_T_C1_5.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   H_F60_T_C2_1.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   H_F60_T_C2_2.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   H_F60_T_C2_3.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   H_F60_T_C2_4.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   H_F60_T_C2_5.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   H_F60_T_C3_1.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   H_F60_T_C3_2.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   H_F60_T_C3_3.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   H_F60_T_C3_4.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   H_F60_T_C3_5.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   H_F60_T_RPM_1.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   H_F60_T_RPM_2.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   H_F60_T_RPM_3.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   H_F60_T_RPM_4.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   H_F60_T_RPM_5.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   H_F60_T_Vx_1.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   H_F60_T_Vx_2.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   H_F60_T_Vx_3.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   H_F60_T_Vx_4.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   H_F60_T_Vx_5.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   H_F60_T_Vy_1.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   H_F60_T_Vy_2.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   H_F60_T_Vy_3.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   H_F60_T_Vy_4.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   H_F60_T_Vy_5.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   H_F60_T_Vz_1.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   H_F60_T_Vz_2.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   H_F60_T_Vz_3.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   H_F60_T_Vz_4.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   H_F60_T_Vz_5.csv
	Description: condition=healthy; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   M_F15_T_C1_1.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   M_F15_T_C1_2.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   M_F15_T_C1_3.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   M_F15_T_C1_4.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   M_F15_T_C1_5.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   M_F15_T_C2_1.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   M_F15_T_C2_2.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   M_F15_T_C2_3.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   M_F15_T_C2_4.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   M_F15_T_C2_5.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   M_F15_T_C3_1.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   M_F15_T_C3_2.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   M_F15_T_C3_3.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   M_F15_T_C3_4.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   M_F15_T_C3_5.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   M_F15_T_RPM_1.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   M_F15_T_RPM_2.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   M_F15_T_RPM_3.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   M_F15_T_RPM_4.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   M_F15_T_RPM_5.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   M_F15_T_Vx_1.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   M_F15_T_Vx_2.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   M_F15_T_Vx_3.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   M_F15_T_Vx_4.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   M_F15_T_Vx_5.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   M_F15_T_Vy_1.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   M_F15_T_Vy_2.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   M_F15_T_Vy_3.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   M_F15_T_Vy_4.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   M_F15_T_Vy_5.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   M_F15_T_Vz_1.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   M_F15_T_Vz_2.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   M_F15_T_Vz_3.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   M_F15_T_Vz_4.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   M_F15_T_Vz_5.csv
	Description: condition=misalignment; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   M_F50_T_C1_1.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   M_F50_T_C1_2.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   M_F50_T_C1_3.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   M_F50_T_C1_4.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   M_F50_T_C1_5.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   M_F50_T_C2_1.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   M_F50_T_C2_2.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   M_F50_T_C2_3.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   M_F50_T_C2_4.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   M_F50_T_C2_5.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   M_F50_T_C3_1.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   M_F50_T_C3_2.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   M_F50_T_C3_3.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   M_F50_T_C3_4.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   M_F50_T_C3_5.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   M_F50_T_RPM_1.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   M_F50_T_RPM_2.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   M_F50_T_RPM_3.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   M_F50_T_RPM_4.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   M_F50_T_RPM_5.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   M_F50_T_Vx_1.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   M_F50_T_Vx_2.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   M_F50_T_Vx_3.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   M_F50_T_Vx_4.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   M_F50_T_Vx_5.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   M_F50_T_Vy_1.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   M_F50_T_Vy_2.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   M_F50_T_Vy_3.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   M_F50_T_Vy_4.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   M_F50_T_Vy_5.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   M_F50_T_Vz_1.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   M_F50_T_Vz_2.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   M_F50_T_Vz_3.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   M_F50_T_Vz_4.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   M_F50_T_Vz_5.csv
	Description: condition=misalignment; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   M_F5_T_C1_1.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   M_F5_T_C1_2.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   M_F5_T_C1_3.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   M_F5_T_C1_4.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   M_F5_T_C1_5.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   M_F5_T_C2_1.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   M_F5_T_C2_2.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   M_F5_T_C2_3.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   M_F5_T_C2_4.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   M_F5_T_C2_5.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   M_F5_T_C3_1.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   M_F5_T_C3_2.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   M_F5_T_C3_3.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   M_F5_T_C3_4.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   M_F5_T_C3_5.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   M_F5_T_RPM_1.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   M_F5_T_RPM_2.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   M_F5_T_RPM_3.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   M_F5_T_RPM_4.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   M_F5_T_RPM_5.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   M_F5_T_Vx_1.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   M_F5_T_Vx_2.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   M_F5_T_Vx_3.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   M_F5_T_Vx_4.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   M_F5_T_Vx_5.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   M_F5_T_Vy_1.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   M_F5_T_Vy_2.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   M_F5_T_Vy_3.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   M_F5_T_Vy_4.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   M_F5_T_Vy_5.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   M_F5_T_Vz_1.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   M_F5_T_Vz_2.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   M_F5_T_Vz_3.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   M_F5_T_Vz_4.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   M_F5_T_Vz_5.csv
	Description: condition=misalignment; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   M_F60_T_C1_1.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   M_F60_T_C1_2.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   M_F60_T_C1_3.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   M_F60_T_C1_4.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   M_F60_T_C1_5.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   M_F60_T_C2_1.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   M_F60_T_C2_2.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   M_F60_T_C2_3.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   M_F60_T_C2_4.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   M_F60_T_C2_5.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   M_F60_T_C3_1.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   M_F60_T_C3_2.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   M_F60_T_C3_3.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   M_F60_T_C3_4.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   M_F60_T_C3_5.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   M_F60_T_RPM_1.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   M_F60_T_RPM_2.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   M_F60_T_RPM_3.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   M_F60_T_RPM_4.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   M_F60_T_RPM_5.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   M_F60_T_Vx_1.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   M_F60_T_Vx_2.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   M_F60_T_Vx_3.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   M_F60_T_Vx_4.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   M_F60_T_Vx_5.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   M_F60_T_Vy_1.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   M_F60_T_Vy_2.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   M_F60_T_Vy_3.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   M_F60_T_Vy_4.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   M_F60_T_Vy_5.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   M_F60_T_Vz_1.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   M_F60_T_Vz_2.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   M_F60_T_Vz_3.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   M_F60_T_Vz_4.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   M_F60_T_Vz_5.csv
	Description: condition=misalignment; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   OB_F15_T_C1_1.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   OB_F15_T_C1_2.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   OB_F15_T_C1_3.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   OB_F15_T_C1_4.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   OB_F15_T_C1_5.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   OB_F15_T_C2_1.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   OB_F15_T_C2_2.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   OB_F15_T_C2_3.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   OB_F15_T_C2_4.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   OB_F15_T_C2_5.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   OB_F15_T_C3_1.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   OB_F15_T_C3_2.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   OB_F15_T_C3_3.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   OB_F15_T_C3_4.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   OB_F15_T_C3_5.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   OB_F15_T_RPM_1.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   OB_F15_T_RPM_2.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   OB_F15_T_RPM_3.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   OB_F15_T_RPM_4.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   OB_F15_T_RPM_5.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   OB_F15_T_Vx_1.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   OB_F15_T_Vx_2.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   OB_F15_T_Vx_3.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   OB_F15_T_Vx_4.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   OB_F15_T_Vx_5.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   OB_F15_T_Vy_1.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   OB_F15_T_Vy_2.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   OB_F15_T_Vy_3.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   OB_F15_T_Vy_4.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   OB_F15_T_Vy_5.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   OB_F15_T_Vz_1.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   OB_F15_T_Vz_2.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   OB_F15_T_Vz_3.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   OB_F15_T_Vz_4.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   OB_F15_T_Vz_5.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   OB_F50_T_C1_1.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   OB_F50_T_C1_2.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   OB_F50_T_C1_3.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   OB_F50_T_C1_4.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   OB_F50_T_C1_5.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   OB_F50_T_C2_1.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   OB_F50_T_C2_2.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   OB_F50_T_C2_3.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   OB_F50_T_C2_4.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   OB_F50_T_C2_5.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   OB_F50_T_C3_1.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   OB_F50_T_C3_2.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   OB_F50_T_C3_3.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   OB_F50_T_C3_4.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   OB_F50_T_C3_5.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   OB_F50_T_RPM_1.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   OB_F50_T_RPM_2.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   OB_F50_T_RPM_3.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   OB_F50_T_RPM_4.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   OB_F50_T_RPM_5.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   OB_F50_T_Vx_1.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   OB_F50_T_Vx_2.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   OB_F50_T_Vx_3.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   OB_F50_T_Vx_4.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   OB_F50_T_Vx_5.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   OB_F50_T_Vy_1.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   OB_F50_T_Vy_2.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   OB_F50_T_Vy_3.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   OB_F50_T_Vy_4.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   OB_F50_T_Vy_5.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   OB_F50_T_Vz_1.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   OB_F50_T_Vz_2.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   OB_F50_T_Vz_3.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   OB_F50_T_Vz_4.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   OB_F50_T_Vz_5.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   OB_F5_T_C1_1.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   OB_F5_T_C1_2.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   OB_F5_T_C1_3.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   OB_F5_T_C1_4.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   OB_F5_T_C1_5.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   OB_F5_T_C2_1.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   OB_F5_T_C2_2.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   OB_F5_T_C2_3.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   OB_F5_T_C2_4.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   OB_F5_T_C2_5.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   OB_F5_T_C3_1.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   OB_F5_T_C3_2.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   OB_F5_T_C3_3.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   OB_F5_T_C3_4.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   OB_F5_T_C3_5.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   OB_F5_T_RPM_1.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   OB_F5_T_RPM_2.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   OB_F5_T_RPM_3.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   OB_F5_T_RPM_4.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   OB_F5_T_RPM_5.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   OB_F5_T_Vx_1.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   OB_F5_T_Vx_2.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   OB_F5_T_Vx_3.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   OB_F5_T_Vx_4.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   OB_F5_T_Vx_5.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   OB_F5_T_Vy_1.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   OB_F5_T_Vy_2.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   OB_F5_T_Vy_3.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   OB_F5_T_Vy_4.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   OB_F5_T_Vy_5.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   OB_F5_T_Vz_1.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   OB_F5_T_Vz_2.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   OB_F5_T_Vz_3.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   OB_F5_T_Vz_4.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   OB_F5_T_Vz_5.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   OB_F60_T_C1_1.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   OB_F60_T_C1_2.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   OB_F60_T_C1_3.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   OB_F60_T_C1_4.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   OB_F60_T_C1_5.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   OB_F60_T_C2_1.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   OB_F60_T_C2_2.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   OB_F60_T_C2_3.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   OB_F60_T_C2_4.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   OB_F60_T_C2_5.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   OB_F60_T_C3_1.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   OB_F60_T_C3_2.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   OB_F60_T_C3_3.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   OB_F60_T_C3_4.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   OB_F60_T_C3_5.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   OB_F60_T_RPM_1.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   OB_F60_T_RPM_2.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   OB_F60_T_RPM_3.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   OB_F60_T_RPM_4.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   OB_F60_T_RPM_5.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   OB_F60_T_Vx_1.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   OB_F60_T_Vx_2.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   OB_F60_T_Vx_3.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   OB_F60_T_Vx_4.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   OB_F60_T_Vx_5.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   OB_F60_T_Vy_1.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   OB_F60_T_Vy_2.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   OB_F60_T_Vy_3.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   OB_F60_T_Vy_4.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   OB_F60_T_Vy_5.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   OB_F60_T_Vz_1.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   OB_F60_T_Vz_2.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   OB_F60_T_Vz_3.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   OB_F60_T_Vz_4.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   OB_F60_T_Vz_5.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   U_F15_T_C1_1.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   U_F15_T_C1_2.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   U_F15_T_C1_3.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   U_F15_T_C1_4.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   U_F15_T_C1_5.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   U_F15_T_C2_1.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   U_F15_T_C2_2.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   U_F15_T_C2_3.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   U_F15_T_C2_4.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   U_F15_T_C2_5.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   U_F15_T_C3_1.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   U_F15_T_C3_2.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   U_F15_T_C3_3.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   U_F15_T_C3_4.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   U_F15_T_C3_5.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   U_F15_T_RPM_1.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   U_F15_T_RPM_2.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   U_F15_T_RPM_3.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   U_F15_T_RPM_4.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   U_F15_T_RPM_5.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   U_F15_T_Vx_1.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   U_F15_T_Vx_2.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   U_F15_T_Vx_3.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   U_F15_T_Vx_4.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   U_F15_T_Vx_5.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   U_F15_T_Vy_1.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   U_F15_T_Vy_2.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   U_F15_T_Vy_3.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   U_F15_T_Vy_4.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   U_F15_T_Vy_5.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   U_F15_T_Vz_1.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   U_F15_T_Vz_2.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   U_F15_T_Vz_3.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   U_F15_T_Vz_4.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   U_F15_T_Vz_5.csv
	Description: condition=unbalance; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   U_F50_T_C1_1.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   U_F50_T_C1_2.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   U_F50_T_C1_3.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   U_F50_T_C1_4.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   U_F50_T_C1_5.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   U_F50_T_C2_1.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   U_F50_T_C2_2.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   U_F50_T_C2_3.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   U_F50_T_C2_4.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   U_F50_T_C2_5.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   U_F50_T_C3_1.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   U_F50_T_C3_2.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   U_F50_T_C3_3.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   U_F50_T_C3_4.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   U_F50_T_C3_5.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   U_F50_T_RPM_1.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   U_F50_T_RPM_2.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   U_F50_T_RPM_3.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   U_F50_T_RPM_4.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   U_F50_T_RPM_5.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   U_F50_T_Vx_1.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   U_F50_T_Vx_2.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   U_F50_T_Vx_3.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   U_F50_T_Vx_4.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   U_F50_T_Vx_5.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   U_F50_T_Vy_1.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   U_F50_T_Vy_2.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   U_F50_T_Vy_3.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   U_F50_T_Vy_4.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   U_F50_T_Vy_5.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   U_F50_T_Vz_1.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   U_F50_T_Vz_2.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   U_F50_T_Vz_3.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   U_F50_T_Vz_4.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   U_F50_T_Vz_5.csv
	Description: condition=unbalance; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   U_F5_T_C1_1.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   U_F5_T_C1_2.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   U_F5_T_C1_3.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   U_F5_T_C1_4.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   U_F5_T_C1_5.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   U_F5_T_C2_1.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   U_F5_T_C2_2.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   U_F5_T_C2_3.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   U_F5_T_C2_4.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   U_F5_T_C2_5.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   U_F5_T_C3_1.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   U_F5_T_C3_2.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   U_F5_T_C3_3.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   U_F5_T_C3_4.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   U_F5_T_C3_5.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   U_F5_T_RPM_1.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   U_F5_T_RPM_2.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   U_F5_T_RPM_3.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   U_F5_T_RPM_4.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   U_F5_T_RPM_5.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   U_F5_T_Vx_1.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   U_F5_T_Vx_2.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   U_F5_T_Vx_3.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   U_F5_T_Vx_4.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   U_F5_T_Vx_5.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   U_F5_T_Vy_1.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   U_F5_T_Vy_2.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   U_F5_T_Vy_3.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   U_F5_T_Vy_4.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   U_F5_T_Vy_5.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   U_F5_T_Vz_1.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   U_F5_T_Vz_2.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   U_F5_T_Vz_3.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   U_F5_T_Vz_4.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   U_F5_T_Vz_5.csv
	Description: condition=unbalance; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   U_F60_T_C1_1.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   U_F60_T_C1_2.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   U_F60_T_C1_3.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   U_F60_T_C1_4.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   U_F60_T_C1_5.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   U_F60_T_C2_1.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   U_F60_T_C2_2.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   U_F60_T_C2_3.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   U_F60_T_C2_4.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   U_F60_T_C2_5.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   U_F60_T_C3_1.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   U_F60_T_C3_2.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   U_F60_T_C3_3.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   U_F60_T_C3_4.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   U_F60_T_C3_5.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   U_F60_T_RPM_1.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   U_F60_T_RPM_2.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   U_F60_T_RPM_3.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   U_F60_T_RPM_4.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   U_F60_T_RPM_5.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   U_F60_T_Vx_1.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   U_F60_T_Vx_2.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   U_F60_T_Vx_3.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   U_F60_T_Vx_4.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   U_F60_T_Vx_5.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   U_F60_T_Vy_1.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   U_F60_T_Vy_2.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   U_F60_T_Vy_3.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   U_F60_T_Vy_4.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   U_F60_T_Vy_5.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   U_F60_T_Vz_1.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   U_F60_T_Vz_2.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   U_F60_T_Vz_3.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   U_F60_T_Vz_4.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   U_F60_T_Vz_5.csv
	Description: condition=unbalance; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   W25_F15_T_C1_1.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   W25_F15_T_C1_2.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   W25_F15_T_C1_3.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   W25_F15_T_C1_4.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   W25_F15_T_C1_5.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   W25_F15_T_C2_1.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   W25_F15_T_C2_2.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   W25_F15_T_C2_3.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   W25_F15_T_C2_4.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   W25_F15_T_C2_5.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   W25_F15_T_C3_1.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   W25_F15_T_C3_2.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   W25_F15_T_C3_3.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   W25_F15_T_C3_4.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   W25_F15_T_C3_5.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   W25_F15_T_RPM_1.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   W25_F15_T_RPM_2.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   W25_F15_T_RPM_3.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   W25_F15_T_RPM_4.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   W25_F15_T_RPM_5.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   W25_F15_T_Vx_1.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   W25_F15_T_Vx_2.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   W25_F15_T_Vx_3.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   W25_F15_T_Vx_4.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   W25_F15_T_Vx_5.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   W25_F15_T_Vy_1.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   W25_F15_T_Vy_2.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   W25_F15_T_Vy_3.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   W25_F15_T_Vy_4.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   W25_F15_T_Vy_5.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   W25_F15_T_Vz_1.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   W25_F15_T_Vz_2.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   W25_F15_T_Vz_3.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   W25_F15_T_Vz_4.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   W25_F15_T_Vz_5.csv
	Description: condition=wear 25%; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   W25_F50_T_C1_1.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   W25_F50_T_C1_2.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   W25_F50_T_C1_3.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   W25_F50_T_C1_4.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   W25_F50_T_C1_5.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   W25_F50_T_C2_1.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   W25_F50_T_C2_2.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   W25_F50_T_C2_3.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   W25_F50_T_C2_4.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   W25_F50_T_C2_5.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   W25_F50_T_C3_1.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   W25_F50_T_C3_2.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   W25_F50_T_C3_3.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   W25_F50_T_C3_4.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   W25_F50_T_C3_5.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   W25_F50_T_RPM_1.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   W25_F50_T_RPM_2.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   W25_F50_T_RPM_3.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   W25_F50_T_RPM_4.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   W25_F50_T_RPM_5.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   W25_F50_T_Vx_1.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   W25_F50_T_Vx_2.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   W25_F50_T_Vx_3.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   W25_F50_T_Vx_4.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   W25_F50_T_Vx_5.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   W25_F50_T_Vy_1.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   W25_F50_T_Vy_2.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   W25_F50_T_Vy_3.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   W25_F50_T_Vy_4.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   W25_F50_T_Vy_5.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   W25_F50_T_Vz_1.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   W25_F50_T_Vz_2.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   W25_F50_T_Vz_3.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   W25_F50_T_Vz_4.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   W25_F50_T_Vz_5.csv
	Description: condition=wear 25%; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   W25_F5_T_C1_1.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   W25_F5_T_C1_2.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   W25_F5_T_C1_3.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   W25_F5_T_C1_4.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   W25_F5_T_C1_5.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   W25_F5_T_C2_1.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   W25_F5_T_C2_2.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   W25_F5_T_C2_3.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   W25_F5_T_C2_4.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   W25_F5_T_C2_5.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   W25_F5_T_C3_1.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   W25_F5_T_C3_2.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   W25_F5_T_C3_3.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   W25_F5_T_C3_4.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   W25_F5_T_C3_5.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   W25_F5_T_RPM_1.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   W25_F5_T_RPM_2.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   W25_F5_T_RPM_3.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   W25_F5_T_RPM_4.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   W25_F5_T_RPM_5.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   W25_F5_T_Vx_1.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   W25_F5_T_Vx_2.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   W25_F5_T_Vx_3.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   W25_F5_T_Vx_4.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   W25_F5_T_Vx_5.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   W25_F5_T_Vy_1.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   W25_F5_T_Vy_2.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   W25_F5_T_Vy_3.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   W25_F5_T_Vy_4.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   W25_F5_T_Vy_5.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   W25_F5_T_Vz_1.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   W25_F5_T_Vz_2.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   W25_F5_T_Vz_3.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   W25_F5_T_Vz_4.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   W25_F5_T_Vz_5.csv
	Description: condition=wear 25%; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   W25_F60_T_C1_1.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   W25_F60_T_C1_2.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   W25_F60_T_C1_3.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   W25_F60_T_C1_4.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   W25_F60_T_C1_5.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   W25_F60_T_C2_1.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   W25_F60_T_C2_2.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   W25_F60_T_C2_3.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   W25_F60_T_C2_4.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   W25_F60_T_C2_5.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   W25_F60_T_C3_1.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   W25_F60_T_C3_2.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   W25_F60_T_C3_3.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   W25_F60_T_C3_4.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   W25_F60_T_C3_5.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   W25_F60_T_RPM_1.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   W25_F60_T_RPM_2.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   W25_F60_T_RPM_3.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   W25_F60_T_RPM_4.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   W25_F60_T_RPM_5.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   W25_F60_T_Vx_1.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   W25_F60_T_Vx_2.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   W25_F60_T_Vx_3.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   W25_F60_T_Vx_4.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   W25_F60_T_Vx_5.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   W25_F60_T_Vy_1.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   W25_F60_T_Vy_2.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   W25_F60_T_Vy_3.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   W25_F60_T_Vy_4.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   W25_F60_T_Vy_5.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   W25_F60_T_Vz_1.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   W25_F60_T_Vz_2.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   W25_F60_T_Vz_3.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   W25_F60_T_Vz_4.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   W25_F60_T_Vz_5.csv
	Description: condition=wear 25%; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   W50_F15_T_C1_1.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   W50_F15_T_C1_2.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   W50_F15_T_C1_3.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   W50_F15_T_C1_4.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   W50_F15_T_C1_5.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   W50_F15_T_C2_1.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   W50_F15_T_C2_2.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   W50_F15_T_C2_3.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   W50_F15_T_C2_4.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   W50_F15_T_C2_5.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   W50_F15_T_C3_1.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   W50_F15_T_C3_2.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   W50_F15_T_C3_3.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   W50_F15_T_C3_4.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   W50_F15_T_C3_5.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   W50_F15_T_RPM_1.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   W50_F15_T_RPM_2.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   W50_F15_T_RPM_3.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   W50_F15_T_RPM_4.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   W50_F15_T_RPM_5.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   W50_F15_T_Vx_1.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   W50_F15_T_Vx_2.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   W50_F15_T_Vx_3.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   W50_F15_T_Vx_4.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   W50_F15_T_Vx_5.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   W50_F15_T_Vy_1.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   W50_F15_T_Vy_2.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   W50_F15_T_Vy_3.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   W50_F15_T_Vy_4.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   W50_F15_T_Vy_5.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   W50_F15_T_Vz_1.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   W50_F15_T_Vz_2.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   W50_F15_T_Vz_3.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   W50_F15_T_Vz_4.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   W50_F15_T_Vz_5.csv
	Description: condition=wear 50%; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   W50_F50_T_C1_1.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   W50_F50_T_C1_2.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   W50_F50_T_C1_3.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   W50_F50_T_C1_4.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   W50_F50_T_C1_5.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   W50_F50_T_C2_1.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   W50_F50_T_C2_2.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   W50_F50_T_C2_3.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   W50_F50_T_C2_4.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   W50_F50_T_C2_5.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   W50_F50_T_C3_1.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   W50_F50_T_C3_2.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   W50_F50_T_C3_3.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   W50_F50_T_C3_4.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   W50_F50_T_C3_5.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   W50_F50_T_RPM_1.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   W50_F50_T_RPM_2.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   W50_F50_T_RPM_3.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   W50_F50_T_RPM_4.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   W50_F50_T_RPM_5.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   W50_F50_T_Vx_1.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   W50_F50_T_Vx_2.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   W50_F50_T_Vx_3.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   W50_F50_T_Vx_4.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   W50_F50_T_Vx_5.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   W50_F50_T_Vy_1.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   W50_F50_T_Vy_2.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   W50_F50_T_Vy_3.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   W50_F50_T_Vy_4.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   W50_F50_T_Vy_5.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   W50_F50_T_Vz_1.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   W50_F50_T_Vz_2.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   W50_F50_T_Vz_3.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   W50_F50_T_Vz_4.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   W50_F50_T_Vz_5.csv
	Description: condition=wear 50%; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   W50_F5_T_C1_1.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   W50_F5_T_C1_2.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   W50_F5_T_C1_3.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   W50_F5_T_C1_4.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   W50_F5_T_C1_5.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   W50_F5_T_C2_1.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   W50_F5_T_C2_2.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   W50_F5_T_C2_3.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   W50_F5_T_C2_4.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   W50_F5_T_C2_5.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   W50_F5_T_C3_1.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   W50_F5_T_C3_2.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   W50_F5_T_C3_3.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   W50_F5_T_C3_4.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   W50_F5_T_C3_5.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   W50_F5_T_RPM_1.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   W50_F5_T_RPM_2.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   W50_F5_T_RPM_3.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   W50_F5_T_RPM_4.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   W50_F5_T_RPM_5.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   W50_F5_T_Vx_1.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   W50_F5_T_Vx_2.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   W50_F5_T_Vx_3.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   W50_F5_T_Vx_4.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   W50_F5_T_Vx_5.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   W50_F5_T_Vy_1.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   W50_F5_T_Vy_2.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   W50_F5_T_Vy_3.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   W50_F5_T_Vy_4.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   W50_F5_T_Vy_5.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   W50_F5_T_Vz_1.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   W50_F5_T_Vz_2.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   W50_F5_T_Vz_3.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   W50_F5_T_Vz_4.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   W50_F5_T_Vz_5.csv
	Description: condition=wear 50%; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   W50_F60_T_C1_1.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   W50_F60_T_C1_2.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   W50_F60_T_C1_3.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   W50_F60_T_C1_4.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   W50_F60_T_C1_5.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   W50_F60_T_C2_1.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   W50_F60_T_C2_2.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   W50_F60_T_C2_3.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   W50_F60_T_C2_4.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   W50_F60_T_C2_5.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   W50_F60_T_C3_1.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   W50_F60_T_C3_2.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   W50_F60_T_C3_3.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   W50_F60_T_C3_4.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   W50_F60_T_C3_5.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   W50_F60_T_RPM_1.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   W50_F60_T_RPM_2.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   W50_F60_T_RPM_3.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   W50_F60_T_RPM_4.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   W50_F60_T_RPM_5.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   W50_F60_T_Vx_1.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   W50_F60_T_Vx_2.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   W50_F60_T_Vx_3.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   W50_F60_T_Vx_4.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   W50_F60_T_Vx_5.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   W50_F60_T_Vy_1.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   W50_F60_T_Vy_2.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   W50_F60_T_Vy_3.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   W50_F60_T_Vy_4.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   W50_F60_T_Vy_5.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   W50_F60_T_Vz_1.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   W50_F60_T_Vz_2.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   W50_F60_T_Vz_3.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   W50_F60_T_Vz_4.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   W50_F60_T_Vz_5.csv
	Description: condition=wear 50%; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   W75_F15_T_C1_1.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   W75_F15_T_C1_2.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   W75_F15_T_C1_3.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   W75_F15_T_C1_4.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   W75_F15_T_C1_5.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   W75_F15_T_C2_1.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   W75_F15_T_C2_2.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   W75_F15_T_C2_3.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   W75_F15_T_C2_4.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   W75_F15_T_C2_5.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   W75_F15_T_C3_1.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   W75_F15_T_C3_2.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   W75_F15_T_C3_3.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   W75_F15_T_C3_4.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   W75_F15_T_C3_5.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   W75_F15_T_RPM_1.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   W75_F15_T_RPM_2.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   W75_F15_T_RPM_3.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   W75_F15_T_RPM_4.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   W75_F15_T_RPM_5.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   W75_F15_T_Vx_1.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   W75_F15_T_Vx_2.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   W75_F15_T_Vx_3.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   W75_F15_T_Vx_4.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   W75_F15_T_Vx_5.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   W75_F15_T_Vy_1.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   W75_F15_T_Vy_2.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   W75_F15_T_Vy_3.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   W75_F15_T_Vy_4.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   W75_F15_T_Vy_5.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   W75_F15_T_Vz_1.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   W75_F15_T_Vz_2.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   W75_F15_T_Vz_3.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   W75_F15_T_Vz_4.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   W75_F15_T_Vz_5.csv
	Description: condition=wear 75%; speed=15 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   W75_F50_T_C1_1.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   W75_F50_T_C1_2.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   W75_F50_T_C1_3.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   W75_F50_T_C1_4.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   W75_F50_T_C1_5.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   W75_F50_T_C2_1.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   W75_F50_T_C2_2.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   W75_F50_T_C2_3.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   W75_F50_T_C2_4.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   W75_F50_T_C2_5.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   W75_F50_T_C3_1.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   W75_F50_T_C3_2.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   W75_F50_T_C3_3.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   W75_F50_T_C3_4.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   W75_F50_T_C3_5.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   W75_F50_T_RPM_1.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   W75_F50_T_RPM_2.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   W75_F50_T_RPM_3.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   W75_F50_T_RPM_4.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   W75_F50_T_RPM_5.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   W75_F50_T_Vx_1.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   W75_F50_T_Vx_2.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   W75_F50_T_Vx_3.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   W75_F50_T_Vx_4.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   W75_F50_T_Vx_5.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   W75_F50_T_Vy_1.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   W75_F50_T_Vy_2.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   W75_F50_T_Vy_3.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   W75_F50_T_Vy_4.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   W75_F50_T_Vy_5.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   W75_F50_T_Vz_1.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   W75_F50_T_Vz_2.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   W75_F50_T_Vz_3.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   W75_F50_T_Vz_4.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   W75_F50_T_Vz_5.csv
	Description: condition=wear 75%; speed=50 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   W75_F5_T_C1_1.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   W75_F5_T_C1_2.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   W75_F5_T_C1_3.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   W75_F5_T_C1_4.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   W75_F5_T_C1_5.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   W75_F5_T_C2_1.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   W75_F5_T_C2_2.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   W75_F5_T_C2_3.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   W75_F5_T_C2_4.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   W75_F5_T_C2_5.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   W75_F5_T_C3_1.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   W75_F5_T_C3_2.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   W75_F5_T_C3_3.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   W75_F5_T_C3_4.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   W75_F5_T_C3_5.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   W75_F5_T_RPM_1.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   W75_F5_T_RPM_2.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   W75_F5_T_RPM_3.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   W75_F5_T_RPM_4.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   W75_F5_T_RPM_5.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   W75_F5_T_Vx_1.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   W75_F5_T_Vx_2.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   W75_F5_T_Vx_3.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   W75_F5_T_Vx_4.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   W75_F5_T_Vx_5.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   W75_F5_T_Vy_1.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   W75_F5_T_Vy_2.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   W75_F5_T_Vy_3.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   W75_F5_T_Vy_4.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   W75_F5_T_Vy_5.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   W75_F5_T_Vz_1.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   W75_F5_T_Vz_2.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   W75_F5_T_Vz_3.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   W75_F5_T_Vz_4.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   W75_F5_T_Vz_5.csv
	Description: condition=wear 75%; speed=5 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   W75_F60_T_C1_1.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=1;

	File name:   W75_F60_T_C1_2.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=2;

	File name:   W75_F60_T_C1_3.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=3;

	File name:   W75_F60_T_C1_4.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=4;

	File name:   W75_F60_T_C1_5.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=stator current 1; iteration=5;

	File name:   W75_F60_T_C2_1.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=1;

	File name:   W75_F60_T_C2_2.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=2;

	File name:   W75_F60_T_C2_3.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=3;

	File name:   W75_F60_T_C2_4.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=4;

	File name:   W75_F60_T_C2_5.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=stator current 2; iteration=5;

	File name:   W75_F60_T_C3_1.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=1;

	File name:   W75_F60_T_C3_2.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=2;

	File name:   W75_F60_T_C3_3.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=3;

	File name:   W75_F60_T_C3_4.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=4;

	File name:   W75_F60_T_C3_5.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=stator current 3; iteration=5;

	File name:   W75_F60_T_RPM_1.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=speed; iteration=1;

	File name:   W75_F60_T_RPM_2.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=speed; iteration=2;

	File name:   W75_F60_T_RPM_3.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=speed; iteration=3;

	File name:   W75_F60_T_RPM_4.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=speed; iteration=4;

	File name:   W75_F60_T_RPM_5.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=speed; iteration=5;

	File name:   W75_F60_T_Vx_1.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=1;

	File name:   W75_F60_T_Vx_2.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=2;

	File name:   W75_F60_T_Vx_3.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=3;

	File name:   W75_F60_T_Vx_4.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=4;

	File name:   W75_F60_T_Vx_5.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=vibration axis X; iteration=5;

	File name:   W75_F60_T_Vy_1.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=1;

	File name:   W75_F60_T_Vy_2.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=2;

	File name:   W75_F60_T_Vy_3.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=3;

	File name:   W75_F60_T_Vy_4.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=4;

	File name:   W75_F60_T_Vy_5.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=vibration axis Y; iteration=5;

	File name:   W75_F60_T_Vz_1.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=1;

	File name:   W75_F60_T_Vz_2.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=2;

	File name:   W75_F60_T_Vz_3.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=3;

	File name:   W75_F60_T_Vz_4.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=4;

	File name:   W75_F60_T_Vz_5.csv
	Description: condition=wear 75%; speed=60 Hz; operation=transient; magnitude=vibration axis Z; iteration=5;

	File name:   BD_F15_S_AT.csv
	Description: condition=bearing defect; speed=15 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   BD_F15_S_C1.csv
	Description: condition=bearing defect; speed=15 Hz; operation=stationary; magnitude=stator current 1;

	File name:   BD_F15_S_C2.csv
	Description: condition=bearing defect; speed=15 Hz; operation=stationary; magnitude=stator current 2;

	File name:   BD_F15_S_C3.csv
	Description: condition=bearing defect; speed=15 Hz; operation=stationary; magnitude=stator current 3;

	File name:   BD_F15_S_RPM.csv
	Description: condition=bearing defect; speed=15 Hz; operation=stationary; magnitude=speed;

	File name:   BD_F15_S_T1.csv
	Description: condition=bearing defect; speed=15 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   BD_F15_S_T2.csv
	Description: condition=bearing defect; speed=15 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   BD_F15_S_T3.csv
	Description: condition=bearing defect; speed=15 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   BD_F15_S_T4.csv
	Description: condition=bearing defect; speed=15 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   BD_F15_S_T5.csv
	Description: condition=bearing defect; speed=15 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   BD_F15_S_T6.csv
	Description: condition=bearing defect; speed=15 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   BD_F15_S_Vx.csv
	Description: condition=bearing defect; speed=15 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   BD_F15_S_Vy.csv
	Description: condition=bearing defect; speed=15 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   BD_F15_S_Vz.csv
	Description: condition=bearing defect; speed=15 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   BD_F50_S_AT.csv
	Description: condition=bearing defect; speed=50 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   BD_F50_S_C1.csv
	Description: condition=bearing defect; speed=50 Hz; operation=stationary; magnitude=stator current 1;

	File name:   BD_F50_S_C2.csv
	Description: condition=bearing defect; speed=50 Hz; operation=stationary; magnitude=stator current 2;

	File name:   BD_F50_S_C3.csv
	Description: condition=bearing defect; speed=50 Hz; operation=stationary; magnitude=stator current 3;

	File name:   BD_F50_S_RPM.csv
	Description: condition=bearing defect; speed=50 Hz; operation=stationary; magnitude=speed;

	File name:   BD_F50_S_T1.csv
	Description: condition=bearing defect; speed=50 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   BD_F50_S_T2.csv
	Description: condition=bearing defect; speed=50 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   BD_F50_S_T3.csv
	Description: condition=bearing defect; speed=50 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   BD_F50_S_T4.csv
	Description: condition=bearing defect; speed=50 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   BD_F50_S_T5.csv
	Description: condition=bearing defect; speed=50 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   BD_F50_S_T6.csv
	Description: condition=bearing defect; speed=50 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   BD_F50_S_Vx.csv
	Description: condition=bearing defect; speed=50 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   BD_F50_S_Vy.csv
	Description: condition=bearing defect; speed=50 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   BD_F50_S_Vz.csv
	Description: condition=bearing defect; speed=50 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   BD_F5_S_AT.csv
	Description: condition=bearing defect; speed=5 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   BD_F5_S_C1.csv
	Description: condition=bearing defect; speed=5 Hz; operation=stationary; magnitude=stator current 1;

	File name:   BD_F5_S_C2.csv
	Description: condition=bearing defect; speed=5 Hz; operation=stationary; magnitude=stator current 2;

	File name:   BD_F5_S_C3.csv
	Description: condition=bearing defect; speed=5 Hz; operation=stationary; magnitude=stator current 3;

	File name:   BD_F5_S_RPM.csv
	Description: condition=bearing defect; speed=5 Hz; operation=stationary; magnitude=speed;

	File name:   BD_F5_S_T1.csv
	Description: condition=bearing defect; speed=5 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   BD_F5_S_T2.csv
	Description: condition=bearing defect; speed=5 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   BD_F5_S_T3.csv
	Description: condition=bearing defect; speed=5 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   BD_F5_S_T4.csv
	Description: condition=bearing defect; speed=5 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   BD_F5_S_T5.csv
	Description: condition=bearing defect; speed=5 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   BD_F5_S_T6.csv
	Description: condition=bearing defect; speed=5 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   BD_F5_S_Vx.csv
	Description: condition=bearing defect; speed=5 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   BD_F5_S_Vy.csv
	Description: condition=bearing defect; speed=5 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   BD_F5_S_Vz.csv
	Description: condition=bearing defect; speed=5 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   BD_F60_S_AT.csv
	Description: condition=bearing defect; speed=60 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   BD_F60_S_C1.csv
	Description: condition=bearing defect; speed=60 Hz; operation=stationary; magnitude=stator current 1;

	File name:   BD_F60_S_C2.csv
	Description: condition=bearing defect; speed=60 Hz; operation=stationary; magnitude=stator current 2;

	File name:   BD_F60_S_C3.csv
	Description: condition=bearing defect; speed=60 Hz; operation=stationary; magnitude=stator current 3;

	File name:   BD_F60_S_RPM.csv
	Description: condition=bearing defect; speed=60 Hz; operation=stationary; magnitude=speed;

	File name:   BD_F60_S_T1.csv
	Description: condition=bearing defect; speed=60 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   BD_F60_S_T2.csv
	Description: condition=bearing defect; speed=60 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   BD_F60_S_T3.csv
	Description: condition=bearing defect; speed=60 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   BD_F60_S_T4.csv
	Description: condition=bearing defect; speed=60 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   BD_F60_S_T5.csv
	Description: condition=bearing defect; speed=60 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   BD_F60_S_T6.csv
	Description: condition=bearing defect; speed=60 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   BD_F60_S_Vx.csv
	Description: condition=bearing defect; speed=60 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   BD_F60_S_Vy.csv
	Description: condition=bearing defect; speed=60 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   BD_F60_S_Vz.csv
	Description: condition=bearing defect; speed=60 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   HB_F15_S_AT.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   HB_F15_S_C1.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=stationary; magnitude=stator current 1;

	File name:   HB_F15_S_C2.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=stationary; magnitude=stator current 2;

	File name:   HB_F15_S_C3.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=stationary; magnitude=stator current 3;

	File name:   HB_F15_S_RPM.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=stationary; magnitude=speed;

	File name:   HB_F15_S_T1.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   HB_F15_S_T2.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   HB_F15_S_T3.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   HB_F15_S_T4.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   HB_F15_S_T5.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   HB_F15_S_T6.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   HB_F15_S_Vx.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   HB_F15_S_Vy.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   HB_F15_S_Vz.csv
	Description: condition=half rotor bar; speed=15 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   HB_F50_S_AT.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   HB_F50_S_C1.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=stationary; magnitude=stator current 1;

	File name:   HB_F50_S_C2.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=stationary; magnitude=stator current 2;

	File name:   HB_F50_S_C3.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=stationary; magnitude=stator current 3;

	File name:   HB_F50_S_RPM.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=stationary; magnitude=speed;

	File name:   HB_F50_S_T1.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   HB_F50_S_T2.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   HB_F50_S_T3.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   HB_F50_S_T4.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   HB_F50_S_T5.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   HB_F50_S_T6.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   HB_F50_S_Vx.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   HB_F50_S_Vy.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   HB_F50_S_Vz.csv
	Description: condition=half rotor bar; speed=50 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   HB_F5_S_AT.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   HB_F5_S_C1.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=stationary; magnitude=stator current 1;

	File name:   HB_F5_S_C2.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=stationary; magnitude=stator current 2;

	File name:   HB_F5_S_C3.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=stationary; magnitude=stator current 3;

	File name:   HB_F5_S_RPM.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=stationary; magnitude=speed;

	File name:   HB_F5_S_T1.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   HB_F5_S_T2.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   HB_F5_S_T3.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   HB_F5_S_T4.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   HB_F5_S_T5.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   HB_F5_S_T6.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   HB_F5_S_Vx.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   HB_F5_S_Vy.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   HB_F5_S_Vz.csv
	Description: condition=half rotor bar; speed=5 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   HB_F60_S_AT.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   HB_F60_S_C1.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=stationary; magnitude=stator current 1;

	File name:   HB_F60_S_C2.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=stationary; magnitude=stator current 2;

	File name:   HB_F60_S_C3.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=stationary; magnitude=stator current 3;

	File name:   HB_F60_S_RPM.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=stationary; magnitude=speed;

	File name:   HB_F60_S_T1.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   HB_F60_S_T2.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   HB_F60_S_T3.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   HB_F60_S_T4.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   HB_F60_S_T5.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   HB_F60_S_T6.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   HB_F60_S_Vx.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   HB_F60_S_Vy.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   HB_F60_S_Vz.csv
	Description: condition=half rotor bar; speed=60 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   H_F15_S_AT.csv
	Description: condition=healthy; speed=15 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   H_F15_S_C1.csv
	Description: condition=healthy; speed=15 Hz; operation=stationary; magnitude=stator current 1;

	File name:   H_F15_S_C2.csv
	Description: condition=healthy; speed=15 Hz; operation=stationary; magnitude=stator current 2;

	File name:   H_F15_S_C3.csv
	Description: condition=healthy; speed=15 Hz; operation=stationary; magnitude=stator current 3;

	File name:   H_F15_S_RPM.csv
	Description: condition=healthy; speed=15 Hz; operation=stationary; magnitude=speed;

	File name:   H_F15_S_T1.csv
	Description: condition=healthy; speed=15 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   H_F15_S_T2.csv
	Description: condition=healthy; speed=15 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   H_F15_S_T3.csv
	Description: condition=healthy; speed=15 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   H_F15_S_T4.csv
	Description: condition=healthy; speed=15 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   H_F15_S_T5.csv
	Description: condition=healthy; speed=15 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   H_F15_S_T6.csv
	Description: condition=healthy; speed=15 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   H_F15_S_Vx.csv
	Description: condition=healthy; speed=15 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   H_F15_S_Vy.csv
	Description: condition=healthy; speed=15 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   H_F15_S_Vz.csv
	Description: condition=healthy; speed=15 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   H_F50_S_AT.csv
	Description: condition=healthy; speed=50 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   H_F50_S_C1.csv
	Description: condition=healthy; speed=50 Hz; operation=stationary; magnitude=stator current 1;

	File name:   H_F50_S_C2.csv
	Description: condition=healthy; speed=50 Hz; operation=stationary; magnitude=stator current 2;

	File name:   H_F50_S_C3.csv
	Description: condition=healthy; speed=50 Hz; operation=stationary; magnitude=stator current 3;

	File name:   H_F50_S_RPM.csv
	Description: condition=healthy; speed=50 Hz; operation=stationary; magnitude=speed;

	File name:   H_F50_S_T1.csv
	Description: condition=healthy; speed=50 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   H_F50_S_T2.csv
	Description: condition=healthy; speed=50 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   H_F50_S_T3.csv
	Description: condition=healthy; speed=50 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   H_F50_S_T4.csv
	Description: condition=healthy; speed=50 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   H_F50_S_T5.csv
	Description: condition=healthy; speed=50 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   H_F50_S_T6.csv
	Description: condition=healthy; speed=50 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   H_F50_S_Vx.csv
	Description: condition=healthy; speed=50 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   H_F50_S_Vy.csv
	Description: condition=healthy; speed=50 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   H_F50_S_Vz.csv
	Description: condition=healthy; speed=50 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   H_F5_S_AT.csv
	Description: condition=healthy; speed=5 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   H_F5_S_C1.csv
	Description: condition=healthy; speed=5 Hz; operation=stationary; magnitude=stator current 1;

	File name:   H_F5_S_C2.csv
	Description: condition=healthy; speed=5 Hz; operation=stationary; magnitude=stator current 2;

	File name:   H_F5_S_C3.csv
	Description: condition=healthy; speed=5 Hz; operation=stationary; magnitude=stator current 3;

	File name:   H_F5_S_RPM.csv
	Description: condition=healthy; speed=5 Hz; operation=stationary; magnitude=speed;

	File name:   H_F5_S_T1.csv
	Description: condition=healthy; speed=5 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   H_F5_S_T2.csv
	Description: condition=healthy; speed=5 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   H_F5_S_T3.csv
	Description: condition=healthy; speed=5 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   H_F5_S_T4.csv
	Description: condition=healthy; speed=5 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   H_F5_S_T5.csv
	Description: condition=healthy; speed=5 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   H_F5_S_T6.csv
	Description: condition=healthy; speed=5 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   H_F5_S_Vx.csv
	Description: condition=healthy; speed=5 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   H_F5_S_Vy.csv
	Description: condition=healthy; speed=5 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   H_F5_S_Vz.csv
	Description: condition=healthy; speed=5 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   H_F60_S_AT.csv
	Description: condition=healthy; speed=60 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   H_F60_S_C1.csv
	Description: condition=healthy; speed=60 Hz; operation=stationary; magnitude=stator current 1;

	File name:   H_F60_S_C2.csv
	Description: condition=healthy; speed=60 Hz; operation=stationary; magnitude=stator current 2;

	File name:   H_F60_S_C3.csv
	Description: condition=healthy; speed=60 Hz; operation=stationary; magnitude=stator current 3;

	File name:   H_F60_S_RPM.csv
	Description: condition=healthy; speed=60 Hz; operation=stationary; magnitude=speed;

	File name:   H_F60_S_T1.csv
	Description: condition=healthy; speed=60 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   H_F60_S_T2.csv
	Description: condition=healthy; speed=60 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   H_F60_S_T3.csv
	Description: condition=healthy; speed=60 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   H_F60_S_T4.csv
	Description: condition=healthy; speed=60 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   H_F60_S_T5.csv
	Description: condition=healthy; speed=60 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   H_F60_S_T6.csv
	Description: condition=healthy; speed=60 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   H_F60_S_Vx.csv
	Description: condition=healthy; speed=60 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   H_F60_S_Vy.csv
	Description: condition=healthy; speed=60 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   H_F60_S_Vz.csv
	Description: condition=healthy; speed=60 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   M_F15_S_AT.csv
	Description: condition=misalignment; speed=15 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   M_F15_S_C1.csv
	Description: condition=misalignment; speed=15 Hz; operation=stationary; magnitude=stator current 1;

	File name:   M_F15_S_C2.csv
	Description: condition=misalignment; speed=15 Hz; operation=stationary; magnitude=stator current 2;

	File name:   M_F15_S_C3.csv
	Description: condition=misalignment; speed=15 Hz; operation=stationary; magnitude=stator current 3;

	File name:   M_F15_S_RPM.csv
	Description: condition=misalignment; speed=15 Hz; operation=stationary; magnitude=speed;

	File name:   M_F15_S_T1.csv
	Description: condition=misalignment; speed=15 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   M_F15_S_T2.csv
	Description: condition=misalignment; speed=15 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   M_F15_S_T3.csv
	Description: condition=misalignment; speed=15 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   M_F15_S_T4.csv
	Description: condition=misalignment; speed=15 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   M_F15_S_T5.csv
	Description: condition=misalignment; speed=15 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   M_F15_S_T6.csv
	Description: condition=misalignment; speed=15 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   M_F15_S_Vx.csv
	Description: condition=misalignment; speed=15 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   M_F15_S_Vy.csv
	Description: condition=misalignment; speed=15 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   M_F15_S_Vz.csv
	Description: condition=misalignment; speed=15 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   M_F50_S_AT.csv
	Description: condition=misalignment; speed=50 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   M_F50_S_C1.csv
	Description: condition=misalignment; speed=50 Hz; operation=stationary; magnitude=stator current 1;

	File name:   M_F50_S_C2.csv
	Description: condition=misalignment; speed=50 Hz; operation=stationary; magnitude=stator current 2;

	File name:   M_F50_S_C3.csv
	Description: condition=misalignment; speed=50 Hz; operation=stationary; magnitude=stator current 3;

	File name:   M_F50_S_RPM.csv
	Description: condition=misalignment; speed=50 Hz; operation=stationary; magnitude=speed;

	File name:   M_F50_S_T1.csv
	Description: condition=misalignment; speed=50 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   M_F50_S_T2.csv
	Description: condition=misalignment; speed=50 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   M_F50_S_T3.csv
	Description: condition=misalignment; speed=50 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   M_F50_S_T4.csv
	Description: condition=misalignment; speed=50 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   M_F50_S_T5.csv
	Description: condition=misalignment; speed=50 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   M_F50_S_T6.csv
	Description: condition=misalignment; speed=50 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   M_F50_S_Vx.csv
	Description: condition=misalignment; speed=50 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   M_F50_S_Vy.csv
	Description: condition=misalignment; speed=50 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   M_F50_S_Vz.csv
	Description: condition=misalignment; speed=50 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   M_F5_S_AT.csv
	Description: condition=misalignment; speed=5 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   M_F5_S_C1.csv
	Description: condition=misalignment; speed=5 Hz; operation=stationary; magnitude=stator current 1;

	File name:   M_F5_S_C2.csv
	Description: condition=misalignment; speed=5 Hz; operation=stationary; magnitude=stator current 2;

	File name:   M_F5_S_C3.csv
	Description: condition=misalignment; speed=5 Hz; operation=stationary; magnitude=stator current 3;

	File name:   M_F5_S_RPM.csv
	Description: condition=misalignment; speed=5 Hz; operation=stationary; magnitude=speed;

	File name:   M_F5_S_T1.csv
	Description: condition=misalignment; speed=5 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   M_F5_S_T2.csv
	Description: condition=misalignment; speed=5 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   M_F5_S_T3.csv
	Description: condition=misalignment; speed=5 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   M_F5_S_T4.csv
	Description: condition=misalignment; speed=5 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   M_F5_S_T5.csv
	Description: condition=misalignment; speed=5 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   M_F5_S_T6.csv
	Description: condition=misalignment; speed=5 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   M_F5_S_Vx.csv
	Description: condition=misalignment; speed=5 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   M_F5_S_Vy.csv
	Description: condition=misalignment; speed=5 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   M_F5_S_Vz.csv
	Description: condition=misalignment; speed=5 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   M_F60_S_AT.csv
	Description: condition=misalignment; speed=60 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   M_F60_S_C1.csv
	Description: condition=misalignment; speed=60 Hz; operation=stationary; magnitude=stator current 1;

	File name:   M_F60_S_C2.csv
	Description: condition=misalignment; speed=60 Hz; operation=stationary; magnitude=stator current 2;

	File name:   M_F60_S_C3.csv
	Description: condition=misalignment; speed=60 Hz; operation=stationary; magnitude=stator current 3;

	File name:   M_F60_S_RPM.csv
	Description: condition=misalignment; speed=60 Hz; operation=stationary; magnitude=speed;

	File name:   M_F60_S_T1.csv
	Description: condition=misalignment; speed=60 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   M_F60_S_T2.csv
	Description: condition=misalignment; speed=60 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   M_F60_S_T3.csv
	Description: condition=misalignment; speed=60 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   M_F60_S_T4.csv
	Description: condition=misalignment; speed=60 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   M_F60_S_T5.csv
	Description: condition=misalignment; speed=60 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   M_F60_S_T6.csv
	Description: condition=misalignment; speed=60 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   M_F60_S_Vx.csv
	Description: condition=misalignment; speed=60 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   M_F60_S_Vy.csv
	Description: condition=misalignment; speed=60 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   M_F60_S_Vz.csv
	Description: condition=misalignment; speed=60 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   OB_F15_S_AT.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   OB_F15_S_C1.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=stationary; magnitude=stator current 1;

	File name:   OB_F15_S_C2.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=stationary; magnitude=stator current 2;

	File name:   OB_F15_S_C3.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=stationary; magnitude=stator current 3;

	File name:   OB_F15_S_RPM.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=stationary; magnitude=speed;

	File name:   OB_F15_S_T1.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   OB_F15_S_T2.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   OB_F15_S_T3.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   OB_F15_S_T4.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   OB_F15_S_T5.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   OB_F15_S_T6.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   OB_F15_S_Vx.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   OB_F15_S_Vy.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   OB_F15_S_Vz.csv
	Description: condition=one rotor bar; speed=15 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   OB_F50_S_AT.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   OB_F50_S_C1.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=stationary; magnitude=stator current 1;

	File name:   OB_F50_S_C2.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=stationary; magnitude=stator current 2;

	File name:   OB_F50_S_C3.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=stationary; magnitude=stator current 3;

	File name:   OB_F50_S_RPM.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=stationary; magnitude=speed;

	File name:   OB_F50_S_T1.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   OB_F50_S_T2.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   OB_F50_S_T3.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   OB_F50_S_T4.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   OB_F50_S_T5.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   OB_F50_S_T6.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   OB_F50_S_Vx.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   OB_F50_S_Vy.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   OB_F50_S_Vz.csv
	Description: condition=one rotor bar; speed=50 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   OB_F5_S_AT.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   OB_F5_S_C1.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=stationary; magnitude=stator current 1;

	File name:   OB_F5_S_C2.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=stationary; magnitude=stator current 2;

	File name:   OB_F5_S_C3.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=stationary; magnitude=stator current 3;

	File name:   OB_F5_S_RPM.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=stationary; magnitude=speed;

	File name:   OB_F5_S_T1.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   OB_F5_S_T2.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   OB_F5_S_T3.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   OB_F5_S_T4.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   OB_F5_S_T5.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   OB_F5_S_T6.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   OB_F5_S_Vx.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   OB_F5_S_Vy.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   OB_F5_S_Vz.csv
	Description: condition=one rotor bar; speed=5 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   OB_F60_S_AT.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   OB_F60_S_C1.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=stationary; magnitude=stator current 1;

	File name:   OB_F60_S_C2.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=stationary; magnitude=stator current 2;

	File name:   OB_F60_S_C3.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=stationary; magnitude=stator current 3;

	File name:   OB_F60_S_RPM.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=stationary; magnitude=speed;

	File name:   OB_F60_S_T1.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   OB_F60_S_T2.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   OB_F60_S_T3.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   OB_F60_S_T4.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   OB_F60_S_T5.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   OB_F60_S_T6.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   OB_F60_S_Vx.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   OB_F60_S_Vy.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   OB_F60_S_Vz.csv
	Description: condition=one rotor bar; speed=60 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   U_F15_S_AT.csv
	Description: condition=unbalance; speed=15 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   U_F15_S_C1.csv
	Description: condition=unbalance; speed=15 Hz; operation=stationary; magnitude=stator current 1;

	File name:   U_F15_S_C2.csv
	Description: condition=unbalance; speed=15 Hz; operation=stationary; magnitude=stator current 2;

	File name:   U_F15_S_C3.csv
	Description: condition=unbalance; speed=15 Hz; operation=stationary; magnitude=stator current 3;

	File name:   U_F15_S_RPM.csv
	Description: condition=unbalance; speed=15 Hz; operation=stationary; magnitude=speed;

	File name:   U_F15_S_T1.csv
	Description: condition=unbalance; speed=15 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   U_F15_S_T2.csv
	Description: condition=unbalance; speed=15 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   U_F15_S_T3.csv
	Description: condition=unbalance; speed=15 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   U_F15_S_T4.csv
	Description: condition=unbalance; speed=15 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   U_F15_S_T5.csv
	Description: condition=unbalance; speed=15 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   U_F15_S_T6.csv
	Description: condition=unbalance; speed=15 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   U_F15_S_Vx.csv
	Description: condition=unbalance; speed=15 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   U_F15_S_Vy.csv
	Description: condition=unbalance; speed=15 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   U_F15_S_Vz.csv
	Description: condition=unbalance; speed=15 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   U_F50_S_AT.csv
	Description: condition=unbalance; speed=50 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   U_F50_S_C1.csv
	Description: condition=unbalance; speed=50 Hz; operation=stationary; magnitude=stator current 1;

	File name:   U_F50_S_C2.csv
	Description: condition=unbalance; speed=50 Hz; operation=stationary; magnitude=stator current 2;

	File name:   U_F50_S_C3.csv
	Description: condition=unbalance; speed=50 Hz; operation=stationary; magnitude=stator current 3;

	File name:   U_F50_S_RPM.csv
	Description: condition=unbalance; speed=50 Hz; operation=stationary; magnitude=speed;

	File name:   U_F50_S_T1.csv
	Description: condition=unbalance; speed=50 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   U_F50_S_T2.csv
	Description: condition=unbalance; speed=50 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   U_F50_S_T3.csv
	Description: condition=unbalance; speed=50 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   U_F50_S_T4.csv
	Description: condition=unbalance; speed=50 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   U_F50_S_T5.csv
	Description: condition=unbalance; speed=50 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   U_F50_S_T6.csv
	Description: condition=unbalance; speed=50 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   U_F50_S_Vx.csv
	Description: condition=unbalance; speed=50 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   U_F50_S_Vy.csv
	Description: condition=unbalance; speed=50 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   U_F50_S_Vz.csv
	Description: condition=unbalance; speed=50 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   U_F5_S_AT.csv
	Description: condition=unbalance; speed=5 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   U_F5_S_C1.csv
	Description: condition=unbalance; speed=5 Hz; operation=stationary; magnitude=stator current 1;

	File name:   U_F5_S_C2.csv
	Description: condition=unbalance; speed=5 Hz; operation=stationary; magnitude=stator current 2;

	File name:   U_F5_S_C3.csv
	Description: condition=unbalance; speed=5 Hz; operation=stationary; magnitude=stator current 3;

	File name:   U_F5_S_RPM.csv
	Description: condition=unbalance; speed=5 Hz; operation=stationary; magnitude=speed;

	File name:   U_F5_S_T1.csv
	Description: condition=unbalance; speed=5 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   U_F5_S_T2.csv
	Description: condition=unbalance; speed=5 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   U_F5_S_T3.csv
	Description: condition=unbalance; speed=5 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   U_F5_S_T4.csv
	Description: condition=unbalance; speed=5 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   U_F5_S_T5.csv
	Description: condition=unbalance; speed=5 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   U_F5_S_T6.csv
	Description: condition=unbalance; speed=5 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   U_F5_S_Vx.csv
	Description: condition=unbalance; speed=5 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   U_F5_S_Vy.csv
	Description: condition=unbalance; speed=5 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   U_F5_S_Vz.csv
	Description: condition=unbalance; speed=5 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   U_F60_S_AT.csv
	Description: condition=unbalance; speed=60 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   U_F60_S_C1.csv
	Description: condition=unbalance; speed=60 Hz; operation=stationary; magnitude=stator current 1;

	File name:   U_F60_S_C2.csv
	Description: condition=unbalance; speed=60 Hz; operation=stationary; magnitude=stator current 2;

	File name:   U_F60_S_C3.csv
	Description: condition=unbalance; speed=60 Hz; operation=stationary; magnitude=stator current 3;

	File name:   U_F60_S_RPM.csv
	Description: condition=unbalance; speed=60 Hz; operation=stationary; magnitude=speed;

	File name:   U_F60_S_T1.csv
	Description: condition=unbalance; speed=60 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   U_F60_S_T2.csv
	Description: condition=unbalance; speed=60 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   U_F60_S_T3.csv
	Description: condition=unbalance; speed=60 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   U_F60_S_T4.csv
	Description: condition=unbalance; speed=60 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   U_F60_S_T5.csv
	Description: condition=unbalance; speed=60 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   U_F60_S_T6.csv
	Description: condition=unbalance; speed=60 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   U_F60_S_Vx.csv
	Description: condition=unbalance; speed=60 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   U_F60_S_Vy.csv
	Description: condition=unbalance; speed=60 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   U_F60_S_Vz.csv
	Description: condition=unbalance; speed=60 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   W25_F15_S_AT.csv
	Description: condition=wear 25%; speed=15 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   W25_F15_S_C1.csv
	Description: condition=wear 25%; speed=15 Hz; operation=stationary; magnitude=stator current 1;

	File name:   W25_F15_S_C2.csv
	Description: condition=wear 25%; speed=15 Hz; operation=stationary; magnitude=stator current 2;

	File name:   W25_F15_S_C3.csv
	Description: condition=wear 25%; speed=15 Hz; operation=stationary; magnitude=stator current 3;

	File name:   W25_F15_S_RPM.csv
	Description: condition=wear 25%; speed=15 Hz; operation=stationary; magnitude=speed;

	File name:   W25_F15_S_T1.csv
	Description: condition=wear 25%; speed=15 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   W25_F15_S_T2.csv
	Description: condition=wear 25%; speed=15 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   W25_F15_S_T3.csv
	Description: condition=wear 25%; speed=15 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   W25_F15_S_T4.csv
	Description: condition=wear 25%; speed=15 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   W25_F15_S_T5.csv
	Description: condition=wear 25%; speed=15 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   W25_F15_S_T6.csv
	Description: condition=wear 25%; speed=15 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   W25_F15_S_Vx.csv
	Description: condition=wear 25%; speed=15 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   W25_F15_S_Vy.csv
	Description: condition=wear 25%; speed=15 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   W25_F15_S_Vz.csv
	Description: condition=wear 25%; speed=15 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   W25_F50_S_AT.csv
	Description: condition=wear 25%; speed=50 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   W25_F50_S_C1.csv
	Description: condition=wear 25%; speed=50 Hz; operation=stationary; magnitude=stator current 1;

	File name:   W25_F50_S_C2.csv
	Description: condition=wear 25%; speed=50 Hz; operation=stationary; magnitude=stator current 2;

	File name:   W25_F50_S_C3.csv
	Description: condition=wear 25%; speed=50 Hz; operation=stationary; magnitude=stator current 3;

	File name:   W25_F50_S_RPM.csv
	Description: condition=wear 25%; speed=50 Hz; operation=stationary; magnitude=speed;

	File name:   W25_F50_S_T1.csv
	Description: condition=wear 25%; speed=50 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   W25_F50_S_T2.csv
	Description: condition=wear 25%; speed=50 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   W25_F50_S_T3.csv
	Description: condition=wear 25%; speed=50 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   W25_F50_S_T4.csv
	Description: condition=wear 25%; speed=50 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   W25_F50_S_T5.csv
	Description: condition=wear 25%; speed=50 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   W25_F50_S_T6.csv
	Description: condition=wear 25%; speed=50 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   W25_F50_S_Vx.csv
	Description: condition=wear 25%; speed=50 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   W25_F50_S_Vy.csv
	Description: condition=wear 25%; speed=50 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   W25_F50_S_Vz.csv
	Description: condition=wear 25%; speed=50 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   W25_F5_S_AT.csv
	Description: condition=wear 25%; speed=5 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   W25_F5_S_C1.csv
	Description: condition=wear 25%; speed=5 Hz; operation=stationary; magnitude=stator current 1;

	File name:   W25_F5_S_C2.csv
	Description: condition=wear 25%; speed=5 Hz; operation=stationary; magnitude=stator current 2;

	File name:   W25_F5_S_C3.csv
	Description: condition=wear 25%; speed=5 Hz; operation=stationary; magnitude=stator current 3;

	File name:   W25_F5_S_RPM.csv
	Description: condition=wear 25%; speed=5 Hz; operation=stationary; magnitude=speed;

	File name:   W25_F5_S_T1.csv
	Description: condition=wear 25%; speed=5 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   W25_F5_S_T2.csv
	Description: condition=wear 25%; speed=5 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   W25_F5_S_T3.csv
	Description: condition=wear 25%; speed=5 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   W25_F5_S_T4.csv
	Description: condition=wear 25%; speed=5 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   W25_F5_S_T5.csv
	Description: condition=wear 25%; speed=5 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   W25_F5_S_T6.csv
	Description: condition=wear 25%; speed=5 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   W25_F5_S_Vx.csv
	Description: condition=wear 25%; speed=5 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   W25_F5_S_Vy.csv
	Description: condition=wear 25%; speed=5 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   W25_F5_S_Vz.csv
	Description: condition=wear 25%; speed=5 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   W25_F60_S_AT.csv
	Description: condition=wear 25%; speed=60 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   W25_F60_S_C1.csv
	Description: condition=wear 25%; speed=60 Hz; operation=stationary; magnitude=stator current 1;

	File name:   W25_F60_S_C2.csv
	Description: condition=wear 25%; speed=60 Hz; operation=stationary; magnitude=stator current 2;

	File name:   W25_F60_S_C3.csv
	Description: condition=wear 25%; speed=60 Hz; operation=stationary; magnitude=stator current 3;

	File name:   W25_F60_S_RPM.csv
	Description: condition=wear 25%; speed=60 Hz; operation=stationary; magnitude=speed;

	File name:   W25_F60_S_T1.csv
	Description: condition=wear 25%; speed=60 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   W25_F60_S_T2.csv
	Description: condition=wear 25%; speed=60 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   W25_F60_S_T3.csv
	Description: condition=wear 25%; speed=60 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   W25_F60_S_T4.csv
	Description: condition=wear 25%; speed=60 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   W25_F60_S_T5.csv
	Description: condition=wear 25%; speed=60 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   W25_F60_S_T6.csv
	Description: condition=wear 25%; speed=60 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   W25_F60_S_Vx.csv
	Description: condition=wear 25%; speed=60 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   W25_F60_S_Vy.csv
	Description: condition=wear 25%; speed=60 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   W25_F60_S_Vz.csv
	Description: condition=wear 25%; speed=60 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   W50_F15_S_AT.csv
	Description: condition=wear 50%; speed=15 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   W50_F15_S_C1.csv
	Description: condition=wear 50%; speed=15 Hz; operation=stationary; magnitude=stator current 1;

	File name:   W50_F15_S_C2.csv
	Description: condition=wear 50%; speed=15 Hz; operation=stationary; magnitude=stator current 2;

	File name:   W50_F15_S_C3.csv
	Description: condition=wear 50%; speed=15 Hz; operation=stationary; magnitude=stator current 3;

	File name:   W50_F15_S_RPM.csv
	Description: condition=wear 50%; speed=15 Hz; operation=stationary; magnitude=speed;

	File name:   W50_F15_S_T1.csv
	Description: condition=wear 50%; speed=15 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   W50_F15_S_T2.csv
	Description: condition=wear 50%; speed=15 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   W50_F15_S_T3.csv
	Description: condition=wear 50%; speed=15 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   W50_F15_S_T4.csv
	Description: condition=wear 50%; speed=15 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   W50_F15_S_T5.csv
	Description: condition=wear 50%; speed=15 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   W50_F15_S_T6.csv
	Description: condition=wear 50%; speed=15 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   W50_F15_S_Vx.csv
	Description: condition=wear 50%; speed=15 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   W50_F15_S_Vy.csv
	Description: condition=wear 50%; speed=15 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   W50_F15_S_Vz.csv
	Description: condition=wear 50%; speed=15 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   W50_F50_S_AT.csv
	Description: condition=wear 50%; speed=50 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   W50_F50_S_C1.csv
	Description: condition=wear 50%; speed=50 Hz; operation=stationary; magnitude=stator current 1;

	File name:   W50_F50_S_C2.csv
	Description: condition=wear 50%; speed=50 Hz; operation=stationary; magnitude=stator current 2;

	File name:   W50_F50_S_C3.csv
	Description: condition=wear 50%; speed=50 Hz; operation=stationary; magnitude=stator current 3;

	File name:   W50_F50_S_RPM.csv
	Description: condition=wear 50%; speed=50 Hz; operation=stationary; magnitude=speed;

	File name:   W50_F50_S_T1.csv
	Description: condition=wear 50%; speed=50 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   W50_F50_S_T2.csv
	Description: condition=wear 50%; speed=50 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   W50_F50_S_T3.csv
	Description: condition=wear 50%; speed=50 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   W50_F50_S_T4.csv
	Description: condition=wear 50%; speed=50 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   W50_F50_S_T5.csv
	Description: condition=wear 50%; speed=50 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   W50_F50_S_T6.csv
	Description: condition=wear 50%; speed=50 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   W50_F50_S_Vx.csv
	Description: condition=wear 50%; speed=50 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   W50_F50_S_Vy.csv
	Description: condition=wear 50%; speed=50 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   W50_F50_S_Vz.csv
	Description: condition=wear 50%; speed=50 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   W50_F5_S_AT.csv
	Description: condition=wear 50%; speed=5 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   W50_F5_S_C1.csv
	Description: condition=wear 50%; speed=5 Hz; operation=stationary; magnitude=stator current 1;

	File name:   W50_F5_S_C2.csv
	Description: condition=wear 50%; speed=5 Hz; operation=stationary; magnitude=stator current 2;

	File name:   W50_F5_S_C3.csv
	Description: condition=wear 50%; speed=5 Hz; operation=stationary; magnitude=stator current 3;

	File name:   W50_F5_S_RPM.csv
	Description: condition=wear 50%; speed=5 Hz; operation=stationary; magnitude=speed;

	File name:   W50_F5_S_T1.csv
	Description: condition=wear 50%; speed=5 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   W50_F5_S_T2.csv
	Description: condition=wear 50%; speed=5 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   W50_F5_S_T3.csv
	Description: condition=wear 50%; speed=5 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   W50_F5_S_T4.csv
	Description: condition=wear 50%; speed=5 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   W50_F5_S_T5.csv
	Description: condition=wear 50%; speed=5 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   W50_F5_S_T6.csv
	Description: condition=wear 50%; speed=5 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   W50_F5_S_Vx.csv
	Description: condition=wear 50%; speed=5 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   W50_F5_S_Vy.csv
	Description: condition=wear 50%; speed=5 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   W50_F5_S_Vz.csv
	Description: condition=wear 50%; speed=5 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   W50_F60_S_AT.csv
	Description: condition=wear 50%; speed=60 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   W50_F60_S_C1.csv
	Description: condition=wear 50%; speed=60 Hz; operation=stationary; magnitude=stator current 1;

	File name:   W50_F60_S_C2.csv
	Description: condition=wear 50%; speed=60 Hz; operation=stationary; magnitude=stator current 2;

	File name:   W50_F60_S_C3.csv
	Description: condition=wear 50%; speed=60 Hz; operation=stationary; magnitude=stator current 3;

	File name:   W50_F60_S_RPM.csv
	Description: condition=wear 50%; speed=60 Hz; operation=stationary; magnitude=speed;

	File name:   W50_F60_S_T1.csv
	Description: condition=wear 50%; speed=60 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   W50_F60_S_T2.csv
	Description: condition=wear 50%; speed=60 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   W50_F60_S_T3.csv
	Description: condition=wear 50%; speed=60 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   W50_F60_S_T4.csv
	Description: condition=wear 50%; speed=60 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   W50_F60_S_T5.csv
	Description: condition=wear 50%; speed=60 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   W50_F60_S_T6.csv
	Description: condition=wear 50%; speed=60 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   W50_F60_S_Vx.csv
	Description: condition=wear 50%; speed=60 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   W50_F60_S_Vy.csv
	Description: condition=wear 50%; speed=60 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   W50_F60_S_Vz.csv
	Description: condition=wear 50%; speed=60 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   W75_F15_S_AT.csv
	Description: condition=wear 75%; speed=15 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   W75_F15_S_C1.csv
	Description: condition=wear 75%; speed=15 Hz; operation=stationary; magnitude=stator current 1;

	File name:   W75_F15_S_C2.csv
	Description: condition=wear 75%; speed=15 Hz; operation=stationary; magnitude=stator current 2;

	File name:   W75_F15_S_C3.csv
	Description: condition=wear 75%; speed=15 Hz; operation=stationary; magnitude=stator current 3;

	File name:   W75_F15_S_RPM.csv
	Description: condition=wear 75%; speed=15 Hz; operation=stationary; magnitude=speed;

	File name:   W75_F15_S_T1.csv
	Description: condition=wear 75%; speed=15 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   W75_F15_S_T2.csv
	Description: condition=wear 75%; speed=15 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   W75_F15_S_T3.csv
	Description: condition=wear 75%; speed=15 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   W75_F15_S_T4.csv
	Description: condition=wear 75%; speed=15 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   W75_F15_S_T5.csv
	Description: condition=wear 75%; speed=15 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   W75_F15_S_T6.csv
	Description: condition=wear 75%; speed=15 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   W75_F15_S_Vx.csv
	Description: condition=wear 75%; speed=15 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   W75_F15_S_Vy.csv
	Description: condition=wear 75%; speed=15 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   W75_F15_S_Vz.csv
	Description: condition=wear 75%; speed=15 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   W75_F50_S_AT.csv
	Description: condition=wear 75%; speed=50 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   W75_F50_S_C1.csv
	Description: condition=wear 75%; speed=50 Hz; operation=stationary; magnitude=stator current 1;

	File name:   W75_F50_S_C2.csv
	Description: condition=wear 75%; speed=50 Hz; operation=stationary; magnitude=stator current 2;

	File name:   W75_F50_S_C3.csv
	Description: condition=wear 75%; speed=50 Hz; operation=stationary; magnitude=stator current 3;

	File name:   W75_F50_S_RPM.csv
	Description: condition=wear 75%; speed=50 Hz; operation=stationary; magnitude=speed;

	File name:   W75_F50_S_T1.csv
	Description: condition=wear 75%; speed=50 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   W75_F50_S_T2.csv
	Description: condition=wear 75%; speed=50 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   W75_F50_S_T3.csv
	Description: condition=wear 75%; speed=50 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   W75_F50_S_T4.csv
	Description: condition=wear 75%; speed=50 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   W75_F50_S_T5.csv
	Description: condition=wear 75%; speed=50 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   W75_F50_S_T6.csv
	Description: condition=wear 75%; speed=50 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   W75_F50_S_Vx.csv
	Description: condition=wear 75%; speed=50 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   W75_F50_S_Vy.csv
	Description: condition=wear 75%; speed=50 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   W75_F50_S_Vz.csv
	Description: condition=wear 75%; speed=50 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   W75_F5_S_AT.csv
	Description: condition=wear 75%; speed=5 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   W75_F5_S_C1.csv
	Description: condition=wear 75%; speed=5 Hz; operation=stationary; magnitude=stator current 1;

	File name:   W75_F5_S_C2.csv
	Description: condition=wear 75%; speed=5 Hz; operation=stationary; magnitude=stator current 2;

	File name:   W75_F5_S_C3.csv
	Description: condition=wear 75%; speed=5 Hz; operation=stationary; magnitude=stator current 3;

	File name:   W75_F5_S_RPM.csv
	Description: condition=wear 75%; speed=5 Hz; operation=stationary; magnitude=speed;

	File name:   W75_F5_S_T1.csv
	Description: condition=wear 75%; speed=5 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   W75_F5_S_T2.csv
	Description: condition=wear 75%; speed=5 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   W75_F5_S_T3.csv
	Description: condition=wear 75%; speed=5 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   W75_F5_S_T4.csv
	Description: condition=wear 75%; speed=5 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   W75_F5_S_T5.csv
	Description: condition=wear 75%; speed=5 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   W75_F5_S_T6.csv
	Description: condition=wear 75%; speed=5 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   W75_F5_S_Vx.csv
	Description: condition=wear 75%; speed=5 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   W75_F5_S_Vy.csv
	Description: condition=wear 75%; speed=5 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   W75_F5_S_Vz.csv
	Description: condition=wear 75%; speed=5 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   W75_F60_S_AT.csv
	Description: condition=wear 75%; speed=60 Hz; operation=stationary; magnitude=ambient temperature;

	File name:   W75_F60_S_C1.csv
	Description: condition=wear 75%; speed=60 Hz; operation=stationary; magnitude=stator current 1;

	File name:   W75_F60_S_C2.csv
	Description: condition=wear 75%; speed=60 Hz; operation=stationary; magnitude=stator current 2;

	File name:   W75_F60_S_C3.csv
	Description: condition=wear 75%; speed=60 Hz; operation=stationary; magnitude=stator current 3;

	File name:   W75_F60_S_RPM.csv
	Description: condition=wear 75%; speed=60 Hz; operation=stationary; magnitude=speed;

	File name:   W75_F60_S_T1.csv
	Description: condition=wear 75%; speed=60 Hz; operation=stationary; magnitude=temperature probe 1;

	File name:   W75_F60_S_T2.csv
	Description: condition=wear 75%; speed=60 Hz; operation=stationary; magnitude=temperature probe 2;

	File name:   W75_F60_S_T3.csv
	Description: condition=wear 75%; speed=60 Hz; operation=stationary; magnitude=temperature probe 3;

	File name:   W75_F60_S_T4.csv
	Description: condition=wear 75%; speed=60 Hz; operation=stationary; magnitude=temperature probe 4;

	File name:   W75_F60_S_T5.csv
	Description: condition=wear 75%; speed=60 Hz; operation=stationary; magnitude=temperature probe 5;

	File name:   W75_F60_S_T6.csv
	Description: condition=wear 75%; speed=60 Hz; operation=stationary; magnitude=temperature probe 6;

	File name:   W75_F60_S_Vx.csv
	Description: condition=wear 75%; speed=60 Hz; operation=stationary; magnitude=vibration axis X;

	File name:   W75_F60_S_Vy.csv
	Description: condition=wear 75%; speed=60 Hz; operation=stationary; magnitude=vibration axis Y;

	File name:   W75_F60_S_Vz.csv
	Description: condition=wear 75%; speed=60 Hz; operation=stationary; magnitude=vibration axis Z;

	File name:   H_F5_S.mat
	Description: Infrared images for condition=healthy; speed=5 Hz, operation=stationary;

	File name:   H_F5_S_IR_1_control.jpg
	Description: Control image for condition=healthy; speed=5 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   H_F5_S_IR_450_control.jpg
	Description: Control image for condition=healthy; speed=5 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   H_F15_S.mat
	Description: Infrared images for condition=healthy; speed=15 Hz, operation=stationary;

	File name:   H_F15_S_IR_1_control.jpg
	Description: Control image for condition=healthy; speed=15 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   H_F15_S_IR_450_control.jpg
	Description: Control image for condition=healthy; speed=15 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   H_F50_S.mat
	Description: Infrared images for condition=healthy; speed=50 Hz, operation=stationary;

	File name:   H_F50_S_IR_1_control.jpg
	Description: Control image for condition=healthy; speed=50 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   H_F50_S_IR_450_control.jpg
	Description: Control image for condition=healthy; speed=50 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   H_F60_S.mat
	Description: Infrared images for condition=healthy; speed=60 Hz, operation=stationary;

	File name:   H_F60_S_IR_1_control.jpg
	Description: Control image for condition=healthy; speed=60 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   H_F60_S_IR_450_control.jpg
	Description: Control image for condition=healthy; speed=60 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   BD_F5_S.mat
	Description: Infrared images for condition=bearing defect; speed=5 Hz, operation=stationary;

	File name:   BD_F5_S_IR_1_control.jpg
	Description: Control image for condition=bearing defect; speed=5 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   BD_F5_S_IR_450_control.jpg
	Description: Control image for condition=bearing defect; speed=5 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   BD_F15_S.mat
	Description: Infrared images for condition=bearing defect; speed=15 Hz, operation=stationary;

	File name:   BD_F15_S_IR_1_control.jpg
	Description: Control image for condition=bearing defect; speed=15 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   BD_F15_S_IR_450_control.jpg
	Description: Control image for condition=bearing defect; speed=15 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   BD_F50_S.mat
	Description: Infrared images for condition=bearing defect; speed=50 Hz, operation=stationary;

	File name:   BD_F50_S_IR_1_control.jpg
	Description: Control image for condition=bearing defect; speed=50 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   BD_F50_S_IR_450_control.jpg
	Description: Control image for condition=bearing defect; speed=50 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   BD_F60_S.mat
	Description: Infrared images for condition=bearing defect; speed=60 Hz, operation=stationary;

	File name:   BD_F60_S_IR_1_control.jpg
	Description: Control image for condition=bearing defect; speed=60 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   BD_F60_S_IR_450_control.jpg
	Description: Control image for condition=bearing defect; speed=60 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   HB_F5_S.mat
	Description: Infrared images for condition=half rotor bar; speed=5 Hz, operation=stationary;

	File name:   HB_F5_S_IR_1_control.jpg
	Description: Control image for condition=half rotor bar; speed=5 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   HB_F5_S_IR_450_control.jpg
	Description: Control image for condition=half rotor bar; speed=5 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   HB_F15_S.mat
	Description: Infrared images for condition=half rotor bar; speed=15 Hz, operation=stationary;

	File name:   HB_F15_S_IR_1_control.jpg
	Description: Control image for condition=half rotor bar; speed=15 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   HB_F15_S_IR_450_control.jpg
	Description: Control image for condition=half rotor bar; speed=15 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   HB_F50_S.mat
	Description: Infrared images for condition=half rotor bar; speed=50 Hz, operation=stationary;

	File name:   HB_F50_S_IR_1_control.jpg
	Description: Control image for condition=half rotor bar; speed=50 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   HB_F50_S_IR_450_control.jpg
	Description: Control image for condition=half rotor bar; speed=50 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   HB_F60_S.mat
	Description: Infrared images for condition=half rotor bar; speed=60 Hz, operation=stationary;

	File name:   HB_F60_S_IR_1_control.jpg
	Description: Control image for condition=half rotor bar; speed=60 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   HB_F60_S_IR_450_control.jpg
	Description: Control image for condition=half rotor bar; speed=60 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   OB_F5_S.mat
	Description: Infrared images for condition=one rotor bar; speed=5 Hz, operation=stationary;

	File name:   OB_F5_S_IR_1_control.jpg
	Description: Control image for condition=one rotor bar; speed=5 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   OB_F5_S_IR_450_control.jpg
	Description: Control image for condition=one rotor bar; speed=5 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   OB_F15_S.mat
	Description: Infrared images for condition=one rotor bar; speed=15 Hz, operation=stationary;

	File name:   OB_F15_S_IR_1_control.jpg
	Description: Control image for condition=one rotor bar; speed=15 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   OB_F15_S_IR_450_control.jpg
	Description: Control image for condition=one rotor bar; speed=15 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   OB_F50_S.mat
	Description: Infrared images for condition=one rotor bar; speed=50 Hz, operation=stationary;

	File name:   OB_F50_S_IR_1_control.jpg
	Description: Control image for condition=one rotor bar; speed=50 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   OB_F50_S_IR_450_control.jpg
	Description: Control image for condition=one rotor bar; speed=50 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   OB_F60_S.mat
	Description: Infrared images for condition=one rotor bar; speed=60 Hz, operation=stationary;

	File name:   OB_F60_S_IR_1_control.jpg
	Description: Control image for condition=one rotor bar; speed=60 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   OB_F60_S_IR_450_control.jpg
	Description: Control image for condition=one rotor bar; speed=60 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   U_F5_S.mat
	Description: Infrared images for condition=unbalance; speed=5 Hz, operation=stationary;

	File name:   U_F5_S_IR_1_control.jpg
	Description: Control image for condition=unbalance; speed=5 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   U_F5_S_IR_450_control.jpg
	Description: Control image for condition=unbalance; speed=5 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   U_F15_S.mat
	Description: Infrared images for condition=unbalance; speed=15 Hz, operation=stationary;

	File name:   U_F15_S_IR_1_control.jpg
	Description: Control image for condition=unbalance; speed=15 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   U_F15_S_IR_450_control.jpg
	Description: Control image for condition=unbalance; speed=15 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   U_F50_S.mat
	Description: Infrared images for condition=unbalance; speed=50 Hz, operation=stationary;

	File name:   U_F50_S_IR_1_control.jpg
	Description: Control image for condition=unbalance; speed=50 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   U_F50_S_IR_450_control.jpg
	Description: Control image for condition=unbalance; speed=50 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   U_F60_S.mat
	Description: Infrared images for condition=unbalance; speed=60 Hz, operation=stationary;

	File name:   U_F60_S_IR_1_control.jpg
	Description: Control image for condition=unbalance; speed=60 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   U_F60_S_IR_450_control.jpg
	Description: Control image for condition=unbalance; speed=60 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   M_F5_S.mat
	Description: Infrared images for condition=misalignment; speed=5 Hz, operation=stationary;

	File name:   M_F5_S_IR_1_control.jpg
	Description: Control image for condition=misalignment; speed=5 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   M_F5_S_IR_450_control.jpg
	Description: Control image for condition=misalignment; speed=5 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   M_F15_S.mat
	Description: Infrared images for condition=misalignment; speed=15 Hz, operation=stationary;

	File name:   M_F15_S_IR_1_control.jpg
	Description: Control image for condition=misalignment; speed=15 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   M_F15_S_IR_450_control.jpg
	Description: Control image for condition=misalignment; speed=15 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   M_F50_S.mat
	Description: Infrared images for condition=misalignment; speed=50 Hz, operation=stationary;

	File name:   M_F50_S_IR_1_control.jpg
	Description: Control image for condition=misalignment; speed=50 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   M_F50_S_IR_450_control.jpg
	Description: Control image for condition=misalignment; speed=50 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   M_F60_S.mat
	Description: Infrared images for condition=misalignment; speed=60 Hz, operation=stationary;

	File name:   M_F60_S_IR_1_control.jpg
	Description: Control image for condition=misalignment; speed=60 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   M_F60_S_IR_450_control.jpg
	Description: Control image for condition=misalignment; speed=60 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   W25_F5_S.mat
	Description: Infrared images for condition=wear 25%; speed=5 Hz, operation=stationary;

	File name:   W25_F5_S_IR_1_control.jpg
	Description: Control image for condition=wear 25%; speed=5 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   W25_F5_S_IR_450_control.jpg
	Description: Control image for condition=wear 25%; speed=5 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   W25_F15_S.mat
	Description: Infrared images for condition=wear 25%; speed=15 Hz, operation=stationary;

	File name:   W25_F15_S_IR_1_control.jpg
	Description: Control image for condition=wear 25%; speed=15 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   W25_F15_S_IR_450_control.jpg
	Description: Control image for condition=wear 25%; speed=15 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   W25_F50_S.mat
	Description: Infrared images for condition=wear 25%; speed=50 Hz, operation=stationary;

	File name:   W25_F50_S_IR_1_control.jpg
	Description: Control image for condition=wear 25%; speed=50 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   W25_F50_S_IR_450_control.jpg
	Description: Control image for condition=wear 25%; speed=50 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   W25_F60_S.mat
	Description: Infrared images for condition=wear 25%; speed=60 Hz, operation=stationary;

	File name:   W25_F60_S_IR_1_control.jpg
	Description: Control image for condition=wear 25%; speed=60 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   W25_F60_S_IR_450_control.jpg
	Description: Control image for condition=wear 25%; speed=60 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   W50_F5_S.mat
	Description: Infrared images for condition=wear 50%; speed=5 Hz, operation=stationary;

	File name:   W50_F5_S_IR_1_control.jpg
	Description: Control image for condition=wear 50%; speed=5 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   W50_F5_S_IR_450_control.jpg
	Description: Control image for condition=wear 50%; speed=5 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   W50_F15_S.mat
	Description: Infrared images for condition=wear 50%; speed=15 Hz, operation=stationary;

	File name:   W50_F15_S_IR_1_control.jpg
	Description: Control image for condition=wear 50%; speed=15 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   W50_F15_S_IR_450_control.jpg
	Description: Control image for condition=wear 50%; speed=15 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   W50_F50_S.mat
	Description: Infrared images for condition=wear 50%; speed=50 Hz, operation=stationary;

	File name:   W50_F50_S_IR_1_control.jpg
	Description: Control image for condition=wear 50%; speed=50 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   W50_F50_S_IR_450_control.jpg
	Description: Control image for condition=wear 50%; speed=50 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   W50_F60_S.mat
	Description: Infrared images for condition=wear 50%; speed=60 Hz, operation=stationary;

	File name:   W50_F60_S_IR_1_control.jpg
	Description: Control image for condition=wear 50%; speed=60 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   W50_F60_S_IR_450_control.jpg
	Description: Control image for condition=wear 50%; speed=60 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   W75_F5_S.mat
	Description: Infrared images for condition=wear 75%; speed=5 Hz, operation=stationary;

	File name:   W75_F5_S_IR_1_control.jpg
	Description: Control image for condition=wear 75%; speed=5 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   W75_F5_S_IR_450_control.jpg
	Description: Control image for condition=wear 75%; speed=5 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   W75_F15_S.mat
	Description: Infrared images for condition=wear 75%; speed=15 Hz, operation=stationary;

	File name:   W75_F15_S_IR_1_control.jpg
	Description: Control image for condition=wear 75%; speed=15 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   W75_F15_S_IR_450_control.jpg
	Description: Control image for condition=wear 75%; speed=15 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   W75_F50_S.mat
	Description: Infrared images for condition=wear 75%; speed=50 Hz, operation=stationary;

	File name:   W75_F50_S_IR_1_control.jpg
	Description: Control image for condition=wear 75%; speed=50 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   W75_F50_S_IR_450_control.jpg
	Description: Control image for condition=wear 75%; speed=50 Hz; operation=stationary; magnitude=temperature, sample=450;

	File name:   W75_F60_S.mat
	Description: Infrared images for condition=wear 75%; speed=60 Hz, operation=stationary;

	File name:   W75_F60_S_IR_1_control.jpg
	Description: Control image for condition=wear 75%; speed=60 Hz; operation=stationary; magnitude=temperature, sample=1;

	File name:   W75_F60_S_IR_450_control.jpg
	Description: Control image for condition=wear 75%; speed=60 Hz; operation=stationary; magnitude=temperature, sample=450;
     
3. Relationship between files:
Not applicable

4. File format:
txt for files with information about experiments
csv for the raw data of currents, vibrations, temperatures and rotational speeds
mat for the RGB data of thermal images
jpg for the raw thermal images for reference 

5. If the dataset includes multiple files, specify the directory structure and relationships between the files:
All the files are in the same directory