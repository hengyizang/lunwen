function [figIndex,plotData] = gfrp_make_shap_figures( ...
    shapLoadTbl,globalLoadTbl,globalModeTbl,folderMain,folderSupp,opts)
%GFRP_MAKE_SHAP_FIGURES Publication figures for grouped SHAP analyses.
%   [FIGINDEX,PLOTDATA] = GFRP_MAKE_SHAP_FIGURES(LOCALLOAD,
%   GLOBALLOAD,GLOBALMODE,MAIN,SUPP,OPTS) creates three deterministic
%   manuscript figures without fitting or selecting a model:
%     F08_SHAP_Load_Global       global mean absolute load contribution;
%     F09_SHAP_Mode_Global       mode-by-group importance heat map; and
%     S03_SHAP_Load_Distribution specimen-level signed load contributions.
%
%   GLOBALLOAD requires one row per physical group and variables Group and
%   MeanAbsSHAP_kN. MeanSHAP_kN, Rank and Column are optional. GLOBALMODE
%   requires one row per mode/group pair and variables Mode, Group and
%   MeanAbsSHAP_probability. MeanSHAP_probability and Rank are optional.
%
%   LOCALLOAD may be long (Group, SHAP_kN) or wide. For a wide table, the
%   optional GLOBALLOAD.Column variable gives the LOCALLOAD variable for
%   each group. Otherwise variable names are matched to group names after
%   removing punctuation and the prefixes SHAP/Phi. Set opts.groupColumns
%   (one name per GLOBALLOAD input row) when names cannot be inferred.
%
%   PLOTDATA contains the exact, standardised tables used by each figure:
%   LoadGlobal, ModeGlobal and LoadDistribution. FIGINDEX has the same
%   schema as gfrp_make_figures so the indices can be concatenated.
%
%   MATLAB R2020a compatible. Only base MATLAB graphics are used. Native
%   FIG, 600-dpi PNG (or opts.dpi) and vector PDF files are exported.

if nargin < 6 || isempty(opts), opts=struct(); end
if ~isstruct(opts) || ~isscalar(opts)
    error('GFRP:SHAPFigures:BadOptions', ...
        'opts must be one scalar structure.');
end
if ~istable(shapLoadTbl) || ~istable(globalLoadTbl) || ...
        ~istable(globalModeTbl)
    error('GFRP:SHAPFigures:BadInput', ...
        'All three SHAP inputs must be MATLAB tables.');
end
if ~exist(folderMain,'dir'), mkdir(folderMain); end
if ~exist(folderSupp,'dir'), mkdir(folderSupp); end
if ~isfield(opts,'visible'), opts.visible='off'; end
if ~isfield(opts,'dpi'), opts.dpi=600; end
if ~isfield(opts,'fontName'), opts.fontName='Times New Roman'; end
if ~isfield(opts,'modelLabel') || isempty(opts.modelLabel)
    opts.modelLabel='LMCCL';
end
if ~isfield(opts,'shapMethodLabel') || isempty(opts.shapMethodLabel)
    opts.shapMethodLabel='exact grouped interventional SHAP';
end

[loadPlot,loadMeta] = standardiseLoadGlobal(globalLoadTbl);
modePlot = standardiseModeGlobal(globalModeTbl,loadPlot,opts);
distributionPlot = standardiseLoadDistribution( ...
    shapLoadTbl,globalLoadTbl,loadPlot,loadMeta,opts);

plotData=struct();
plotData.LoadGlobal=loadPlot;
plotData.ModeGlobal=modePlot;
plotData.LoadDistribution=distributionPlot;
if isempty(distributionPlot)
    nExplained=0;
else
    validRecord=~ismissing(distributionPlot.RecordID) & ...
        string(distributionPlot.RecordID)~="";
    nExplained=numel(unique(string(distributionPlot.RecordID(validRecord))));
end

template=struct('FigureID','','Section','','CaptionEN','','Model','', ...
    'N',0,'FIG','','PNG','','PDF','','WidthMm',0,'HeightMm',0,'DPI',0);
