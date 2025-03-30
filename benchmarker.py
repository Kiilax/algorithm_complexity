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

if __name__ == "__main__":
    main()