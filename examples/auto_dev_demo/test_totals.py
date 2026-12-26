def total_test_results(passed: int, failed: int, skipped: int) -> int:
    """Return the total number of passed, failed, and skipped tests."""
    counts = (passed, failed, skipped)
    if any(type(count) is not int for count in counts):
        raise TypeError("test counts must be integers")
    if any(count < 0 for count in counts):
        raise ValueError("test counts must be non-negative")
    return sum(counts)
