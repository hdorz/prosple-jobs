.\.venv\Scripts\activate

$WorkingDir = Get-Location

Set-Location .\prosple_grad_jobs\

python .\get_data.py

Set-Location $WorkingDir