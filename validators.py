def validate_string(value, field_name):
    ## check type of value
    if not isinstance(value, str):
        raise TypeError(f"{field_name} must be a string value")
    
    ## check if string is empty
    if not value.strip():
        raise ValueError(f"{field_name} cannot be an empty string")
              
def validate_positive_integer(value, field_name):
    ## check type of value
    if not isinstance(value, int) or isinstance(value, bool):
        raise TypeError(f"{field_name} must be a int value")
    
    ## check int is positive
    if value <= 0:
        raise ValueError(f"{field_name} must be a positive number")
    
def validate_numeric_range(value, field_name, min_value, max_value):
    ## check type of value
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        raise TypeError(f"{field_name} must be a numeric value")
    if not min_value <= value <= max_value:
        raise ValueError(f"{field_name} must be a between {min_value} and {max_value}")
