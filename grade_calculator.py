#!/usr/bin/env python3
"""
Student Grade Calculator
Week 2 - Control Flow & Data Structures
Author: prasanna Koppineedi
Description:
  - Collect multiple students' marks (3 subjects)
  - Validate inputs (while + try/except)
  - Calculate averages, grades, comments
  - Store data in lists/dicts and show formatted table
  - Provide class statistics, search, save to file, load from sample file
"""

from typing import List, Dict, Tuple
import os
import csv

# ANSI color codes for terminal color-coding (works on most terminals)
COLOR_RESET = "\033[0m"
COLOR_GREEN = "\033[92m"
COLOR_CYAN = "\033[96m"
COLOR_YELLOW = "\033[93m"
COLOR_RED = "\033[91m"
COLOR_MAGENTA = "\033[95m"
COLOR_BOLD = "\033[1m"

def calculate_grade(average: float) -> Tuple[str, str]:
    """Return (grade, comment) based on average marks."""
    if average >= 90:
        return 'A', 'Excellent! Keep up the great work!'
    elif average >= 80:
        return 'B', "Very Good! You're doing well."
    elif average >= 70:
        return 'C', 'Good. Room for improvement.'
    elif average >= 60:
        return 'D', 'Needs Improvement. Please study more.'
    else:
        return 'F', 'Failed. Please seek help from teacher.'

def get_valid_int(prompt: str, min_val: int = None, allow_zero: bool = False) -> int:
    """Prompt until user gives a valid integer. Optionally enforce a min_val."""
    while True:
        try:
            value = int(input(prompt))
            if min_val is not None:
                if allow_zero:
                    if value < min_val:
                        print(f"Please enter an integer >= {min_val}.")
                        continue
                else:
                    if value <= min_val - 1:
                        print(f"Please enter an integer >= {min_val}.")
                        continue
            return value
        except ValueError:
            print("Invalid input! Please enter a whole number (integer).")

def get_valid_float(prompt: str, min_val: float = 0.0, max_val: float = 100.0) -> float:
    """Prompt until user gives a valid float within [min_val, max_val]."""
    while True:
        try:
            value = float(input(prompt))
            if value < min_val or value > max_val:
                print(f"Please enter a number between {min_val} and {max_val}.")
                continue
            return value
        except ValueError:
            print("Invalid input! Please enter a number (e.g., 85 or 85.0).")

def collect_students(num_students: int) -> List[Dict]:
    """Collect student names and marks; return a list of result dicts."""
    results = []
    for i in range(num_students):
        print(f"\n=== STUDENT {i+1} ===")
        # Get valid name
        while True:
            name = input("Student name: ").strip()
            if name == "":
                print("Name cannot be empty!")
            else:
                break

        print("Enter marks for 3 subjects (0 - 100):")
        math = get_valid_float("  Math: ")
        science = get_valid_float("  Science: ")
        english = get_valid_float("  English: ")

        average = (math + science + english) / 3.0
        grade, comment = calculate_grade(average)

        results.append({
            'name': name,
            'marks': [math, science, english],
            'average': average,
            'grade': grade,
            'comment': comment
        })
    return results

def grade_color(grade: str) -> str:
    """Return ANSI color based on grade letter."""
    if grade == 'A':
        return COLOR_GREEN
    elif grade == 'B':
        return COLOR_CYAN
    elif grade == 'C':
        return COLOR_YELLOW
    elif grade == 'D':
        return COLOR_MAGENTA
    else:
        return COLOR_RED  # F

def display_results(results: List[Dict]):
    """Print formatted table of results with color-coded grades."""
    if not results:
        print("No student data available.")
        return

    print("\n" + "=" * 72)
    print(" " * 12 + COLOR_BOLD + "RESULTS SUMMARY" + COLOR_RESET)
    print("=" * 72)
    header = f"{'Name':<22} | {'Math':>5} {'Sci':>5} {'Eng':>5} | {'Avg':>5} | {'Grade':^7} | Comment"
    print(header)
    print("-" * 72)
    for r in results:
        name = r['name'][:22]
        m, s, e = r['marks']
        avg = r['average']
        grade = r['grade']
        comment = r['comment']
        color = grade_color(grade)
        grade_display = f"{color}{grade}{COLOR_RESET}"
        print(f"{name:<22} | {m:5.1f} {s:5.1f} {e:5.1f} | {avg:5.1f} | {grade_display:^7} | {comment}")
    print("=" * 72)

