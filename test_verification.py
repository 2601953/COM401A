import numpy as np
import pandas as pd

import parse_csv
import sorter
import analysis

FILE_PATH = "deliveries.csv"

def load_pandas_df():
    return pd.read_csv(FILE_PATH)

# Assert record count
def test_record_count_matches_pandas():
    pandas_file = load_pandas_df()
    headers, rows = parse_csv.read_csv(FILE_PATH)

    assert len(headers) == len(pandas_file.columns)
    assert parse_csv.record_count(rows) == len(pandas_file)

# Assert filtered results match pandas filetered results (assuming if the count is the same they are the same)
def test_count_and_filter_match_pandas():
    pandas_file = load_pandas_df()
    headers, rows = parse_csv.read_csv(FILE_PATH)

    custom_count = analysis.count_entries_containing(headers, rows, "priority", "Urgent")
    pandas_count = int((pandas_file["priority"].str.strip().str.lower() == "urgent").sum())

    filtered_rows = analysis.filter_rows_matching(headers, rows, "priority", "Urgent")

    # Manual count
    assert custom_count == 205
    # Determined count compared to pandas
    assert custom_count == pandas_count
    # Filtered rows count compared to pandas
    assert len(filtered_rows) == pandas_count    

# Test the averages of a few columns
def test_averages_match_pandas_and_numpy():
    pandas_file = load_pandas_df()
    headers, rows = parse_csv.read_csv(FILE_PATH)

    custom_averages = analysis.average_entries_containing(
        headers,
        rows,
        "priority",
        "Urgent",
        average_columns=["parcel_weight_kg", "distance_km", "attempts", "delivery_cost"],
    )

    # Urgent rows
    urgent_pandas_rows = pandas_file[pandas_file["priority"] == "Urgent"]

    expected_cost = round(float(np.mean(urgent_pandas_rows["delivery_cost"].to_numpy())), 2)
    expected_dist = round(float(urgent_pandas_rows["distance_km"].mean()), 2)
    expected_attempts = round(float(urgent_pandas_rows["attempts"].mean()), 2)

    assert custom_averages["delivery_cost"] == expected_cost
    assert custom_averages["distance_km"] == expected_dist
    assert custom_averages["attempts"] == expected_attempts

# Test some of the analysis columns against pandas
def test_analyse_counts_match_pandas():
    pandas_file = load_pandas_df()
    headers, rows = parse_csv.read_csv(FILE_PATH)

    result = analysis.analyse_entries_containing(headers, rows, "priority", "Urgent")
    urgent_pandas_rows = pandas_file[pandas_file["priority"] == "Urgent"]

    # Get counts from custom method and from pandas
    # Dict of {status value: count} e.g. {failed, 100}, {success, 50}
    expected_status_counts = urgent_pandas_rows["status"].value_counts().to_dict()
    actual_status_counts = {
        status: stats["count"] for status, stats in result["status"].items()
    }

    assert actual_status_counts == expected_status_counts

def test_quicksort_matches_sorted_order():
    sample_items = [
        ("Delivered", {"count": 10}),
        ("Failed", {"count": 10}),
        ("Late", {"count": 25}),
        ("Cancelled", {"count": 5}),
    ]
    sorted_custom = sorter.quicksort(sample_items)
    expected_order = ["Late", "Delivered", "Failed", "Cancelled"]

    assert [name for name, _ in sorted_custom] == expected_order

def test_sort_rows_by_column_sorts_numeric_values_and_preserves_input():
    headers = ["name", "attempts"]
    rows = [["A", "10"], ["B", "2"], ["C", "1"], ["D", "5"]]

    sorted_rows = analysis.sort_rows_by_column(headers, rows, "attempts")

    assert sorted_rows == [["C", "1"], ["B", "2"], ["D", "5"], ["A", "10"]]