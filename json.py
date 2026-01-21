import json 


def read(filename):
    """Read a JSON file and return the contents as a dict.

    If no file exists, it will create a new one and return an empty dictionary.

    Args:
        filename: String with path to file.

    Returns:
        Data in dictionary format.
    """
    pass


def change_data(data, key, value):
    """Get a dictionary and add a key-value pair.

    Args:
        data: The dictionary to modify.
        key: The key to add or update.
        value: The value to associate with the key.

    Returns:
        The modified dictionary with the new key-value pair.
    """
    pass

def write(data, filename):
    """Write a dictionary to a JSON file.

    Args:
        data: The dictionary to write.
        filename: String with path to the output file.

    Returns:
        None.
    """
    pass


def read_change_write(filename, key, value):
    """Read a JSON file, add a key-value pair, and write it back.

    Args:
        filename: String with path to the JSON file.
        key: The key to add or update.
        value: The value to associate with the key.

    Returns:
        None.
    """

    data = read(filename)

    changed_data = change_data(data, key, value)

    write(changed_data, filename)

    
