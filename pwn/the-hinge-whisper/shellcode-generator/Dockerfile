FROM --platform=linux/amd64 alpine:latest AS base

RUN apk add --no-cache nasm

WORKDIR /app

FROM --platform=linux/amd64 base

COPY shell.asm .

COPY _get_hexcode.sh get_hexcode.sh

RUN nasm shell.asm

CMD ["./get_hexcode.sh", "shell"]
