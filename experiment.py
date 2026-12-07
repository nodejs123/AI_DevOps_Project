import csv
import os
from datetime import datetime, timezone


def log_experiment(
    model_version,
    prompt_version,
    model_name,
    temperature,
    review,
    result,
    execution_time,
):
    os.makedirs("experiments", exist_ok=True)
    file_path = "experiments/experiment_log.csv"
    file_exists = os.path.exists(file_path) and os.path.getsize(file_path) > 0

    with open(file_path, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow([
                "date_utc", "model_version", "prompt_version", "model_name",
                "temperature", "review", "result", "execution_time_seconds",
            ])
        writer.writerow([
            datetime.now(timezone.utc).isoformat(),
            model_version, prompt_version, model_name, temperature,
            review, result, execution_time,
        ])
