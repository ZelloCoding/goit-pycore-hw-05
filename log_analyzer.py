from typing import List, Dict

def parse_log_line(line: str) -> dict:
    parts = line.strip().split(" ", 3)
    if len(parts) < 4:
        return {}
    date, time, level, message = parts
    return {"date": date, "time": time, "level": level.upper(), "message": message}

def load_logs(file_path: str) -> List[dict]:
    logs = []
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                log_entry = parse_log_line(line)
                if log_entry:
                    logs.append(log_entry)
    except FileNotFoundError:
        print(f"File {file_path} not found.")
    except Exception as e:
        print(f"Error reading file: {e}")
    return logs

def filter_logs_by_level(logs: List[dict], level: str) -> List[dict]:
    level = level.upper()
    return list(filter(lambda log: log["level"] == level, logs))

def count_logs_by_level(logs: List[dict]) -> Dict[str, int]:
    counts = {}
    for log in logs:
        lvl = log.get("level", "UNKNOWN")
        counts[lvl] = counts.get(lvl, 0) + 1
    return counts

def display_log_counts(counts: dict):
    print(f"{'Log level':<15} | {'Count':<10}")
    print("-" * 28)
    for level, count in counts.items():
        print(f"{level:<15} | {count:<10}")
