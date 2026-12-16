#!/bin/bash
# usage: gates.sh <repo dir>   — tests, quiz gate, strict content gate
cd "$1" || exit 1
f=$(ls -d content/*/ | head -1); f=${f%/}
dotnet test --no-build -v q 2>&1 | grep -E "Failed |Passed!|Failed!"
[ -f tools/quizlib.py ] && python tools/quizlib.py --check 2>&1 | tail -1
dotnet run --project C:/Users/Ron/Source/repos/LearningCore/tools/Learning.Cli/Learning.Cli.csproj -- check $f --strict 2>&1 | tail -1
