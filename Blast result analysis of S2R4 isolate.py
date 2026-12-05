from Bio.Blast import NCBIXML

with open("Blast Result.xml") as b:
    Blast_analysis=NCBIXML.read(b)
print(len(Blast_analysis.alignments))
First_alignment=Blast_analysis.alignments[0]
print(First_alignment.title)
print(First_alignment.length)
print(First_alignment.hsps)
for a in Blast_analysis.alignments[0:11]:
    hsp=a.hsps[0]
    if hsp.expect < 0.1:
        similarity_percent=round((hsp.identities/hsp.align_length)*100,2)
        print(a.title,similarity_percent,hsp.expect,hsp.score)
        print("Query :", hsp.query[:1050]) #For the deteremination of conserved regions 
        print("Match :", hsp.match[:1050])
        print("Sbjct :", hsp.sbjct[:1050])
