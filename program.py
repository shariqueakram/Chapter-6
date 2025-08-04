import re
with open("moby_01.txt") as infile:
    with open("moby_01_clean.txt", "w") as outfile:
        for line in infile:  # make all one (lower) case
            line = line.lower()  # remove punctuation
            line = re.sub(r'[^\w\s]', '', line)  # split into words
            words = line.split()  # write all words for line
            outfile.write(' '.join(words) + '\n')
