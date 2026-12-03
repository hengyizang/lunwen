function [C, logP0, effective] = gfrp_lmccl_capacities(u, f, t0, p)
%GFRP_LMCCL_CAPACITIES Three positive effective-strength branches, kN.
% Areas are mm; equivalent strengths are N/mm^2 (MPa), converted to kN.
% e-d/2 and w-d proxy the net ligaments because hole diameter is absent.
if numel(u) ~= 11 || ~(isinf(t0) || (isfinite(t0) && t0 > 0)) || p <= 0
    error('LMCCL:CapacityArgs', 'Expected 11 parameters, t0>0 or Inf, and p>0.');
end
lo = log(1); hi = log(800);
base = reshape(exp(min(max(u(1:6),lo),hi)),3,2);
gfs = exp(min(max(u(7:9),lo),hi));
delta = min(max(u(10:11),-log(4)),log(4));
family = [1, exp(delta(1)), exp(delta(2))];
if isinf(t0)
    tEff = f.t_gfs_mm;
else
    tEff = t0 * (-expm1(-f.t_gfs_mm/t0));
end
factor = f.q * family(:);
n = numel(f.tp);
C = zeros(n,3);
for m = 1:3
    b = base(m,f.gradeIndex).';
    C(:,m) = f.area(:,m)/1000 .* ...
        (f.tp .* b + tEff .* factor .* gfs(m));
end
if any(~isfinite(C(:))) || any(C(:) <= 0)
    error('LMCCL:NonpositiveCapacity', 'Physics capacities must be positive and finite.');
end
logC = log(C);
v = -p * logC;
vmax = max(v,[],2);
logSum = vmax + log(sum(exp(bsxfun(@minus,v,vmax)),2));
logP0 = -logSum / p;
effective = struct('base_MPa',base,'gfs_MPa',gfs, ...
    'family_factor_0_90_CSM_pm45',family,'t_gfs_effective_mm',tEff);
end
