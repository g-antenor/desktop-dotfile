# dotfiles

![preview](./.config/wallpaper/los-angeles.jpg)

Dark, minimal rice for Arch Linux + i3. **Mountain** color palette — muted tones, monochromatic borders, no distractions.

---

## Stack

| Role | Tool |
|---|---|
| WM | i3 |
| Bar | Polybar |
| Terminal | Kitty |
| Shell | Fish + Starship |
| Editor | Neovim (NvChad) |
| Notifications | Dunst |
| File manager | Yazi |
| Launcher | Rofi / dmenu |
| Screenshot | Flameshot |
| Clipboard | Greenclip |
| Wallpaper | feh |
| System monitor | Btop |
| Fetch | Fastfetch |

## Colors — Mountain

```
bg       #0f0f0f    bg-alt   #242424
fg       #f0f0f0    fg-dim   #555555
cyan     #8aabac    purple   #8f8aac
border   #3b3b3b    urgent   #cc2222
```

## Keybinds

> Mod = Super

| Key | Action |
|---|---|
| `Mod + Enter` | Kitty (fish) |
| `Mod + d` | dmenu |
| `Mod + Shift + e` | Yazi (file manager) |
| `Mod + Shift + v` | Greenclip clipboard history |
| `Mod + f` | Fullscreen toggle |
| `Mod + e` | Split toggle |
| `Mod + h / v` | Split horizontal / vertical |
| `Mod + r` | Resize mode |
| `Mod + Shift + q` | Kill window |
| `Mod + Shift + space` | Float toggle |
| `Mod + 1–0` | Switch workspace |
| `Mod + Shift + 1–0` | Move window to workspace |
| `Mod + n` | Notification history |
| `Mod + Shift + n` | Clear all notifications |
| `Print` | Flameshot GUI |
| `Mod + m` | Waydroid (Weston) |
| `Mod + Shift + r` | Restart i3 |
| `Mod + Shift + x` | Exit i3 |

## Install

```bash
curl -fsSL https://raw.githubusercontent.com/g-antenor/dotfiles/master/install.sh | bash
```

Or clone and run manually:

```bash
git clone https://github.com/g-antenor/dotfiles.git ~/dotfiles
cd ~/dotfiles
bash install.sh
```

> Tested on a fresh Arch install with `base-devel` and `git` already present.
