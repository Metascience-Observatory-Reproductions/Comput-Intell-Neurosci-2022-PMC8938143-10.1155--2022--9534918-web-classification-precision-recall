% Regenerate Table 2 of PMC8938143 ("Estimation of P and R values of WPC effects under three
% algorithms") in MATLAB or GNU Octave and compare it, cell by cell, with the published table.
%
% Recipe: rng('default'); x = rand(18, 3), displayed with 4 decimals.
% Octave's generator is MATLAB's Mersenne Twister, but its startup state differs, so in Octave the
% MATLAB default state (seed 5489) is loaded from mt19937_seed5489_state.txt.
%
% Run:  octave --no-gui --quiet replay.m     (or run replay in MATLAB)

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
x = rand(18, 3);

fid = fopen('table2_precision_recall.csv', 'r');
fgetl(fid);                                   % header
ok = 0; n = 0;
for i = 1:18
  parts = strsplit(fgetl(fid), ',');
  printed = parts(end-2:end);                 % TFIDF, PageRank, WordRank as printed
  for j = 1:3
    n = n + 1;
    if strcmp(sprintf('%.4f', x(i, j)), printed{j})
      ok = ok + 1;
    else
      fprintf('MISMATCH row %d column %d: published %s, generated %.4f\n', i, j, printed{j}, x(i, j));
    end
  end
end
fclose(fid);
fprintf('%d of %d Table 2 cells reproduced at their printed precision in MATLAB/Octave.\n', ok, n);
if ok ~= n
  exit(1);
end
