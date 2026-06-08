# Tutaj podmieniasz plik danych i parametry.
$InputFile = ".\dane\dna_male_latwe_01.txt"
$Ants = 10
$Iterations = 50
$Alpha = 1.0
$Beta = 2.0
$Evaporation = 0.1
$Deposit = 1.0
$Seed = 1

python .\msa_run.py `
  --input $InputFile `
  --ants $Ants `
  --iterations $Iterations `
  --alpha $Alpha `
  --beta $Beta `
  --evaporation $Evaporation `
  --deposit $Deposit `
  --seed $Seed
