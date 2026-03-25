from sys import argv
import locale

locale.setlocale(locale.LC_ALL, "en_US")

def create_table(database, table_name, columns):
    # Create a new table with specified columns.
    database[table_name] = {"columns": columns, "data": []}

    print(f"###################### CREATE #########################")
    print(f"Table '{table_name}' created with columns: {columns}")
    print("#######################################################")
    print()


def insert(database, table_name, data):
    try:
        table = database[table_name]     # Fetch the specified table.

        row = dict(zip(table["columns"], data))     # Map the data to corresponding columns.

        table["data"].append(row)     # Add the row to the table.

        print(f"###################### INSERT #########################")
        print(f"Inserted into '{table_name}': {tuple(data)}")
        print_table(table_name, table)
        print("#######################################################")
        print()

    except KeyError:
        print(f"###################### INSERT #########################")
        print(f"Table {table_name} not found.")
        print(f"Inserted into '{table_name}': {tuple(data)}")
        print("#######################################################")
        print()


def delete(database, table_name, conditions):
    try:
        condition_str = conditions

        table = database[table_name]     # Fetch the specified table.

        original_len = len(table["data"])     # Store the original number of rows in the table.

        # Check if conditions are provided.
        if conditions:
            # Ensure that all keys in the conditions exist in the table's columns.
            for condition_key in conditions.keys():
                # Raise an error for invalid columns.
                if condition_key not in table["columns"]:
                    raise ValueError

        # Delete rows matching the conditions.
        if conditions:
            table["data"] = [row for row in table["data"] if not all(str(row[k]) == str(v) for k, v in conditions.items())]     # Keep only those rows that do not match all conditions (i.e., delete the matching rows)
            deleted_rows = original_len - len(table["data"])      # Calculate how many rows were deleted.
            print(f"###################### DELETE #########################")
            print(f"Deleted from '{table_name}' where {condition_str}")
            print(f"{deleted_rows} rows deleted.")
            print_table(table_name, table)
            print("#######################################################")
            print()

        # If no conditions are specified, clear all rows.
        elif conditions is None:
            table["data"].clear()
            deleted_rows = original_len - len(table["data"])
            print(f"###################### DELETE #########################")
            print(f"Deleted from '{table_name}' where")
            print(f"{deleted_rows} rows deleted.")
            print_table1(table_name, table)
            print("#######################################################")
            print()

    except KeyError:
        print(f"###################### DELETE #########################")
        if conditions:
            print(f"Deleted from '{table_name}' where {condition_str}")
            print(f"Table {table_name} not found.")
            print(f"0 rows deleted.")
        elif conditions is None:
            print(f"Deleted from '{table_name}' where")
            print(f"Table {table_name} not found.")
            print(f"0 rows deleted.")
        print("#######################################################")
        print()

    except ValueError:
        print(f"###################### DELETE #########################")
        print(f"Deleted from '{table_name}' where {condition_str}")
        print(f"Column {condition_key} does not exist")
        print(f"0 rows deleted.")
        print_table(table_name, table)
        print("#######################################################")
        print()


def count(database, table_name, conditions, is_last_line):

    try:
        table = database[table_name]     # Fetch the table by name from the database.

        # Check if the conditions reference valid column names.
        if conditions:
            for condition_key in conditions.keys():
                # Raise an error for invalid columns.
                if condition_key not in table["columns"]:
                    raise ValueError

        if conditions:
            count = sum(1 for row in table["data"] if all(row[k] == v for k, v in conditions.items()))      # Count rows where all conditions match.
        else:
            count = len(table["data"])     # Count all rows if no conditions are provided.

        if not is_last_line:
            print(f"###################### COUNT #########################")
            print(f"Count: {count}")
            print(f"Total number of entries in '{table_name}' is {count}")
            print("#######################################################")
            print()
        else:
            print(f"###################### COUNT #########################")
            print(f"Count: {count}")
            print(f"Total number of entries in '{table_name}' is {count}")
            print("#######################################################")


    except KeyError:
        print(f"###################### COUNT #########################")
        print(f"Table {table_name} not found.")
        print(f"Total number of entries in '{table_name}' is 0")
        print("#######################################################")
        print()

    except ValueError:
        print(f"###################### COUNT #########################")
        print(f"Column {condition_key} does not exist")
        print(f"Total number of entries in '{table_name}' is 0")
        print("#######################################################")
        print()


