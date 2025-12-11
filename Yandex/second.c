#include <stdio.h>
#include <stdlib.h>


int mian(int ac, char **argv)
{   
    int i;

    i = 0;
    while (argv[i])
        i++;
    if (ac != i)
        return (1);
    i = 0;
    while (argv[i])
    {
        
        i++;
    }
}