rows=repmat(template,0,1);
modelName=char(string(opts.modelLabel));
methodName=char(string(opts.shapMethodLabel));

%% F08: global load importance, ordered independently of signed direction.
nGroup=height(loadPlot);
if nGroup>0
    widthMm=130; heightMm=max(76,30+11*nGroup);
    f=newFigure(widthMm,heightMm,opts);
    y=nGroup:-1:1;
    values=double(loadPlot.MeanAbsSHAP_kN);
    barh(y,values,.62,'FaceColor',[.62 .62 .62], ...
        'EdgeColor',[.15 .15 .15],'LineWidth',.65);
    setupRows(gca,y,string(loadPlot.Group),nGroup,.34);
    xlabel('Mean absolute SHAP value (kN)');
    xMaximum=max(values(isfinite(values)));
    if isempty(xMaximum) || xMaximum<=0, xMaximum=1; end
    xlim([0 1.18*xMaximum]);
    for i=1:nGroup
        if isfinite(values(i))
            text(values(i),y(i),sprintf('  %.3g',values(i)), ...
                'HorizontalAlignment','left','VerticalAlignment','middle', ...
                'FontSize',8,'FontName',opts.fontName);
        end
    end
    caption=sprintf(['Global grouped SHAP importance for the out-of-fold ' ...
        'ultimate-load predictions of %s. Bars are mean absolute %s ' ...
        'contributions in kN; magnitude does not indicate effect direction.'], ...
        modelName,methodName);
    rows(end+1,1)=exportOne(f,'F08_SHAP_Load_Global','Main',caption, ...
        modelName,nExplained,folderMain,widthMm,heightMm,opts); %#ok<AGROW>
end

%% F09: failure-mode importance in probability units.
if ~isempty(modePlot)
    groupNames=unique(string(modePlot.Group),'stable');
    % Retain the global-load ordering, then append any mode-only groups.
    ordered=string(loadPlot.Group);
    ordered=[ordered;groupNames(~ismember(groupNames,ordered))]; %#ok<AGROW>
    modeKeys=unique(string(modePlot.Mode),'stable');
    modeLabels=cellstr(unique(string(modePlot.ModeLabel),'stable'));
    if numel(modeLabels)~=numel(modeKeys)
        modeLabels=cellstr(modeKeys);
    end
    matrix=nan(numel(ordered),numel(modeKeys));
    for r=1:height(modePlot)
        i=find(ordered==string(modePlot.Group(r)),1);
        j=find(modeKeys==string(modePlot.Mode(r)),1);
        if ~isempty(i) && ~isempty(j)
            if isfinite(matrix(i,j))
                error('GFRP:SHAPFigures:DuplicateModeGroup', ...
                    'GLOBALMODE has more than one row for mode %s and group %s.', ...
                    char(string(modePlot.Mode(r))),char(string(modePlot.Group(r))));
            end
            matrix(i,j)=double(modePlot.MeanAbsSHAP_probability(r));
        end
    end
    widthMm=max(140,62+17*numel(modeKeys));
    heightMm=max(82,32+12*numel(ordered));
    f=newFigure(widthMm,heightMm,opts);
    imageHandle=imagesc(matrix);
    set(imageHandle,'AlphaData',double(isfinite(matrix)));
    axesHandle=gca;
    set(axesHandle,'Color',[.94 .94 .94], ...
        'XTick',1:numel(modeKeys),'XTickLabel',modeLabels, ...
        'YTick',1:numel(ordered),'YTickLabel',cellstr(ordered));
    if numel(modeKeys)>4, xtickangle(32); end
    xlabel('Failure mode'); ylabel('Physical input group');
    colourMaximum=max(matrix(isfinite(matrix)));
    if isempty(colourMaximum) || colourMaximum<=0, colourMaximum=1; end
    caxis([0 colourMaximum]);
    shades=linspace(1,.18,256).';
    colormap(f,[shades shades shades]);
    cb=colorbar;
    cb.Label.String='Mean absolute SHAP value (probability)';
    cb.Label.FontName=opts.fontName;
    cb.Label.FontSize=10;
    for i=1:size(matrix,1)
        for j=1:size(matrix,2)
            if ~isfinite(matrix(i,j)), continue; end
            ink='k'; if matrix(i,j)>.57*colourMaximum, ink='w'; end
            text(j,i,sprintf('%.3f',matrix(i,j)), ...
                'HorizontalAlignment','center','VerticalAlignment','middle', ...
                'FontName',opts.fontName,'FontSize',8,'Color',ink);
        end
    end
    caption=sprintf(['Global grouped SHAP importance for the out-of-fold ' ...
        'failure-mode probabilities of %s. Each cell is the mean absolute ' ...
        '%s contribution in probability units; grey cells denote unavailable ' ...
        'mode/group combinations.'],modelName,methodName);
    rows(end+1,1)=exportOne(f,'F09_SHAP_Mode_Global','Main',caption, ...
        modelName,nExplained,folderMain,widthMm,heightMm,opts); %#ok<AGROW>
