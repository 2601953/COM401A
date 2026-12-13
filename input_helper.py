# Params: mininum number, maximum number, error message on fail, input style
# Returns: Single integer within range min-max (inclusive)
# Purpose: Get a valid integer input from the user
def get_int(min, max, error_message = "invalid input", input_style = ">> "):
    while True:
        try:
            user_in = None
            while user_in is None or (user_in < min or user_in > max):
                user_in = int(input(input_style))
                if(user_in < min or user_in > max):
                    print(error_message)
            return user_in
        except ValueError:
            print(error_message)
            continue

# Params: a list of strings, input style
# Returns: a single string from the valid strings
# Purpose: make the user enter a valid string from the list
def get_string(valid_strings, input_style = ">> ", error_message="Not an existing header. Please try again."):
    normalised_strings = [string.strip().lower() for string in valid_strings]
    user_in = None
    while user_in is None or user_in not in normalised_strings:
        user_in = input(input_style).strip().lower()
        if(user_in not in normalised_strings):
            print(error_message)
    # Return the original non-normalised string
    return valid_strings[normalised_strings.index(user_in)]