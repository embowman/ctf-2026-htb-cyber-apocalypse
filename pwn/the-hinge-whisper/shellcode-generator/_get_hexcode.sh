#!/bin/sh

if [ -z "$1" ]; then
    echo "Usage: $0 <binary_file>"
    exit 1
fi

hexdump -v -e '"\\" "x" /1 "%02x"' "$1"
echo
