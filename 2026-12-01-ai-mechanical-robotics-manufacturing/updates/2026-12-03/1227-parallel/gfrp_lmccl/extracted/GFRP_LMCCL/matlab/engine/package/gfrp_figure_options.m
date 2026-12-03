function opts = gfrp_figure_options()
%GFRP_FIGURE_OPTIONS Scalar defaults for manuscript figure export.
%   Fields are assigned one at a time because COMPOSE can return a cell
%   array of character vectors in some MATLAB releases. Supplying such a
%   cell array directly to STRUCT(...) expands the result into a struct
%   array and prevents later scalar field assignment.

opts=struct();
opts.primaryModel='LMCCL';
opts.visible='off';
opts.dpi=600;
opts.fontName='Times New Roman';
opts.classKeys=1:7;
opts.modeLabels=compose('Mode %d',1:7);

if ~isscalar(opts)
    error('GFRP:FigureOptions', ...
        'Figure options must remain one scalar structure.');
end
end
