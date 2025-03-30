#!/bin/python3
import subprocess
import random

def time_command(command):
    """
    Fonction pour mesurer le temps d'exécution et la consommation mémoire
    :param command: commande à exécuter
    """
    result = subprocess.run("/usr/bin/time -f'%U %M' "+command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    res = result.stderr.decode("utf-8")
    return res.split("\n")[0].split(" ")
    
# Main 
def main():
    print(",".join(["xp","taille","time","memory"]))
    for xp in range(1, 20):
        taille = random.randint(1000, 10000)
        output = time_command("python3 recherche.py {0}".format(taille))
        print(",".join([str(s) for s in [xp,taille]+output]), flush=True)

if __name__ == "__main__":
    main()