end

%% Supplement: signed specimen-level distribution for ultimate load.
if ~isempty(distributionPlot)
    groupNames=string(loadPlot.Group);
    hasRows=false(numel(groupNames),1);
    for i=1:numel(groupNames)
        hasRows(i)=any(string(distributionPlot.Group)==groupNames(i) & ...
            isfinite(double(distributionPlot.SHAP_kN)));
    end
    groupNames=groupNames(hasRows);
    nGroup=numel(groupNames);
    if nGroup>0
        widthMm=178; heightMm=max(82,30+12*nGroup);
        f=newFigure(widthMm,heightMm,opts); hold on;
        allValues=double(distributionPlot.SHAP_kN);
        finiteValues=allValues(isfinite(allValues));
        span=max(abs(finiteValues));
        if isempty(span) || span<=0, span=1; end
        plot([0 0],[.45 nGroup+.55],'k--','LineWidth',.75);
        y=nGroup:-1:1;
        for i=1:nGroup
            take=string(distributionPlot.Group)==groupNames(i) & ...
                isfinite(double(distributionPlot.SHAP_kN));
            values=double(distributionPlot.SHAP_kN(take));
            [values,order]=sort(values); %#ok<ASGLU>
            offsets=deterministicJitter(numel(values));
            scatter(values,y(i)+offsets,13,'o', ...
                'MarkerFaceColor',[.72 .72 .72], ...
                'MarkerEdgeColor',[.28 .28 .28],'LineWidth',.35);
            quartiles=linearPercentile(values,[25 50 75]);
            plot(quartiles([1 3]),[y(i) y(i)],'k-', ...
                'LineWidth',2.1);
            plot(quartiles(2),y(i),'kd','MarkerFaceColor','k', ...
                'MarkerSize',4.5);
        end
        setupRows(gca,y,groupNames,nGroup,.28);
        xlim(1.08*[-span span]);
        xlabel('Signed SHAP contribution to ultimate load (kN)');
        caption=sprintf(['Specimen-level grouped SHAP contributions for the ' ...
            'out-of-fold ultimate-load predictions of %s. Grey points are ' ...
            'individual predictions, thick segments span the interquartile ' ...
            'range, diamonds mark medians, and the dashed line denotes zero.'], ...
            modelName);
        rows(end+1,1)=exportOne(f,'S03_SHAP_Load_Distribution', ...
            'Supplement',caption,modelName,nExplained, ...
            folderSupp,widthMm,heightMm,opts); %#ok<AGROW>
    end
end

figIndex=struct2table(rows);
end

function [out,meta]=standardiseLoadGlobal(T)
groupVar=findVariable(T,{'Group','group','FeatureGroup','feature_group'},true);
absVar=findVariable(T,{'MeanAbsSHAP_kN','mean_abs_shap_kn', ...
    'MeanAbsSHAP','mean_abs_shap','MeanAbsoluteSHAP_kN','Importance'},true);
