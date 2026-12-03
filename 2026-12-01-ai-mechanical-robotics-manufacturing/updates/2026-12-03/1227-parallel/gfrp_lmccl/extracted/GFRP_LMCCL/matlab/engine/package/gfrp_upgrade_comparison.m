function T=gfrp_upgrade_comparison(metrics)
%GFRP_UPGRADE_COMPARISON No assumption that every metric must improve.
new=metrics(string(metrics.model)=="LMCCL",:);
T=table(); if isempty(new),return;end
keys={'MAE','RMSE','R2','MAPE_pct','sMAPE_pct','Accuracy', ...
    'MacroF1_7','BalAcc_7','LogLoss','Brier','ECE10'};
high=[false false true false false true true true false false false];
for comparator=["LMCCL_V3","LMCCL_V2","LMCCL_Legacy"]
old=metrics(string(metrics.model)==comparator,:);
if isempty(old),continue;end
for j=1:numel(keys)
    key=keys{j};a=double(new.(key));b=double(old.(key));
    delta=a-b;improved=delta<0;if high(j),improved=delta>0;end
    direction="Lower";if high(j),direction="Higher";end
    row=table(comparator,string(key),b,a,delta,direction,improved, ...
        'VariableNames',{'Comparator','Metric','Comparator_same_protocol','Upgraded', ...
        'Delta_new_minus_comparator','Better_direction','Descriptive_improvement'});
    if isempty(T),T=row;else,T=[T;row];end %#ok<AGROW>
end
end
end
