function spec=gfrp_prepare_spec(spec,quick)
%GFRP_PREPARE_SPEC Shared QUICK preparation for v3 and legacy specifications.
% FULL is a no-op. QUICK is an integration/export test, not model selection
% evidence. The decoupled model retains one load candidate and one LEGACY
% mode reference candidate, keeping the mode-gate contract well defined.
if nargin<2,quick=false;end
if ~isstruct(spec)||~isscalar(spec)||~isfield(spec,'family')|| ...
        ~isfield(spec,'candidates')||~iscell(spec.candidates)||isempty(spec.candidates)
    error('GFRP:PrepareSpec:Input','Expected one model specification with candidates.');
end
if ~isscalar(quick)||~(islogical(quick)||isnumeric(quick))|| ...
        ~ismember(double(quick),[0,1])
    error('GFRP:PrepareSpec:Quick','quick must be a scalar logical value.');
end
if ~logical(quick),return;end
if any(strcmp(spec.family,{'DecoupledLMCCL','CalibratedLMCCL'}))
    c=spec.candidates{1};
    if ~isstruct(c)||~isscalar(c)||~isfield(c,'loadCandidates')|| ...
            ~isfield(c,'modeCandidates')||~iscell(c.loadCandidates)|| ...
            ~iscell(c.modeCandidates)||isempty(c.loadCandidates)||isempty(c.modeCandidates)
        error('GFRP:PrepareSpec:Decoupled','Missing nested load/mode candidate sets.');
    end
    reference=[];
    for k=1:numel(c.modeCandidates)
        m=c.modeCandidates{k};
        if isstruct(m)&&isfield(m,'modeApproach')&&strcmp(char(string(m.modeApproach)),'legacy')
            reference=k;break;
        end
    end
    if isempty(reference)
        error('GFRP:PrepareSpec:LegacyReference', ...
            'Decoupled QUICK selection requires a legacy mode reference.');
    end
    c.loadCandidates={limitPhysics(c.loadCandidates{1})};
    c.modeCandidates={limitPhysics(c.modeCandidates{reference})};
    spec.candidates={c};
else
    c=spec.candidates{1};
    if any(strcmp(spec.family,{'LMCCL','AdaptiveLMCCL','V3Load','V3Mode'}))
        c=limitPhysics(c);
    elseif strcmp(spec.family,'RandomForest')
        c.nTrees=30;
    end
    spec.candidates={c};
end
end

function c=limitPhysics(c)
if ~isstruct(c)||~isscalar(c)
    error('GFRP:PrepareSpec:Candidate','Each candidate must be a scalar struct.');
end
c.maxFunEvals=500;c.physicsRestarts=1;c.maxModeIter=150;
end
