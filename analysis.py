import sorter

# Params: headers, rows, desired column, desired data, case sensitivity
# Returns: Single integer, count of rows where column contains data
# Purpose: Count entries where x column contains y data
def count_entries_containing(headers, rows, column, data, case_sensitive = False):
    column_index = headers.index(column)
    target = data if case_sensitive else data.strip().lower()
    total = 0

    for row in rows:
        # If row doesn't have  that index column, skip it
        if(len(row) <= column_index):
            continue

        # Column exists in row and data is matched (taking into account case sensitivity)
        cell = row[column_index] if case_sensitive else row[column_index].strip().lower()
        if(cell == target):
            total+=1

    return total

# Params: headers, rows, target column, desired data, case_sensitivty
# Returns: Filtered rows
# Purpose: Filter rows by desired data in desired column
def filter_rows_matching(headers, rows, column, data, case_sensitive=False):
    column_index = headers.index(column)
    target = data if case_sensitive else data.strip().lower()

    matching_rows = []
    for row in rows:
        # If row doesn't have that index column, skip it
        if(len(row) <= column_index):
            continue

        cell = row[column_index] if case_sensitive else row[column_index].strip().lower()
        if(cell == target):
            matching_rows.append(row)

    return matching_rows

# Params: headers, rows, target column
# Returns: List of sorted columns
# Purpose: Sort rows by values in target column
def sort_rows_by_column(headers, rows, column):
    # Index of target column
    column_index = headers.index(column)

    # Collect non-empty stripped values from rows that have enough column
    values = [
        row[column_index].strip()
        for row in rows
        if len(row) > column_index and row[column_index].strip()
    ]

    # Assume column is numeric, unless fails float conversion
    numeric = True
    for value in values:
        try:
            float(value)
        except ValueError:
            numeric = False
            break

    # Sort key for quicksort
    def sort_key(row):
        # Missing column (1, 0) or (1, "") if not numeric
        if len(row) <= column_index:
            return (1, 0 if numeric else "")

        value = row[column_index].strip()
        # Blank/whitespace cell (1, 0) or (1, "") if not numeric
        if not value:
            return (1, 0 if numeric else "")

        # Non empty cells (0, float value), if not numeric (0, value.casefold()) to it sorts case insensitively
        return (0, float(value) if numeric else value.casefold())

        # The 0 and 1 act as priority flags, 1 for empty or missing, 0 for populated, so that populated / valid rows appear first when sorted. 

    # Quicksort using our key
    return sorter.quicksort(rows, key=sort_key)

# Params: headers, rows, column, data, case sensitivty, columns to ignore
# Returns: Dictionary of (K: column : V: Dictionary of (K: Value : V: Count, Total, Ratio (str)))  
# Purpose: Allow the user to analyse their data by viewing different statistics
def analyse_entries_containing(headers, rows, column, data, case_sensitive = False, ignored_columns = ["delivery_id", "longitude", "latitude", "delivery_cost"]):
    column_index = headers.index(column)
    target = data if case_sensitive else data.strip().lower()

    matching_rows = filter_rows_matching(headers, rows, column, data, case_sensitive)
    total_matches = len(matching_rows)
    ignored_set = set(ignored_columns)

    # Add each column that is not the target column to the analysis with an empty dict
    analysis = {}
    for header in headers:
        if header != column and header not in ignored_set:
            analysis[header] = {}

    for row in matching_rows:
        for i, header in enumerate(headers):
            # Skip the target column or missing columns or ignored column
            if i == column_index or header in ignored_set or i >= len(row):
                continue

            # Get value taking into account case sensitivity
            value = row[i].strip() if not case_sensitive else row[i]

            # If the found value has not been found for this column before
            if(value not in analysis[header]):
                # Add it to the analysis of that column
                analysis[header][value] = {"count": 0, "total": total_matches}

            # Increment the counter of that value
            analysis[header][value]["count"] += 1

    # Iterate through analysis getting header and tallies
    for header, counts in analysis.items():
        # Iterate through inner dictionary of stats
        for value, stats, in counts.items():
            # Add a ratio stat
            stats["ratio"] = f"{stats['count']}/{total_matches}"

    for header, counts in analysis.items():
        for value, stats, in counts.items():
            # Prevent div/0 error
            percentage = (stats["count"] / total_matches) * 100 if total_matches else 0
            stats["percentage"] = f"{percentage:.1f}%"

    # Sort each columns tallies by count then label
    for header, counts in analysis.items():
        sorted_items = sorter.quicksort(list(counts.items()))
        analysis[header] = dict(sorted_items)

    return analysis

# Params: headers, rows, target column, target data, case sensitivity, columns to ignore, columns to columns to average
# Returns: dictionary of (column name, averaged data) 
# Purpose: Get averages of numerical values
def average_entries_containing(headers, rows, column, data, case_sensitive=False, ignored_columns=[""], average_columns=['date', 'customer_id', 'location_id', 'depot_id', 'driver_id', 'vehicle_id', 'latitude', 'longitude', 'parcel_weight_kg', 'priority', 'delivery_window_start', 'delivery_window_end', 'distance_km', 'estimated_minutes', 'actual_minutes', 'status', 'attempts', 'delivery_cost']):
    ignored_set = set(ignored_columns)

    # Filter rows
    matching_rows = filter_rows_matching(headers, rows, column, data, case_sensitive)

    averages = {}
    for column_name in average_columns:
        # Skip if should be ignored or missing
        if(column_name in ignored_set or column_name not in headers):
            continue

        column_index = headers.index(column_name)
        numeric_values = []
        non_numeric_counts = {}

        for row in matching_rows:
            # If row doesn't have that index column, skip it
            if(len(row) <= column_index):
                continue

            # Get a sanitised version of this rows columns value
            sanitised = str(row[column_index]).strip()
            if not sanitised:
                continue

            # Catch casting errors
            try:
                # Add to values list
                # If fails, then its not numeric and should be added to non numeric counts
                numeric_values.append(float(sanitised))
            except ValueError:
                # If exists add one, if not default to 0 and add one
                non_numeric_counts[sanitised] = non_numeric_counts.get(sanitised, 0) + 1

        # Calculate averages for each column
        # Round to 2 d.p. the sum of values / total values
        # If values is missing, None instead

        if numeric_values:
            averages[column_name] = round(sum(numeric_values) / len(numeric_values), 2)
        elif non_numeric_counts:
            # Max iterates over the keys of non_numeric and returns the winning key
            # Our key is non_numberic_counts.get, telling max to compare using their count 
            # Rather than the strings
            averages[column_name] = max(non_numeric_counts, key = non_numeric_counts.get)
        else:
            averages[column_name] = None

    return averages