Python 3.14.2 (v3.14.2:df793163d58, Dec  5 2025, 12:18:06) [Clang 16.0.0 (clang-1600.0.26.6)] on darwin
Enter "help" below or click "Help" above for more information.

================ RESTART: /Users/tanyasharma/Desktop/project.py ================
Enter number of organisms (minimum 3): 5
Enter organism 1 scientific name: Homo sapien
Enter organism 2 scientific name: Gorilla gorilla
Enter organism 3 scientific name: Sus scrofa
Enter organism 4 scientific name: Panthera tigris
Enter organism 5 scientific name: Elephas maximus

Searching for: Homo sapien
Organism: Homo sapien
Accession number: OZ587673.1
Sequence length: 16565
Download successful!

Searching for: Gorilla gorilla
Organism: Gorilla gorilla
Accession number: CM082747.1
Sequence length: 16407
Download successful!

Searching for: Sus scrofa
Organism: Sus scrofa
Accession number: CM208292.1
Sequence length: 16720
Download successful!

Searching for: Panthera tigris
Organism: Panthera tigris
Accession number: NC_014770.1
Sequence length: 17001
Download successful!

Searching for: Elephas maximus
Organism: Elephas maximus
Accession number: PQ720758.1
Sequence length: 17039
Download successful!

Total sequences downloaded: 5

Sequences saved successfully!

Starting MAFFT alignment...
Sequence alignment completed!
Alignment length: 21360

Evolutionary Distance Matrix:
Homo_sapien 0.000000
Gorilla_gorilla 0.131929    0.000000
Sus_scrofa  0.696770    0.675890    0.000000
Panthera_tigris 0.254588    0.286049    0.708661    0.000000
Elephas_maximus 0.310674    0.278230    0.651217    0.319897    0.000000
    Homo_sapien Gorilla_gorilla Sus_scrofa  Panthera_tigris Elephas_maximus

Phylogenetic Tree:
      _________________ Panthera_tigris
  ___|
 |   |       _______ Homo_sapien
 |   |______|
_|          |______ Gorilla_gorilla
 |
 |____________________________________________________________ Sus_scrofa
 |
 |______________ Elephas_maximus


Newick tree saved successfully!

Phylogenetic tree image saved successfully!

PROJECT COMPLETED!
