#include <stdio.h>

int main() {
    int tokens, lines;
    float token_density;
    int threshold = 5; // Justification: Average code complexity threshold

    // Input
    printf("Enter total number of tokens: ");
    scanf("%d", &tokens);

    printf("Enter total number of lines: ");
    scanf("%d", &lines);

    // Avoid division by zero
    if (lines == 0) {
        printf("Error: Number of lines cannot be zero.\n");
        return 0;
    }

    // Feature computation
    token_density = (float)tokens / lines;

    // Output results
    printf("\n--- Output ---\n");
    printf("Total Tokens: %d\n", tokens);
    printf("Total Lines: %d\n", lines);
    printf("Token Density: %.2f\n", token_density);

    // Flag generation
    if (token_density > threshold) {
        printf("Is_Token_Heavy: TRUE\n");
    } else {
        printf("Is_Token_Heavy: FALSE\n");
    }

    return 0;
}
