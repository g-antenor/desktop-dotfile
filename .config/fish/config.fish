starship init fish | source
set -gx EDITOR nvim
set -gx VISUAL nvim

# Força o uso da NVIDIA para renderização EGL/GL
set -gx __GLX_VENDOR_LIBRARY_NAME nvidia
set -gx __GL_GSYNC_ALLOWED 0
set -gx __GL_VRR_ALLOWED 0

if status is-interactive
    fastfetch
end

function y
	set tmp (mktemp -t "yazi-cwd.XXXXXX")
	yazi $argv --cwd-file="$tmp"
	if set cwd (command cat -- "$tmp"); and [ -n "$cwd" ]; and [ "$cwd" != "$PWD" ]
		builtin cd -- "$cwd"
	end
	rm -f -- "$tmp"
end

# Mountain Colors for Fish Shell
set -U fish_color_normal #f0f0f0
set -U fish_color_command #8f8aac
set -U fish_color_quote #8aabac
set -U fish_color_redirection #ac8a8c
set -U fish_color_end #4c4c4c
set -U fish_color_error #ac8a8c
set -U fish_color_param #f0f0f0
set -U fish_color_comment #4c4c4c
set -U fish_color_selection --background=#4c4c4c
set -U fish_color_search_match --background=#4c4c4c
set -U fish_color_operator #8aabac
set -U fish_color_escape #ac8a8c
set -U fish_color_autosuggestion #4c4c4c
