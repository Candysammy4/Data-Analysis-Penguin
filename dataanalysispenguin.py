import csv
 
def read_penguins(filename):
penguins = []
 
with open(filename, "r", encoding="utf-8") as file:
reader = csv.DictReader(file)
 
for row in reader:
penguins.append(row)
 
return penguins
 
 
def average_body_mass(data):
totals = {}
counts = {}
 
for row in data:
species = row["species"]
 
if row["body_mass_g"] != "":
mass = float(row["body_mass_g"])
 
totals[species] = totals.get(species, 0) + mass
counts[species] = counts.get(species, 0) + 1
 
averages = {}
 
for species in totals:
averages[species] = totals[species] / counts[species]
 
return averages
 
 
def largest_species(averages):
species = max(averages, key=averages.get)
return species, averages[species]
 

def write_results(filename, averages, winner, average):
with open(filename, "w") as file:
file.write("Penguin Body Mass Analysis\n\n")
 
for species in averages:
file.write(f"{species}: {averages[species]:.2f} grams\n" file.write("\nSpecies with the largest average body mass:\n")
file.write(f"{winner}: {average:.2f} grams\n")
 
 
penguins = read_penguins("penguins.csv")
 
averages = average_body_mass(penguins)
 
winner, average = largest_species(averages)
 
write_results("results.txt", averages, winner, average)
 
print("Analysis complete. Check results.txt")