meanVar=findVariable(T,{'MeanSHAP_kN','mean_shap_kn','MeanSHAP', ...
    'mean_shap'},false);
rankVar=findVariable(T,{'Rank','rank','ImportanceRank','importance_rank'},false);
columnVar=findVariable(T,{'Column','column','Variable','variable', ...
    'SHAPColumn','shap_column'},false);

groups=string(T.(groupVar));
importance=toDouble(T.(absVar),absVar);
valid=~ismissing(groups) & groups~="" & isfinite(importance) & importance>=0;
groups=groups(valid); importance=importance(valid);
if isempty(groups)
    error('GFRP:SHAPFigures:NoLoadImportance', ...
        'GLOBALLOAD contains no finite, nonnegative group importance values.');
end
if numel(unique(groups))~=numel(groups)
    error('GFRP:SHAPFigures:DuplicateLoadGroup', ...
        'GLOBALLOAD must contain exactly one row per physical group.');
end
if isempty(meanVar), meanValue=nan(size(importance));
else
    allMean=toDouble(T.(meanVar),meanVar); meanValue=allMean(valid);
end
if isempty(rankVar), rankValue=nan(size(importance));
else
    allRank=toDouble(T.(rankVar),rankVar); rankValue=allRank(valid);
end
sourceRows=find(valid);
if all(isfinite(rankValue)) && numel(unique(rankValue))==numel(rankValue)
    [~,order]=sort(rankValue,'ascend');
else
    [~,order]=sort(importance,'descend');
    rankValue=(1:numel(importance)).';
    inverse=zeros(size(order)); inverse(order)=1:numel(order);
    rankValue=inverse;
end
groups=groups(order); importance=importance(order);
meanValue=meanValue(order); rankValue=rankValue(order);
sourceRows=sourceRows(order);
out=table(groups,importance,meanValue,rankValue, ...
    'VariableNames',{'Group','MeanAbsSHAP_kN','MeanSHAP_kN','Rank'});
meta=struct('SourceRows',sourceRows,'ColumnVar',columnVar);
end

function out=standardiseModeGlobal(T,loadPlot,opts)
if isempty(T)
    out=table(string.empty(0,1),string.empty(0,1), ...
        string.empty(0,1),zeros(0,1),zeros(0,1),zeros(0,1), ...
        'VariableNames',{'Mode','ModeLabel','Group', ...
        'MeanAbsSHAP_probability','MeanSHAP_probability','Rank'});
    return;
end
modeVar=findVariable(T,{'Mode','mode','Class','class','FailureMode', ...
    'failure_mode'},true);
groupVar=findVariable(T,{'Group','group','FeatureGroup','feature_group'},true);
absVar=findVariable(T,{'MeanAbsSHAP_probability', ...
    'mean_abs_shap_probability','MeanAbsSHAP_prob','MeanAbsSHAP', ...
    'mean_abs_shap','MeanAbsoluteSHAP','Importance'},true);
meanVar=findVariable(T,{'MeanSHAP_probability','mean_shap_probability', ...
    'MeanSHAP_prob','MeanSHAP','mean_shap'},false);
rankVar=findVariable(T,{'Rank','rank','ImportanceRank','importance_rank'},false);

rawMode=T.(modeVar); modes=string(rawMode); groups=string(T.(groupVar));
importance=toDouble(T.(absVar),absVar);
valid=~ismissing(modes) & modes~="" & ~ismissing(groups) & groups~="" & ...
    isfinite(importance) & importance>=0;
modes=modes(valid); groups=groups(valid); importance=importance(valid);
if isempty(meanVar), meanValue=nan(size(importance));
else
    values=toDouble(T.(meanVar),meanVar); meanValue=values(valid);