def class_statistics(results: List[Dict]):
    """Compute and print class-level statistics."""
    if not results:
        print("No data to compute statistics.")
        return
    averages = [r['average'] for r in results]
    class_avg = sum(averages) / len(averages)
    max_avg = max(averages)
    min_avg = min(averages)
    max_index = averages.index(max_avg)
    min_index = averages.index(min_avg)
    print("\n" + "=" * 50)
    print("          CLASS STATISTICS")
    print("=" * 50)
    print(f"Total Students: {len(results)}")
    print(f"Class Average: {class_avg:.2f}")
    print(f"Highest Average: {max_avg:.2f} ({results[max_index]['name']})")
    print(f"Lowest Average: {min_avg:.2f} ({results[min_index]['name']})")
    print("=" * 50)

def search_student(results: List[Dict], query: str):
    """Search for students by name (case-insensitive, partial match)."""
    found = [r for r in results if query.lower() in r['name'].lower()]
    if not found:
        print(f"No student found matching '{query}'.")
        return
    print(f"\nFound {len(found)} result(s) for '{query}':")
    display_results(found)

def save_results(filename: str, results: List[Dict]):
    """Save results to CSV file."""
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(['Name', 'Math', 'Science', 'English', 'Average', 'Grade', 'Comment'])
            for r in results:
                row = [r['name'], *r['marks'], f"{r['average']:.2f}", r['grade'], r['comment']]
                writer.writerow(row)
        print(f"Results saved to '{filename}'.")
    except Exception as e:
        print("Error saving file:", e)

def load_from_file(filename: str) -> List[Dict]:
    """
    Load students from simple CSV/text file format:
      name,math,science,english
    Will skip malformed lines but report them.
    """
    loaded = []
    if not os.path.exists(filename):
        print("File does not exist:", filename)
        return loaded

    with open(filename, 'r', encoding='utf-8') as f:
        line_no = 0
        for line in f:
            line_no += 1
            line = line.strip()
            if not line:
                continue
            parts = [p.strip() for p in line.split(',')]
            if len(parts) != 4:
                print(f"Skipping line {line_no}: wrong number of fields.")
                continue
            name, m_s, s_s, e_s = parts
            try:
                m = float(m_s); s = float(s_s); e = float(e_s)
                if not (0 <= m <= 100 and 0 <= s <= 100 and 0 <= e <= 100):
                    print(f"Skipping line {line_no}: marks out of range.")
                    continue
            except ValueError:
                print(f"Skipping line {line_no}: invalid marks.")
                continue
            avg = (m + s + e) / 3.0
            grade, comment = calculate_grade(avg)
            loaded.append({
                'name': name,
                'marks': [m, s, e],
                'average': avg,
                'grade': grade,
                'comment': comment
            })
    print(f"Loaded {len(loaded)} student(s) from '{filename}'.")
    return loaded

def main_menu():
    """Main interactive menu."""
    results: List[Dict] = []
    while True:
        print("\n" + "=" * 40)
        print(" STUDENT GRADE CALCULATOR - MENU")
        print("=" * 40)
        print("A. Add students manually")
        print("L. Load students from file (test_students.txt)")
        print("S. Show all results")
        print("T. Show class statistics")
        print("F. Save results to file (CSV)")
        print("Q. Search for a student")
        print("E. Exit")
        choice = input("Choose an option (A/L/S/T/F/Q/E): ").strip().upper()

        if choice == 'A':
            n = get_valid_int("Enter number of students to add: ", min_val=1)
            new = collect_students(n)
            results.extend(new)
            print(f"Added {len(new)} student(s).")
        elif choice == 'L':
            fname = input("Enter filename to load (default test_students.txt): ").strip()
            if fname == "":
                fname = "test_students.txt"
            loaded = load_from_file(fname)
            results.extend(loaded)
        elif choice == 'S':
            display_results(results)
        elif choice == 'T':
            class_statistics(results)
        elif choice == 'F':
            fname = input("Enter filename to save to (default results.csv): ").strip()
            if fname == "":
                fname = "results.csv"
            save_results(fname, results)
        elif choice == 'Q':
            q = input("Enter full or partial student name to search: ").strip()
            if q:
                search_student(results, q)
            else:
                print("Search query cannot be empty.")
        elif choice == 'E':
            print("Goodbye! Thank you for using the Grade Calculator.")
            break
        else:
            print("Unknown option. Please choose A, L, S, T, F, Q or E.")

if __name__ == "__main__":
    main_menu()
