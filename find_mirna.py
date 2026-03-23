import os
import re
import pandas as pd

# Open files and create read objects
mirna = pd.read_csv("C:/Users/hg277/Desktop/HighThroughPut/Project/DATA/mus_mus.csv")

with open("C:/Users/hg277/Desktop/HighThroughPut/Project/DATA/SRR16192157.fasta", 'r') as file:
    fasta = file.read()

file.close()  # close file

lists = []  #set up empty list to fill

for ind in mirna.index:
    ID = mirna['miRNA'][ind]
    RNA = mirna['seq'][ind]
    Count = len(re.findall(RNA, fasta))
    lists.append([ID, Count])
    print(lists)

outdf = pd.DataFrame(lists)
outdf.columns = "miRNA" , "Count"


outdf.to_csv(r"C:/Users/hg277/Desktop/HighThroughPut/Project/DATA/MIRNA_Counts.CSV", index=False)