end
if isempty(rankVar), rankValue=nan(size(importance));
else
    values=toDouble(T.(rankVar),rankVar); rankValue=values(valid);
end

% Prefer the physically meaningful group order used in the load panel.
groupOrder=string(loadPlot.Group);
groupOrder=[groupOrder;unique(groups(~ismember(groups,groupOrder)),'stable')];
modeOrder=modeOrderFromValues(rawMode(valid),modes,opts);
ordinal=nan(numel(modes),1);
for i=1:numel(modes)
    modeIndex=find(modeOrder==modes(i),1);
    groupIndex=find(groupOrder==groups(i),1);
    ordinal(i)=modeIndex*(numel(groupOrder)+1)+groupIndex;
end
[~,order]=sort(ordinal,'ascend');
modes=modes(order); groups=groups(order); importance=importance(order);
meanValue=meanValue(order); rankValue=rankValue(order);
labels=modeLabels(modes,modeOrder,opts);
out=table(modes,labels,groups,importance,meanValue,rankValue, ...
    'VariableNames',{'Mode','ModeLabel','Group', ...
    'MeanAbsSHAP_probability','MeanSHAP_probability','Rank'});
end

function order=modeOrderFromValues(raw,modes,opts)
present=unique(modes,'stable');
if isfield(opts,'classKeys') && ~isempty(opts.classKeys)
    keys=string(opts.classKeys(:));
    if all(ismember(present,keys))
        order=keys(ismember(keys,present));
        return;
    end
    prefixed="Mode "+keys;
    if all(ismember(present,prefixed))
        order=prefixed(ismember(prefixed,present));
        return;
    end
end
if isnumeric(raw) || islogical(raw)
    numeric=double(raw(:)); numeric=numeric(isfinite(numeric));
    order=string(sort(unique(numeric),'ascend'));
else
    % The core exporter uses labels "Mode 1" ... "Mode 7". Strip that
    % presentation prefix before numerical sorting, but retain the exact
    % original labels as matrix keys.
    numeric=str2double(regexprep(present,'^\s*[Mm]ode\s*',''));
    if all(isfinite(numeric))
        [~,idx]=sort(numeric,'ascend');
        order=present(idx);
    else
        order=present;
    end
end
end

function labels=modeLabels(modes,modeOrder,opts)
labels=modes;
if isfield(opts,'modeLabels') && numel(opts.modeLabels)>=numel(modeOrder)
    supplied=string(opts.modeLabels(:));
    for i=1:numel(modes)
        j=find(modeOrder==modes(i),1);
        if ~isempty(j), labels(i)=supplied(j); end
    end
else
    numeric=str2double(modes);
    for i=1:numel(modes)
        if isfinite(numeric(i)), labels(i)="Mode "+string(numeric(i)); end
    end
end
end

function out=standardiseLoadDistribution(localT,globalInput,globalPlot,meta,opts)
if isempty(localT)
    out=emptyDistribution(); return;
end
groupVar=findVariable(localT,{'Group','group','FeatureGroup', ...
    'feature_group'},false);
valueVar=findVariable(localT,{'SHAP_kN','shap_kn','SHAP','shap', ...
    'Phi_kN','phi_kn','Contribution_kN','contribution_kn'},false);
