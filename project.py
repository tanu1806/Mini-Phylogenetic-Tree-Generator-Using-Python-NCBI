
from Bio import Entrez, SeqIO, AlignIO, Phylo
from Bio.Phylo.TreeConstruction import (
    DistanceCalculator,
    DistanceTreeConstructor
)

import subprocess
import matplotlib.pyplot as plt
import os
import time

# --------------------------------
# 1. NCBI CONNECTION
# --------------------------------

Entrez.email = "your_actual_email@example.com"

folder = os.path.expanduser("~/Documents")

sequences = []

# --------------------------------
# 2. INPUT ORGANISM NAMES
# --------------------------------

number = int(input("Enter number of organisms (minimum 3): "))

if number < 3:
    raise ValueError("Please enter at least 3 organisms.")

organisms = []

for i in range(number):
    name = input(f"Enter organism {i+1} scientific name: ").strip()
    organisms.append(name)

# --------------------------------
# 3. SEARCH AND DOWNLOAD SEQUENCES
# --------------------------------

for name in organisms:

    print("\nSearching for:", name)

    try:
        search_term = (
            f'"{name}"[Organism] AND '
            'mitochondrion[Title]'
        )

        search_handle = Entrez.esearch(
            db="nucleotide",
            term=search_term,
            retmax=10,
            sort="relevance"
        )

        search_results = Entrez.read(search_handle)
        search_handle.close()

        ids = search_results["IdList"]

        if not ids:
            print("No mitochondrial record found for", name)
            continue

        # Select the first NCBI result
        selected_id = ids[0]

        fetch_handle = Entrez.efetch(
            db="nucleotide",
            id=selected_id,
            rettype="fasta",
            retmode="text"
        )

        record = SeqIO.read(fetch_handle, "fasta")
        fetch_handle.close()

        accession = record.id

        # Give the sequence an organism-based label
        record.id = name.replace(" ", "_")
        record.name = record.id
        record.description = (
            f"{record.id} | Accession: {accession}"
        )

        sequences.append(record)

        print("Organism:", name)
        print("Accession number:", accession)
        print("Sequence length:", len(record.seq))
        print("Download successful!")

    except Exception as e:
        print("Could not retrieve", name)
        print("Reason:", e)

    time.sleep(0.4)

# --------------------------------
# 4. CHECK RETRIEVED SEQUENCES
# --------------------------------

if len(sequences) < 3:
    raise ValueError(
        "Fewer than 3 sequences were retrieved. "
        "Please check your organism names."
    )

print("\nTotal sequences downloaded:", len(sequences))

# --------------------------------
# 5. SAVE FASTA FILE
# --------------------------------

fasta_file = os.path.join(folder, "primates.fasta")

SeqIO.write(sequences, fasta_file, "fasta")

print("\nSequences saved successfully!")

# --------------------------------
# 6. MULTIPLE SEQUENCE ALIGNMENT
# --------------------------------

print("\nStarting MAFFT alignment...")

alignment_file = os.path.join(
    folder, "aligned_sequences.fasta"
)

result = subprocess.run(
    ["mafft", "--auto", fasta_file],
    capture_output=True,
    text=True
)

if result.returncode != 0:
    print(result.stderr)
    raise RuntimeError("MAFFT alignment failed.")

with open(alignment_file, "w") as output:
    output.write(result.stdout)

print("Sequence alignment completed!")

# --------------------------------
# 7. READ ALIGNMENT
# --------------------------------

alignment = AlignIO.read(alignment_file, "fasta")

print("Alignment length:", alignment.get_alignment_length())

# --------------------------------
# 8. CALCULATE EVOLUTIONARY DISTANCE
# --------------------------------

calculator = DistanceCalculator("identity")

distance_matrix = calculator.get_distance(alignment)

print("\nEvolutionary Distance Matrix:")
print(distance_matrix)

# --------------------------------
# 9. CONSTRUCT PHYLOGENETIC TREE
# --------------------------------

constructor = DistanceTreeConstructor()

tree = constructor.nj(distance_matrix)

print("\nPhylogenetic Tree:")
Phylo.draw_ascii(tree)

# --------------------------------
# 10. SAVE NEWICK TREE
# --------------------------------

newick_file = os.path.join(
    folder, "phylogenetic_tree.nwk"
)

Phylo.write(tree, newick_file, "newick")

print("\nNewick tree saved successfully!")

# --------------------------------
# 11. VISUALIZE PHYLOGENETIC TREE
# --------------------------------

plt.figure(figsize=(12, 8))

Phylo.draw(tree, do_show=False)

plt.title("Mini Phylogenetic Tree")

plt.savefig(
    os.path.join(folder, "phylogenetic_tree.png"),
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nPhylogenetic tree image saved successfully!")

print("\nPROJECT COMPLETED!")
