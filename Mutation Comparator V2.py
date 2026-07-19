# Mutation Comparator V2.0
# Detects substitutions, insertions, and deletions in DNA sequences.

VALID_BASES = {"A", "T", "C", "G"}


def is_valid_sequence(sequence):
    """Check if a DNA sequence contains only valid nucleotides."""
    for base in sequence:
        if base not in VALID_BASES:
            return False
    return True



def mutation_type(reference_base, sample_base):
    transitions = {
        ("A", "G"),
        ("G", "A"),
        ("C", "T"),
        ("T", "C")
    }

    if (reference_base, sample_base) in transitions:
        return "Transition"

    return "Transversion"


def compare_sequences(reference, sample):
    """Compare two DNA sequences and identify mutations."""

    mutations = []

    substitutions = 0
    insertions = 0
    deletions = 0
    matches = 0

    min_length = min(len(reference), len(sample))
    max_length = max(len(reference), len(sample))

    # Compare matching positions
    for i in range(min_length):
        if reference[i] == sample[i]:
            matches += 1
        else:
            substitutions += 1
            mutations.append({
               "type": "Substitution",
               "position": i + 1,
               "reference": reference[i],
               "sample": sample[i],
               "mutation_class": mutation_type(reference[i], sample[i])
            })

    # Detect insertions
    if len(sample) > len(reference):
        for i in range(min_length, len(sample)):
            insertions += 1
            mutations.append({
                "type": "Insertion",
                "position": i + 1,
                "sample": sample[i]
            })

    # Detect deletions
    elif len(reference) > len(sample):
        for i in range(min_length, len(reference)):
            deletions += 1
            mutations.append({
                "type": "Deletion",
                "position": i + 1,
                "reference": reference[i]
            })

    similarity = (matches / max_length) * 100 if max_length > 0 else 100

    return (
        mutations,
        substitutions,
        insertions,
        deletions,
        similarity
    )


def print_report(mutations, substitutions, insertions, deletions, similarity):
    """Display the mutation report."""

    print("\n========== MUTATION REPORT ==========\n")

    if not mutations:
        print("No mutations detected.")
    else:
        for mutation in mutations:

            if mutation["type"] == "Substitution":
                print("Substitution")
                print(f"Position : {mutation['position']}")
                print(f"Reference: {mutation['reference']}")
                print(f"Class    : {mutation['mutation_class']}") 

            elif mutation["type"] == "Insertion":
                print("Insertion")
                print(f"Position : {mutation['position']}")
                print(f"Inserted : {mutation['sample']}")

            elif mutation["type"] == "Deletion":
                print("Deletion")
                print(f"Position : {mutation['position']}")
                print(f"Deleted  : {mutation['reference']}")

            print("-" * 30)

    print("\n========== SUMMARY ==========")
    print(f"Substitutions : {substitutions}")
    print(f"Insertions    : {insertions}")
    print(f"Deletions     : {deletions}")
    print(f"Similarity    : {similarity:.2f}%")
    print("=============================")


def main():

    print("DNA Mutation Comparator V2.0")
    print("-" * 30)

    reference = input("Enter reference DNA sequence: ").upper()
    sample = input("Enter sample DNA sequence: ").upper()

    if not is_valid_sequence(reference):
        print("Error: Reference sequence contains invalid DNA bases.")
        return

    if not is_valid_sequence(sample):
        print("Error: Sample sequence contains invalid DNA bases.")
        return

    (
        mutations,
        substitutions,
        insertions,
        deletions,
        similarity
    ) = compare_sequences(reference, sample)

    print_report(
        mutations,
        substitutions,
        insertions,
        deletions,
        similarity
    )


if __name__ == "__main__":
    main()
