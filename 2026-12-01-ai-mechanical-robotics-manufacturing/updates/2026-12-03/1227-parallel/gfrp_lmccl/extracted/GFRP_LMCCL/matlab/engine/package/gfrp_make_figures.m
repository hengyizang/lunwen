function figIndex = gfrp_make_figures(predTbl, metricTbl, folderMain, folderSupp, opts)
%GFRP_MAKE_FIGURES Manuscript figures from stored out-of-fold predictions.
%   FIGINDEX = GFRP_MAKE_FIGURES(PREDTBL,METRICTBL,MAIN,SUPP,OPTS)
%   only draws figures; it never fits, reselects or recalibrates a model.
%   PREDTBL is the long, out-of-fold prediction table. Required variables:
%     record_id,cfg_id,fold,model,y_true,y_pred,mode_true,mode_pred
%   Optional variables: p_mode_1,...,p_mode_7,lower90,upper90 and experimental
%   categories such as pgfrp_type, gfs_type, stack, grade.
%   METRICTBL has model,MAE,RMSE,R2,MacroF1,BalAcc. All models retain their
%   input order. Set OPTS.primaryModel from development selection; otherwise
%   the first model in PREDTBL is used. No model is chosen from OOF errors.
%
%   Native FIG, true 600-dpi PNG and vector PDF are exported. The FIGINDEX
%   table records file paths, captions, dimensions and the plotted model.
%   Compatible with MATLAB R2020a; only base MATLAB functions are used.

if nargin < 5 || isempty(opts), opts = struct(); end
if ~isstruct(opts) || ~isscalar(opts)
    error('gfrp:figures:BadOptions', ...
        ['opts must be one scalar structure. Assign option fields ' ...
         'sequentially; a cell-array value passed to struct(...) can ' ...
         'create a nonscalar structure array.']);
end
if ~istable(predTbl) || ~istable(metricTbl)
    error('gfrp:figures:BadInput','predTbl and metricTbl must be tables.');
end
mustHave = {'record_id','cfg_id','fold','model','y_true','y_pred', ...
    'mode_true','mode_pred'};
assertColumns(predTbl, mustHave, 'predTbl');
assertColumns(metricTbl, {'model','MAE','RMSE','R2','MacroF1','BalAcc'}, ...
    'metricTbl');
if ~exist(folderMain,'dir'), mkdir(folderMain); end
if ~exist(folderSupp,'dir'), mkdir(folderSupp); end
if ~isfield(opts,'visible'), opts.visible = 'off'; end
if ~isfield(opts,'dpi'), opts.dpi = 600; end
if ~isfield(opts,'fontName'), opts.fontName = 'Times New Roman'; end
if ~isfield(opts,'modelLabel'), opts.modelLabel = ''; end

allNames = string(predTbl.model);
if isempty(allNames)
    error('gfrp:figures:NoPrediction','No prediction rows were supplied.');
end
if isfield(opts,'primaryModel') && ~isempty(opts.primaryModel)
    primary = string(opts.primaryModel);
else
    primary = allNames(1);  % deterministic, independent of score
end
use = allNames == primary;
if ~any(use)
    error('gfrp:figures:UnknownModel', ...
        'The development-selected primary model is absent from predTbl.');
end
T = predTbl(use,:);
modelName = char(primary);
if ~isempty(opts.modelLabel), modelName = char(string(opts.modelLabel)); end

template = struct('FigureID','','Section','','CaptionEN','','Model','', ...
    'N',0,'FIG','','PNG','','PDF','','WidthMm',0,'HeightMm',0,'DPI',0);
rows = repmat(template,0,1);
mainW = 90; mainH = 80; wideW = 178; wideH = 105;

