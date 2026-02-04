def recommend_seats(seat_layout, booked_seats, seat_count):
    """
    Returns a list of recommended seat IDs like ['E6','E7','E8']
    """

    preferred_rows = ["E", "D", "F", "C", "B", "G", "A", "H"]
    recommendations = []

    for row in preferred_rows:
        total_seats = seat_layout[row]
        seats = [f"{row}{i}" for i in range(1, total_seats + 1)]

        # Remove booked seats
        available = [s for s in seats if s not in booked_seats]

        # Try contiguous blocks
        for i in range(len(available) - seat_count + 1):
            block = available[i:i + seat_count]

            # Check contiguity
            nums = [int(s[1:]) for s in block]
            if nums == list(range(nums[0], nums[0] + seat_count)):
                return block

    return recommendations
