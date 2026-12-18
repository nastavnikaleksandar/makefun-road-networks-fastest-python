# Road Networks — Python 3.13

Multi-source Dijkstra for directed, non-negative weighted road networks.
The implementation builds compact adjacency arrays by counting-sort offsets
and stores heap entries as packed integer distance/node keys.

The program reads the single .in file from MAKEFUN_INPUT_DIR (fallback /input)
and writes the matching .out file to MAKEFUN_OUTPUT_DIR (fallback /output).
It uses only the Python standard library.
