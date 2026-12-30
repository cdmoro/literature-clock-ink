#!/bin/sh
# Display the generated minute image using the Kindle's image viewer.
# Run from an existing terminal session on the device.
set -f
root=$(CDPATH= cd "$(dirname "$0")" && pwd) || exit 1
if [ ! -r "$root/player.conf" ]; then
    echo "Missing player.conf beside play.sh" >&2
    exit 1
fi
{
    IFS= read -r mode
    IFS= read -r locales
} < "$root/player.conf"
if [ -z "$locales" ]; then
    echo "No locales configured" >&2
    exit 1
fi
case "$mode" in single|rotate) ;; *) echo "Invalid player mode" >&2; exit 1 ;; esac

show_minute() {
    stamp=$1
    shift
    hh=${stamp%??}
    mm=${stamp#??}
    hour=${hh#0}; hour=${hour:-0}
    minute=${mm#0}; minute=${minute:-0}
    if [ "$mode" = rotate ]; then
        index=$(( (hour * 60 + minute) % $# ))
    else
        index=0
    fi
    shift "$index"
    locale=$1
    count=1
    if [ -r "$root/$locale/counts.txt" ]; then
        line=$((hour * 60 + minute + 1))
        count=$(sed -n "${line}p" "$root/$locale/counts.txt")
        count=${count:-1}
    fi
    day=$(date +%j)
    day=${day#0}; day=${day#0}; day=${day:-1}
    year=$(date +%Y)
    variant=$(awk -v y="$year" -v d="$day" -v h="$hour" -v m="$minute" -v n="$count" 'BEGIN {
        s = ((y * 366 + d) * 1440 + h * 60 + m) % 2147483647
        s = (s * 48271) % 2147483647
        s = (s * 48271) % 2147483647
        printf "%d", s % n + 1
    }')
    suffix="-$variant"
    image="$root/$locale/$stamp$suffix.png"
    if [ ! -r "$image" ]; then
        echo "Image unavailable: $image" >&2
        return 1
    fi
    eips -g "$image" -f
}

case "${1:-}" in
    --once)
        stamp=$(date +%H%M) || exit 1
        set -- $locales
        show_minute "$stamp" "$@"
        exit $?
        ;;
    "") ;;
    *) echo "Usage: sh play.sh [--once]" >&2; exit 2 ;;
esac
last=
while :; do
    stamp=$(date +%H%M) || exit 1
    if [ "$stamp" != "$last" ]; then
        set -- $locales
        if show_minute "$stamp" "$@"; then last=$stamp; fi
    fi
    sleep 2
done
