def touch(file):
    """Create a file if it doesn't exist, or update its modification time if it does."""
    with open(file, 'a'):
        os.utime(file, None)