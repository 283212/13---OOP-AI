import matplotlib.pyplot as plt






class Sequence:
    def __init__(self, name, sequence):
        self.name = name
        self.sequence = sequence.upper()   # vždy uložíme velkými písmeny

    def length(self):
        return len(self.sequence)

    def __str__(self):
        return f"[{self.name}] délka={self.length()} nt, začátek: {self.sequence[:8]}..."



class DNASequence(Sequence):
    def gc_content(self):
        gc = self.sequence.count("G") + self.sequence.count("C")
        return gc / len(self.sequence)

    def base_counts(self):
        slovnik = {}
        A = self.sequence.count("A")
        C = self.sequence.count("C")
        G = self.sequence.count("G")
        T = self.sequence.count("T")

        slovnik["A"] = A
        slovnik["C"] = C
        slovnik["G"] = G
        slovnik["T"] = T

        return slovnik

    def plot_composition(self):
        counts = self.base_counts()
        bases = ["A", "C", "G", "T"]
        values = [counts[b] for b in bases]
        colors = ["tab:green", "tab:blue", "tab:orange", "tab:red"]

        plt.figure(figsize=(5, 3))
        plt.bar(bases, values, color=colors, edgecolor="black")
        plt.title(f"Složení bází: {self.name}")
        plt.ylabel("Počet")
        plt.tight_layout()
        plt.show()




seq = Sequence("testovací", "acgtagctagc")
print(seq)  # [testovací] délka=11 nt, začátek: ACGTAGCT...
print(seq.length())  # 11
print(seq.sequence)  # ACGTAGCTAGC – automaticky převedeno na velká písmena

# Změna z Sequence na DNASequence
seq = DNASequence("testovací", "acgtagctagc")
print(seq.gc_content())  # Teď už to bude fungovat (cca 0.545)

dna = DNASequence("mini", "ACCGGGTT")
print(dna.base_counts())   # {"A": 1, "C": 2, "G": 3, "T": 2}
dna.plot_composition()