def select(database, table_name, columns, conditions=None):

    try:
        table = database[table_name]     # Access the specified table from the database.

        # Validate that the specified columns exist if they are not ["*"].
        if columns != ["*"]:
            for col in columns:
                # Raise an error for any invalid column.
                if col not in table["columns"]:
                    raise ValueError

        # Validate that the condition keys exist in the table's columns.
        if conditions:
            for cond_key in conditions.keys():
                # Raise an error for any invalid condition key.
                if cond_key not in table["columns"]:
                    raise ValueError

        result = []      # Initialize an empty list to store the results.

        # Iterate over each row in the table's data.
        for row in table["data"]:
            # Check if the row matches the conditions (if any)
            if conditions is None or all(row[k] == v for k, v in conditions.items()):
                result.append(tuple(row[col] for col in columns if col in row) if columns != ["*"] else tuple(row.values()))     # If selecting all columns, return all row values as a tuple or select only the specified columns (if they exist in the row)

        print(f"###################### SELECT #########################")
        print(f"Condition: {conditions}")
        print(f"Select result from '{table_name}': {result}")
        print("#######################################################")
        print()

    except ValueError:
        print(f"##################### SELECT ######################")
        # Check if the error relates to a column.
        if col not in table["columns"]:
            print(f"Column {col} does not exist")
        # Check if the error relates to a condition key.
        elif cond_key not in table["columns"]:
            print(f"Column {cond_key} does not exist")
        print(f"Condition: {conditions}")
        print(f"Select result from '{table_name}': None")
        print("#######################################################")
        print()

    except KeyError:
        print(f"###################### SELECT #########################")
        print(f"Table {table_name} not found.")
        print(f"Condition: {conditions}")
        print(f"Select result from '{table_name}': None")
        print("#######################################################")
        print()


def update(database, table_name, updates, conditions):
    try:
        table = database[table_name]      # Retrieve the specified table from the database.

        # Validate that all columns in the updates exist in the table.
        for update_key in updates.keys():
            # Raise an error for invalid update keys.
            if update_key not in table["columns"]:
                raise ValueError

        # Validate that all condition keys exist in the table's columns.
        for condition_key in conditions.keys():
            # Raise an error for invalid condition keys.
            if condition_key not in table["columns"]:
                raise ValueError

        updated_rows = 0     # Initialize a counter for the number of updated rows.

        # Iterate through each row in the table's data.
        for row in table["data"]:
            # Check if the row matches all the given conditions.
            if all(row[k] == v for k, v in conditions.items()):
                # Apply each update to the matching row.
                for key, value in updates.items():
                    row[key] = value
                updated_rows += 1

        print(f"###################### UPDATE #########################")
        print(f"Updated '{table_name}' with {updates} where {conditions}")
        print(f"{updated_rows} rows updated.")
        print_table(table_name, table)
        print("#######################################################")
        print()

    except KeyError:
        print(f"###################### UPDATE #########################")
        print(f"Updated '{table_name}' with {updates} where {conditions}")
        print(f"Table {table_name} not found")
        print(f"0 rows updated.")
        print("#######################################################")
        print()

    except ValueError:
        print(f"###################### UPDATE #########################")
        print(f"Updated '{table_name}' with {updates} where {conditions}")
        # Determine whether the error is related to updates or conditions.
        if update_key not in table["columns"]:
            print(f"Column {update_key} does not exist")
        elif condition_key not in table["columns"]:
            print(f"Column {condition_key} does not exist")
        print(f"0 rows updated.")
        print_table(table_name, table)
        print("#######################################################")
        print()


def print_table(table_name, table):
    print(f"\nTable: {table_name}")
    headers = table["columns"]     # Get the table headers.
    data = table["data"]     # Get the table data (rows)

    # Calculate the maximum width of each column based on header and data length.
    column_widths = {col: max(len(col), *(len(str(row.get(col, ""))) for row in data)) for col in headers}

    # Construct the header row with appropriate formatting.
    header_line = "+-" + "-+-".join("-" * column_widths[col] for col in headers) + "-+"
    header_row = "| " + " | ".join(f"{col.ljust(column_widths[col])}" for col in headers) + " |"

    print(header_line)
    print(header_row)
    print(header_line)

    # Print each data row (formatted with proper alignment)
    for row in data:
        print("| " + " | ".join(f"{str(row.get(col, '')).ljust(column_widths[col])}" for col in headers) + " |")
    print(header_line)


