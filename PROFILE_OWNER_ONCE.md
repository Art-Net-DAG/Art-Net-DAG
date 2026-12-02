# One-time owner steps (2–3 min)

CLI cannot set **Name/Bio** without `user` scope and cannot **pin repos** (no public API).

## 1. Profile picture (avatar)

1. Open [Profile settings](https://github.com/settings/profile)
2. **Profile picture** → Upload file
3. Use local file: `H:\github-profile-Art-Net-DAG\assets\avatar.png`  
   Or download: https://github.com/Art-Net-DAG/Art-Net-DAG/raw/main/assets/avatar.png

Regenerate assets after design tweaks:

```powershell
pip install pillow
python H:\github-profile-Art-Net-DAG\scripts\render_brand_assets.py
```

## 2. Profile name & bio

```powershell
gh auth refresh -h github.com -s user
# Open https://github.com/login/device and enter the code shown in the terminal

cd H:\github-profile-Art-Net-DAG
.\scripts\apply-account-meta.ps1
```

Or manually: Name `ArtNet`, Bio `ArtNet studio · bots, automation & web · https://iartnet.ru`.

## 3. Pinned repositories

1. Open https://github.com/Art-Net-DAG
2. **Customize your pins**
3. Select **Art-Net-DAG** and **lending_me** (profile first)
4. Save

Verify:

```powershell
gh api users/Art-Net-DAG --jq '{name,bio,blog}'
```