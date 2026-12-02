#!/usr/bin/env node
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const root = process.argv[2];
const out = process.argv[3];
if (!root || !out) throw new Error('usage: node analyze_trussgraph_subset.js SUBSET_ROOT OUTPUT_DIR');
fs.mkdirSync(out, {recursive: true});

const sha256 = b => crypto.createHash('sha256').update(b).digest('hex');
const csv = v => {
  const s = String(v ?? '');
  return /[",\r\n]/.test(s) ? `"${s.replaceAll('"', '""')}"` : s;
};
function walk(d) {
  return fs.readdirSync(d, {withFileTypes: true}).flatMap(e => {
    const p = path.join(d, e.name);
    return e.isDirectory() ? walk(p) : [p];
  });
}
function finiteObject(v) {
  if (typeof v === 'number') return Number.isFinite(v);
  if (Array.isArray(v)) return v.every(finiteObject);
  if (v && typeof v === 'object') return Object.values(v).every(finiteObject);
  return true;
}

const files = walk(root).filter(p => p.endsWith('.json')).sort();
const rows = [];
const anomalies = [];
const hashes = new Set();
const panelCounts = {};
const seedCounts = {};
let totalNodes = 0, totalEdges = 0, totalFaces = 0, totalForces = 0;
let maxEquilibriumResidual = 0;

for (const file of files) {
  const rel = path.relative(root, file).replaceAll(path.sep, '/');
  const buf = fs.readFileSync(file);
  const h = sha256(buf);
  hashes.add(h);
  let j;
  try { j = JSON.parse(buf); }
  catch (e) {
    anomalies.push([rel, 'invalid_json', e.message]);
    continue;
  }
  const m = rel.match(/^Fink\/p_(\d+)_seed_(\d+)\/graph_(\d+)\.json$/);
  if (!m) anomalies.push([rel, 'unexpected_path', rel]);
  const folderPanel = m ? Number(m[1]) : null;
  const folderSeed = m ? Number(m[2]) : null;
  const folderGraph = m ? Number(m[3]) : null;
  if (j.panels !== folderPanel || j.seed !== folderSeed || j.graph_id !== folderGraph) {
    anomalies.push([rel, 'path_metadata_mismatch', `json=${j.panels}/${j.seed}/${j.graph_id}`]);
  }
  if (!finiteObject(j)) anomalies.push([rel, 'non_finite_number', 'NaN or Infinity detected']);

  const nodes = Array.isArray(j.nodes) ? j.nodes : [];
  const edges = Array.isArray(j.edges) ? j.edges : [];
  const faces = Array.isArray(j.faces) ? j.faces : [];
  const forces = Array.isArray(j.forces) ? j.forces : [];
  const nodeIds = new Set(nodes.map(x => x.node_id));
  for (const e of edges) {
    if (!nodeIds.has(e.start_id) || !nodeIds.has(e.end_id)) {
      anomalies.push([rel, 'dangling_edge', `edge ${e.edge_id}: ${e.start_id}->${e.end_id}`]);
    }
  }
  const adj = new Map([...nodeIds].map(id => [id, []]));
  for (const e of edges) {
    if (adj.has(e.start_id) && adj.has(e.end_id)) {
      adj.get(e.start_id).push(e.end_id);
      adj.get(e.end_id).push(e.start_id);
    }
  }
  const seen = new Set();
  const first = nodes[0]?.node_id;
  if (first !== undefined) {
    const q = [first];
    while (q.length) {
      const n = q.shift();
      if (seen.has(n)) continue;
      seen.add(n);
      for (const v of adj.get(n) || []) if (!seen.has(v)) q.push(v);
    }
    if (seen.size !== nodes.length) anomalies.push([rel, 'disconnected_graph', `${seen.size}/${nodes.length} nodes reachable`]);
  }

  const sum = forces.reduce((a, f) => {
    a.x += Number(f.X || 0); a.y += Number(f.Y || 0); a.z += Number(f.Z || 0); return a;
  }, {x: 0, y: 0, z: 0});
  const eq = Math.max(Math.abs(sum.x), Math.abs(sum.y), Math.abs(sum.z));
  maxEquilibriumResidual = Math.max(maxEquilibriumResidual, eq);
  if (eq > 1e-8) anomalies.push([rel, 'force_equilibrium_residual', eq]);

  const maxAbs = (xs, key) => xs.reduce((m, x) => Math.max(m, Math.abs(Number(x[key] || 0))), 0);
  panelCounts[j.panels] = (panelCounts[j.panels] || 0) + 1;
  seedCounts[j.seed] = (seedCounts[j.seed] || 0) + 1;
  totalNodes += nodes.length; totalEdges += edges.length; totalFaces += faces.length; totalForces += forces.length;
  rows.push([
    rel, buf.length, h, j.panels, j.seed, j.graph_id,
    nodes.length, edges.length, faces.length, forces.length,
    j.Mass, j['Min Length'], j['Max Length'],
    maxAbs(nodes, 'Ux'), maxAbs(nodes, 'Uz'), maxAbs(edges, 'axial_f'),
    sum.x, sum.y, sum.z, eq
  ]);
}

fs.writeFileSync(path.join(out, 'representative_manifest.csv'), [
  'path,bytes,sha256,panels,seed,graph_id,nodes,edges,faces,forces,mass_coefficient,min_length_m,max_length_m,max_abs_ux_coefficient,max_abs_uz_coefficient,max_abs_axial_force_coefficient,sum_force_x,sum_force_y,sum_force_z,max_equilibrium_residual',
  ...rows.map(r => r.map(csv).join(','))
].join('\n') + '\n');

fs.writeFileSync(path.join(out, 'subset_anomalies.csv'), [
  'path,issue,detail',
  ...anomalies.map(r => r.map(csv).join(','))
].join('\n') + '\n');

const report = {
  source_record_doi: '10.5281/zenodo.21841194',
  source_file: 'Fink.zip',
  selection_rule: 'For each of 3 panel counts x 10 LHS seeds, select the lowest numeric surviving graph_id.',
  json_files: files.length,
  parsed_rows: rows.length,
  unique_sha256: hashes.size,
  panel_counts: panelCounts,
  seed_counts: seedCounts,
  total_nodes: totalNodes,
  total_edges: totalEdges,
  total_faces: totalFaces,
  total_forces: totalForces,
  anomalies: anomalies.length,
  max_force_equilibrium_residual: maxEquilibriumResidual,
  unit_interpretation: 'JSON labels use SI-looking units, but the article states stored structural responses are nominal dimensionless coefficients that require scaling by load, E, A, yield strength and density.'
};
fs.writeFileSync(path.join(out, 'subset_audit.json'), JSON.stringify(report, null, 2) + '\n');
console.log(JSON.stringify(report, null, 2));