recordVar=findVariable(localT,{'record_id','RecordID','record','Specimen'},false);
foldVar=findVariable(localT,{'fold','Fold','CVFold','cv_fold'},false);
if ~isempty(groupVar) && ~isempty(valueVar)
    n=height(localT);
    if isempty(recordVar), records="row_"+string((1:n).');
    else, records=string(localT.(recordVar)); end
    if isempty(foldVar), folds=nan(n,1);
    else, folds=toDouble(localT.(foldVar),foldVar); end
    groups=string(localT.(groupVar));
    values=toDouble(localT.(valueVar),valueVar);
    valid=ismember(groups,string(globalPlot.Group)) & isfinite(values);
    out=table(records(valid),folds(valid),groups(valid),values(valid), ...
        'VariableNames',{'RecordID','Fold','Group','SHAP_kN'});
    return;
end

groups=string(globalPlot.Group); nGroup=numel(groups);
columns=strings(nGroup,1);
if isfield(opts,'groupColumns') && ~isempty(opts.groupColumns)
    supplied=string(opts.groupColumns(:));
    if numel(supplied)~=height(globalInput)
        error('GFRP:SHAPFigures:GroupColumnCount', ...
            'opts.groupColumns must have one entry per GLOBALLOAD input row.');
    end
    columns=supplied(meta.SourceRows);
elseif ~isempty(meta.ColumnVar)
    supplied=string(globalInput.(meta.ColumnVar));
    columns=supplied(meta.SourceRows);
else
    columns=inferGroupColumns(localT,groups);
end
missing=columns(~ismember(columns,string(localT.Properties.VariableNames)));
if ~isempty(missing)
    error('GFRP:SHAPFigures:MissingLocalColumn', ...
        'LOCALLOAD lacks SHAP variable(s): %s',strjoin(cellstr(missing),', '));
end

n=height(localT);
if isempty(recordVar), records="row_"+string((1:n).');
else, records=string(localT.(recordVar)); end
if isempty(foldVar), folds=nan(n,1);
else, folds=toDouble(localT.(foldVar),foldVar); end
recordLong=strings(n*nGroup,1); foldLong=nan(n*nGroup,1);
groupLong=strings(n*nGroup,1); valueLong=nan(n*nGroup,1);
for j=1:nGroup
    rows=(j-1)*n+(1:n);
    recordLong(rows)=records; foldLong(rows)=folds;
    groupLong(rows)=groups(j);
    valueLong(rows)=toDouble(localT.(char(columns(j))),char(columns(j)));
end
valid=isfinite(valueLong);
out=table(recordLong(valid),foldLong(valid),groupLong(valid), ...
    valueLong(valid),'VariableNames',{'RecordID','Fold','Group','SHAP_kN'});
end

function columns=inferGroupColumns(T,groups)
names=string(T.Properties.VariableNames); tokens=strings(size(names));
for i=1:numel(names), tokens(i)=canonicalGroupToken(names(i)); end
columns=strings(numel(groups),1);
for j=1:numel(groups)
    groupToken=canonicalGroupToken(groups(j));
    matches=tokens==groupToken;
    found=find(matches);
    if numel(found)~=1
        error('GFRP:SHAPFigures:CannotInferLocalColumn', ...
            ['Cannot uniquely infer the LOCALLOAD SHAP column for group "%s". ' ...
             'Add GLOBALLOAD.Column or set opts.groupColumns.'],char(groups(j)));
    end
    columns(j)=names(found);
end
end

function token=canonicalGroupToken(value)
token=lower(regexprep(char(string(value)),'[^A-Za-z0-9]',''));
% Accept both presentation labels (for example, "Base laminate") and the
% explicit core-analysis variables (for example,
% "Group_BaseLaminate_kN") without hard-coding any one physical group.
prefixes={'group','shap','phi','contribution'};
suffixes={'probability','prob','kn','value'};
changed=true;
while changed
    changed=false;
    for i=1:numel(prefixes)
        p=prefixes{i};
        if numel(token)>numel(p) && strncmp(token,p,numel(p))
            token=token(numel(p)+1:end); changed=true; break;
        end
    end
end
changed=true;
while changed
    changed=false;
    for i=1:numel(suffixes)
        s=suffixes{i};
        if numel(token)>numel(s) && ...
                strcmp(token(end-numel(s)+1:end),s)
            token=token(1:end-numel(s)); changed=true; break;
        end
    end
end
token=string(token);
end

function out=emptyDistribution()
out=table(string.empty(0,1),zeros(0,1),string.empty(0,1),zeros(0,1), ...
    'VariableNames',{'RecordID','Fold','Group','SHAP_kN'});
end

function name=findVariable(T,candidates,required)
names=string(T.Properties.VariableNames); name='';
for i=1:numel(candidates)
    match=find(strcmpi(names,string(candidates{i})),1);
    if ~isempty(match), name=char(names(match)); return; end
end
if required
    error('GFRP:SHAPFigures:MissingVariable', ...
        'Required table variable is absent. Accepted names: %s.', ...
        strjoin(candidates,', '));
end
end

function values=toDouble(values,name)
if isnumeric(values) || islogical(values)
    values=double(values(:));
else
    values=str2double(string(values(:)));
end
if ~isvector(values)
    error('GFRP:SHAPFigures:NonVector', ...
        'Table variable %s must be a single column.',name);
end
end

function offsets=deterministicJitter(n)
if n<=0, offsets=zeros(0,1); return; end
pattern=[0 .055 -.055 .11 -.11 .165 -.165 .22 -.22].';
offsets=repmat(pattern,ceil(n/numel(pattern)),1);
offsets=offsets(1:n);
end

function q=linearPercentile(values,percent)
values=sort(double(values(:)));
if isempty(values), q=nan(size(percent)); return; end
if numel(values)==1, q=repmat(values,size(percent)); return; end
position=1+(numel(values)-1)*double(percent(:).')/100;
low=floor(position); high=ceil(position); fraction=position-low;
q=values(low).*(1-fraction)+values(high).*fraction;
end

function fig=newFigure(wmm,hmm,opts)
fig=figure('Visible',opts.visible,'Color','w','Renderer','painters', ...
    'Units','centimeters','Position',[2 2 wmm/10 hmm/10], ...
    'PaperUnits','centimeters','PaperPosition',[0 0 wmm/10 hmm/10], ...
    'PaperSize',[wmm/10 hmm/10],'PaperPositionMode','manual', ...
    'InvertHardcopy','off');
axes('Parent',fig,'FontName',opts.fontName,'FontSize',9,'Box','off', ...
    'LineWidth',.7,'TickDir','out');
end

function setupRows(ax,positions,names,n,leftMargin)
positions=double(positions(:)); names=string(names(:));
if numel(positions)~=numel(names) || any(~isfinite(positions)) || ...
        numel(unique(positions))~=numel(positions)
    error('GFRP:SHAPFigures:BadRowTicks', ...
        'Row positions must be finite, unique and match the labels.');
end
[ticks,order]=sort(positions,'ascend');
set(ax,'YTick',ticks,'YTickLabel',cellstr(names(order)), ...
    'YGrid','on','GridAlpha',.10);
ylim(ax,[.4 n+.6]);
set(ax,'Position',[leftMargin .14 .95-leftMargin .80]);
end

function row=exportOne(fig,id,section,caption,model,n,folder,wmm,hmm,opts)
ax=findall(fig,'Type','axes');
for a=1:numel(ax)
    set(ax(a),'FontName',opts.fontName,'FontSize',9, ...
        'LineWidth',.7,'TickDir','out','Box','off');
    label=get(ax(a),'XLabel');
    if isgraphics(label), set(label,'FontName',opts.fontName,'FontSize',10); end
    label=get(ax(a),'YLabel');
    if isgraphics(label), set(label,'FontName',opts.fontName,'FontSize',10); end
end
figPath=fullfile(folder,[id '.fig']);
pngPath=fullfile(folder,[id '.png']);
pdfPath=fullfile(folder,[id '.pdf']);
try
    drawnow;
    savefig(fig,figPath);
    print(fig,pngPath,'-dpng',sprintf('-r%d',opts.dpi));
    print(fig,pdfPath,'-dpdf','-painters');
catch ME
    close(fig); rethrow(ME);
end
close(fig);
row=struct('FigureID',id,'Section',section,'CaptionEN',caption, ...
    'Model',model,'N',n,'FIG',figPath,'PNG',pngPath,'PDF',pdfPath, ...
    'WidthMm',wmm,'HeightMm',hmm,'DPI',opts.dpi);
end