%% F01: load parity. The same equality limits are used on both axes.
y = double(T.y_true); yp = double(T.y_pred);
good = isfinite(y) & isfinite(yp);
if any(good)
    f = newFigure(mainW,mainH,opts);
    plot(y(good),yp(good),'o','LineStyle','none','Color',[.25 .25 .25], ...
        'MarkerSize',4,'MarkerFaceColor',[.8 .8 .8]); hold on;
    lo = min([y(good);yp(good)]); hi = max([y(good);yp(good)]);
    if hi > lo
        pad = .04*(hi-lo);
    else
        % eps is too small to change a nonzero floating-point value after
        % subtraction/addition.  A scale-aware pad guarantees valid,
        % increasing equality limits even when every finite load is equal.
        pad = .04*max([abs(lo),abs(hi),1]);
    end
    lo = lo-pad; hi = hi+pad;
    plot([lo hi],[lo hi],'k--','LineWidth',.9);
    xlim([lo hi]); ylim([lo hi]); axis square;
    xlabel('Measured ultimate load (kN)'); ylabel('Predicted ultimate load (kN)');
    grid on; set(gca,'GridAlpha',.15);
    c = sprintf(['Out-of-fold ultimate-load parity for %s (n = %d). ' ...
        'Dashed line denotes equality; every plotted point is one specimen.'], ...
        modelName,sum(good));
    rows(end+1,1) = exportOne(f,'F01_Load_Parity','Main',c, ...
        modelName,sum(good),folderMain,mainW,mainH,opts); %#ok<AGROW>

    %% F02: residuals versus measured load; no fitted trend is asserted.
    f = newFigure(mainW,mainH,opts);
    plot(y(good),yp(good)-y(good),'o','LineStyle','none', ...
        'Color',[.25 .25 .25],'MarkerFaceColor',[.8 .8 .8], ...
        'MarkerSize',4); hold on;
    xl = xlim;
    plot(xl,[0 0],'k--','LineWidth',.9); xlim(xl);
    xlabel('Measured ultimate load (kN)');
    ylabel('Prediction error (kN)'); grid on; set(gca,'GridAlpha',.15);
    c = sprintf(['Out-of-fold ultimate-load residuals for %s (n = %d); ' ...
        'error is prediction minus measurement. All specimens are shown.'], ...
        modelName,sum(good));
    rows(end+1,1) = exportOne(f,'F02_Load_Residuals','Main',c, ...
        modelName,sum(good),folderMain,mainW,mainH,opts); %#ok<AGROW>
end

%% F03: confusion matrix with fixed seven classes when integer coded.
[observed,predicted,keys,labels] = modeVectors(T,opts);
valid = ~ismissing(observed) & ~ismissing(predicted) & ...
    observed ~= "" & predicted ~= "";
if any(valid)
    nClass = numel(keys); C = zeros(nClass,nClass);
    if any(~ismember(observed(valid),keys)) || ...
            any(~ismember(predicted(valid),keys))
        error('gfrp:figures:ModeKeyMismatch', ...
            'Observed/predicted failure modes are absent from opts.classKeys.');
    end
    for r = find(valid).'
        ii = find(keys == observed(r),1);
        jj = find(keys == predicted(r),1);
        if ~isempty(ii) && ~isempty(jj), C(ii,jj) = C(ii,jj)+1; end
    end
    f = newFigure(130,112,opts);
    denom = sum(C,2); normC = zeros(size(C));
    for i = 1:nClass
        if denom(i)>0, normC(i,:) = C(i,:)/denom(i); end
    end
    imagesc(normC,[0 1]); colormap(flipud(gray(256))); axis image;
    set(gca,'XTick',1:nClass,'YTick',1:nClass, ...
        'XTickLabel',cellstr(labels),'YTickLabel',cellstr(labels));
    if nClass > 4, xtickangle(35); end
    xlabel('Predicted failure mode'); ylabel('Measured failure mode');
    for i = 1:nClass
        for j = 1:nClass
            ink = 'k'; if normC(i,j)>.55, ink = 'w'; end
            text(j,i,sprintf('%d',C(i,j)),'HorizontalAlignment','center', ...
                'VerticalAlignment','middle','FontSize',9,'FontName', ...
                opts.fontName,'Color',ink);
        end
    end
    c = sprintf(['Out-of-fold failure-mode confusion matrix for %s (n = %d). ' ...
        'Cell labels are specimen counts; greyscale represents row-normalised ' ...
        'frequencies. Rows with zero support remain visible.'], ...
        modelName,sum(C(:)));
    rows(end+1,1) = exportOne(f,'F03_Mode_Confusion','Main',c, ...
        modelName,sum(C(:)),folderMain,130,112,opts); %#ok<AGROW>
end

