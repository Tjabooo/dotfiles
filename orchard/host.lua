-- orchard host settings for unit-01 (Zenbook S 16)
local function sysfs(p) local f = io.open(p); if not f then return nil end; local v = f:read("l"); f:close(); return v end
local ON_AC = sysfs("/sys/class/power_supply/AC0/online") ~= "0"
local HOME = os.getenv("HOME")

return {
    monitors = {
        { output = "eDP-1", mode = ON_AC and "2880x1800@120" or "2880x1800@60", position = "0x0", scale = 1.5, bitdepth = 10, cm = "srgb" },
        { output = "HDMI-A-1", mode = "1920x1080@60", position = "auto", scale = "auto" },
        { output = "", mode = "preferred", position = "auto", scale = "auto" },
    },
    input = {
        kb_layout  = "us,se",
        kb_options = "grp:win_space_toggle,fkeys:basic_13-24",
        touchpad   = { natural_scroll = false, scroll_factor = 0.2 },   -- same direction as neon (Oliver 12-13)
    },
    devices = {
        { name = "asup1207:00-093a:3012-touchpad", sensitivity = 0.2 },
        { name = "razer-razer-viper-v3-pro",       sensitivity = -0.5 },
    },
    env = { HYPRLAND_USE_FRACTIONAL_SCALE = 1 },
    cursor_size = 24,
    glass_blur = 0.3,   -- Liquid Glass blur: clearer than the default (Oliver 12-13)
    -- tty1 logs in by itself on this machine: the lock screen is the password prompt
    lock_on_start = io.open("/etc/systemd/system/getty@tty1.service.d/unit01-autologin.conf") ~= nil,
    extra = function(o)
        local bin = HOME .. "/.local/bin/"
        hl.bind("SUPER + ALT + A", o.sh("kitty --class archfleet --title Archfleet -e " .. bin .. "archfleet"))
        hl.bind("SUPER + SHIFT + L", o.sh(bin .. "hearth"))
        hl.bind("SUPER + ALT + T", o.sh(bin .. "browser-handoff pick"))
    end,
}
