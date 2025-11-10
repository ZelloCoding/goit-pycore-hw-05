import sys
from fibonacci import caching_fibonacci
from profit import generator_numbers, sum_profit
from log_analyzer import load_logs, filter_logs_by_level, count_logs_by_level, display_log_counts
from assistant_bot import run_bot

def main():
    print("=== Завдання 1: Фібоначчі з кешуванням ===")
    fib = caching_fibonacci()
    print([fib(n) for n in range(10)])
    print()

    print("=== Завдання 2: Генератор чисел та сумування прибутку ===")
    text = "Our profit this month was 1200.50 300 450.25 1500"
    total_profit = sum_profit(text, generator_numbers)
    print(f"Total profit: {total_profit}")
    print()

    # Завдання 3: лог-аналітика
    if len(sys.argv) > 1:
        log_file = sys.argv[1]
        logs = load_logs(log_file)
        if logs:
            counts = count_logs_by_level(logs)
            display_log_counts(counts)
            if len(sys.argv) > 2:
                level_filter = sys.argv[2]
                filtered_logs = filter_logs_by_level(logs, level_filter)
                print(f"\nLevel records {level_filter.upper()}:")
                for log in filtered_logs:
                    print(f"{log['date']} {log['time']} {log['level']} {log['message']}")
        else:
            print("The log file is empty or could not be loaded.")
    else:
        print("To analyze logs, pass the file path as an argument.")

    # Завдання 4: запуск бота
    run_bot()


if __name__ == "__main__":
    main()
