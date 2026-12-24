#!/bin/bash
# usage: gates.sh <repo dir>   — tests, quiz gate, strict content gate
cd "$1" || exit 1
f=$(dirname "$(ls content/*/manifest.json | head -1)")
# one test project at a time (all at once made window tests fail from contention), naming any failed test
for t in $(ls tests/*/*.csproj 2>/dev/null); do
  dotnet test "$t" --no-build -m:1 --logger "console;verbosity=normal" 2>&1 | grep -E "^\s+Failed |Passed!|Failed!|Total tests|^\s+Passed: |^\s+Failed: |Test Run (Successful|Failed)"
done
[ -f tools/quizlib.py ] && python tools/quizlib.py --check 2>&1 | tail -1
dotnet run --project C:/Users/Ron/Source/repos/LearningCore/tools/Learning.Cli/Learning.Cli.csproj -- check $f --strict 2>&1 | tail -1
