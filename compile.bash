# !/bin/bash
# compile c code in C/

cd C
make clean
make all

echo -e "\e[42mCompilation of C code completed successfully!\e[0m"

cd ..

cd typescript/src
npx tsc

echo -e "\e[42mCompilation of typescript code completed successfully!\e[0m"

cd ../..

# Compilation du code C#
echo "Compiling C# code..."
cd csharp
mcs -optimize+ -debug- -unsafe -codepage:utf8 -langversion:latest -out:Main.exe Main.cs Algorithms/*.cs Generator/*.cs
# print in green background
echo -e "\e[42mCompilation of C# code completed successfully!\e[0m"

cd ..

# Compilation du code Java
echo "Compiling Java code..."
cd java
if ! command -v javac &> /dev/null; then
    echo "Error: javac is not installed. Please install the Java Development Kit (JDK)."
    exit 1
fi
javac *.java
echo -e "\e[42mCompilation of Java completed successfully!\e[0m"

cd ..

# Vérification des scripts Python
echo "Checking Python scripts..."
cd python
if ! command -v python3 &> /dev/null; then
    echo "Error: python3 is not installed. Please install Python 3."
    exit 1
fi
python3 -m py_compile main.py triinsertion.py trifusion.py trirapide.py
cd ..

echo -e "\e[42mCompilation completed successfully!\e[0m"