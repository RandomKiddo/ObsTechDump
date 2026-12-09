#!/bin/bash

conda activate radio-lab
which python

SCRIPT_PATH="C:\Users\lab\Desktop\Lab\RTL_SDR_HI_Observations\RadioLab.py"

TOTAL_RUNS=288 # 24 hours = 1440 minutes --> 5 min/obs = 288 observations

echo "Starting task:"

for ((i=1; i<=TOTAL_RUNS; i++)); do
    echo "[$i/$TOTAL_RUNS] Running scripts at $(date)..."

    # Run Python script.
    python "$SCRIPT_PATH"

    sleep 3m
done

echo "Task completed successfully at $(date)"
