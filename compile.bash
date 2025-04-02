# !/bin/bash
# compile c code in C/

cd C
make clean
make all
cd ..

cd typescript/src
npx tsc
cd ../..

# Compilation du code C#
echo "Compiling C# code..."
cd C#
if ! command -v mcs &> /dev/null; then
    echo "Error: mcs (Mono C# compiler) is not installed. Please install Mono."
    exit 1
fi
mcs -out:triinsertion.exe triinsertion.cs
mcs -out:trifusion.exe trifusion.cs
mcs -out:trirapide.exe trirapide.cs
cd ..

# Compilation du code Java
echo "Compiling Java code..."
cd java
if ! command -v javac &> /dev/null; then
    echo "Error: javac is not installed. Please install the Java Development Kit (JDK)."
    exit 1
fi
javac triinsertion.java
javac trifusion.java
javac trirapide.java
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

echo "Compilation completed successfully!"