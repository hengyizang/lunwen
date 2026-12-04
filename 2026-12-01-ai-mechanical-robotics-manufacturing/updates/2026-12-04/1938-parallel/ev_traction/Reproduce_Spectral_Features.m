%% REPRODUCE SPECTRAL FEATURES FROM SHARED DATASET
% DSPF20 + GSSF14 = CSF34
% No retraining and no modification of original features

clear; clc;

% Place this script in 04_MATLAB_Codes inside the dataset folder.
% Requires Signal Processing Toolbox and Statistics and Machine Learning Toolbox.
datasetRoot = fileparts(fileparts(mfilename('fullpath')));
featureFolder = fullfile(datasetRoot,'03_Spectral_Features');
metaFolder = fullfile(datasetRoot,'02_Dataset_Metadata');

%% 1. Load the four shared signal files

signalFolder = fullfile(datasetRoot,'01_Resampled_Signals');

BG = load(fullfile(signalFolder, ...
    'Battery_Current_5kHz.mat'));

MG = load(fullfile(signalFolder, ...
    'Motor_PhaseA_Current_5kHz.mat'));

BD = load(fullfile(signalFolder, ...
    'Battery_Current_Interpolated_5kHz.mat'));

MD = load(fullfile(signalFolder, ...
    'Motor_PhaseA_Interpolated_5kHz.mat'));

Fs = 5000;
K = 10;
N = 382;

%% 2. Align all scenarios using SampleID

BR = load(fullfile(featureFolder,'Battery_Current_Features.mat'),'BatteryFeatures');
MR = load(fullfile(featureFolder,'Motor_PhaseA_Features.mat'),'MotorFeatures');
Meta = load(fullfile(metaFolder,'Dataset_Metadata.mat'),'DatasetMetadata');
BatteryRef = sortrows(BR.BatteryFeatures,'SampleID');
MotorRef = sortrows(MR.MotorFeatures,'SampleID');
Index = sortrows(Meta.DatasetMetadata,'SampleID');
assert(all(string(BatteryRef.DatasetSplit)==string(Index.DatasetSplit)));
assert(all(string(MotorRef.DatasetSplit)==string(Index.DatasetSplit)));
assert(all(string(BatteryRef.FaultType)==string(Index.FaultType)));
assert(all(string(MotorRef.FaultType)==string(Index.FaultType)));

SampleID = Index.SampleID(:);

assert(numel(SampleID)==N);
assert(numel(unique(SampleID))==N);

assert(isequal(SampleID,BatteryRef.SampleID(:)));
assert(isequal(SampleID,MotorRef.SampleID(:)));

assert(isequal(SampleID,BG.SampleID(:)));
assert(isequal(SampleID,MG.SampleID(:)));
assert(isequal(SampleID,BD.SampleID(:)));
assert(isequal(SampleID,MD.SampleID(:)));

assert(isequal(size(BG.BatteryCurrent),[N 5000]));
assert(isequal(size(MG.MotorPhaseA),[N 5000]));
assert(isequal(size(BD.BatteryInterpolated),[N 5000]));
assert(isequal(size(MD.MotorInterpolated),[N 5000]));

assert(all([BG.Fs MG.Fs BD.Fs MD.Fs]==Fs));

%% 3. Recover original fundamental frequencies

FundamentalFrequencyHz = double(Index.FundamentalFrequencyHz);

assert(all(isfinite(FundamentalFrequencyHz)));
assert(all(FundamentalFrequencyHz>0));

%% 4. Feature names

BatteryNames = cell(1,34);
MotorNames = cell(1,34);

for j = 1:K

    BatteryNames{2*j-1} = ...
        sprintf('Battery_Order_%d',j);

    BatteryNames{2*j} = ...
        sprintf('Battery_Magnitude_%d',j);

    MotorNames{2*j-1} = ...
        sprintf('Motor_Order_%d',j);

    MotorNames{2*j} = ...
        sprintf('Motor_Magnitude_%d',j);

end

StatNames = { ...
    'SpecMean','SpecStd', ...
    'SpecSkewness','SpecKurtosis', ...
    'SpecTotalEnergy','SpecEnergyLow', ...
    'SpecEnergyMid','SpecEnergyHigh', ...
    'SpecCentroid','SpecSpread', ...
    'SpecEntropy','SpecFlatness', ...
    'SpecRolloff85','SpecCrestFactor'};

BatteryNames(21:34) = StatNames;
MotorNames(21:34) = StatNames;

%% 5. Reference feature matrices

B_original = BatteryRef{:,BatteryNames};
M_original = MotorRef{:,MotorNames};

