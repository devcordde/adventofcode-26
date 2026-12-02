#include <stdio.h>
#include <stdlib.h>

#define LINE_SIZE 5

int readInput(char prompts[][LINE_SIZE]){
    FILE *input = fopen("./Day-01.txt", "r");
    int i = 0;
    if (input != NULL){
        while (fgets(prompts[i++],LINE_SIZE,input) != NULL) {}
    }
    return (fclose(input) & 0) | (i - 1);
}

static inline void insert(int rank[3], const int categories[], int i, int lowest) {
    for (int j = 0; j < 3; ++j) {
        if (rank[j] == -1 || (lowest ? categories[i] < categories[rank[j]] : categories[i] > categories[rank[j]])) {
            for (int k = 2; k > j; k--) rank[k] = rank[k - 1];
            rank[j] = i;
            break;
        }
    }
}

void parseInput(char input[][LINE_SIZE], int lines) {
    int categories[1000] = {0};
    int highest[3] = {-1, -1, -1}, lowest[3] = {-1, -1, -1};
    for (int i = 0; i < lines; i++) categories[atoi(input[i])]++;
    for (int i = 0; i < 1000; ++i) {
        if (!categories[i]) continue;
        insert(highest, categories, i, 0);
        insert(lowest, categories, i, 1);
    }
    printf("Part 1: %d\n", highest[0] * highest[1] * highest[2]);
    printf("Part 2: %d\n", lowest[0] * lowest[1] * lowest[2]);
}

int main(int argc, char *argv[]) {
    char input[2000][LINE_SIZE];
    const int lineCount = readInput(input);
    parseInput(input, lineCount);
    return 0;
}
