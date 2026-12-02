# One-time: extends gh token with `user` scope, then sets profile Name/Bio/Blog.
# Pins: GitHub has no public API — use Profile ? Customize your pins (Art-Net-DAG + lending_me).

$ErrorActionPreference = "Stop"
Write-Host "If PATCH fails, run: gh auth refresh -h github.com -s user"
gh api -X PATCH user `
  -f name="ArtNet" `
  -f bio="ArtNet studio · bots, automation & web · https://iartnet.ru" `
  -f blog="https://iartnet.ru/" `
  --jq '{login, name, bio, blog}'
Write-Host "Done. Pin repos at https://github.com/Art-Net-DAG (Customize your pins)."