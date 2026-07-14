def jaccard_similarity(str1: str, str2: str) -> float:
    """
    Compute the Jaccard similarity between two strings based on character sets.

    Jaccard similarity = |A ∩ B| / |A ∪ B|, where A and B are the sets of
    characters in str1 and str2 respectively.

    Handles empty strings gracefully: if both sets are empty, similarity is 0.
    
    Args:
        str1: First input string.
        str2: Second input string.

    Returns:
        A float between 0.0 and 1.0 representing the Jaccard similarity.

    Raises:
        TypeError: If either input is not a string.
    """
    # Validate inputs
    if not isinstance(str1, str) or not isinstance(str2, str):
        raise TypeError("Both inputs must be strings.")

    # Convert strings to sets of characters
    set1 = set(str1)
    set2 = set(str2)

    # Compute intersection and union
    intersection = set1 & set2
    union = set1 | set2

    # Handle division by zero (both strings empty or no characters at all)
    if not union:
        return 0.0

    return len(intersection) / len(union)


# Example usage (commented out for production):
# if __name__ == "__main__":
#     s1 = "123456"
#     s2 = "123789"
#     similarity = jaccard_similarity(s1, s2)
#     print(f"Jaccard similarity: {similarity:.4f}")  # Expected: 0.3333