assert(all(isfinite(B_original(:))));
assert(all(isfinite(M_original(:))));

%% 6. Re-extract features

B_reproduced = nan(N,34);
M_reproduced = nan(N,34);

fprintf('\n=== FEATURE REPRODUCTION ===\n');

tic;

for i = 1:N

    f0 = FundamentalFrequencyHz(i);

    % Battery DSPF20

    B_reproduced(i,1:20) = extractDSPF20( ...
        BD.BatteryInterpolated(i,:),Fs,f0,K);

    % Battery GSSF14

    B_reproduced(i,21:34) = extractGSSF14( ...
        BG.BatteryCurrent(i,:),Fs);

    % Motor DSPF20

    M_reproduced(i,1:20) = extractDSPF20( ...
        MD.MotorInterpolated(i,:),Fs,f0,K);

    % Motor GSSF14

    M_reproduced(i,21:34) = extractGSSF14( ...
        MG.MotorPhaseA(i,:),Fs);

    if mod(i,20)==0 || i==N
        fprintf('Processed %d/%d\n',i,N);
    end

end

elapsedTime = toc;

%% 7. Numerical comparison

% Preliminary numerical tolerances

AbsTol = 1e-8;
RelTol = 1e-6;

B_error = abs(B_reproduced-B_original);
M_error = abs(M_reproduced-M_original);

B_match = B_error <= ...
    AbsTol + RelTol*abs(B_original);

M_match = M_error <= ...
    AbsTol + RelTol*abs(M_original);

%% 8. Comparison summary

fprintf('\n=== VALIDATION SUMMARY ===\n');

printComparison('Battery DSPF20', ...
    B_match(:,1:20),B_error(:,1:20));

printComparison('Battery GSSF14', ...
    B_match(:,21:34),B_error(:,21:34));

printComparison('Motor DSPF20', ...
    M_match(:,1:20),M_error(:,1:20));

printComparison('Motor GSSF14', ...
    M_match(:,21:34),M_error(:,21:34));

printComparison('Battery CSF34', ...
    B_match,B_error);

printComparison('Motor CSF34', ...
    M_match,M_error);

totalMatched = nnz(B_match)+nnz(M_match);
totalValues = numel(B_match)+numel(M_match);

fprintf('\nTotal matched values: %d/%d\n', ...
    totalMatched,totalValues);

fprintf('Overall agreement: %.6f %%\n', ...
    100*totalMatched/totalValues);

fprintf('Processing time: %.2f seconds\n', ...
    elapsedTime);

%% 9. Detailed feature audit

BatteryAudit = table( ...
    string(BatteryNames(:)), ...
    sum(B_match,1)', ...
    sum(~B_match,1)', ...
    max(B_error,[],1)', ...
    'VariableNames', ...
    {'Feature','Matched','Mismatched','MaxAbsError'});

MotorAudit = table( ...
    string(MotorNames(:)), ...
    sum(M_match,1)', ...
    sum(~M_match,1)', ...
    max(M_error,[],1)', ...
    'VariableNames', ...
    {'Feature','Matched','Mismatched','MaxAbsError'});

ScenarioAudit = table( ...
    SampleID, ...
    string(Index.FaultType), ...
    string(Index.DatasetSplit), ...
    sum(~B_match(:,1:20),2), ...
    sum(~B_match(:,21:34),2), ...
    sum(~M_match(:,1:20),2), ...
    sum(~M_match(:,21:34),2), ...
    'VariableNames', ...
    {'SampleID','FaultType','DatasetSplit', ...
    'Battery_DSPF20_Errors', ...
    'Battery_GSSF14_Errors', ...
    'Motor_DSPF20_Errors', ...
    'Motor_GSSF14_Errors'});

%% 10. Save validation results locally

auditFolder = fullfile(datasetRoot,'Reproduction_Results');

if ~isfolder(auditFolder)
    mkdir(auditFolder);
end

writetable(BatteryAudit, ...
    fullfile(auditFolder,'Battery_Feature_Validation.csv'));

writetable(MotorAudit, ...
    fullfile(auditFolder,'Motor_Feature_Validation.csv'));

writetable(ScenarioAudit, ...
    fullfile(auditFolder,'Scenario_Feature_Validation.csv'));

save(fullfile(auditFolder, ...
    'Spectral_Feature_Validation.mat'), ...
    'SampleID','FundamentalFrequencyHz', ...
    'B_original','M_original', ...
    'B_reproduced','M_reproduced', ...
    'B_error','M_error','B_match','M_match', ...
    'BatteryAudit','MotorAudit','ScenarioAudit', ...
    'BatteryNames','MotorNames','AbsTol','RelTol');

