.\.venv\Scripts\activate

$WorkingDir = Get-Location

Set-Location .\prosple_grad_jobs\

python .\process_data.py

Set-Location $WorkingDir