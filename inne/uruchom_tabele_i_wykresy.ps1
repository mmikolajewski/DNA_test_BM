$Profile = "quick"
$Seeds = "1-3"

python .\msa_eksperymenty_tabela.py --profile $Profile --seeds $Seeds

$latestSummary = Get-ChildItem .\wyniki\podsumowanie_eksperymenty_${Profile}_*.csv |
    Sort-Object LastWriteTime -Descending |
    Select-Object -First 1

if ($null -eq $latestSummary) {
    Write-Host "Nie znaleziono pliku podsumowania."
    exit 1
}

python .\msa_wykresy.py --summary $latestSummary.FullName

Write-Host "Gotowe."
Write-Host "Podsumowanie: $($latestSummary.FullName)"
