function out=gfrp_subgroup_metrics(predTbl)
%GFRP_SUBGROUP_METRICS Descriptive LMCCL errors by grade and stack.
    T=predTbl(string(predTbl.model)=="LMCCL",:);
    out=table();
    for column={'pgfrp_grade','gfs_stack_code'}
        key=column{1}; labels=string(T.(key));
        categories=unique(labels,'stable');
        for j=1:numel(categories)
            ix=labels==categories(j);
            if ~any(ix), continue; end
            y=double(T.y_true(ix)); p=double(T.y_pred(ix));
            row=table(string(key),categories(j),sum(ix),mean(abs(p-y)), ...
                sqrt(mean((p-y).^2)),mean(p-y), ...
                'VariableNames',{'Stratifier','Level','N','MAE','RMSE','Bias'});
            if isempty(out), out=row; else, out=[out;row]; end %#ok<AGROW>
        end
    end
end
