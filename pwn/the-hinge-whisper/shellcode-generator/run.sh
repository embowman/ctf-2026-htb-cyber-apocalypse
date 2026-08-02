docker build -qt shellcode-generator . > /dev/null
docker run --rm shellcode-generator 2>/dev/null
