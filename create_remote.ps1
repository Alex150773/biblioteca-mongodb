param([string]$repoUrl)

git init
git add .
git commit -m "CRUD MongoDB - Biblioteca"
git branch -M main
git remote add origin $repoUrl
git push -u origin main
