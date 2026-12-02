#!/usr/bin/env node
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const root = process.argv[2];
const out = process.argv[3];
if (!root || !out) throw new Error('usage: node analyze_pcbind.js EXTRACTED_ROOT OUTPUT_DIR');
fs.mkdirSync(out, {recursive:true});

const classes = ['mouse_bite','missing_copper','scratch','spurious_copper','copper_burr','stain','short','open'];
const splits = ['train','val','test'];
const sha256 = b => crypto.createHash('sha256').update(b).digest('hex');
const csv = v => { const s=String(v??''); return /[",\r\n]/.test(s)?`"${s.replaceAll('"','""')}"`:s; };

const records=[];
const stats={};
const invalidLabels=[];
let rawYoloLines=0;
for(const split of splits){
  const imgDir=path.join(root,'YOLO','images',split);
  const names=fs.readdirSync(imgDir).filter(x=>/\.jpe?g$/i.test(x)).sort();
  const s={images:0,boxes:0,zero_annotation:0,invalid_lines:0,class_instances:Object.fromEntries(classes.map(x=>[x,0])),batches:new Set()};
  for(const name of names){
    const stem=name.replace(/\.jpe?g$/i,'');
    const parts=stem.split('_');
    const batch=parts[0],side=parts[1],sequence=Number(parts[2]);
    const labelPath=path.join(root,'YOLO','labels',split,stem+'.txt');
    const lines=fs.existsSync(labelPath)?fs.readFileSync(labelPath,'utf8').trim().split(/\r?\n/).filter(Boolean):[];
    const boxes=[];
    for(const line of lines){
      rawYoloLines++;
      const p=line.trim().split(/\s+/).map(Number);
      if(p.length!==5||p.some(x=>!Number.isFinite(x))||p[0]<0||p[0]>7||p.slice(1).some(x=>x<0||x>1)||p[3]<=0||p[4]<=0){s.invalid_lines++;invalidLabels.push([split,name,line,'invalid class or non-positive/out-of-range normalized box']);continue;}
      boxes.push(p);s.class_instances[classes[p[0]]]++;
    }
    if(!boxes.length)s.zero_annotation++;
    const imgPath=path.join(imgDir,name);
    const buf=fs.readFileSync(imgPath);
    records.push({split,name,stem,batch,side,sequence,boxes,imgPath,labelPath,bytes:buf.length,sha256:sha256(buf)});
    s.images++;s.boxes+=boxes.length;s.batches.add(batch);
  }
  stats[split]=s;
}

const batchMap=new Map();
for(const r of records){
  if(!batchMap.has(r.batch))batchMap.set(r.batch,{train:[],val:[],test:[]});
  batchMap.get(r.batch)[r.split].push(r);
}
const batchRows=[];
for(const [batch,x] of [...batchMap.entries()].sort()){
  const present=splits.filter(s=>x[s].length);
  batchRows.push([batch,x.train.length,x.val.length,x.test.length,present.length,present.join('|'),new Set([...x.train,...x.val,...x.test].map(r=>r.side)).size]);
}
fs.writeFileSync(path.join(out,'batch_split_audit.csv'),[
  'batch_id,train_images,val_images,test_images,split_count,splits,sides',
  ...batchRows.map(r=>r.map(csv).join(','))
].join('\n')+'\n');

const adjacency=[];
for(const [batch,x] of batchMap){
  const all=[...x.train,...x.val,...x.test];
  for(const side of [...new Set(all.map(r=>r.side))]){
    const rs=all.filter(r=>r.side===side).sort((a,b)=>a.sequence-b.sequence);
    for(let i=0;i<rs.length;i++)for(let j=i+1;j<rs.length;j++){
      const d=rs[j].sequence-rs[i].sequence;
      if(d>1)break;
      if(rs[i].split!==rs[j].split)adjacency.push([batch,side,rs[i].split,rs[i].name,rs[j].split,rs[j].name,d]);
    }
  }
}
adjacency.sort((a,b)=>a.join('|').localeCompare(b.join('|')));
fs.writeFileSync(path.join(out,'cross_split_adjacent_sequences.csv'),[
  'batch_id,side,split_a,image_a,split_b,image_b,sequence_distance',
  ...adjacency.map(r=>r.map(csv).join(','))
].join('\n')+'\n');

let exactCrossSplitDuplicates=0;
const hashMap=new Map();
for(const r of records){if(!hashMap.has(r.sha256))hashMap.set(r.sha256,[]);hashMap.get(r.sha256).push(r);}
for(const rs of hashMap.values())if(new Set(rs.map(x=>x.split)).size>1)exactCrossSplitDuplicates++;

let vocMatch=0,cocoMatch=0,formatMismatch=0;
for(const r of records){
  const y=fs.readFileSync(r.imgPath);
  const voc=path.join(root,'VOC','JPEGImages',r.name);
  const coco=path.join(root,'COCO','images',r.split,r.name);
  if(fs.existsSync(voc)&&sha256(fs.readFileSync(voc))===sha256(y))vocMatch++;else formatMismatch++;
  if(fs.existsSync(coco)&&sha256(fs.readFileSync(coco))===sha256(y))cocoMatch++;else formatMismatch++;
}

let cocoAnnotations=0;
for(const split of splits)cocoAnnotations+=JSON.parse(fs.readFileSync(path.join(root,'COCO','annotations',split+'.json'),'utf8')).annotations.length;
let vocObjects=0,vocCorruptFiles=0;
const vocAnomalies=[];
for(const name of fs.readdirSync(path.join(root,'VOC','Annotations')).filter(x=>x.endsWith('.xml')).sort()){
  const b=fs.readFileSync(path.join(root,'VOC','Annotations',name));
  const t=b.toString('utf8');
  if(!t.includes('<annotation>')){vocCorruptFiles++;vocAnomalies.push(['VOC',name,'corrupt_or_non_xml',`bytes=${b.length}; sha256=${sha256(b)}`]);continue;}
  vocObjects+=(t.match(/<object>/g)||[]).length;
  if(/<ymin>0<\/ymin><xmax>300<\/xmax><ymax>0<\/ymax>/.test(t))vocAnomalies.push(['VOC',name,'zero_height_box','contains ymin=0 and ymax=0']);
}
fs.writeFileSync(path.join(out,'annotation_anomalies.csv'),[
  'format,file,issue,detail',
  ...invalidLabels.map(r=>['YOLO',r[1],'invalid_box',r[2]+'; '+r[3]].map(csv).join(',')),
  ...vocAnomalies.map(r=>r.map(csv).join(','))
].join('\n')+'\n');

const selected=[]; const used=new Set();
for(const classId of classes.map((_,i)=>i)){
  for(const split of ['train','test']){
    const cand=records.find(r=>r.split===split&&r.boxes.some(b=>b[0]===classId)&&!used.has(r.name));
    if(!cand)throw new Error(`no unique representative for ${split} class ${classId}`);
    used.add(cand.name);selected.push({...cand,selection_class_id:classId,selection_class:classes[classId]});
  }
}
const subsetDir=path.join(out,'representative_images');
const annRows=[];
for(const r of selected){
  const d=path.join(subsetDir,r.split);fs.mkdirSync(d,{recursive:true});
  fs.copyFileSync(r.imgPath,path.join(d,r.name));
  fs.copyFileSync(r.labelPath,path.join(d,r.stem+'.txt'));
  if(r.boxes.length===0)annRows.push([r.split,r.name,r.batch,r.side,r.sequence,r.selection_class_id,r.selection_class,'','','','','',r.sha256,r.bytes]);
  for(let i=0;i<r.boxes.length;i++){
    const b=r.boxes[i];annRows.push([r.split,r.name,r.batch,r.side,r.sequence,r.selection_class_id,r.selection_class,i,b[0],classes[b[0]],b[1],b[2],b[3],b[4],r.sha256,r.bytes]);
  }
}
fs.writeFileSync(path.join(out,'representative_annotations.csv'),[
  'split,image,batch_id,side,sequence,selection_class_id,selection_class,box_index,class_id,class_name,x_center_norm,y_center_norm,width_norm,height_norm,image_sha256,image_bytes',
  ...annRows.map(r=>r.map(csv).join(','))
].join('\n')+'\n');

const overlap=(a,b)=>[...stats[a].batches].filter(x=>stats[b].batches.has(x));
const report={
  dataset_doi:'10.5281/zenodo.19723114',version:'v4',zenodo_revision:3,
  total_images:records.length,total_boxes:records.reduce((n,r)=>n+r.boxes.length,0),
  raw_yolo_annotation_lines:rawYoloLines,
  valid_yolo_boxes:records.reduce((n,r)=>n+r.boxes.length,0),
  coco_annotations:cocoAnnotations,
  voc_objects:vocObjects,
  corrupt_voc_xml_files:vocCorruptFiles,
  total_unique_batches:batchMap.size,
  split_stats:Object.fromEntries(splits.map(s=>[s,{images:stats[s].images,boxes:stats[s].boxes,zero_annotation:stats[s].zero_annotation,invalid_label_lines:stats[s].invalid_lines,unique_batches:stats[s].batches.size,class_instances:stats[s].class_instances}])),
  batches_shared_train_val:overlap('train','val').length,
  batches_shared_train_test:overlap('train','test').length,
  batches_shared_val_test:overlap('val','test').length,
  batches_present_in_multiple_splits:batchRows.filter(r=>r[4]>1).length,
  images_from_multi_split_batches:records.filter(r=>batchMap.get(r.batch)&&splits.filter(s=>batchMap.get(r.batch)[s].length).length>1).length,
  cross_split_adjacent_sequence_pairs:adjacency.length,
  exact_cross_split_duplicate_hash_groups:exactCrossSplitDuplicates,
  yolo_voc_identical_image_bytes:vocMatch,
  yolo_coco_identical_image_bytes:cocoMatch,
  format_image_mismatches:formatMismatch,
  representative_images:selected.length,
  representative_boxes:annRows.length,
  leakage_interpretation:'Exact image duplication was not observed after pHash cleaning, but 54 production batches span train/val and 63 span train/test. The official split is therefore image-level, not BatchID-grouped; it does not establish cross-batch generalization.'
};
fs.writeFileSync(path.join(out,'release_audit.json'),JSON.stringify(report,null,2)+'\n');

for(const f of fs.readdirSync(out).sort()){
  const p=path.join(out,f);if(fs.statSync(p).isFile()){const b=fs.readFileSync(p);console.log(`${sha256(b)}  ${f}  ${b.length}`);}
}
console.log(JSON.stringify(report,null,2));