%% F04 and F05: every comparator retained in input order.
modelLabels = string(metricTbl.model);
modelLabels = replace(modelLabels,"_","-");
nModels = height(metricTbl);
if nModels > 0
    heightMm = max(85,16+7*nModels);
    [mm,rr] = deal(double(metricTbl.MAE),double(metricTbl.RMSE));
    f = newFigure(wideW,heightMm,opts);
    yy = nModels:-1:1;
    plot(mm,yy-.13,'ko','MarkerSize',5,'MarkerFaceColor','w', ...
        'LineStyle','none'); hold on;
    plot(rr,yy+.13,'ks','MarkerSize',5,'MarkerFaceColor','k', ...
        'LineStyle','none');
    setupRows(gca,yy,modelLabels,nModels);
    lim = max([mm(isfinite(mm));rr(isfinite(rr));0]);
    if lim<=0, lim=1; end
    xlim([0 1.08*lim]); xlabel('Out-of-fold error (kN)');
    legend({'MAE','RMSE'},'Location','southeast','Box','off');
    c = ['Ultimate-load error of all reported procedures on the same out-of-fold ' ...
        'predictions. Models retain the metric-table order; open circles denote ' ...
        'MAE and filled squares denote RMSE.'];
    rows(end+1,1) = exportOne(f,'F04_Load_Model_Comparison','Main',c, ...
        'All models',nModels,folderMain,wideW,heightMm,opts); %#ok<AGROW>

    mf = double(metricTbl.MacroF1); ba = double(metricTbl.BalAcc);
    if any(isfinite(mf) | isfinite(ba))
        f = newFigure(wideW,heightMm,opts);
        plot(mf,yy-.13,'ko','MarkerSize',5,'MarkerFaceColor','w', ...
            'LineStyle','none'); hold on;
        plot(ba,yy+.13,'ks','MarkerSize',5,'MarkerFaceColor','k', ...
            'LineStyle','none');
        setupRows(gca,yy,modelLabels,nModels);
        xlim([0 1]); xlabel('Out-of-fold classification score');
        legend({'Macro F1','Balanced accuracy'}, ...
            'Location','southeast','Box','off');
        c = ['Failure-mode scores of all reported procedures from out-of-fold ' ...
            'predictions. Macro F1 and balanced accuracy give each observed ' ...
            'class equal weight; inspect class counts and recall for rare modes.'];
        rows(end+1,1) = exportOne(f,'F05_Mode_Model_Comparison', ...
            'Main',c,'All models',nModels,folderMain,wideW,heightMm,opts); %#ok<AGROW>
    end
end

%% F06: empirical accuracy versus reported maximum class probability.
pNames = arrayfun(@(k)sprintf('p_mode_%d',k),1:7,'UniformOutput',false);
if all(ismember(pNames,T.Properties.VariableNames)) && any(valid)
    P = nan(height(T),7);
    for k = 1:7, P(:,k) = double(T.(pNames{k})); end
    [confidence,~] = max(P,[],2);
    sumP = sum(P,2);
    ok = valid & all(isfinite(P),2) & all(P>=0 & P<=1,2) & ...
        abs(sumP-1)<1e-4;
    if sum(ok)>=15
        correct = double(observed == predicted);
        xx = []; yy = []; ns = [];
        for b = 1:10
            low = (b-1)/10; high = b/10;
            take = ok & confidence>=low & confidence<high;
            if b==10, take = ok & confidence>=low & confidence<=1; end
            if any(take)
                xx(end+1) = mean(confidence(take)); %#ok<AGROW>
                yy(end+1) = mean(correct(take)); %#ok<AGROW>
                ns(end+1) = sum(take); %#ok<AGROW>
            end
        end
        f = newFigure(mainW,mainH,opts);
        plot([0 1],[0 1],'k--','LineWidth',.9); hold on;
        scatter(xx,yy,16+1.5*ns,'MarkerEdgeColor','k', ...
            'MarkerFaceColor',[.65 .65 .65]);
        for b=1:numel(xx)
            text(xx(b),min(1,yy(b)+.035),sprintf('%d',ns(b)), ...
                'HorizontalAlignment','center','FontSize',8);
        end
        xlim([0 1]); ylim([0 1]); axis square;
        xlabel('Mean predicted confidence'); ylabel('Observed accuracy');
        c = sprintf(['Reliability of maximum failure-mode probability for %s ' ...
            '(n = %d), in ten equal-width confidence bins. Labels show bin ' ...
            'counts; the dashed line denotes ideal calibration.'], ...
            modelName,sum(ok));
        rows(end+1,1) = exportOne(f,'F06_Mode_Calibration','Main',c, ...
            modelName,sum(ok),folderMain,mainW,mainH,opts); %#ok<AGROW>
    end
