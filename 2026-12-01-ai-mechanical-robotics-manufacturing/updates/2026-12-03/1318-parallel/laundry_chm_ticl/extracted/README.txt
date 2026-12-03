Data and code for the CHM–TICL residential drying study

See the companion Supplementary Material for table definitions, experiment
populations and result summaries. Tables/S1 through Tables/S9 contain the
machine-readable files corresponding to the numbered tables in the manuscript.
Data/cases.parquet is the full library of 55,296 simulated drying cases. Q24_kg
is the nominal mass of a batch that first meets the drying criterion within 24 h,
and is zero if the criterion is not reached. P24 is the first-completion indicator;
dry_at_24 records the state of the uncollected fabric at the end of 24 h.
The Code directory contains the study modules and a worked reproduction of the
temporal test metrics. CSV files are text tables; Parquet files can be read with
pandas (read_parquet) or R (arrow::read_parquet).