def join(database, table1_name, table2_name, join_column):
    try:
        # Retrieve the two tables from the database.
        table1 = database[table1_name]
        table2 = database[table2_name]

        # Extract column names from both tables.
        table1_columns = table1["columns"]
        table2_columns = table2["columns"]

        # Validate that the join column exists in both tables.
        if join_column not in table1["columns"]:
            raise ValueError     # Raise error if the column is not in the first table.
        elif join_column not in table2["columns"]:
            raise ValueError     # Raise error if the column is not in the second table.

        # Create the combined list of columns for the joined table and avoid duplication of the join column.
        combined_columns = table1_columns + [f"{col}" if col != join_column else col for col in table2_columns]


        joined_data = []     # Initialize the data for the joined table.

        for row1 in table1["data"]:
            for row2 in table2["data"]:
                # Check if the rows have matching values in the join column.
                if row1[join_column] == row2[join_column]:
                    # Merge the two rows, avoiding duplicate join columns.
                    joined_row = {**row1, **{f"{k}" if k != join_column else k: v for k, v in row2.items()}}
                    # Add the joined row to the result set.
                    joined_data.append(joined_row)


        joined_table = {"columns": combined_columns, "data": joined_data}     # Create the resulting joined table.

        print("####################### JOIN ##########################")
        print(f"Join tables {table1_name} and {table2_name}")
        print(f"Join result ({len(joined_data)} rows):")
        print_table("Joined Table", joined_table)
        print("#######################################################")
        print()

    except KeyError:
        print("####################### JOIN ##########################")
        print(f"Join tables {table1_name} and {table2_name}")
        # If the first table is not found, print an error message.
        if table1_name not in database:
            print(f"Table {table1_name} does not exist")
        # If the second table is not found, print an error message.
        elif table2_name not in database:
            print(f"Table {table2_name} does not exist")
        print("#######################################################")
        print()

    except ValueError:
        print("####################### JOIN ##########################")
        print(f"Join tables {table1_name} and {table2_name}")
        print(f"Column {join_column} does not exist")
        print("#######################################################")
        print()

# Just for the <DELETE table all>
def print_table1(table_name, table):
    print(f"\nTable: {table_name}")

    headers = table["columns"]

    column_widths = {col: len(col) for col in headers}

    header_line = "+-" + "-+-".join("-" * column_widths[col] for col in headers) + "-+"
    header_row = "| " + " | ".join(f"{col.ljust(column_widths[col])}" for col in headers) + " |"

    print(header_line)
    print(header_row)
    print(header_line)


def main():
    database = {}     # Initialize the database as an empty dictionary.

    input_file = argv[1]

    with open(input_file, "r") as file:
        commands = file.readlines()


    total_lines = len(commands)  # Get the total number of lines to determine the last command.

    for line_num, command in enumerate(commands, 1):
        command = command.strip()
        # Skip empty lines
        if not command:
            continue

        is_last_line = line_num == total_lines     # Determine if the current line is the last line.

        parts = command.split(" ", 2)     # Split the command into its action and parameters.
        action = parts[0]     # The action (e.g., CREATE_TABLE, INSERT)


        if action == "CREATE_TABLE":
            table_name, columns = parts[1], parts[2].split(",")     # Parse table name and columns, then create the table.
            create_table(database, table_name, columns)

        elif action == "INSERT":
            table_name, data = parts[1], parts[2].split(",")     # Parse table name and data, then insert into the table.
            insert(database, table_name, data)

        elif action == "DELETE":
            # Parse table name and optional conditions, then delete matching rows.
            table_name = parts[1]

            # If conditions are provided
            if len(parts) > 2:
                rest2 = parts[2].split(" ", 1)
                rest =rest2[1]
                conditions = eval(rest)
                delete(database, table_name, conditions)
            # If no conditions are provided
            elif len(parts) == 2:
                conditions = None
                delete(database, table_name, conditions)

        elif action == "COUNT":
            # Parse table name and conditions, then count matching rows.
            table_name = parts[1]
            rest2 = parts[2].split(" ", 1)
            rest = rest2[1]
            # If no conditions are specified.
            if rest[0] == "*":
                rest = None
            conditions = eval(rest)
            count(database, table_name, conditions, is_last_line)

        elif action == "SELECT":
            # Parse table name, columns, and conditions, then select rows.
            table_name, rest = parts[1], parts[2].split(" WHERE ")
            columns = rest[0].split(",") if rest[0] != "*" else ["*"]
            conditions = eval(rest[1])
            select(database, table_name, columns, conditions)

        elif action == "UPDATE":
            # Parse table name, updates, and conditions, then update matching rows.
            table_name, rest = parts[1], parts[2].split(" WHERE ")
            updates = eval(rest[0])
            conditions = eval(rest[1])
            update(database, table_name, updates, conditions)

        elif action == "JOIN":
            # Parse the names of two tables and the join column, then join them.
            parts2 = parts[1].split(",")
            table1_name, table2_name = parts2[0], parts2[1]
            parts3 = parts[2].split(" ")
            join_column = parts3[1]
            join(database, table1_name, table2_name, join_column)


if __name__ == "__main__":
    main()
