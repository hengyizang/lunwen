function [row,classRows,confMat] = gfrp_metrics(y,p,modeTrue,prob,modelName,fold)
%GFRP_METRICS Paired load and seven-label classification metrics.
    y=double(y(:)); p=double(p(:)); modeTrue=double(modeTrue(:));
    if any(~isfinite(p)) || any(p<=0) || size(prob,1)~=numel(y) || size(prob,2)~=7 || ...
            any(~isfinite(prob(:))) || any(prob(:)<0) || ...
            any(abs(sum(prob,2)-1)>1e-6)
        error('GFRP:InvalidPrediction','Missing/invalid load or probability output.');
    end
    [~,modePred]=max(prob,[],2); err=p-y;
    mae=mean(abs(err)); rmse=sqrt(mean(err.^2));
    den=sum((y-mean(y)).^2);
    if den>0, r2=1-sum(err.^2)/den; else, r2=NaN; end
    cmat=accumarray([modeTrue,modePred],1,[7 7]);
    precision=diag(cmat)./sum(cmat,1)';
    recall=diag(cmat)./sum(cmat,2);
    f1=2.*precision.*recall./(precision+recall);
    support=sum(cmat,2);
    f1(~isfinite(f1))=0;
    f1(support==0)=NaN; % no true class observations: recall/F1 undefined
    recall(support==0)=NaN;
    macroF1=mean(f1(support>0));
    f1Fixed=f1; f1Fixed(~isfinite(f1Fixed))=0;
    macroF1Fixed7=mean(f1Fixed); % fixed-universe variant for comparisons
    balAcc=mean(recall(support>0));
    recallFixed=recall; recallFixed(~isfinite(recallFixed))=0;
    balAccFixed7=mean(recallFixed);
    nll=-mean(log(max(realmin,prob(sub2ind(size(prob),(1:numel(y))',modeTrue)))));
    row=table(string(modelName),double(fold),numel(y),mae,rmse,r2,mean(err), ...
        mean(abs(err)./y)*100,mean(modePred==modeTrue),macroF1,balAcc, ...
        macroF1Fixed7,balAccFixed7,nll, ...
        'VariableNames',{'model','fold','N','MAE','RMSE','R2','Bias', ...
        'MAPE_pct','Accuracy','MacroF1','BalAcc','MacroF1_7', ...
        'BalAcc_7','LogLoss'});
    classRows=table(repmat(string(modelName),7,1),repmat(double(fold),7,1), ...
        (1:7)',support,precision,recall,f1, ...
        'VariableNames',{'model','fold','mode','support','precision','recall','F1'});
    confMat=cmat;
    row.sMAPE_pct=mean(200*abs(err)./max(realmin,abs(y)+abs(p)));
    Y=full(sparse((1:numel(y))',modeTrue,1,numel(y),7));
    row.Brier=mean(sum((prob-Y).^2,2));
    [confidence,pred]=max(prob,[],2);
    correct=double(pred==modeTrue);ece=0;
    for bin=1:10
        ix=confidence>=(bin-1)/10 & confidence<bin/10;
        if bin==10, ix=confidence>=0.9 & confidence<=1; end
        if any(ix), ece=ece+mean(ix)*abs(mean(confidence(ix))-mean(correct(ix))); end
    end
    row.ECE10=ece;
end
