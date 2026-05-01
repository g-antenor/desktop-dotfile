#!/usr/bin/env bash
set -euo pipefail

DOTFILES_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# ── colors ──────────────────────────────────────────────────────────────────
CYAN='\033[0;36m'; BOLD='\033[1m'; RESET='\033[0m'
info()    { echo -e "${CYAN}${BOLD}==> ${RESET}${BOLD}$*${RESET}"; }
success() { echo -e "${CYAN}${BOLD}  ✓ ${RESET}$*"; }

# ── 1. pacman packages ───────────────────────────────────────────────────────
info "Installing packages (pacman)"

PKGS=(
  # WM + compositor
  i3-wm i3lock xss-lock dex

  # Bar
  polybar

  # Terminal + shell
  kitty fish starship

  # Editor
  neovim

  # Launcher
  rofi dmenu

  # Notifications
  dunst

  # File manager
  yazi ffmpegthumbnailer unarr jq poppler fd ripgrep fzf zoxide

  # Fonts
  ttf-jetbrains-mono-nerd ttf-nerd-fonts-symbols

  # Clipboard
  xclip xdotool

  # Screenshot
  flameshot

  # Wallpaper
  feh

  # Audio
  pipewire pipewire-pulse wireplumber

  # Network
  networkmanager network-manager-applet

  # Utilities
  btop fastfetch xsetroot xorg-xsetroot
)

sudo pacman -Syu --needed --noconfirm "${PKGS[@]}"
success "pacman packages installed"

# ── 2. AUR packages (yay) ────────────────────────────────────────────────────
if ! command -v yay &>/dev/null; then
  info "Installing yay (AUR helper)"
  tmp=$(mktemp -d)
  git clone --depth=1 https://aur.archlinux.org/yay.git "$tmp/yay"
  (cd "$tmp/yay" && makepkg -si --noconfirm)
  rm -rf "$tmp"
  success "yay installed"
fi

info "Installing AUR packages"

AUR_PKGS=(
  greenclip       # clipboard manager
  wiremix-bin     # TUI volume mixer (polybar click)
)

yay -S --needed --noconfirm "${AUR_PKGS[@]}"
success "AUR packages installed"

# ── 3. Link dotfiles ─────────────────────────────────────────────────────────
info "Linking dotfiles → ~/.config"

link() {
  local src="$DOTFILES_DIR/.config/$1"
  local dst="$HOME/.config/$1"
  mkdir -p "$(dirname "$dst")"
  # back up existing config only if it is a real dir/file, not our symlink
  if [[ -e "$dst" && ! -L "$dst" ]]; then
    mv "$dst" "${dst}.bak.$(date +%s)"
    echo "  backed up $dst"
  fi
  ln -sfn "$src" "$dst"
  success "$1"
}

link i3
link polybar
link kitty
link fish
link starship.toml
link nvim
link rofi
link dunst
link yazi
link btop
link lazygit
link lazydocker
link git
link gtk-3.0
link gtk-4.0
link scripts

# ── 4. Wallpaper directory ───────────────────────────────────────────────────
info "Setting up wallpaper"

mkdir -p "$HOME/Downloads"
# copy bundled wallpaper if no wallpaper exists yet
if [[ ! -f "$HOME/Downloads/wp1825941-los-angeles-wallpapers.jpg" ]]; then
  if [[ -f "$DOTFILES_DIR/losangeles.jpg" ]]; then
    cp "$DOTFILES_DIR/losangeles.jpg" \
       "$HOME/Downloads/wp1825941-los-angeles-wallpapers.jpg"
    success "wallpaper copied to ~/Downloads"
  fi
fi

# ── 5. Default shell → fish ──────────────────────────────────────────────────
if [[ "$SHELL" != "$(command -v fish)" ]]; then
  info "Setting fish as default shell"
  FISH_BIN="$(command -v fish)"
  grep -qxF "$FISH_BIN" /etc/shells || echo "$FISH_BIN" | sudo tee -a /etc/shells
  chsh -s "$FISH_BIN"
  success "default shell set to fish (re-login to apply)"
fi

# ── 6. Enable NetworkManager ─────────────────────────────────────────────────
info "Enabling NetworkManager"
sudo systemctl enable --now NetworkManager
success "NetworkManager active"

# ── 7. NvChad (submodule) ────────────────────────────────────────────────────
info "Initialising Neovim / NvChad"

# The nvim config is a git submodule; initialise it if not already
if [[ -f "$DOTFILES_DIR/.config/nvim/.git" || -d "$DOTFILES_DIR/.config/nvim/.git" ]]; then
  git -C "$DOTFILES_DIR" submodule update --init --recursive
  success "NvChad submodule updated"
else
  success "NvChad already present (standalone clone)"
fi

echo ""
echo -e "${CYAN}${BOLD}All done.${RESET} Log out and start i3 to enjoy the rice."
