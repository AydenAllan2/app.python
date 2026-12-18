#include <stdio.h>
int main()
{
    int marks;
    printf("Enter your marks: ");
    scanf("%d", &marks);

    if (marks >= 80 && marks <= 100)
        printf("Grade: A");
    else if (marks >= 70 && marks < 79)
        printf("Grade: B");
    else if (marks >= 60 && marks < 69)
        printf("Grade: C");
    else if (marks >= 50 && marks < 59)
        printf("Grade: D");
    else
        printf("Grade: F");
    return 0;
}