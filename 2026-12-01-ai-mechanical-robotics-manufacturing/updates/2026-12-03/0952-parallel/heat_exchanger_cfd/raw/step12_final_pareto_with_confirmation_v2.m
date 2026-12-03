fprintf('\n[12-v2] Publication-quality final Pareto figure...\n');

%% ------------------------------------------------------------------------
% This script ONLY redraws the final 42-case Pareto figure.
% It does NOT refit models and does NOT change any Pareto calculations.
%
% Required input:
%   matlab_results/final_pareto_42.mat
%
% Generated outputs:
%   final_pareto_42_v2.png
%   final_pareto_42_v2.pdf
%   final_pareto_42_v2.fig
%% ------------------------------------------------------------------------

if ~exist('projectDir', 'var')
    projectDir = fileparts(mfilename('fullpath'));
end

if ~exist('resultsDir', 'var')
    resultsDir = fullfile(projectDir, 'matlab_results');
end

resultFile = fullfile(resultsDir, 'final_pareto_42.mat');

assert(isfile(resultFile), ...
    ['final_pareto_42.mat bulunamadi. Once ' ...
     'step12_final_pareto_with_confirmation.m calistirilmalidir.']);

S = load(resultFile, ...
    'CombinedData', ...
    'ParetoDetail', ...
    'ParetoSummary');

CombinedData = S.CombinedData;
ParetoDetail = S.ParetoDetail;
ParetoSummary = S.ParetoSummary;

flows = [0.076, 0.092, 0.106];
panelLabels = {'(a)', '(b)', '(c)'};

%% ------------------------------------------------------------------------
% Figure
%% ------------------------------------------------------------------------

figure('Color', 'w', ...
    'Units', 'centimeters', ...
    'Position', [2 2 17.8 22.2]);

tl = tiledlayout(3, 1, ...
    'Padding', 'compact', ...
    'TileSpacing', 'compact');

% Colors
cOriginal = [0.00 0.45 0.74];
cConfirm  = [0.85 0.33 0.10];
cPareto   = [0.93 0.69 0.13];
cFront    = [0.30 0.55 0.20];
cComp     = [0.49 0.18 0.56];

legendHandles = gobjects(5,1);

