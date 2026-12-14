import parse_csv as csv
import analysis as anyl
import input_helper

FILE_PATH = "deliveries.csv"
INPUT_STYLE = ">> "

def main():
    try:
        headers, rows = csv.read_csv(FILE_PATH)
        print(f"File '{FILE_PATH}' found and loaded successfully.\n")
    except:
        print(f"'{FILE_PATH}' is not a valid csv file.")
        return

    # Array of menu actions
    actions = [
        "View columns",
        "Count entries",
        "Count entries where <column> matches <data>",
        "Filter by entries where <column> matches <data>",
        "Analyse entries where <column> matches <data>",
        "View averages of <columns> where <column> matches <data>",
        "Sort records by column"
    ]

    while True:
        print("Which action would you like to perform?")
        print("[-1] Quit")
        # Output all actions from array actions with a matching index for the users input
        for i, action in enumerate(actions):
            print(f"[{i}] {action}")
        # Use input helper to get a valid integer
        action = input_helper.get_int(-1, len(actions)-1, "Please select a valid action.", INPUT_STYLE)
        
        match action:
            case -1:
                return
            case 0:
                print(headers)
            case 1:
                print(f"\nTotal Entries: {csv.record_count(rows)}")
            case 2:
                print("Which column would you like to check?")
                column = input_helper.get_string(headers)
                print("What data would you like to search for?")
                data = input(INPUT_STYLE)
                print(f"\n{anyl.count_entries_containing(headers, rows, column, data)}/{csv.record_count(rows)} entries contain {data} in the {column} column.")
            case 3:
                print("Which column would you like to check?")
                column = input_helper.get_string(headers)
                print("What data would you like to search for?")
                data = input(INPUT_STYLE)
                matching_rows = anyl.filter_rows_matching(headers, rows, column, data)
                print(headers)
                for row in matching_rows:
                    print(row)
            case 4:
                print("Which column would you like to check?")
                column = input_helper.get_string(headers)
                print("What data would you like to search for?")
                data = input(INPUT_STYLE)
                print(f"\nOut of all entries where {column} contains {data}")
                analysis = anyl.analyse_entries_containing(headers, rows, column, data)

                has_any_data = any(bool(counts) for counts in analysis.values())
                if(not has_any_data):
                    print("No matching records found.")
                else:
                    for header, counts in analysis.items():
                        print(f"\n{header}:")
                        if(not counts):
                            print("    (No data)")
                        else:
                            for value, stats in counts.items():
                                print(f"    - {value}: {stats['ratio']} | {stats['percentage']}")
            case 5:
                print("Which column would you like to check?")
                column = input_helper.get_string(headers, INPUT_STYLE)
                print("What data would you like to search for?")
                data = input(INPUT_STYLE)
                
                averages = anyl.average_entries_containing(headers, rows, column, data)

                print(f"\nAverages where {column} contains {data}:")
                if not averages:
                    print("No numeric data to average...")
                else:
                    for column_name, average_value in averages.items():
                        display_value = f"{average_value}" if average_value is not None else "No numeric data"
                        print(f"    - {column_name}: {display_value}")
            case 6:
                print("Which column would you like to sort by?")
                column = input_helper.get_string(headers, INPUT_STYLE)
                sorted_rows = anyl.sort_rows_by_column(headers, rows, column)
                print(headers)
                for row in sorted_rows:
                    print(row)
        print()
            
            
    
if __name__ == "__main__":
    main()