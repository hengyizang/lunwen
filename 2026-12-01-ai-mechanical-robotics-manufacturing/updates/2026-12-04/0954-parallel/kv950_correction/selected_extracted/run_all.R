# MAIN ENTRYPOINT: run once in RStudio after install_packages.R.
# File > Open Project... > JEST_KV950_Reproducibility.Rproj, then source('run_all.R').

if (!file.exists(file.path("data","RAW_MANIFEST_SHA256.csv"))) {
  stop("Open the .Rproj first so the working directory is the project root.")
}
for (f in c("00_utilities.R", "01_extract_steady_state.R",
            "02_predictive_models.R", "03_validation.R", "04_publication_figures.R")) {
  source(file.path("R",f), encoding="UTF-8")
}
check_environment()
set.seed(20261124L)
for (dir in c("outputs", "outputs/figures", "outputs/tables", "outputs/metadata"))
  dir.create(dir, recursive=TRUE, showWarnings=FALSE)

# Optional checksum verification when the digest package is present.
manifest <- utils::read.csv("data/RAW_MANIFEST_SHA256.csv",stringsAsFactors=FALSE)
stopifnot(nrow(manifest)==9L)
if (requireNamespace("digest",quietly=TRUE)) {
  got <- vapply(manifest$filename,function(f) digest::digest(object=file.path("data","raw",f),
                                   algo="sha256",serialize=FALSE,file=TRUE), character(1))
  if (!all(tolower(got)==tolower(manifest$sha256))) stop("RAW SHA256 checksum mismatch!")
  message("All nine SHA-256 checksums confirmed.")
} else message("Optional package digest is not installed; SHA-256 verification skipped.")

message("Phase 1/3: importing nine RAW CSVs and extracting steady-state samples")
data <- extract_steady_state()
message("Phase 2/3: running 5 predictive baselines and 2 grouped CV protocols")
validation <- run_all_validation(data$summary)
message("Phase 3/3: rendering seven data-grounded publication figures")
make_publication_figures(data$raw, data$summary, validation)

writeLines(capture.output(sessionInfo()), "outputs/metadata/R_sessionInfo.txt")
writeLines(c(paste0("Executed: ",as.character(Sys.time())),
             "Source: nine RAW CSVs listed in data/RAW_MANIFEST_SHA256.csv",
             "No previous/invalid datasets were used.",
             "Model implementation: pure R PCHIP/Ridge/GPR/Sugeno; ranger ExtraTrees.",
             "Numerical agreement with prior Python results is NOT assumed; see IMPLEMENTATION_DIFFERENCES.md."),
           "outputs/metadata/analysis_provenance.txt")
message("DONE: outputs/figures contains 7 figures (PNG, PDF, TIFF, optional SVG)")
message("DONE: outputs/tables contains raw-derived points, OOF predictions and metrics")
