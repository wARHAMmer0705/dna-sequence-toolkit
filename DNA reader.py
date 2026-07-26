# DNA reader
# takes a string of DNA and returns the complementary strand
# gives facts
# counts c and g

import tkinter as tk 


def findMotif(dna, motif):   #positions counted from 0
    positions = []

    
    for i in range(len(dna)-len(motif)+1):
        if dna[i:i+len(motif)] == motif:
            positions.append(i)
    
    if positions == []:
        return None
    return positions

def getGCContent(dna):
    count = 0

    for char in dna:
        if char == 'C' or char == 'G':
            count += 1
    return count / len(dna) if len(dna) > 0 else 0


def get_complementary_strand(dna):
    complementary_sequence = ""

    
    
    for char in dna:
        if char == "A":
            pair = "T"
        elif char == "T":
            pair = "A"
        elif char == "C":
            pair = "G"
        elif char == "G":
            pair = "C"
        else:
            return "Invalid DNA sequence"

        complementary_sequence = complementary_sequence + pair
    
    return complementary_sequence


def reverse_string(dna):
    return dna[::-1]


def reversed_strand(dna):
    return reverse_string(get_complementary_strand(dna))



def main():
    root = tk.Tk() #root = window, root is tradition
    root.geometry("420x420")
    root.title("DNA Reader")


    dna_entry = tk.Entry(root, width=50)
    dna_entry.config(font=("Arial", 12), justify="center", fg="black", bg="white")
    
    motif_entry = tk.Entry(root, width=50)
    motif_entry.config(font=("Arial", 12), justify="center", fg="black", bg="white", )
    
    label = tk.Label(root, text="DNA Sequence:")

    label.pack(pady=5)
    dna_entry.pack(pady=5)

    def Complementary_Click():
        dna = dna_entry.get()
        dna = dna.upper()
   
        

        complementary_strand = get_complementary_strand(dna)
        if (complementary_strand == "Invalid DNA sequence"):
            newlabel = tk.Label(root, text="Invalid DNA sequence")
        else:
            newlabel = tk.Label(root, text=f"Complementary Strand: {complementary_strand}")
        newlabel.pack()

    def GC_Click():
        dna = dna_entry.get()
        dna = dna.upper()
        
        gc_content = getGCContent(dna)
        newlabel = tk.Label(root, text=f"GC Content: {round(gc_content*100, 2)}%")
        newlabel.pack()

    def Motif_Click():
        dna = dna_entry.get()
        dna = dna.upper()
       
        motif = motif_entry.get()
        motif = motif.upper()
        motif_positions = findMotif(dna, motif)

        if motif_positions is None:
            newlabel = tk.Label(root, text="Motif not found")
        else:
            newlabel = tk.Label(root, text= f"Motif found at positions: {motif_positions}")
        newlabel.pack()

    button_complementary_strand = tk.Button(root, text="Complementary Strand")
    button_complementary_strand.config(command=Complementary_Click)

    button_gc = tk.Button(root, text="GC Content")
    button_gc.config(command= GC_Click)

    button_motif = tk.Button(root, text="Find Motif")
    button_motif.config(command=Motif_Click)

    
    

    
    button_complementary_strand.pack(pady=5)
    button_gc.pack(pady=5)

    label = tk.Label(root, text="Enter Motif:")
    label.pack(pady=5)

    motif_entry.pack(pady=5)
    
    button_motif.pack(pady=5)


    root.mainloop()



if __name__ == "__main__":
    main()