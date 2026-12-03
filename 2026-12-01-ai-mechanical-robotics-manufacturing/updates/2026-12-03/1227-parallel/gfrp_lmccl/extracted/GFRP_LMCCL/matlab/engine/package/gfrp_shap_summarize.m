function [shapGlobalLoad,shapGlobalMode,shapGlobalModeOverall] = gfrp_shap_summarize(shapLoad,shapMode)
%GFRP_SHAP_SUMMARIZE Aggregate row-level OOF grouped SHAP results.
%   Rankings are descending mean absolute SHAP magnitude. Signed means are
%   retained to show the average direction of each group contribution.

if ~istable(shapLoad) || ~istable(shapMode)
    error('GFRP:SHAP:SummaryInput','Both inputs must be tables.');
end
groups = gfrp_shap_groups();
loadNames = { ...
    'Group_BaseLaminate_kN','Group_GFSReinforcement_kN', ...
    'Group_BoltDiameter_kN','Group_EndDistance_kN','Group_Width_kN'};
modeNames = { ...
    'Group_BaseLaminate_prob','Group_GFSReinforcement_prob', ...
    'Group_BoltDiameter_prob','Group_EndDistance_prob','Group_Width_prob'};
requireVariables(shapLoad,loadNames);
requireVariables(shapMode,[{'Mode'},modeNames]);

nGroups = numel(groups);
Group = string({groups.label}).';
MeanAbsSHAP_kN = zeros(nGroups,1);
MeanSHAP_kN = zeros(nGroups,1);
for j = 1:nGroups
    value = double(shapLoad.(loadNames{j}));
    requireFinite(value,loadNames{j});
    MeanAbsSHAP_kN(j) = mean(abs(value));
    MeanSHAP_kN(j) = mean(value);
end
Rank = descendingRank(MeanAbsSHAP_kN);
shapGlobalLoad = table(Group,MeanAbsSHAP_kN,MeanSHAP_kN,Rank);
shapGlobalLoad = sortrows(shapGlobalLoad,'Rank');

modes = "Mode " + string((1:7).');
nRows = 7*nGroups;
Mode = strings(nRows,1);
Group = strings(nRows,1);
MeanAbsSHAP_prob = zeros(nRows,1);
MeanSHAP_prob = zeros(nRows,1);
Rank = zeros(nRows,1);
row = 0;
for k = 1:7
    ixMode = string(shapMode.Mode)==modes(k);
    if ~any(ixMode)
        error('GFRP:SHAP:MissingMode','No row-level SHAP values for %s.',modes(k));
    end
    meanAbs = zeros(nGroups,1);
    meanSigned = zeros(nGroups,1);
    for j = 1:nGroups
        value = double(shapMode.(modeNames{j})(ixMode));
        requireFinite(value,modeNames{j});
        meanAbs(j) = mean(abs(value));
        meanSigned(j) = mean(value);
    end
    rankHere = descendingRank(meanAbs);
    for j = 1:nGroups
        row = row+1;
        Mode(row) = modes(k);
        Group(row) = string(groups(j).label);
        MeanAbsSHAP_prob(row) = meanAbs(j);
        MeanSHAP_prob(row) = meanSigned(j);
        Rank(row) = rankHere(j);
    end
end
shapGlobalMode = table(Mode,Group,MeanAbsSHAP_prob,MeanSHAP_prob,Rank);
shapGlobalMode = sortrows(shapGlobalMode,{'Mode','Rank'});

Group = string({groups.label}).';
MeanAbsSHAP_prob = zeros(nGroups,1);
MeanSHAP_prob = zeros(nGroups,1);
for j = 1:nGroups
    value = double(shapMode.(modeNames{j}));
    requireFinite(value,modeNames{j});
    MeanAbsSHAP_prob(j) = mean(abs(value));
    MeanSHAP_prob(j) = mean(value);
end
Rank = descendingRank(MeanAbsSHAP_prob);
shapGlobalModeOverall = table(Group,MeanAbsSHAP_prob,MeanSHAP_prob,Rank);
shapGlobalModeOverall = sortrows(shapGlobalModeOverall,'Rank');
end

function requireVariables(T,names)
missing = names(~ismember(names,T.Properties.VariableNames));
if ~isempty(missing)
    error('GFRP:SHAP:SummaryColumns','Missing table variable %s.',missing{1});
end
end

function requireFinite(value,name)
if isempty(value) || any(~isfinite(value(:)))
    error('GFRP:SHAP:SummaryFinite','%s must contain finite values.',name);
end
end

function rank = descendingRank(value)
[~,order] = sort(value,'descend');
rank = zeros(numel(value),1);
rank(order) = (1:numel(value)).';
end
