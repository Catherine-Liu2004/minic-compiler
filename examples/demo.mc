// 答辩演示
int n;
int i = 1;
int sum = 0;
int fact = 1;
read(n);
while (i <= n) {
    sum = sum + i;
    fact = fact * i;
    i = i + 1;
}
write(sum);
write(fact);
if (n - n / 2 * 2 == 0) {
    write(0);
} else {
    write(1);
}
