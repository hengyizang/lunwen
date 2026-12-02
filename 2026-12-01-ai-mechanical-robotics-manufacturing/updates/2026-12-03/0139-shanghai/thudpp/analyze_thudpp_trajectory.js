#!/usr/bin/env node
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const root = process.argv[2], out = process.argv[3];
if (!root || !out) throw new Error('usage: node analyze_thudpp_trajectory.js ROOT OUTPUT_DIR');
fs.mkdirSync(out, {recursive: true});
const csv = v => /[",\r\n]/.test(String(v)) ? '"' + String(v).replaceAll('"','""') + '"' : String(v);
const sha256 = b => crypto.createHash('sha256').update(b).digest('hex');
const files = fs.readdirSync(root).sort().flatMap(scene => {
  const d = path.join(root, scene);
  return fs.statSync(d).isDirectory() ? fs.readdirSync(d).filter(x=>x.endsWith('.txt')).map(x=>path.join(d,x)) : [];
});
const rows = [], anomalies = [], cleaned = [];
for (const file of files) {
  const scene = path.basename(path.dirname(file));
  const buf = fs.readFileSync(file);
  const lines = buf.toString('utf8').trim().split(/\r?\n/);
  const parsed = [];
  const keys = new Set();
  for (let i=0;i<lines.length;i++) {
    const a = lines[i].split('\t');
    if (a.length !== 4) { anomalies.push([scene,i+1,'column_count',a.length]); continue; }
    const frame = Number(a[0]), pedRaw = Number(a[1]), x = Number(a[2]), y = Number(a[3]);
    if (![frame,pedRaw,x,y].every(Number.isFinite)) { anomalies.push([scene,i+1,'non_finite',lines[i]]); continue; }
    if (!Number.isInteger(frame)) anomalies.push([scene,i+1,'frame_not_integer',a[0]]);
    if (!Number.isInteger(pedRaw)) anomalies.push([scene,i+1,'ped_id_not_integer',a[1]]);
    const key = frame+'|'+pedRaw;
    if (keys.has(key)) anomalies.push([scene,i+1,'duplicate_frame_ped',key]);
    keys.add(key);
    parsed.push({frame,ped:pedRaw,x,y,line:i+1});
    cleaned.push([scene,frame,pedRaw,x,y]);
  }
  const frameMap = new Map(), trackMap = new Map();
  for (const r of parsed) {
    if (!frameMap.has(r.frame)) frameMap.set(r.frame,0);
    frameMap.set(r.frame,frameMap.get(r.frame)+1);
    if (!trackMap.has(r.ped)) trackMap.set(r.ped,[]);
    trackMap.get(r.ped).push(r);
  }
  let gapCount=0, nonMonotonic=0, maxGap=0;
  const trackLengths=[];
  for (const tr of trackMap.values()) {
    tr.sort((a,b)=>a.frame-b.frame);
    trackLengths.push(tr.length);
    for(let i=1;i<tr.length;i++) {
      const d=tr[i].frame-tr[i-1].frame;
      if(d<=0) nonMonotonic++;
      if(d!==10) gapCount++;
      maxGap=Math.max(maxGap,d);
    }
  }
  const frames=[...frameMap.keys()].sort((a,b)=>a-b);
  const counts=[...frameMap.values()].sort((a,b)=>a-b);
  const xs=parsed.map(r=>r.x), ys=parsed.map(r=>r.y);
  const base=path.basename(file);
  const bm=base.match(/_x\[(-?[0-9.]+),(-?[0-9.]+)\]_y\[(-?[0-9.]+),(-?[0-9.]+)\]\.txt$/);
  const declared=bm?bm.slice(1).map(Number):[null,null,null,null];
  const outside=parsed.filter(r=>bm && (r.x<declared[0] || r.x>declared[1] || r.y<declared[2] || r.y>declared[3]));
  const missingFrameSlots=frames.length ? ((frames.at(-1)-frames[0])/10+1)-frames.length : 0;
  const peds=[...trackMap.keys()].sort((a,b)=>a-b);
  const missingPedIds=peds.length ? (peds.at(-1)-peds[0]+1)-peds.length : 0;
  const q=(a,p)=>a.length?a[Math.min(a.length-1,Math.floor((a.length-1)*p))]:null;
  rows.push([
    scene,path.relative(root,file).replaceAll(path.sep,'/'),buf.length,sha256(buf),parsed.length,
    frames.length,frames[0],frames.at(-1),trackMap.size,
    Math.min(...trackLengths),q(trackLengths.sort((a,b)=>a-b),0.5),Math.max(...trackLengths),
    Math.min(...counts),q(counts,0.5),Math.max(...counts),
    Math.min(...xs),Math.max(...xs),Math.min(...ys),Math.max(...ys),
    gapCount,maxGap,nonMonotonic,missingFrameSlots,missingPedIds,
    declared[0],declared[1],declared[2],declared[3],outside.length
  ]);
}
fs.writeFileSync(path.join(out,'trajectory_scene_audit.csv'),[
  'scene,path,bytes,sha256,rows,unique_frames,min_frame,max_frame,unique_ped_ids,min_track_rows,median_track_rows,max_track_rows,min_pedestrians_per_frame,median_pedestrians_per_frame,max_pedestrians_per_frame,min_x,max_x,min_y,max_y,non_10_frame_gaps,max_frame_gap,non_monotonic_steps,missing_10_frame_slots,missing_pedestrian_ids,declared_min_x,declared_max_x,declared_min_y,declared_max_y,rows_outside_declared_bounds',
  ...rows.map(r=>r.map(csv).join(','))
].join('\n')+'\n');
fs.writeFileSync(path.join(out,'trajectory_clean.csv'),[
  'scene,frame_id,pedestrian_id,x_m,y_m',
  ...cleaned.map(r=>r.map(csv).join(','))
].join('\n')+'\n');
fs.writeFileSync(path.join(out,'trajectory_anomalies.csv'),[
  'scene,line,issue,detail',
  ...anomalies.map(r=>r.map(csv).join(','))
].join('\n')+'\n');
const report={
  source_doi:'10.5281/zenodo.18459791',
  source_file:'Trajectory_Dataset.zip',
  scenes:rows.length,
  total_rows:rows.reduce((a,r)=>a+r[4],0),
  summed_scene_unique_frames:rows.reduce((a,r)=>a+r[5],0),
  summed_scene_unique_pedestrian_ids:rows.reduce((a,r)=>a+r[8],0),
  anomalies:anomalies.length,
  note:'Pedestrian IDs restart within each scene, so scene + pedestrian_id is the track key. The paper reports 6,363 sampled frames and 1,257 tracks; the current official ZIP contains 6,343 scene-unique frame IDs and 1,259 scene-local pedestrian IDs. The abstract phrase over 6,000 pedestrian trajectories conflates frames with tracks.'
};
fs.writeFileSync(path.join(out,'trajectory_audit.json'),JSON.stringify(report,null,2)+'\n');
console.log(JSON.stringify(report,null,2));
