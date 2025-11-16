""" STEP A
    Identify all 1-based starting positions where a given motif (pattern) appears in a DNA sequence.
    This function performs the core bioinformatics task:
    it cleans the inputs (removing spaces/newlines, converting to uppercase),
    slides a window across the sequence, and returns all matching positions.

    It does not handle file reading — it only performs the motif search logic.
    """

def find_motif(sequence: str, pattern: str) -> list[int]: #return all starting positions (1-based) where 'pattern' appears in 'sequence'. 
    sequence = sequence.replace(" ", "").replace("\n", "").upper() #Spaces and newline characters removed. Pattern and sequence converted to uppercase.
    pattern = pattern.replace(" ", "").replace("\n", "").upper()

    positions: list[int] = [] #list of positions

    seq_len = len(sequence)
    pat_len = len(pattern)

    if pat_len == 0 or pat_len > seq_len: #if pattern is longer than sequence, return empty list
        return positions
    
    for i in range(seq_len - pat_len + 1): #Slide a window of length pat_len over the sequence.
        window = sequence[i : i + pat_len]

        if window == pattern: # i is 0-based, so position for bioinformatics is i + 1
            positions.append(i + 1)
    return positions 

# STEP B:  Reading a sequence and a motif from two text files, and return the raw contents as strings (sequence, motif).
# This function only handles data inputs; the analysis is performed by find-motif()
def load_from_files(seq_path: str, motif_path: str) -> tuple[str, str]: # Returns two values together as a tuple : (full DNA sequence, motif/pattern)
    with open(seq_path, "r") as f:
        sequence = f.read() # This function reads everything in the file called f. It returns sequence == " the sequence "

    with open(motif_path, "r") as f:
        motif = f.read()

    return sequence, motif

# STEP C : save the positions in a file text.
def save_positions(positions: list[int], out_path: str):
    """
    Save the list of motif positions to a text file.
    If the list is empty, write 'No occurrences found.' instead.
    """
    with open(out_path, "w") as f:
        if positions:
            f.write(" ".join(str(pos) for pos in positions)) # Join all positions into one space-separated string (e.g. [2, 4, 10] → "2 4 10")
        else:
            f.write("No occurrences found.")


if __name__ == "__main__":
# ============================================================
# Example 1 – Simple in-memory test (easy to read for everyone)
# ============================================================
    seq_example = "GATATATGCATATACTT"
    pat_example = "ATAT"
    positions_example = find_motif(seq_example, pat_example)

    print("=== Example 1: direct strings ===")
    print("Sequence:", seq_example)
    print("Pattern:", pat_example)
    print("Positions (1-based):", positions_example)
    print()

# ============================================================
# Example 2 – Real use case with files (data/ → outputs/)
# ============================================================
    seq_file = "../data/sequence.txt"
    motif_file = "../data/motif.txt"
    output_file = "../outputs/motif_positions.txt"

    # Read both files and unpack the results
    sequence_from_file, motif_from_file = load_from_files(seq_file, motif_file)

    print("=== Example 2: using files ===")
    print("Sequence from file:", sequence_from_file.strip())
    print("Motif from file:", motif_from_file.strip())

    positions_from_file = find_motif(sequence_from_file, motif_from_file)
    print("Positions from file (1-based):", positions_from_file)

    save_positions(positions_from_file, output_file)
    print("Results saved to:", output_file)