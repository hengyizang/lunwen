function report = CHECK_REFERENCE(optionalWorkbook)
%CHECK_REFERENCE Verify the deposited LMCCL out-of-fold predictions without refitting.
%   report = CHECK_REFERENCE()
%   report = CHECK_REFERENCE('path/to/Verified_Test_Predictions.xlsx')
% The optional second comparison reports numerical differences for a new run;
% it does not assert bit-for-bit equivalence across MATLAB releases.
here = fileparts(mfilename('fullpath'));
ref = fullfile(fileparts(here),'reference');
T = readtable(fullfile(ref,'lmccl_oof.csv'),'TextType','string','VariableNamingRule','preserve');
A = readtable(fullfile(ref,'model_ranking.csv'),'TextType','string','VariableNamingRule','preserve');
R = A(strcmp(string(A.model),'LMCCL'),:);
assert(height(R)==1 && height(A)==10,'Expected ten archived models, including one LMCCL row.');
assert(height(T)==316 && numel(unique(T.record_id))==316,'Specimen IDs are not unique.');
[groupIndex,groups] = findgroups(T.cfg_id);
assert(numel(groups)==91 && all(splitapply(@(x) numel(unique(x))==1,T.fold,groupIndex)), ...
    'A configuration is absent or split across folds.');
assert(isequal(unique(T.fold(:)),(1:5)'),'Unexpected outer folds.');
P = T{:,compose('p_mode_%d',1:7)};
assert(all(isfinite(P),'all') && all(P>=0 & P<=1,'all') && max(abs(sum(P,2)-1))<1e-10,'Invalid probabilities.');
[~,top] = max(P,[],2);
y = T.mode_true; yp = T.mode_pred;
assert(all(top==yp) && all(ismember(y,1:7)),'Predicted or observed labels are invalid.');
C = accumarray([y,yp],1,[7,7]);
den = sum(C,2)+sum(C,1)'; tp=diag(C); f1=zeros(7,1);
f1(den>0)=2*tp(den>0)./den(den>0);
e = T.y_pred - T.y_true;
report = struct('nSpecimens',height(T),'nConfigurations',numel(groups), ...
    'loadMAE_kN',mean(abs(e)),'loadRMSE_kN',sqrt(mean(e.^2)), ...
    'correctModes',sum(yp==y),'macroF1_fixed7',mean(f1));
assert(abs(report.loadMAE_kN-R.MAE)<1e-9 && abs(report.loadRMSE_kN-R.RMSE)<1e-9);
assert(report.correctModes==274 && abs(report.macroF1_fixed7-R.MacroF1_7)<1e-9);
capacity = T{:,{'C_bearing_kN','C_shear_kN','C_net_kN'}};
assert(all(isfinite(capacity) & capacity>0,'all'),'Nonpositive or missing capacity.');
P0 = sum(capacity.^(-24),2).^(-1/24);
report.envelopeMAE_kN=mean(abs(P0-T.y_true));
assert(abs(report.envelopeMAE_kN-1.8348993088)<1e-8,'Smooth-envelope check failed.');
mismatch = (y==3) & (min(capacity(:,[1,3]),[],2) < capacity(:,2));
report.mode3_other_minimum=sum(mismatch);
report.correct_in_that_subset=sum(yp(mismatch)==3);
assert(report.mode3_other_minimum==72 && report.correct_in_that_subset==65);
fprintf('Reference: %d / %d modes correct; load MAE %.6f kN; RMSE %.6f kN.\n', ...
    report.correctModes,height(T),report.loadMAE_kN,report.loadRMSE_kN);
if nargin>0 && ~isempty(optionalWorkbook)
    U=readtable(optionalWorkbook,'Sheet','OOF_Proposed_LMCCL','TextType','string','VariableNamingRule','preserve');
    [found,idx]=ismember(string(T.record_id),string(U.record_id));
    assert(height(U)==height(T) && all(found) && numel(unique(idx))==height(T),'Different specimen set.');
    U=U(idx,:);
    assert(all(string(U.cfg_id)==string(T.cfg_id)) && all(U.fold==T.fold) && ...
        max(abs(U.y_true-T.y_true))<1e-9 && all(U.mode_true==T.mode_true),'Different inputs, targets or folds.');
    newP=U{:,compose('p_mode_%d',1:7)};
    assert(all(isfinite(U.y_pred)) && all(ismember(U.mode_pred,1:7)) && ...
        all(isfinite(newP) & newP>=0 & newP<=1,'all') && max(abs(sum(newP,2)-1))<1e-8, ...
        'The comparison workbook has invalid predictions or probabilities.');
    report.maxAbsDifferenceInPredictedLoad_kN=max(abs(U.y_pred-T.y_pred));
    report.numberOfChangedTopLabels=sum(U.mode_pred~=T.mode_pred);
    report.maxAbsDifferenceInClassProbability=max(abs(newP-P),[],'all');
    fprintf('New run vs archive: max load difference %.6g kN; %d changed top labels; max probability difference %.6g.\n', ...
       report.maxAbsDifferenceInPredictedLoad_kN,report.numberOfChangedTopLabels,report.maxAbsDifferenceInClassProbability);
end
end