fprintf('\n=== VALIDATION COMPLETED ===\n');
if totalMatched == totalValues
    fprintf('PASS: All feature values match within tolerance.\n');
else
    warning('Some feature values differ. Inspect the validation reports.');
end
fprintf('Results folder: %s\n',auditFolder);


%% LOCAL FUNCTIONS

function features = extractDSPF20(x,Fs,f0,K)

    x = double(x(:));
    x = x-mean(x);

    N = numel(x);

    Y = fft(x,N);

    A = abs(Y(1:floor(N/2)+1))/N;

    if mod(N,2)==0
        A(2:end-1) = 2*A(2:end-1);
    else
        A(2:end) = 2*A(2:end);
    end

    f = (0:floor(N/2))'*(Fs/N);

    order = f/f0;

    [ord,mag] = selectK10(order,A,K);

    features = nan(1,2*K);

    for j = 1:K
        features(2*j-1) = ord(j);
        features(2*j) = mag(j);
    end

    assert(all(isfinite(features)));

end


function features = extractGSSF14(x,Fs)

    x = double(x(:));

    x = x-mean(x);

    N = numel(x);

    w = hann(N,'periodic');

    Z = fft(x.*w);

    aa = abs(Z(1:floor(N/2)+1))*2/sum(w);

    aa(1) = abs(Z(1))/sum(w);

    if mod(N,2)==0
        aa(end) = abs(Z(floor(N/2)+1))/sum(w);
    end

    ff = (0:floor(N/2))'*(Fs/N);

    use = ff>0 & ff<=500;

    aa = aa(use);
    ff = ff(use);

    assert(any(aa>0));

    power = aa.^2;
    total = sum(power);
    prob = power/total;

    centroid = sum(ff.*power)/total;

    spread = sqrt( ...
        sum((ff-centroid).^2.*power)/total);

    rollIdx = find(cumsum(prob)>=0.85,1,'first');

    features = [ ...
        mean(aa), ...
        std(aa), ...
        skewness(aa), ...
        kurtosis(aa), ...
        total, ...
        sum(power(ff<=50)), ...
        sum(power(ff>50 & ff<=200)), ...
        sum(power(ff>200 & ff<=500)), ...
        centroid, ...
        spread, ...
        -sum(prob.*log2(prob+eps))/log2(numel(prob)), ...
        exp(mean(log(power+eps)))/mean(power+eps), ...
        ff(rollIdx), ...
        max(aa)/max(sqrt(mean(aa.^2)),eps)];

    assert(all(isfinite(features)));

end


function [selectedOrd,selectedMag] = selectK10(order,mag,K)

    valid = isfinite(order) & isfinite(mag) & ...
        mag>=0 & order>=0.5 & order<=20;

    order = order(valid);
    mag = mag(valid);

    [order,idx] = sort(order,'ascend');
    mag = mag(idx);

    [order,idx] = unique(order,'stable');
    mag = mag(idx);

    assert(numel(order)>=K);

    [pm,po] = findpeaks(mag,order, ...
        'MinPeakDistance',0.5);

    [pm,idx] = sort(pm,'descend');
    po = po(idx);

    selectedOrd = zeros(0,1);
    selectedMag = zeros(0,1);

    for j = 1:numel(po)

        if isempty(selectedOrd) || ...
                all(abs(po(j)-selectedOrd)>=0.5-1e-10)

            selectedOrd(end+1,1) = po(j);
            selectedMag(end+1,1) = pm(j);

        end

        if numel(selectedOrd)==K
            break;
        end

    end

    if numel(selectedOrd)<K

        [sortedMag,idx] = sort(mag,'descend');

        for j = 1:numel(idx)

            candidate = order(idx(j));

            if isempty(selectedOrd) || ...
                    all(abs(candidate-selectedOrd)>=0.5-1e-10)

                selectedOrd(end+1,1) = candidate;
                selectedMag(end+1,1) = sortedMag(j);

            end

            if numel(selectedOrd)==K
                break;
            end

        end

    end

    assert(numel(selectedOrd)==K);

    [selectedMag,idx] = sort(selectedMag,'descend');

    selectedOrd = selectedOrd(idx);

end


function printComparison(name,match,errorValues)

    fprintf('\n%s\n',name);

    fprintf('Matched values: %d/%d\n', ...
        nnz(match),numel(match));

    fprintf('Agreement: %.6f %%\n', ...
        100*nnz(match)/numel(match));

    fprintf('Maximum absolute error: %.12g\n', ...
        max(errorValues(:)));

    fprintf('Fully matched scenarios: %d/%d\n', ...
        nnz(all(match,2)),size(match,1));

end