import subprocess
import sys

def main():
    if len(sys.argv) != 4:
        print("Usage: python main.py <algo> <order> <size>")
        sys.exit(1)

    algo = sys.argv[1]
    order = sys.argv[2]
    size = sys.argv[3]

    # Map algo to corresponding C# executable
    algo_map = {
        'i': 'triinsertion.exe',
        'q': 'trirapide.exe',
        'm': 'trifusion.exe'
    }

    if algo not in algo_map:
        print(f"Unknown algorithm: {algo}")
        sys.exit(1)


    # Run the corresponding C# executable
    command = f"mono ./C#/{algo_map[algo]} {order} {size}"
    try:
        subprocess.run(command, shell=True, check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error running {command}: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()