end

%% F07: the available interval has nominal 90%% coverage, not a full curve.
names = T.Properties.VariableNames;
if all(ismember({'lower90','upper90'},names))
    lowerBound = double(T.lower90); upperBound = double(T.upper90);
    ok = good & isfinite(lowerBound) & isfinite(upperBound) & ...
        lowerBound<=upperBound;
    if sum(ok)>=30
        tx = yp(ok);
        cover = y(ok)>=lowerBound(ok) & y(ok)<=upperBound(ok);
        [tx,ix] = sort(tx); cover = cover(ix);
        n = numel(tx); nBins = min(10,floor(n/15));
        xx = zeros(1,nBins); yy = zeros(1,nBins); nn = zeros(1,nBins);
        for b=1:nBins
            ids = floor((b-1)*n/nBins)+1:floor(b*n/nBins);
            xx(b) = median(tx(ids)); yy(b) = mean(cover(ids));
            nn(b) = numel(ids);
        end
        f = newFigure(wideW,85,opts);
        plot(xx,yy,'ko-','MarkerFaceColor','w','LineWidth',1, ...
            'MarkerSize',5); hold on;
        xl = xlim; plot(xl,[.9 .9],'k--','LineWidth',.8); xlim(xl);
        ylim([0 1]); xlabel('Median predicted load within bin (kN)');
        ylabel('Observed 90% interval coverage');
        for b=1:nBins
            text(xx(b),min(1,yy(b)+.045),sprintf('n=%d',nn(b)), ...
                'HorizontalAlignment','center','FontSize',8);
        end
        c = sprintf(['Empirical coverage of the stored nominal 90%% load ' ...
            'intervals for %s (n = %d), binned by predicted load. The dashed ' ...
            'line is nominal coverage; plotted proportions are descriptive ' ...
            'and do not recalibrate intervals.'],modelName,n);
        rows(end+1,1) = exportOne(f,'F07_Load_Interval_Coverage', ...
            'Main',c,modelName,n,folderMain,wideW,85,opts); %#ok<AGROW>
    end
end

%% Supplementary error diagnostics only if the category follows the rows.
categories = {'gfs_stack_code','pgfrp_grade', ...
    'stack','stack_type','reinforcement_stack', ...
    'pgfrp_type','PGFRP_type','grade','gfs_type','GFS_type'};
seen = string.empty(0,1); sCount = 0;
for q=1:numel(categories)
    name = categories{q};
    if ~ismember(name,T.Properties.VariableNames), continue; end
    val = string(T.(name));
    if ismember(lower(string(name)),seen), continue; end
    seen(end+1,1) = lower(string(name)); %#ok<AGROW>
    cats = unique(val(~ismissing(val) & val~=""),'stable');
    if numel(cats)<2 || numel(cats)>16, continue; end
    mae = nan(numel(cats),1); nr = zeros(numel(cats),1);
    for j=1:numel(cats)
        ix = val==cats(j) & good;
        nr(j)=sum(ix);
        if nr(j)>0, mae(j)=mean(abs(yp(ix)-y(ix))); end
    end
    keep = nr>=2;
    if sum(keep)<2, continue; end
    cats=cats(keep); mae=mae(keep); nr=nr(keep);
    sCount = sCount+1;
    f = newFigure(150,max(68,25+9*numel(cats)),opts);
    h = numel(cats); k = h:-1:1;
    plot(mae,k,'ko','MarkerFaceColor',[.55 .55 .55], ...
        'LineStyle','none','MarkerSize',6);
    setupRows(gca,k,cats,h);
    ylim([.5 h+.5]); xlabel('Out-of-fold MAE (kN)');
    xl = xlim; xlim([0 max(xl(2),1.1*max(mae))]);
    for j=1:h
        text(mae(j),k(j),sprintf('  n=%d',nr(j)), ...
            'FontSize',8,'VerticalAlignment','middle');
    end
    fieldName = strrep(name,'_',' ');
    c = sprintf(['Out-of-fold ultimate-load MAE by %s for %s. Counts are ' ...
        'individual specimens; categories with fewer than two specimens ' ...
        'are omitted from this descriptive display.'],fieldName,modelName);
    code = sprintf('S%02d_Load_Error_By_%s',sCount,name);
    rows(end+1,1) = exportOne(f,code,'Supplement',c,modelName, ...
        sum(nr),folderSupp,150,max(68,25+9*h),opts); %#ok<AGROW>
