function [X,Y,Trace,rawAudit,qa]=gfrp_build_frozen_from_raw(rawFile,referenceFile)
%GFRP_BUILD_FROZEN_FROM_RAW Reproduce the immutable GFRP v1 tables.
%   Build X_inputs/Y_targets/Trace_splits from the deposited source worksheet.
%   Reference frozen v1 supplies the LOCKED group-fold lookup and verifies
%   every reconstructed cell. No target, post-failure column, or sample ID
%   is included as a predictor. Only the four matched control entries are dropped.
    root=fileparts(fileparts(fileparts(mfilename('fullpath'))));
    if nargin<1 || isempty(rawFile)
        rawFile=fullfile(root,'data','raw','GFRP_single_bolt_source.xlsx');
    end
    if nargin<2 || isempty(referenceFile)
        referenceFile=fullfile(root,'data','processed','GFRP_frozen.xlsx');
    end
    expectedRaw='f627381d823a5e74d611d792da7b5c6df7a067f8958d106f8f9e5f1eda7c7a3b';
    expectedReference='0799355e51f553b57a137e856f8f1f674bc286ceeebf2ceac53e064b1b133936';
    rawSHA=gfrp_curation_sha256(rawFile); referenceSHA=gfrp_curation_sha256(referenceFile);
    if ~strcmp(rawSHA,expectedRaw) || ~strcmp(referenceSHA,expectedReference)
        error('GFRP:SourceIdentity', ...
            'Workbook SHA-256 does not match the deposited source/model-input workbook.');
    end
    C=readcell(rawFile,'Sheet','Single-bolted connection', ...
        'Range','A1:U329','UseExcel',false);
    if size(C,1)<329 || size(C,2)<21
        error('GFRP:RawShape','Expected source cells A1:U329.');
    end
    headers={'Connection type','Specimen','PGFRP type','GFS type', ...
        'GFS layer No.','tGFRP (mm)','tGFM (mm)','tUD (mm)','tGFS (mm)', ...
        'd (mm)','e (mm)','w (mm)','e/d','w/d','Failure load (kN)','Failure mode '};
    for j=1:numel(headers)
        if strtrim(string(C{1,j}))~=strtrim(string(headers{j}))
            error('GFRP:RawHeader','Unexpected header in column %d.',j);
        end
    end

    % Legend R:U defines the empirical meaning of Mode 1,...,Mode 7.
    legendMode=strings(7,1); legendGFS=strings(7,1);
    legendGFM=strings(7,1); legendUD=strings(7,1);
    for r=2:329
        if isBlank(C{r,18}), continue; end
        tag=asText(C{r,18},'legend mode');
        mt=regexp(char(tag),'^Mode ([1-7])$','tokens','once');
        if isempty(mt), error('GFRP:Legend','Invalid legend label at R%d.',r); end
        k=str2double(mt{1});
        if legendMode(k)~="", error('GFRP:Legend','Duplicate Mode %d legend.',k); end
        legendMode(k)=tag; legendGFS(k)=asText(C{r,19},'legend GFS');
        legendGFM(k)=asText(C{r,20},'legend GFM');
        legendUD(k)=asText(C{r,21},'legend UD');
    end
    if any(legendMode=="")
        error('GFRP:Legend','All seven empirical failure-mode definitions are required.');
    end

    nAudit=328; excelRows=(2:329)';
    auditSpecimen=strings(nAudit,1); auditCampaign=NaN(nAudit,1);
    auditStatus=strings(nAudit,1); auditReason=strings(nAudit,1);
    auditMatched=NaN(nAudit,1); auditRecord=strings(nAudit,1);
    auditConfig=strings(nAudit,1); auditLoad=NaN(nAudit,1);
    auditMode=strings(nAudit,1);
    raw=table(); separators=[];
    for r=2:329
        a=r-1;
        if isBlank(C{r,15})
            if any(~cellfun(@isBlank,C(r,1:16)))
                error('GFRP:Separator','Row %d has specimen cells but no load.',r);
            end
            separators(end+1)=r; %#ok<AGROW>
            auditStatus(a)="SEPARATOR"; auditReason(a)="Blank separator within source data";
            continue;
        end
        campaign=asNumber(C{r,1},'campaign',r);
        specimen=asText(C{r,2},'specimen');
        grade=asText(C{r,3},'grade');
        stack=asText(C{r,4},'GFS stack');
        layers=asNumber(C{r,5},'layer count',r);
        tgfrp=asNumber(C{r,6},'tGFRP',r);
        tgfm=asNumber(C{r,7},'tGFM',r);
        tud=asNumber(C{r,8},'tUD',r);
        tgfs=asNumber(C{r,9},'tGFS',r);
        d=asNumber(C{r,10},'d',r);
        e=asNumber(C{r,11},'e',r);
        w=asNumber(C{r,12},'w',r);
        y=asNumber(C{r,15},'failure load',r);
        mode=asText(C{r,16},'failure mode');
        if ~ismember(campaign,[1,2,3]) || ~ismember(grade,["C100B","C150"]) || ...
                layers~=round(layers) || layers<0 || tgfs<0 || ...
                tgfrp<=0 || tgfm<0 || tud<0 || d<=0 || e<=d || w<=d || y<=0
            error('GFRP:RawGeometry','Invalid raw geometry/load at Excel row %d.',r);
        end
        if abs(tgfrp-tgfm-tud)>1e-9 || ...
                ((layers==0)~=(tgfs==0)) || ((layers==0)~=(stack=="0"))
            error('GFRP:RawIdentity','Thickness or GFS identity invalid at Excel row %d.',r);
        end
        checkRatioCell(C{r,13},e/d,r,'K');
        checkRatioCell(C{r,14},w/d,r,'L');
        if ~ismember(mode,legendMode)
            error('GFRP:RawMode','Unknown failure label in P%d.',r);
        end
        item=table(r,specimen,campaign,grade,stack,layers,tgfrp,tgfm,tud,tgfs, ...
            d,e,w,e/d,w/d,y,mode, ...
            'VariableNames',{'source_excel_row','source_specimen','campaign_id', ...
            'pgfrp_grade','gfs_stack_code','gfs_layer_count','t_gfrp_mm', ...
            't_gfm_mm','t_ud_mm','t_gfs_mm','d_mm','e_mm','w_mm', ...
            'e_over_d','w_over_d','failure_load_kN','failure_mode'});
        if isempty(raw), raw=item; else, raw=[raw;item]; end %#ok<AGROW>
        auditSpecimen(a)=specimen; auditCampaign(a)=campaign;
        auditStatus(a)="RETAINED"; auditReason(a)="Measured specimen";
        auditLoad(a)=y; auditMode(a)=mode;
    end
    if height(raw)~=320 || ~isequal(separators,[42,71,100,141,182,219,256,293])
        error('GFRP:RawCount','Expected 320 measurements and 8 known separators.');
    end
    if numel(unique(raw.source_specimen))~=320
        error('GFRP:RawIDs','Raw specimen names are not unique.');
    end

    % These four Type 2 records duplicate every measured field in Type 1.
    % Physical identity itself cannot be independently proven from the XLSX.
    exclude=[101 102 103 104]; retain=[2 3 4 5];
    comparison={'pgfrp_grade','gfs_stack_code','gfs_layer_count', ...
        't_gfrp_mm','t_gfm_mm','t_ud_mm','t_gfs_mm','d_mm','e_mm','w_mm', ...
        'e_over_d','w_over_d','failure_load_kN','failure_mode'};
    for k=1:4
        ix=find(raw.source_excel_row==exclude(k));
        iy=find(raw.source_excel_row==retain(k));
        if numel(ix)~=1 || numel(iy)~=1 || ...
                raw.campaign_id(ix)~=2 || raw.campaign_id(iy)~=1 || ...
                raw.source_specimen(ix)~=string(sprintf('NS-16-3-%d',k)) || ...
                raw.source_specimen(iy)~=string(sprintf('NS-16-%d',k))
            error('GFRP:ReusedControls','Duplicate provenance does not match at pair %d.',k);
        end
        for j=1:numel(comparison)
            col=comparison{j}; v=raw.(col); left=v(ix); right=v(iy);
            if isnumeric(left), same=abs(left-right)<1e-10;
            else, same=string(left)==string(right); end
            if ~same
                error('GFRP:ReusedControls', ...
                    'Source rows %d and %d disagree in %s.',exclude(k),retain(k),col);
            end
        end
        a=exclude(k)-1;
        auditStatus(a)="EXCLUDED_REUSED_CONTROL";
        auditReason(a)="Same measured specimen reused in Type 1 and Type 2";
        auditMatched(a)=retain(k);
    end
    raw=raw(~ismember(raw.source_excel_row,exclude),:);
    if height(raw)~=316 || numel(unique(raw.source_specimen))~=316
        error('GFRP:CleanCount','Exactly 316 distinct physical measurements expected.');
    end

    n=height(raw); record_id=compose('OBS_%04d',(1:n)');
    key=strings(n,1);
    for i=1:n
        key(i)=string(sprintf('%s|%s|%d|%.12g|%.12g|%.12g', ...
            char(raw.pgfrp_grade(i)),char(raw.gfs_stack_code(i)), ...
            raw.gfs_layer_count(i),raw.d_mm(i),raw.e_mm(i),raw.w_mm(i)));
    end
    [uniqueKey,~,groupIdx]=unique(key,'stable');
    if numel(uniqueKey)~=91, error('GFRP:GroupCount','Expected 91 nominal geometries.'); end
    configuration_id=compose('CFG_%03d',groupIdx);
    replicate_in_configuration=zeros(n,1); groupCounts=zeros(91,1);
    for i=1:n
        groupCounts(groupIdx(i))=groupCounts(groupIdx(i))+1;
        replicate_in_configuration(i)=groupCounts(groupIdx(i));
    end
    if sum(groupCounts==3)~=48 || sum(groupCounts==4)~=43
        error('GFRP:GroupSizes','Unexpected replicate structure.');
    end

    X=table(record_id,raw.pgfrp_grade,raw.gfs_stack_code, ...
        raw.gfs_layer_count,raw.t_gfrp_mm,raw.t_gfm_mm,raw.t_ud_mm, ...
        raw.t_gfs_mm,raw.d_mm,raw.e_mm,raw.w_mm,raw.e_over_d,raw.w_over_d, ...
        'VariableNames',{'record_id','pgfrp_grade','gfs_stack_code', ...
        'gfs_layer_count','t_gfrp_mm','t_gfm_mm','t_ud_mm','t_gfs_mm', ...
        'd_mm','e_mm','w_mm','e_over_d','w_over_d'});
    gfs_failure=strings(n,1); gfm_failure=strings(n,1);
    ud_failure=strings(n,1);
    for k=1:7
        take=raw.failure_mode==legendMode(k);
        gfs_failure(take)=legendGFS(k);
        gfm_failure(take)=legendGFM(k);
        ud_failure(take)=legendUD(k);
    end
    Y=table(record_id,raw.failure_load_kN,raw.failure_mode, ...
        gfs_failure,gfm_failure,ud_failure, ...
        'VariableNames',{'record_id','failure_load_kN','failure_mode', ...
        'gfs_failure','gfm_failure','ud_failure'});

    % The original scikit-learn 1.8 GroupKFold(shuffle,seed=42) assignments
    % are immutable. Resolve by reconstructed CFG IDs, never by MATLAB RNG.
    refX=readtable(referenceFile,'Sheet','X_inputs','UseExcel',false);
    refY=readtable(referenceFile,'Sheet','Y_targets','UseExcel',false);
    refT=readtable(referenceFile,'Sheet','Trace_splits','UseExcel',false);
    compareTables(X,refX,'X_inputs');
    compareTables(Y,refY,'Y_targets');
    [known,loc]=ismember(configuration_id,string(refT.configuration_id));
    if ~all(known), error('GFRP:FoldMap','New group absent from locked reference.'); end
    grouped_cv_fold=double(refT.grouped_cv_fold(loc));
    Trace=table(record_id,configuration_id,raw.source_excel_row, ...
        raw.source_specimen,raw.campaign_id,replicate_in_configuration, ...
        grouped_cv_fold, ...
        'VariableNames',{'record_id','configuration_id','source_excel_row', ...
        'source_specimen','campaign_id','replicate_in_configuration', ...
        'grouped_cv_fold'});
    compareTables(Trace,refT,'Trace_splits');
    for i=1:n
        a=raw.source_excel_row(i)-1;
        auditRecord(a)=record_id(i); auditConfig(a)=configuration_id(i);
    end
    rawAudit=table(excelRows,auditSpecimen,auditCampaign,auditStatus, ...
        auditReason,auditMatched,auditRecord,auditConfig,auditLoad,auditMode, ...
        'VariableNames',{'source_excel_row','source_specimen','campaign_id', ...
        'status','reason','matched_retained_excel_row','record_id', ...
        'configuration_id','failure_load_kN','failure_mode'});
    groupFold=accumarray(groupIdx,grouped_cv_fold,[],@(z)numel(unique(z)));
    if any(groupFold~=1)
        error('GFRP:GroupLeakage','A nominal configuration crosses outer folds.');
    end
    qa=struct('status','FROZEN_V1_REPRODUCED','source_sha256',rawSHA, ...
        'frozen_reference_sha256',referenceSHA,'source_measurements',320, ...
        'separator_rows',separators,'excluded_excel_rows',exclude, ...
        'retained_records',n,'configurations',numel(uniqueKey), ...
        'source_formula_ratios_materialized',640, ...
        'group_fold_origin','Locked reference; sklearn 1.8 GroupKFold shuffle seed 42', ...
        'grade_counts',[sum(X.pgfrp_grade=="C100B"),sum(X.pgfrp_grade=="C150")]);
end

function compareTables(actual,expected,sheet)
    if height(actual)~=height(expected) || ...
            ~isequal(actual.Properties.VariableNames,expected.Properties.VariableNames)
        error('GFRP:ReferenceMismatch','%s dimensions or columns differ.',sheet);
    end
    for j=1:width(actual)
        name=actual.Properties.VariableNames{j}; a=actual.(name); b=expected.(name);
        if isnumeric(a) && isnumeric(b)
            mismatch=~isequal(size(a),size(b)) || ...
                any(~isfinite(double(a(:))) | ~isfinite(double(b(:))) | ...
                abs(double(a(:))-double(b(:)))>1e-9);
        else
            mismatch=any(string(a(:))~=string(b(:)));
        end
        if mismatch
            error('GFRP:ReferenceMismatch','%s.%s does not match frozen v1.',sheet,name);
        end
    end
end

function checkRatioCell(value,derived,excelRow,numerator)
    if isBlank(value), return; end  % Formulas may lack cached values.
    if ischar(value) || isstring(value)
        s=strtrim(string(value));
        if startsWith(s,"=")
            expected=string(sprintf('=+%s%d/J%d',numerator,excelRow,excelRow));
            alternative=string(sprintf('=%s%d/J%d',numerator,excelRow,excelRow));
            if s~=expected && s~=alternative
                error('GFRP:RatioFormula','Unexpected ratio formula at source row %d.',excelRow);
            end
            return;
        end
    end
    observed=asNumber(value,'source ratio',excelRow);
    if abs(observed-derived)>1e-9
        error('GFRP:RatioValue','Ratio disagrees with geometry at source row %d.',excelRow);
    end
end

function value=asNumber(cellValue,label,excelRow)
    if isnumeric(cellValue) && isscalar(cellValue), value=double(cellValue);
    else, value=str2double(string(cellValue)); end
    if ~isscalar(value) || ~isfinite(value)
        error('GFRP:RawNumber','Invalid %s at source row %d.',label,excelRow);
    end
end

function value=asText(cellValue,label)
    if isBlank(cellValue), error('GFRP:RawText','Missing %s.',label); end
    value=strtrim(string(cellValue));
    if ~isscalar(value), error('GFRP:RawText','Invalid %s.',label); end
end

function tf=isBlank(cellValue)
    tf=isempty(cellValue);
    if tf, return; end
    if ischar(cellValue) || isstring(cellValue)
        tf=all(ismissing(string(cellValue)) | strlength(strtrim(string(cellValue)))==0);
    elseif isnumeric(cellValue)
        tf=all(isnan(cellValue(:)));
    else
        try, tf=all(ismissing(cellValue)); catch, tf=false; end
    end
end
