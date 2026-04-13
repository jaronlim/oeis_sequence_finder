# oeis_sequence_finder

Custom search engine for OEIS sequences containing specific whole numbers and sequence tags.

Dependencies in requirements.txt

When v2/main.py is run, this project opens a tkinter window allowing the user to input a number and a sparcity factor. The program will search the list of OEIS sequences in the src folder to find and display the list of sequences containing specified number where the sequence is relatively sparce near the number of interest (this helps with finding unique sequences where the number is particularly special). The sequences in src/ only contain nonnegative seqeunces, so the program can only presently search through those.

A sparcity factor close to 1 will allow dense entries around the number in the seqeunce while a sparcity factor close to 0 will filter out sequences which are dense around the number of interest.

Buttons will indicate certain tags to require (green), exclude (red), or ignore (purple), except for the following: "math" filters for sequences whose description contains arithmetic words, "geom" filters for sequences whose description contains geometry words, and "strt" filters for sequences that start with the specified number.
