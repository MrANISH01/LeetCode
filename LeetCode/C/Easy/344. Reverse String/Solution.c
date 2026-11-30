void swap(char* a, char* b) {
    char temp 
    = *a;
    *a = *b;
    *b = temp;
}

void reverseString(char* s, int sSize) {
    int n = sSize;
    for (int i = 0; i < n / 2; i++) {
        swap(&s[i], &s[n - 1 - i]);
    }
}