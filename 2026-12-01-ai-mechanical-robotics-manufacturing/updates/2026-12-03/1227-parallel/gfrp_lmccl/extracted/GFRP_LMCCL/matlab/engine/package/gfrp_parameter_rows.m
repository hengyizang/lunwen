function out=gfrp_parameter_rows(model,phase,fold)
%GFRP_PARAMETER_ROWS Flatten model parameters for an audit-friendly sheet.
%   For a fitted Ridge classifier, its multinomial coefficients are named
%   by failure mode and training feature. Forest objects remain in the MAT
%   artifact and are deliberately not serialized into the XLSX sheet.
    if nargin<3, fold=0; end
    if isfield(model,'familyTag')&&strcmp(model.familyTag,'CalibratedLMCCL')
        base=model.baseModel;base.modelName=model.modelName;
        out=gfrp_parameter_rows(base,phase,fold);
        out=flattenValue(out,phase,model.modelName,fold, ...
            'v4_calibration',model.calibration.audit);
        return;
    end
    if isfield(model,'params'), params=model.params; else, params=struct(); end
    for extra={'meanLoad','modePrior','modeCounts','coefficients', ...
            'dualCoefficients','audit'}
        field=extra{1};
        if isfield(model,field), params.(field)=model.(field); end
    end
    params.selectedCfg=model.selectedCfg;
    names=fieldnames(params); out=table();
    for j=1:numel(names)
        value=params.(names{j});
        out=flattenValue(out,phase,model.modelName,fold,names{j},value);
    end
    if isfield(model,'modeHead') && isstruct(model.modeHead) && ...
            isfield(model.modeHead,'type')
        head=model.modeHead;
        out=addRow(out,phase,model.modelName,fold,'modeHead.type', ...
            NaN,string(head.type));
        if strcmp(char(string(head.type)),'Softmax')
            out=appendSoftmaxCoefficients(out,model,phase,fold);
        end
    end
end

function out=appendSoftmaxCoefficients(out,model,phase,fold)
    head=model.modeHead;
    if ~isfield(head,'activeClasses') || ~isfield(head,'coefficients') || ...
            ~isfield(model,'feature')
        error('GFRP:ParameterRows:Softmax', ...
            'The fitted Softmax head lacks active classes, coefficients or feature names.');
    end
    active=double(head.activeClasses(:));
    beta=double(head.coefficients);
    predictorNames=softmaxFeatureNames(model.feature);
    if any(active<1 | active>7 | active~=round(active)) || ...
            numel(unique(active))~=numel(active) || ...
            ~isequal(size(beta),[numel(predictorNames),numel(active)]) || ...
            any(~isfinite(beta(:)))
        error('GFRP:ParameterRows:Softmax', ...
            'Softmax coefficients do not match the saved active classes and training predictors.');
    end
    for mode=1:7
        present=double(any(active==mode));
        key=sprintf('modeHead.class_present_Mode_%d',mode);
        out=addRow(out,phase,model.modelName,fold,key,present,string(present));
    end
    for j=1:numel(active)
        for r=1:numel(predictorNames)
            key=sprintf('modeHead.beta_Mode_%d__%s',active(j),predictorNames{r});
            value=beta(r,j);
            out=addRow(out,phase,model.modelName,fold,key,value, ...
                string(sprintf('%.12g',value)));
        end
    end
    if isfield(head,'iterations')
        value=double(head.iterations);
        out=addRow(out,phase,model.modelName,fold, ...
            'modeHead.training_iterations',value, ...
            string(sprintf('%.12g',value)));
    end
end

function names=softmaxFeatureNames(feature)
    needed={'numericNames','gradeLevels','gfsLevels'};
    for i=1:numel(needed)
        if ~isfield(feature,needed{i})
            error('GFRP:ParameterRows:Features', ...
                'Saved feature mapping lacks %s.',needed{i});
        end
    end
    names={'Intercept'};
    numericNames=cellstr(string(feature.numericNames));
    names=[names, reshape(numericNames,1,[])]; %#ok<AGROW>
    grade=string(feature.gradeLevels(:));
    for i=1:numel(grade)
        names{end+1}=sprintf('grade_%s',char(grade(i))); %#ok<AGROW>
    end
    stack=string(feature.gfsLevels(:));
    for i=1:numel(stack)
        names{end+1}=sprintf('gfs_stack_%s',char(stack(i))); %#ok<AGROW>
    end
end

function out=flattenValue(out,phase,modelName,fold,key,value)
    if isstruct(value) && isscalar(value)
        members=fieldnames(value);
        for ii=1:numel(members)
            out=flattenValue(out,phase,modelName,fold, ...
                [key '.' members{ii}],value.(members{ii}));
        end
        return;
    end
    if (isnumeric(value) || islogical(value)) && ~isempty(value)
        for ii=1:numel(value)
            if isscalar(value), label=key;
            else
                [rr,cc]=ind2sub(size(value),ii);
                label=sprintf('%s(%d,%d)',key,rr,cc);
            end
            num=double(value(ii));
            if isfinite(num), typed=num; else, typed=NaN; end
            out=addRow(out,phase,modelName,fold,label,typed, ...
                string(sprintf('%.12g',num)));
        end
    else
        try, label=string(jsonencode(value));
        catch, label=string(class(value)); end
        out=addRow(out,phase,modelName,fold,key,NaN,label);
    end
end

function out=addRow(out,phase,modelName,fold,label,numericValue,textValue)
    row=table(string(phase),string(modelName),fold,string(label), ...
        numericValue,string(textValue),'VariableNames', ...
        {'phase','model','fold','parameter','value_numeric','value_text'});
    if isempty(out), out=row; else, out=[out;row]; end %#ok<AGROW>
end
