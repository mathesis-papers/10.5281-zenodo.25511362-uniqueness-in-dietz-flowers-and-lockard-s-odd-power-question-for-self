Uniqueness in Dietz, Flowers and Lockard's odd-power question for
self-conjugate partitions beyond the Ma-Zhang threshold
Haobo Ma and Wenlin Zhang, 20 December 2026. CC BY 4.0.

Extract the files together. Run tectonic --untrusted note.tex with
Tectonic 0.17.0, or run pdflatex note.tex twice. References are embedded.

The two Lean links in the PDF give the definition of a conjugate m-ary
partition and the least odd exponent, including attainment, for even
bases. Theorem 1 gives a written proof of the counts by boundary paths.
Corollary 2 locates the first odd exponent with two or more diagrams.

Run python3 verify.py with Python 3.9 or later for an independent finite
check. The output lists counts by odd exponent. The last counts for bases
2, 4, 6 and 8 are 2, 8, 68 and 746, respectively.

For a nonempty set of allowed lengths x_1 < ... < x_k, put x_0 = 0.
In a self-conjugate diagram the columns in positions x_(j-1)+1 to x_j
must have height x_(k+1-j). Indeed the column heights decrease strictly
between blocks and their distinct values are the row lengths. Conversely
these blocks define a symmetric diagram, since the rows in the same
positions have the same lengths. This gives exactly one diagram per set.
For area m^r with r odd and r <= 3m-1 the width is strictly smaller
than the area, since a single row of length greater than one is asymmetric.
It suffices to enumerate nonempty subsets of powers from 1 to m^(3m-2).
The code sums the block areas in integers and compares each count with
Theorem 1.
