function data = gfrp_load_frozen(inputFile)
%GFRP_LOAD_FROZEN Read only frozen predictors, targets, and grouped folds.
%   data=gfrp_load_frozen('...xlsx') preserves the X_inputs record order.
%   Post-test failure descriptions are never added to the predictor table.
    if ~isfile(inputFile)
        error('GFRP:MissingInput','Input workbook does not exist: %s',inputFile);
    end
    X = readtable(inputFile,'Sheet','X_inputs','UseExcel',false);
    Y = readtable(inputFile,'Sheet','Y_targets','UseExcel',false);
    T = readtable(inputFile,'Sheet','Trace_splits','UseExcel',false);
    id = string(X.record_id);
    [foundY,locY] = ismember(id,string(Y.record_id));
    [foundT,locT] = ismember(id,string(T.record_id));
    if ~all(foundY) || ~all(foundT) || height(X)~=height(Y) || height(X)~=height(T)
        error('GFRP:RecordAlignment','Record IDs differ among frozen sheets.');
    end
    Y=Y(locY,:); T=T(locT,:);
    info=gfrp_validate_input(X,Y,T);
    tokens=regexp(cellstr(string(Y.failure_mode)),'^Mode ([1-7])$','tokens','once');
    if any(cellfun(@isempty,tokens))
        error('GFRP:FailureMode','Unrecognized failure_mode label.');
    end
    modeIdx=cellfun(@(t) str2double(t{1}),tokens);
    data=struct('X',X,'Y',Y,'Trace',T,'yLoad',double(Y.failure_load_kN), ...
        'modeIdx',modeIdx(:),'group',string(T.configuration_id), ...
        'fold',double(T.grouped_cv_fold),'info',info, ...
        'inputFile',char(inputFile));
end
