# Compiler
CC = gcc
CFLAGS = -Wall
BIN_DIR = bin

# Trouver tous les fichiers .c dans le dossier actuel
SRC_FILES := $(wildcard *.c)
EXECUTABLES := $(patsubst %.c, $(BIN_DIR)/%, $(SRC_FILES))

# Règle principale : compiler tous les exécutables
all: $(BIN_DIR) $(EXECUTABLES)

# Règle de compilation
$(BIN_DIR)/%: %.c
	$(CC) $(CFLAGS) $< -o $@

# Création du dossier bin/ si nécessaire
$(BIN_DIR):
	mkdir -p $(BIN_DIR)

# Nettoyage
clean:
	rm -rf $(BIN_DIR)

.PHONY: all clean