end

figIndex = struct2table(rows);
end

function assertColumns(T,names,argument)
missing = names(~ismember(names,T.Properties.VariableNames));
if ~isempty(missing)
    error('gfrp:figures:MissingColumn','%s lacks: %s', ...
        argument,strjoin(missing,', '));
end
end

function fig = newFigure(wmm,hmm,opts)
fig = figure('Visible',opts.visible,'Color','w','Renderer','painters', ...
    'Units','centimeters','Position',[2 2 wmm/10 hmm/10], ...
    'PaperUnits','centimeters','PaperPosition',[0 0 wmm/10 hmm/10], ...
    'PaperSize',[wmm/10 hmm/10],'PaperPositionMode','manual', ...
    'InvertHardcopy','off');
axes('Parent',fig,'FontName',opts.fontName,'FontSize',9,'Box','off', ...
    'LineWidth',.7,'TickDir','out');
end

function setupRows(ax,positions,names,n)
% MATLAB requires numeric tick locations to be strictly increasing.  The
% plotted rows intentionally use n:-1:1 so that the first table entry is at
% the top.  Sort the tick locations and apply the same permutation to the
% labels; this preserves the label-to-row association without relying on a
% MATLAB-version-dependent acceptance of descending YTick values.
positions = double(positions(:));
names = string(names(:));
if numel(positions) ~= numel(names) || any(~isfinite(positions)) || ...
        numel(unique(positions)) ~= numel(positions)
    error('gfrp:figures:BadRowTicks', ...
        'Row positions must be finite, unique and match the number of labels.');
end
[ticks,order] = sort(positions,'ascend');
set(ax,'YTick',ticks,'YTickLabel',cellstr(names(order)));
ylim(ax,[.4 n+.6]); set(ax,'YGrid','on','GridAlpha',.12);
set(ax,'Position',[.34 .12 .62 .84]);
end

function row = exportOne(fig,id,section,caption,model,n,folder,wmm,hmm,opts)
ax = findall(fig,'Type','axes');
for a=1:numel(ax)
    set(ax(a),'FontName',opts.fontName,'FontSize',9, ...
        'LineWidth',.7,'TickDir','out','Box','off');
    set(get(ax(a),'XLabel'),'FontName',opts.fontName,'FontSize',10);
    set(get(ax(a),'YLabel'),'FontName',opts.fontName,'FontSize',10);
end
figPath = fullfile(folder,[id '.fig']);
pngPath = fullfile(folder,[id '.png']);
pdfPath = fullfile(folder,[id '.pdf']);
try
    drawnow;
    savefig(fig,figPath);
    print(fig,pngPath,'-dpng',sprintf('-r%d',opts.dpi));
    print(fig,pdfPath,'-dpdf','-painters');
catch ME
    close(fig);
    rethrow(ME);
end
close(fig);
row = struct('FigureID',id,'Section',section,'CaptionEN',caption, ...
    'Model',model,'N',n,'FIG',figPath,'PNG',pngPath,'PDF',pdfPath, ...
    'WidthMm',wmm,'HeightMm',hmm,'DPI',opts.dpi);
end

function [actual,estimate,keys,labels] = modeVectors(T,opts)
actual = string(T.mode_true); estimate = string(T.mode_pred);
both = [actual;estimate]; both = both(~ismissing(both) & both~="");
numericCodes = all(ismember(both,string(1:7)));
if isfield(opts,'classKeys') && ~isempty(opts.classKeys)
    keys = string(opts.classKeys(:));
elseif numericCodes
    keys = string((1:7).');
else
    keys = unique(both,'stable');
end
labels = keys;
if isfield(opts,'modeLabels') && numel(opts.modeLabels)==numel(keys)
    labels = string(opts.modeLabels(:));
end
end
