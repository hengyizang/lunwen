function metrics=gfrp_metric_struct_array(row,count)
%GFRP_METRIC_STRUCT_ARRAY Preallocate using an actual metric schema.
% MATLAB rejects indexed assignment of a populated struct into a fieldless
% struct([]). Derive every field and its order from the first pooled row.
if ~istable(row)||height(row)~=1||width(row)<1
    error('GFRP:MetricStruct:Row','Need one nonempty table row.');
end
if ~isnumeric(count)||~isreal(count)||~isscalar(count)||~isfinite(count)|| ...
        count<1||count~=floor(count)
    error('GFRP:MetricStruct:Count','count must be a positive integer.');
end
prototype=table2struct(row);
metrics=repmat(prototype,1,double(count));
end
