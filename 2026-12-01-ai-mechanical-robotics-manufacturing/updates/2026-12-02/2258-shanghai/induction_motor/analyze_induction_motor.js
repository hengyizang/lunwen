#!/usr/bin/env node
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const root = process.argv[2];
const outDir = process.argv[3];
if (!root || !outDir) {
  console.error('usage: node analyze_induction_motor.js EXTRACTED_ROOT OUTPUT_DIR');
  process.exit(2);
}
fs.mkdirSync(outDir, {recursive: true});

function walk(dir) {
  const out = [];
  for (const ent of fs.readdirSync(dir, {withFileTypes: true})) {
    const p = path.join(dir, ent.name);
    if (ent.isDirectory()) out.push(...walk(p));
    else if (ent.isFile() && ent.name.toLowerCase().endsWith('.csv')) out.push(p);
  }
  return out.sort((a, b) => a.localeCompare(b));
}

function sha256(buf) {
  return crypto.createHash('sha256').update(buf).digest('hex');
}

function csv(v) {
  const s = String(v ?? '');
  return /[",\n\r]/.test(s) ? `"${s.replaceAll('"', '""')}"` : s;
}

function faultMeta(filename) {
  const n = filename.toUpperCase().replace('.CSV', '').replaceAll('_', ' ');
  if (n.includes('NORMAL')) return ['normal', 0];
  if (n.includes('LOOSE')) return ['loose', 1];
  if (n.includes('HORIZONTAL') && (n.includes('3MM') || n.includes('3 MM'))) return ['horizontal_misalignment_3mm', 2];
  if (n.includes('HORIZONTAL') && (n.includes('5MM') || n.includes('5 MM'))) return ['horizontal_misalignment_5mm', 3];
  if (n.includes('VERTICAL') && (n.includes('3MM') || n.includes('3 MM'))) return ['vertical_misalignment_3mm', 4];
  if (n.includes('VERTICAL') && (n.includes('5MM') || n.includes('5 MM'))) return ['vertical_misalignment_5mm', 5];
  throw new Error(`unknown fault filename: ${filename}`);
}

const files = walk(root);
if (files.length !== 60) throw new Error(`expected 60 CSV files, found ${files.length}`);

const manifest = [];
const subsetRows = [];
let totalRows = 0;
let totalBytes = 0;
let totalInvalid = 0;
let headerVariants = new Set();
const globalMin = Array(6).fill(Infinity);
const globalMax = Array(6).fill(-Infinity);

for (const file of files) {
  const rel = path.relative(root, file).split(path.sep).join('/');
  const [loadDir, speedDir] = rel.split('/');
  const load = loadDir === 'LOAD_5KG' ? 'load_5kg' : loadDir === 'NO LOAD' ? 'no_load' : (() => { throw new Error(`unknown load: ${loadDir}`); })();
  const speedHz = Number(speedDir.replace(/HZ$/i, ''));
  const [fault, label] = faultMeta(path.basename(file));
  const buf = fs.readFileSync(file);
  totalBytes += buf.length;
  const text = buf.toString('utf8').replaceAll('\r\n', '\n').replaceAll('\r', '\n');
  const lines = text.endsWith('\n') ? text.slice(0, -1).split('\n') : text.split('\n');
  const header = lines.shift();
  headerVariants.add(header);
  const valid = [];
  let invalidRows = 0;
  for (let i = 0; i < lines.length; i++) {
    if (!lines[i]) continue;
    const cols = lines[i].split(',');
    if (cols.length !== 6) { invalidRows++; continue; }
    const nums = cols.map(Number);
    if (nums.some(x => !Number.isFinite(x))) { invalidRows++; continue; }
    for (let c = 0; c < 6; c++) {
      if (nums[c] < globalMin[c]) globalMin[c] = nums[c];
      if (nums[c] > globalMax[c]) globalMax[c] = nums[c];
    }
    valid.push({row: i + 1, nums});
  }
  totalRows += valid.length;
  totalInvalid += invalidRows;
  const wanted = new Set();
  for (let j = 0; j < 100; j++) wanted.add(Math.round(j * (valid.length - 1) / 99));
  for (const idx of [...wanted].sort((a,b)=>a-b)) {
    const rec = valid[idx];
    subsetRows.push([
      rel, load, speedHz, fault, label, rec.row,
      ((rec.row - 1) / 4000).toFixed(6), ...rec.nums
    ]);
  }
  const split = speedHz <= 30 ? 'train' : speedHz === 40 ? 'validation' : 'test';
  manifest.push({
    source_path: rel,
    load,
    speed_hz: speedHz,
    fault,
    label,
    original_header: header,
    data_rows: valid.length,
    invalid_rows: invalidRows,
    bytes: buf.length,
    sha256: sha256(buf),
    recommended_cross_speed_split: split
  });
}

const manifestHeader = ['source_path','load','speed_hz','fault','label','original_header','data_rows','invalid_rows','bytes','sha256','recommended_cross_speed_split'];
const manifestCsv = [manifestHeader.join(','), ...manifest.map(r => manifestHeader.map(k => csv(r[k])).join(','))].join('\n') + '\n';
fs.writeFileSync(path.join(outDir, 'source_file_manifest.csv'), manifestCsv);

const subsetHeader = ['source_path','load','speed_hz','fault','label','original_row','sample_time_s','x1_g','y1_g','z1_g','x2_g','y2_g','z2_g'];
const subsetCsv = [subsetHeader.join(','), ...subsetRows.map(r => r.map(csv).join(','))].join('\n') + '\n';
fs.writeFileSync(path.join(outDir, 'representative_subset_100_rows_per_file.csv'), subsetCsv);

const splitHeader = ['source_path','load','speed_hz','fault','label','split','split_rationale'];
const splitCsv = [splitHeader.join(','), ...manifest.map(r => [r.source_path,r.load,r.speed_hz,r.fault,r.label,r.recommended_cross_speed_split,'grouped by whole source file; 10-30 Hz train, 40 Hz validation, 50 Hz test'].map(csv).join(','))].join('\n') + '\n';
fs.writeFileSync(path.join(outDir, 'recommended_cross_speed_split.csv'), splitCsv);

const countsByLoad = Object.fromEntries(['load_5kg','no_load'].map(k => [k, manifest.filter(x => x.load === k).reduce((s,x)=>s+x.data_rows,0)]));
const countsBySpeed = Object.fromEntries([10,20,30,40,50].map(k => [String(k), manifest.filter(x => x.speed_hz === k).reduce((s,x)=>s+x.data_rows,0)]));
const countsByFault = Object.fromEntries([...new Set(manifest.map(x=>x.fault))].sort().map(k => [k, manifest.filter(x => x.fault === k).reduce((s,x)=>s+x.data_rows,0)]));
const report = {
  source_dataset_doi: '10.6084/m9.figshare.31746343.v1',
  source_dataset_version: 1,
  csv_files: manifest.length,
  raw_csv_bytes_uncompressed: totalBytes,
  valid_data_rows: totalRows,
  invalid_data_rows: totalInvalid,
  rows_per_file_min: Math.min(...manifest.map(x=>x.data_rows)),
  rows_per_file_max: Math.max(...manifest.map(x=>x.data_rows)),
  original_headers: [...headerVariants],
  observed_columns: 6,
  observed_label_column: false,
  channel_order_from_author_readme: ['X1','Y1','Z1','X2','Y2','Z2'],
  channel_unit_from_author_readme: 'g',
  value_min_by_channel: Object.fromEntries(['X1','Y1','Z1','X2','Y2','Z2'].map((k,i)=>[k,globalMin[i]])),
  value_max_by_channel: Object.fromEntries(['X1','Y1','Z1','X2','Y2','Z2'].map((k,i)=>[k,globalMax[i]])),
  rows_by_load: countsByLoad,
  rows_by_speed_hz: countsBySpeed,
  rows_by_fault: countsByFault,
  representative_subset_rows: subsetRows.length,
  representative_subset_method: '100 deterministic evenly spaced rows from each of 60 source CSV files; no interpolation or value changes; provenance columns added',
  recommended_split: 'whole-file grouped cross-speed split: 10/20/30 Hz train, 40 Hz validation, 50 Hz test',
  leakage_warning: 'The paper reports a stratified random 80:20 split after 100-sample rolling-window feature extraction. Adjacent windows from the same 10-second source file can therefore enter both train and test sets. Scaling/outlier handling is also described before the split. Treat headline metrics as high leakage risk, not cross-speed generalization evidence.'
};
fs.writeFileSync(path.join(outDir, 'data_quality_report.json'), JSON.stringify(report, null, 2) + '\n');

for (const name of fs.readdirSync(outDir).sort()) {
  const p = path.join(outDir, name);
  const b = fs.readFileSync(p);
  console.log(`${sha256(b)}  ${name}  ${b.length} bytes`);
}
console.log(JSON.stringify(report, null, 2));
