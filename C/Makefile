# Compiler and flags
CC = gcc
CFLAGS = -Wall -Wextra -g -I./src/headers

# Directories
SRC_DIR = src
BUILD_DIR = src/build
BIN_DIR = src/bin
ALGOS_DIR = src/algos
HEADERS_DIR = src/headers

# Executables
EXECUTABLES = main test main_complexity
BINARIES = $(addprefix $(BIN_DIR)/,$(EXECUTABLES))

# Object files
MAIN_OBJ = $(BUILD_DIR)/main.o
TEST_OBJ = $(BUILD_DIR)/test.o
COMPLEXITY_OBJ = $(BUILD_DIR)/main_complexity.o
UTILS_OBJ = $(BUILD_DIR)/utils.o
ALGO_OBJS = $(BUILD_DIR)/insertionSort.o $(BUILD_DIR)/mergeSort.o $(BUILD_DIR)/quickSort.o

# Default target
all: $(BIN_DIR) $(BUILD_DIR) $(BINARIES)

# Create necessary directories
$(BIN_DIR):
	mkdir -p $(BIN_DIR)

$(BUILD_DIR):
	mkdir -p $(BUILD_DIR)

# Main executable
$(BIN_DIR)/main: $(MAIN_OBJ) $(UTILS_OBJ) $(ALGO_OBJS)
	$(CC) $(CFLAGS) $^ -o $@

# Test executable
$(BIN_DIR)/test: $(TEST_OBJ) $(UTILS_OBJ) $(ALGO_OBJS)
	$(CC) $(CFLAGS) $^ -o $@

# Complexity executable
$(BIN_DIR)/main_complexity: $(COMPLEXITY_OBJ) $(UTILS_OBJ) $(ALGO_OBJS)
	$(CC) $(CFLAGS) $^ -o $@

# Pattern rule for object files in build directory
$(BUILD_DIR)/%.o: $(SRC_DIR)/%.c $(HEADERS_DIR)/*.h
	$(CC) $(CFLAGS) -c $< -o $@

$(BUILD_DIR)/%.o: $(ALGOS_DIR)/%.c $(HEADERS_DIR)/*.h
	$(CC) $(CFLAGS) -c $< -o $@

# Clean
clean:
	rm -rf $(BUILD_DIR)/*.o $(BINARIES)

.PHONY: all clean