# !/bin/bash
# compile c code in C/

cd C
make clean
make all
cd ..

cd typescript/src
npx tsc