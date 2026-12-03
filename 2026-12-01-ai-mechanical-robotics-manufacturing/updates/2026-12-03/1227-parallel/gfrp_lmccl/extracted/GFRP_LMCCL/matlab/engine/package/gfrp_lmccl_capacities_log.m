function logP0 = gfrp_lmccl_capacities_log(u, f, t0, p)
%GFRP_LMCCL_CAPACITIES_LOG Scalar-output adapter for fminsearch.
[~,logP0] = gfrp_lmccl_capacities(u,f,t0,p);
end