for f = 1:numel(flows)

    q = flows(f);

    % Base design data
    D = CombinedData(abs(CombinedData.Mass_Flow_In_kg_s - q) < 1e-9, :);

    % Previously calculated Pareto result
    P = ParetoDetail(abs(ParetoDetail.Mass_Flow_kg_s - q) < 1e-9, :);

    [found, loc] = ismember(string(D.Run_ID), string(P.Run_ID));
    assert(all(found), 'ParetoDetail ile CombinedData eslesmedi.');

    isPareto = P.Pareto(loc);
    isCompromise = P.Compromise(loc);

    ax = nexttile;
    hold(ax, 'on');

    originalRows = ~D.Is_Confirmation;
    confirmationRows = D.Is_Confirmation;

    % ------------------------------------------------------------
    % 1) Original CFD designs
    % ------------------------------------------------------------
    hOriginal = scatter(ax, ...
        D.DeltaP_Pa(originalRows), ...
        100 .* D.CV_Flow(originalRows), ...
        42, 'o', ...
        'MarkerFaceColor', cOriginal, ...
        'MarkerEdgeColor', cOriginal, ...
        'LineWidth', 0.6);

    % ------------------------------------------------------------
    % 2) Independent CFD confirmation designs
    % ------------------------------------------------------------
    hConfirm = scatter(ax, ...
        D.DeltaP_Pa(confirmationRows), ...
        100 .* D.CV_Flow(confirmationRows), ...
        62, '^', ...
        'MarkerFaceColor', cConfirm, ...
        'MarkerEdgeColor', cConfirm, ...
        'LineWidth', 0.7);

    % ------------------------------------------------------------
    % 3) Pareto front line
    % ------------------------------------------------------------
    pRows = find(isPareto);
    [~, order] = sort(D.DeltaP_Pa(pRows), 'ascend');
    pRows = pRows(order);

    hFront = plot(ax, ...
        D.DeltaP_Pa(pRows), ...
        100 .* D.CV_Flow(pRows), ...
        '-', ...
        'Color', cFront, ...
        'LineWidth', 1.25);

    % ------------------------------------------------------------
    % 4) Pareto marker:
    %    hollow large circle so the original symbol remains visible
    % ------------------------------------------------------------
    hPareto = scatter(ax, ...
        D.DeltaP_Pa(isPareto), ...
        100 .* D.CV_Flow(isPareto), ...
        105, 'o', ...
        'MarkerFaceColor', 'none', ...
        'MarkerEdgeColor', cPareto, ...
        'LineWidth', 1.6);

    % ------------------------------------------------------------
    % 5) Compromise marker:
    %    hollow diamond; does not hide the underlying CFD marker
    % ------------------------------------------------------------
    hComp = scatter(ax, ...
        D.DeltaP_Pa(isCompromise), ...
        100 .* D.CV_Flow(isCompromise), ...
        145, 'd', ...
        'MarkerFaceColor', 'none', ...
        'MarkerEdgeColor', cComp, ...
        'LineWidth', 2.0);

    % ------------------------------------------------------------
    % Axis ranges
    % ------------------------------------------------------------
    xMin = min(D.DeltaP_Pa);
    xMax = max(D.DeltaP_Pa);
    xSpan = max(xMax - xMin, eps);

    xlim(ax, [xMin - 0.035*xSpan, xMax + 0.075*xSpan]);

    % SAME y-axis for all three panels
    ylim(ax, [0 4.0]);
    yticks(ax, 0:0.5:4.0);

    % ------------------------------------------------------------
    % Labels only for Pareto points
    % Short publication-style labels: D_c = xx.xx mm
    % ------------------------------------------------------------
    for i = pRows'

        dc = D.D_collector_mm(i);

        % Carefully chosen offsets to avoid overlap
        if abs(dc - 21.90) < 1e-6
            dx = 0.014*xSpan;
            dy = 0.16;

        elseif abs(dc - 20.50) < 1e-6
            dx = 0.014*xSpan;
            dy = 0.10;

        elseif abs(dc - 19.50) < 1e-6
            dx = 0.014*xSpan;
            dy = 0.08;

        elseif abs(dc - 18.24) < 1e-6
            dx = 0.014*xSpan;
            dy = -0.15;

        else
            dx = 0.014*xSpan;
            dy = 0.08;
        end

        text(ax, ...
            D.DeltaP_Pa(i) + dx, ...
            100 .* D.CV_Flow(i) + dy, ...
            sprintf('D_c = %.2f mm', dc), ...
            'FontName', 'Times New Roman', ...
            'FontSize', 9.2, ...
            'FontWeight', 'normal', ...
            'Interpreter', 'tex', ...
            'HorizontalAlignment', 'left', ...
            'VerticalAlignment', 'middle', ...
            'BackgroundColor', 'w', ...
            'Margin', 0.8);
    end

    % ------------------------------------------------------------
    % Labels / title
    % ------------------------------------------------------------
    xlabel(ax, '\DeltaP (Pa)', ...
        'FontName', 'Times New Roman', ...
        'FontSize', 11, ...
        'FontWeight', 'bold');

    ylabel(ax, 'CV_{flow} (%)', ...
        'FontName', 'Times New Roman', ...
        'FontSize', 11, ...
        'FontWeight', 'bold');

    title(ax, sprintf('%s  Mass flow rate = %.3f kg s^{-1}', ...
        panelLabels{f}, q), ...
        'FontName', 'Times New Roman', ...
        'FontSize', 11, ...
        'FontWeight', 'bold');

    % ------------------------------------------------------------
    % General axes formatting
    % ------------------------------------------------------------
    ax.FontName = 'Times New Roman';
    ax.FontSize = 10;
    ax.LineWidth = 0.9;
    ax.TickDir = 'out';
    ax.Box = 'on';

    grid(ax, 'on');
    ax.GridAlpha = 0.16;
    ax.MinorGridAlpha = 0.08;

    % Save handles once for common legend
    if f == 1
        legendHandles = [hOriginal; hConfirm; hPareto; hFront; hComp];
    end
end

%% ------------------------------------------------------------------------
% Common legend
%% ------------------------------------------------------------------------

lg = legend(legendHandles, ...
    {'Original CFD', ...
     'Independent CFD', ...
     'Pareto design', ...
     'Pareto front', ...
     'Compromise'}, ...
    'Orientation', 'horizontal', ...
    'FontName', 'Times New Roman', ...
    'FontSize', 8.8, ...
    'Box', 'off');

lg.Layout.Tile = 'north';

%% ------------------------------------------------------------------------
% Save
%% ------------------------------------------------------------------------

pngFile = fullfile(resultsDir, 'final_pareto_42_v2.png');
pdfFile = fullfile(resultsDir, 'final_pareto_42_v2.pdf');
figFile = fullfile(resultsDir, 'final_pareto_42_v2.fig');

exportgraphics(gcf, pngFile, 'Resolution', 600);
exportgraphics(gcf, pdfFile, 'ContentType', 'vector');
savefig(gcf, figFile);

fprintf('\nPublication-quality Pareto figure saved:\n');
fprintf('  %s\n', pngFile);
fprintf('  %s\n', pdfFile);
fprintf('  %s\n', figFile);

fprintf(['\nNOTE: This v2 script changes only the visualization. ' ...
    'All Pareto and compromise calculations are read from the existing ' ...
    'final_pareto_42.mat file and remain unchanged.\n']);
