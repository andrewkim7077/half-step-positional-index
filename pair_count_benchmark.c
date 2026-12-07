/* MIT licensed. Compare checked pair-count methods on identical inputs. */
#include <inttypes.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

typedef bool (*pair_counter)(int32_t, int32_t *);

static bool count_halved(int32_t n, int32_t *result)
{
    if (n < 0) return false;
    if (n < 2) {
        *result = 0;
        return true;
    }
    int32_t a = n;
    int32_t b = n - 1;
    if (a % 2 == 0) a /= 2;
    else b /= 2;
    if (a > INT32_MAX / b) return false;
    *result = a * b;
    return true;
}

static bool count_widened(int32_t n, int32_t *result)
{
    if (n < 0) return false;
    int64_t count = (int64_t)n * (n - 1) / 2;
    if (count > INT32_MAX) return false;
    *result = (int32_t)count;
    return true;
}

static bool boundary_checks(void)
{
    int32_t a, b;
    if (count_halved(-1, &a) || count_widened(-1, &b)) return false;
    for (int32_t n = 0; n <= 65536; ++n) {
        if (!count_halved(n, &a) || !count_widened(n, &b) || a != b) return false;
    }
    return (int64_t)46341 * 46340 <= INT32_MAX
        && (int64_t)46342 * 46341 > INT32_MAX
        && count_halved(46342, &a)
        && a == 1073767311
        && count_halved(65536, &a)
        && a == 2147450880
        && !count_halved(65537, &a)
        && !count_widened(65537, &b);
}

static uint64_t measure(const char *label, pair_counter count)
{
    uint64_t checksum = 0;
    clock_t start = clock();
    for (int pass = 0; pass < 250; ++pass) {
        for (int32_t n = 1; n <= 65536; ++n) {
            int32_t result;
            if (!count(n, &result)) exit(EXIT_FAILURE);
            checksum += (uint32_t)result;
        }
    }
    clock_t finish = clock();
    if (start == (clock_t)-1 || finish == (clock_t)-1) exit(EXIT_FAILURE);
    printf("%s: %.6f CPU seconds, checksum=%" PRIu64 "\n",
           label, (double)(finish - start) / CLOCKS_PER_SEC, checksum);
    return checksum;
}

int main(void)
{
    if (!boundary_checks()) {
        fputs("Boundary checks failed.\n", stderr);
        return EXIT_FAILURE;
    }
    puts("Boundary and agreement checks passed.");
    uint64_t halved = measure("Checked parity halving", count_halved);
    uint64_t widened = measure("Checked widened product", count_widened);
    return halved == widened ? EXIT_SUCCESS : EXIT_FAILURE;
}
